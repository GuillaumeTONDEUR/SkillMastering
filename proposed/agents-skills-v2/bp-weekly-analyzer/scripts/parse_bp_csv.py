#!/usr/bin/env python3
"""
Parse le CSV export du Google Sheet "BP Growth_Marketing - Ads Report Auto - Report - B2C"
et produit un JSON structuré avec Landing, actuel, N-1, MoM, et Q comparisons.

Usage:
    python parse_bp_csv.py <chemin_csv> [--month YYYY-MM] [--output json|markdown]

Le CSV utilise des narrow no-break spaces (U+202F) comme séparateurs de milliers.
"""

import csv
import json
import re
import sys
import os
from datetime import datetime, date

sys.stdout.reconfigure(encoding='utf-8')

# ── Parsing helpers ──────────────────────────────────────────────────────────

def parse_number(s):
    """Parse une valeur numérique du CSV, gère les espaces insécables et formats FR."""
    if not s or s.strip() in ('#DIV/0!', '#REF!', '#N/A', ''):
        return None
    # Supprime tout sauf chiffres, virgule, point, tiret
    s = s.replace(',', '.')
    s = re.sub(r'[^\d.\-]', '', s)
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None

def is_rate_metric(metric_name):
    """Identifie les métriques qui sont des ratios/taux (pas des volumes)."""
    rate_keywords = ['CVR', 'ROAS', 'CAC', 'CPJ', 'CPA', 'CA/session', 'CA/Sessions', '% GMV', 'CPM']
    return any(kw.lower() in metric_name.lower() for kw in rate_keywords)

def is_cost_metric(metric_name):
    """Identifie les métriques de coût (où une hausse est négative)."""
    cost_keywords = ['CAC', 'CPJ', 'CPA', 'Spent', 'Adwords', 'Ads', 'Budget', 'CPM']
    return any(kw.lower() in metric_name.lower() for kw in cost_keywords)

# ── Column detection ─────────────────────────────────────────────────────────

MONTH_MAP_FR = {
    'janv': 1, 'févr': 2, 'mars': 3, 'avr': 4,
    'mai': 5, 'juin': 6, 'juil': 7, 'août': 8,
    'sept': 9, 'oct': 10, 'nov': 11, 'déc': 12
}

def detect_month_columns(header_row):
    """Détecte les indices de colonnes pour chaque mois à partir de la ligne d'en-tête 3."""
    columns = {}
    for i, val in enumerate(header_row):
        val = val.strip()
        if not val or val == 'LANDING':
            if val == 'LANDING':
                columns['_landing_marker'] = i
            continue
        # Format "avr.-26" ou "mars-25"
        for prefix, month_num in MONTH_MAP_FR.items():
            if val.lower().startswith(prefix):
                match = re.search(r'(\d{2})$', val)
                if match:
                    year = 2000 + int(match.group(1))
                    key = f"{year}-{month_num:02d}"
                    if key not in columns:
                        columns[key] = i
                break
    return columns

def detect_current_month(header_row_2, header_row_3):
    """Détecte le mois en cours et les colonnes Landing/Actuel."""
    landing_col = None
    current_month = None

    # Cherche "LANDING" dans header_row_3
    for i, val in enumerate(header_row_3):
        if val.strip() == 'LANDING':
            landing_col = i
            break

    if landing_col is None:
        return None, None, None

    # La colonne juste avant LANDING devrait être le dernier mois complet
    # La colonne BI = landing_col - 1 dans certains cas, ou landing_col lui-même
    # En pratique: BI = col juste avant le label "LANDING" contenant des données
    # BJ = col juste après LANDING

    # Cherche le mois dans header_row_2 autour de LANDING
    bi_col = landing_col  # La colonne du landing estimé
    bj_col = landing_col + 1  # La colonne des données actuelles

    # Détecte le mois depuis header_row_2
    for i in range(max(0, landing_col - 3), min(len(header_row_2), landing_col + 5)):
        val = header_row_2[i].strip()
        match = re.match(r'(\d{4})\s+M(\d{2})', val)
        if match:
            year = int(match.group(1))
            month = int(match.group(2))
            current_month = f"{year}-{month:02d}"

    return current_month, bi_col, bj_col

def detect_quarterly_columns(header_row_3):
    """Détecte les colonnes de comparaison Q1 N-1 vs Q1 actuel + Delta."""
    q_cols = {}
    # Cherche les patterns "Q1 20XX" dans les en-têtes
    for i, val in enumerate(header_row_3):
        val = val.strip()
        if not val:
            continue
        # Match Q1 year patterns
        q_match = re.match(r'Q(\d)\s+(\d{4})', val)
        if q_match:
            quarter = q_match.group(1)
            year = int(q_match.group(2))
            q_cols[f"Q{quarter}_{year}"] = i
        elif val == 'Delta':
            # Premier Delta trouvé après les Q = delta Q
            if 'q_delta' not in q_cols:
                q_cols['q_delta'] = i
    return q_cols

# ── Main parsing ─────────────────────────────────────────────────────────────

