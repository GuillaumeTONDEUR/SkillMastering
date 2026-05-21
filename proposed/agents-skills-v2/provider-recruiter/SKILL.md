---
name: provider-recruiter
description: >
  Génère les séquences d'outreach pour recruter de nouveaux prestataires NeedHelp,
  personnalisées par corps de métier et zone géographique. Déclencher quand l'utilisateur dit
  "recruter des prestataires", "outreach pro", "acquisition supply", "trouver des artisans",
  "recrutement [métier]", "séquence de recrutement", "email de prospection prestataire",
  "recruter des [plombiers/électriciens/etc]", ou mentionne un besoin de supply dans une zone
  spécifique. Use when the user asks to execute, audit, generate, prioritize, or improve work
  that clearly matches provider recruiter, especially NeedHelp growth, SEO, Ads, CRM, data,
  marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `provider-recruiter` workflow or asks for a concrete NeedHelp deliverable in the `provider recruiter` domain.

Do not use this skill for generic explanations, unrelated one-off questions, or tasks owned by a narrower skill.

## Operating Protocol

1. Confirm the task maps to this skill and not to a more specific peer.
2. If quality questions arise, read `references/skillmaker-review.md`.
3. Read only the source files needed for the current request.
4. Execute in batches; avoid asking the user to drive each step.
5. Produce the deliverable in the format requested by the user or by the original skill contract.
6. Run the validation gate before final output.

## Validation Gate

- Check that the deliverable exists or is fully included in the response.
- Check that all business claims are grounded in source files, user-provided data, or clearly marked assumptions.
- Check that the recommendation is actionable for a solo Growth Manager without dev resources unless the task explicitly says otherwise.
- Check for stale paths, broken links, missing inputs, and silent placeholders.
- If the result affects spend, SEO pages, CRM sends, tracking, or reporting, separate `ready to execute` from `needs human validation`.

## Eval Requirement

Use `evals/evals.json` for task quality and `evals/trigger-evals.json` for trigger precision before shipping this skill as production-ready. Compare `with_skill` against a `without_skill` baseline; if the skill does not materially improve quality, speed, or reliability, revise or merge it.

---

# Original Instructions

# Provider Recruiter — NeedHelp

## Quand utiliser ce skill

Quand NeedHelp a besoin de recruter de nouveaux prestataires dans une catégorie et/ou une zone géographique spécifique. Souvent déclenché par un diagnostic du `marketplace-health-analyzer` qui montre un déficit supply.

## Dépendances

Charge `needhelp-brand-context` pour le tone of voice et les arguments supply-side.
Peut être déclenché par `marketplace-health-analyzer` (déficit supply détecté).

## Instructions

### Étape 1 — Définir la cible

Demander à l'utilisateur :
- **Métier** : quel type de prestataire (plombier, électricien, peintre, déménageur, aide ménagère, jardinier, serrurier, etc.)
- **Zone** : quelle ville ou région
- **Volume** : combien de prestataires à recruter (objectif)
- **Canal** : email froid, LinkedIn, SMS, téléphone, ou tous
- **Source des contacts** : scraping Google Maps, Pages Jaunes, LinkedIn, base existante, ou le skill génère juste les templates

### Étape 2 — Adapter les arguments au métier

Chaque métier a des motivations et objections différentes :

| Métier | Motivation principale | Objection principale | Hook recommandé |
|--------|----------------------|---------------------|-----------------|
| Plombier | Urgences = revenus rapides | "J'ai déjà assez de clients" | Demandes d'urgence non pourvues dans la zone |
| Électricien | Projets réguliers (rénovation) | "Les leads sont pas qualifiés" | Volume de demandes qualifiées |
| Peintre | Remplir les creux saisonniers | "La commission est trop élevée" | Pas d'abonnement, paiement au résultat |
| Déménageur | Volumes prévisibles | "On a notre propre site" | Clients qu'ils n'auraient pas eu autrement |
| Aide ménagère | Régularité des missions | "Je préfère le bouche à oreille" | Revenus complémentaires sans effort commercial |
| Jardinier | Saisonnalité (pic printemps) | "C'est un truc internet, pas pour moi" | Simplicité d'utilisation, pas besoin d'être tech |
| Serrurier | Urgences 24/7 | "On a déjà des partenariats" | Demandes d'urgence hors heures ouvrables |
| Bricoleur | Multi-services, flexibilité | "C'est pas assez rémunérateur" | Diversité des missions + volume |

### Étape 3 — Générer la séquence d'outreach

#### Email 1 — Premier contact (J+0)

```
**Objet** : [Personnalisé par métier]
Options :
- "X demandes de [métier] non pourvues à [ville] ce mois"
- "[Prénom], des clients cherchent un [métier] à [ville]"
- "Nouveau canal de clients pour votre activité de [métier]"

**Corps** :

Bonjour [Prénom / "Monsieur/Madame"],

Je me permets de vous contacter car nous avons identifié un besoin important de [métier]s qualifiés à [ville].

NeedHelp est une plateforme qui met en relation des particuliers avec des professionnels vérifiés pour des services à domicile. Ce mois-ci, [X demandes de {métier} n'ont pas trouvé de prestataire à {ville}] — ce sont des clients qualifiés qui cherchent exactement votre expertise.

**Ce que NeedHelp vous apporte :**
- Des demandes qualifiées près de chez vous, sans effort commercial
- Aucun abonnement — vous ne payez que quand vous acceptez une mission
- Un profil professionnel visible qui renforce votre crédibilité
- Paiement sécurisé et rapide

L'inscription prend 5 minutes et est gratuite. Seriez-vous intéressé(e) pour recevoir des demandes de clients dans votre zone ?

[CTA : Créer mon profil gratuitement → URL d'inscription]

Bien cordialement,
[Prénom] — Équipe NeedHelp
```

