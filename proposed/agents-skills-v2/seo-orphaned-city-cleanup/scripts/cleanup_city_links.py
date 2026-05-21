#!/usr/bin/env python3
"""
Nettoie TOUS les liens ville — TOUS les patterns :
  /content/prestation/[service]/[ville]-[codepostal]
  /content/trade/[metier]/[ville]-[codepostal]
  Et tout autre /content/*/[slug]/[ville]-[codepostal]

Sauf les articles (dates type avril-2025, mars-2025)
"""
import os
import re
from pathlib import Path
from collections import defaultdict

# Résolution dynamique du vault (D:\Claude depuis 14/04/2026)
# Priorité : variable d'env CLAUDE_VAULT → mount Cowork (glob /sessions/*/mnt/D:--Claude) → fallback cwd
def _resolve_vault():
    env = os.environ.get("CLAUDE_VAULT")
    if env and Path(env).is_dir():
        return Path(env)
    for base in Path("/sessions").glob("*/mnt/D:--Claude"):
        if base.is_dir():
            return base
    # Fallback : cwd si exécuté depuis le vault
    cwd = Path.cwd()
    for parent in [cwd] + list(cwd.parents):
        if (parent / "seo-monitor").is_dir() and (parent / "CLAUDE.md").is_file():
            return parent
    raise RuntimeError("Vault Claude introuvable — définir CLAUDE_VAULT ou lancer depuis D:\\Claude")

VAULT = _resolve_vault()
PAGES_DIR = VAULT / "seo-monitor" / "pages"

# Mois français pour exclure les faux positifs (dates d'articles)
MOIS_FR = {'janvier', 'fevrier', 'mars', 'avril', 'mai', 'juin',
           'juillet', 'aout', 'septembre', 'octobre', 'novembre', 'decembre'}

def is_date_not_city(slug):
    """Vérifie si le slug est une date (avril-2025) et non une ville"""
    parts = slug.rsplit('-', 1)
    if len(parts) == 2 and parts[0].lower() in MOIS_FR:
        return True
    return False

# Patterns à supprimer — TOUT /content/*/[slug]/[ville]-[codepostal]
# Sauf /content/article/ qui contient des dates
CITY_URL_PATTERN = re.compile(
    r'^- https?://needhelp\.com/content/(?!article/)([^/]+/[^/]+/[a-z][a-z-]*-\d{4,5})\n?',
    re.MULTILINE
)
CITY_LINK_PATTERN = re.compile(
    r'^- \[.+?\]\(/content/(?!article/)([^/]+/[^/]+/[a-z][a-z-]*-\d{4,5})\)\n?',
    re.MULTILINE
)

# H3 Autres villes dans Hn structure
HN_AUTRES_VILLES = re.compile(r'^\s+-\s+H3\s*:\s*Autres villes\n?', re.MULTILINE)

stats = {
    "files_scanned": 0,
    "files_modified": 0,
    "links_removed": 0,
    "cities_found": set(),
    "patterns_found": defaultdict(int),
    "files_detail": defaultdict(int),
}

for md_file in sorted(PAGES_DIR.glob("*.md")):
    stats["files_scanned"] += 1
    content = md_file.read_text(encoding="utf-8")
    original = content
    file_removed = 0

    for pattern in [CITY_URL_PATTERN, CITY_LINK_PATTERN]:
        matches = pattern.findall(content)
        for match in matches:
            # Extract city name from the path
            city_match = re.search(r'/([a-z][a-z-]*)-\d{4,5}$', '/' + match)
            if city_match:
                city = city_match.group(1)
                if not is_date_not_city(city + '-0000'):
                    stats["cities_found"].add(city)
            # Extract pattern type (prestation or trade)
            pattern_type = match.split('/')[0]
            stats["patterns_found"][pattern_type] += 1
            file_removed += 1
        content = pattern.sub('', content)

    # Clean "### Autres villes" if empty
    content = re.sub(r'### Autres villes\n(?=\s*###|\s*##|\s*\n##|\s*_Total|\s*$)', '', content)
    content = HN_AUTRES_VILLES.sub('', content)

    # Fix double blank lines
    content = re.sub(r'\n{3,}', '\n\n', content)

    # Update counts
    if file_removed > 0:
        def update_link_count(m):
            return f'internal_links_count: {max(0, int(m.group(1)) - file_removed)}'
        content = re.sub(r'internal_links_count: (\d+)', update_link_count, content)

        def update_total(m):
            new_count = max(0, int(m.group(1)) - file_removed)
            new_unique = max(0, int(m.group(2)) - file_removed)
            return f'_Total : {new_count} liens internes ({new_unique} uniques)_'
        content = re.sub(r'_Total : (\d+) liens internes \((\d+) uniques\)_', update_total, content)
        content = re.sub(
            r'_Total : (\d+) URLs uniques pour le site live_',
            lambda m: f'_Total : {max(0, int(m.group(1)) - file_removed)} URLs uniques pour le site live_',
            content
        )

    if content != original:
        md_file.write_text(content, encoding="utf-8")
        stats["files_modified"] += 1
        stats["links_removed"] += file_removed
        stats["files_detail"][md_file.name] = file_removed

print(f"{'='*60}")
print(f"NETTOYAGE v2 TERMINÉ")
print(f"{'='*60}")
print(f"Fichiers scannés:  {stats['files_scanned']}")
print(f"Fichiers modifiés: {stats['files_modified']}")
print(f"Liens supprimés:   {stats['links_removed']}")
print(f"Villes trouvées:   {len(stats['cities_found'])}")
print(f"\nPatterns par type:")
for ptype, count in sorted(stats["patterns_found"].items()):
    print(f"  /content/{ptype}/: {count} liens")
print(f"\nVilles: {', '.join(sorted(stats['cities_found']))}")
print(f"\nDétail fichiers modifiés:")
for fname, count in sorted(stats["files_detail"].items(), key=lambda x: -x[1])[:20]:
    print(f"  {fname}: {count} liens supprimés")
if len(stats["files_detail"]) > 20:
    print(f"  ... et {len(stats['files_detail']) - 20} autres fichiers")

# Vérification
print(f"\n{'='*60}")
print(f"VÉRIFICATION")
print(f"{'='*60}")
import subprocess
result = subprocess.run(
    ['grep', '-roh', r'/content/\(prestation\|trade\)/[^/]*/[a-z][a-z-]*-[0-9]\{4,5\}'] +
    [str(f) for f in PAGES_DIR.glob("*.md")],
    capture_output=True, text=True
)
remaining = len(result.stdout.strip().split('\n')) if result.stdout.strip() else 0
print(f"Liens ville restants: {remaining}")
if remaining == 0:
    print("✅ OBJECTIF ATTEINT: 0 lien ville")
else:
    print(f"⚠️  {remaining} liens restants!")
    for line in result.stdout.strip().split('\n')[:10]:
        print(f"  {line}")