def parse_bp_csv(csv_path):
    """Parse le CSV complet et retourne les données structurées."""
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        rows = list(reader)

    if len(rows) < 4:
        raise ValueError("Le CSV doit avoir au moins 4 lignes (3 headers + données)")

    header_1 = rows[0]
    header_2 = rows[1]
    header_3 = rows[2]

    # Detect columns
    month_cols = detect_month_columns(header_3)
    current_month, bi_col, bj_col = detect_current_month(header_2, header_3)
    q_cols = detect_quarterly_columns(header_3)

    if current_month is None:
        # Fallback: dernier mois avec "2026 M" dans header_2
        for i, val in enumerate(header_2):
            match = re.match(r'(\d{4})\s+M(\d{2})', val.strip())
            if match:
                current_month = f"{int(match.group(1))}-{int(match.group(2)):02d}"

    # Calculate comparison periods
    cur_year, cur_month_num = map(int, current_month.split('-'))
    same_month_n1 = f"{cur_year - 1}-{cur_month_num:02d}"
    prev_month_num = cur_month_num - 1 if cur_month_num > 1 else 12
    prev_month_year = cur_year if cur_month_num > 1 else cur_year - 1
    prev_month = f"{prev_month_year}-{prev_month_num:02d}"

    # Parse data rows
    metrics = []
    for row in rows[3:]:
        if len(row) < max(bi_col + 1, bj_col + 1, 3):
            continue

        geo = row[0].strip()
        segment = row[1].strip()
        metric_name = row[2].strip()

        if not metric_name:
            continue

        landing_raw = row[bi_col].strip() if bi_col < len(row) else ''
        actuel_raw = row[bj_col].strip() if bj_col < len(row) else ''

        landing = parse_number(landing_raw)
        actuel = parse_number(actuel_raw)

        if landing is None and actuel is None:
            continue

        # Same month N-1
        n1_col = month_cols.get(same_month_n1)
        n1_val = parse_number(row[n1_col]) if n1_col and n1_col < len(row) else None
        n1_raw = row[n1_col].strip() if n1_col and n1_col < len(row) else ''

        # Previous month
        prev_col = month_cols.get(prev_month)
        prev_val = parse_number(row[prev_col]) if prev_col and prev_col < len(row) else None
        prev_raw = row[prev_col].strip() if prev_col and prev_col < len(row) else ''

        # Q comparisons — find the two Q columns dynamically
        q1_n1_val = None
        q1_cur_val = None
        q_delta_raw = ''
        q_years = sorted([k for k in q_cols if k.startswith('Q')], key=lambda x: q_cols[x])
        if len(q_years) >= 2:
            q_n1_key = q_years[0]  # Earlier year
            q_cur_key = q_years[1]  # Current year
            q_n1_col = q_cols[q_n1_key]
            q_cur_col = q_cols[q_cur_key]
            if q_n1_col < len(row):
                q1_n1_val = parse_number(row[q_n1_col])
            if q_cur_col < len(row):
                q1_cur_val = parse_number(row[q_cur_col])
        if 'q_delta' in q_cols and q_cols['q_delta'] < len(row):
            q_delta_raw = row[q_cols['q_delta']].strip()

        # Compute YoY
        yoy_landing = None
        if landing is not None and n1_val is not None and n1_val != 0:
            yoy_landing = ((landing / n1_val) - 1) * 100

        # Compute MoM (Landing vs previous month)
        mom = None
        if landing is not None and prev_val is not None and prev_val != 0:
            mom = ((landing / prev_val) - 1) * 100

        # Completion ratio
        completion = None
        if actuel is not None and landing is not None and landing != 0:
            completion = (actuel / landing) * 100

        # Alert level
        alert = None
        is_rate = is_rate_metric(metric_name)
        is_cost = is_cost_metric(metric_name)

        if yoy_landing is not None:
            if metric_name == 'ROAS HT' and landing is not None and landing < 1:
                alert = 'critical'
            elif is_cost and yoy_landing > 30:
                alert = 'critical'
            elif is_cost and yoy_landing > 15:
                alert = 'warning'
            elif not is_cost and not is_rate and yoy_landing < -20:
                alert = 'critical'
            elif not is_cost and not is_rate and yoy_landing < -10:
                alert = 'warning'
            elif is_rate and 'ROAS' in metric_name and yoy_landing < -30:
                alert = 'critical'
            elif is_rate and 'ROAS' in metric_name and yoy_landing < -15:
                alert = 'warning'

        metrics.append({
            'geo': geo,
            'segment': segment,
            'metric': metric_name,
            'landing': landing,
            'landing_raw': landing_raw,
            'actuel': actuel,
            'actuel_raw': actuel_raw,
            'n1': n1_val,
            'n1_raw': n1_raw,
            'prev_month': prev_val,
            'prev_month_raw': prev_raw,
            'yoy_pct': round(yoy_landing, 1) if yoy_landing is not None else None,
            'mom_pct': round(mom, 1) if mom is not None else None,
            'completion_pct': round(completion, 0) if completion is not None else None,
            'q1_n1': q1_n1_val,
            'q1_current': q1_cur_val,
            'q_delta_raw': q_delta_raw,
            'is_rate': is_rate,
            'is_cost': is_cost,
            'alert': alert,
        })

    return {
        'current_month': current_month,
        'same_month_n1': same_month_n1,
        'prev_month': prev_month,
        'completion_pct': metrics[0]['completion_pct'] if metrics else None,
        'total_rows': len(rows) - 3,
        'metrics_parsed': len(metrics),
        'metrics': metrics,
    }