#### Email 2 — Relance (J+3)

```
**Objet** : "Suite à mon message — [X] nouvelles demandes de [métier] à [ville]"

**Corps** :

Bonjour [Prénom],

Je vous ai contacté il y a quelques jours concernant les demandes de [métier] à [ville].

Depuis, [X nouvelles demandes] ont été postées dans votre zone — [exemples anonymisés : "remplacement chaudière", "installation tableau électrique", etc.].

Des professionnels comme [témoignage court si disponible : "Marc, plombier à Marseille, a complété 15 missions le mois dernier via NeedHelp"] utilisent déjà la plateforme pour développer leur activité.

Votre expertise est recherchée. L'inscription est gratuite et prend 5 minutes.

[CTA : Voir les demandes dans ma zone → URL]

[Prénom] — Équipe NeedHelp
```

#### Email 3 — Dernière relance (J+7)

```
**Objet** : "Dernier message — vos futurs clients vous attendent"

**Corps** :

Bonjour [Prénom],

C'est mon dernier message. Je ne veux pas être insistant, mais je sais que [X] particuliers à [ville] cherchent un [métier] de confiance en ce moment.

Si vous changez d'avis, l'inscription est toujours gratuite et sans engagement :
[CTA : S'inscrire gratuitement → URL]

Je reste disponible si vous avez des questions.

Bonne continuation,
[Prénom] — Équipe NeedHelp

PS : Pas intéressé du tout ? Répondez simplement "stop" et je ne vous recontacterai plus.
```

#### Message LinkedIn (optionnel)

```
Bonjour [Prénom],

J'ai vu que vous êtes [métier] à [ville] — nous avons [X] demandes de clients dans votre zone qui cherchent exactement vos compétences. NeedHelp met en relation des particuliers avec des pros vérifiés, sans abonnement.

Ça vous intéresserait de recevoir ces demandes ? Je peux vous expliquer en 2 minutes.
```

#### Script téléphonique (optionnel)

```
"Bonjour, [Prénom] ? Je suis [nom] de NeedHelp. On est une plateforme de mise en relation avec des particuliers. Je vous appelle parce qu'on a beaucoup de demandes de [métier] à [ville] en ce moment et pas assez de professionnels pour y répondre. Est-ce que c'est un sujet qui pourrait vous intéresser ?"

→ Si OUI : "Super. Concrètement, on vous envoie les demandes de clients dans votre zone, vous choisissez celles qui vous intéressent, et vous ne payez que quand vous acceptez une mission. Pas d'abonnement, pas d'engagement. L'inscription prend 5 minutes en ligne. Je peux vous envoyer le lien par SMS ?"

→ Si "J'ai déjà assez de clients" : "Je comprends, c'est bon signe ! Beaucoup de nos pros nous utilisent justement pour remplir les creux dans leur planning — les jours où ils ont une annulation par exemple. C'est sans engagement, vous activez et désactivez quand vous voulez."

→ Si "C'est combien la commission ?" : "[X%] sur les missions que vous acceptez. Pas d'abonnement, pas de frais fixes. Vous ne payez que quand vous gagnez de l'argent. Et vos clients vous trouvent sans que vous ayez besoin de faire de la pub."

→ Si NON : "Pas de souci, merci pour votre temps. Si jamais ça change, needhelp.com. Bonne journée !"
```

### Règles

1. **Données réelles obligatoires** : le "[X demandes non pourvues]" doit être un VRAI chiffre fourni par l'utilisateur ou le `marketplace-health-analyzer`. Ne JAMAIS inventer un volume de demandes.
2. **Tone professionnel** : on s'adresse à des professionnels, pas à des "gig workers". Respecter leur expertise.
3. **Pas de promesses excessives** : ne pas promettre de revenus précis, ne pas dire "des dizaines de clients", ne pas garantir un volume.
4. **Anti-spam** : la séquence se limite à 3 emails max. Le 3ème propose explicitement un opt-out.
5. **Personnalisation par métier** : un plombier et un aide ménager n'ont pas les mêmes motivations ni le même vocabulaire. Adapter systématiquement.
6. **RGPD** : rappeler à l'utilisateur que l'outreach par email froid à des professionnels est légal (intérêt légitime B2B) mais doit inclure un moyen de désinscription. Le SMS froid est interdit sans consentement.
7. **Adapter le volume au canal** : LinkedIn = 20-30 messages/jour max, Email froid = 50-100/jour max (avec warm-up), Téléphone = 15-20 appels/jour max

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Tone of voice, catégories de service, arguments supply-side, portraits de prestataires
2. `wiki/entities/market/needhelp.md` — Contexte marketplace (supply gaps actuels, zones à recruter, conversion historiques)
3. `wiki/concepts/marketplace/ton-de-marque-needhelp.md` — Style et positionnement pour adapter le ton d'outreach par métier
4. `wiki/index.md` — Catalogue wiki pour référencer les données de recruitment précédentes

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger la séquence d'outreach conçue (métier, zone, volume cible, canal), les arguments clés utilisés, les messaging hooks, et les prochaines étapes de lancement/suivi