def generate_markdown_report(data):
    """Génère le rapport Markdown structuré."""

    cur = data['current_month']
    n1 = data['same_month_n1']
    prev = data['prev_month']
    completion = data.get('completion_pct', '?')

    lines = []
    lines.append(f"# Analyse BP Growth — Landing {cur}")
    lines.append(f"")
    lines.append(f"**Réalisation** : ~{completion}% du mois")
    lines.append(f"**Comparaisons** : vs {n1} (N-1) | vs {prev} (MoM) | Q1 YoY")
    lines.append("")

    # Group by section
    sections = [
        ("Core FR B2C", lambda m: m['geo'] == 'FR' and m['segment'] in ('All','B2C','B2C_Primo','All_Primo','','FR')),
        ("Google Ads B2C", lambda m: 'Google Ads' in m['segment']),
        ("SEO & CRM", lambda m: m['segment'] in ('SEO- B2C','CRM- B2C')),
        ("Canal Retail (AdminTag)", lambda m: 'AdminTag' in m['segment']),
        ("Canaux secondaires", lambda m: m['segment'] in ('Bing Ads - B2C','Affiliation','FacebookAds')),
        ("Partenaires Retail", lambda m: m['segment'] in ('BricoDépot- Quotation','Castorama - Quotation','IKEA')),
        ("Budget", lambda m: m['metric'] in ('Total','Ads','Ads Internationnal') or (m['segment'] == 'FR' and m['metric'] == 'Adwords')),
    ]

    # Alerts summary
    criticals = [m for m in data['metrics'] if m['alert'] == 'critical']
    warnings = [m for m in data['metrics'] if m['alert'] == 'warning']

    if criticals or warnings:
        lines.append("## 🚨 Alertes")
        lines.append("")
        for m in criticals:
            yoy = f"{m['yoy_pct']:+.1f}%" if m['yoy_pct'] is not None else "N/C"
            lines.append(f"- 🔴 **{m['segment']} {m['metric']}** : Landing {m['landing_raw']} (YoY {yoy})")
        for m in warnings:
            yoy = f"{m['yoy_pct']:+.1f}%" if m['yoy_pct'] is not None else "N/C"
            lines.append(f"- 🟠 **{m['segment']} {m['metric']}** : Landing {m['landing_raw']} (YoY {yoy})")
        lines.append("")

    # Sections
    for title, filter_fn in sections:
        section_metrics = [m for m in data['metrics'] if filter_fn(m)]
        if not section_metrics:
            continue

        lines.append(f"## {title}")
        lines.append("")
        lines.append(f"| Segment | Métrique | Landing | N-1 ({n1}) | YoY | MoM | Réalisé |")
        lines.append(f"|---------|----------|---------|-----------|-----|-----|---------|")

        for m in section_metrics:
            yoy = f"{m['yoy_pct']:+.1f}%" if m['yoy_pct'] is not None else "—"
            mom = f"{m['mom_pct']:+.1f}%" if m['mom_pct'] is not None else "—"
            comp = f"{m['completion_pct']:.0f}%" if m['completion_pct'] is not None else "—"
            flag = ""
            if m['alert'] == 'critical': flag = " 🔴"
            elif m['alert'] == 'warning': flag = " 🟠"

            lines.append(f"| {m['segment']:<20} | {m['metric']:<16} | {m['landing_raw']:>12} | {m['n1_raw']:>12} | {yoy:>8}{flag} | {mom:>8} | {comp:>6} |")

        lines.append("")

    # Q1 comparison
    q_metrics = [m for m in data['metrics'] if m['q1_n1'] is not None and m['q1_current'] is not None]
    if q_metrics:
        lines.append("## Q1 YoY")
        lines.append("")
        lines.append("| Segment | Métrique | Q1 N-1 | Q1 Actuel | Delta |")
        lines.append("|---------|----------|--------|-----------|-------|")
        for m in q_metrics:
            delta = m['q_delta_raw'] if m['q_delta_raw'] else "—"
            lines.append(f"| {m['segment']} | {m['metric']} | {m['q1_n1']:,.0f} | {m['q1_current']:,.0f} | {delta} |")
        lines.append("")

    return "\n".join(lines)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python parse_bp_csv.py <csv_path> [--output json|markdown]")
        sys.exit(1)

    csv_path = sys.argv[1]
    output_format = 'json'

    if '--output' in sys.argv:
        idx = sys.argv.index('--output')
        if idx + 1 < len(sys.argv):
            output_format = sys.argv[idx + 1]

    data = parse_bp_csv(csv_path)

    if output_format == 'markdown':
        print(generate_markdown_report(data))
    else:
        print(json.dumps(data, ensure_ascii=False, indent=2))
