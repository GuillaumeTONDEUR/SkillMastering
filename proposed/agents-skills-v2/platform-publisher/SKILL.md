---
name: platform-publisher
description: >
  Executes the platform publisher workflow for NeedHelp. Use when the user asks to execute,
  audit, generate, prioritize, or improve work that clearly matches platform publisher,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `platform-publisher` workflow or asks for a concrete NeedHelp deliverable in the `platform publisher` domain.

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

# 🚀 Platform Publisher — Execution Primitive #66

> **Problème résolu** : chaque agent produit un artefact qui attend que GT le pousse manuellement. Platform-publisher = **primitive de poussée** réutilisée par tous.

---

## Usage — comment un agent l'appelle

Un agent (ex: CRM-Agent) invoque platform-publisher via un "call" dans sa submission :

```yaml
executed_tier1:
  - primitive: platform-publisher
    target_platform: braze
    action: create_canvas_draft
    payload_source: projects/camille-crm/newsletters/2026-W17_newsletter.html
    metadata:
      campaign_name: "Newsletter W17"
      segment_id: "segment-b2c-actifs"
    result_status: success | failure | partial
    result_id: "braze-canvas-xxx"
    rollback_method: "archive canvas via mcp__braze__update_canvas enabled=false"
```

---

## Plateformes supportées (v1.0)

### 📧 Braze (CRM)
| Action | Tier (default) | MCP requis |
|--------|----------------|-----------|
| `create_canvas_draft` (canvas non activé) | 1 | braze |
| `update_canvas_content` (canvas existant, non envoyé) | 1 | braze |
| `create_email_template` | 1 | braze |
| `activate_canvas` / `send_campaign` | **2** | braze |
| `create_segment` | 1 | braze |
| `update_segment` | **2** | braze |
| `archive_canvas` | 2 | braze |

**Si MCP Braze down** : fallback = écriture du payload dans `raw/outputs/braze-drafts/pending-push/` + flag `tier2-manual-push-required`.

### 🌐 Sanity (SEO/LP)
| Action | Tier | MCP requis |
|--------|------|-----------|
| `create_page_draft` (type page, non publié) | 1 | sanity |
| `update_page_draft` (modifier draft existant) | 1 | sanity |
| `publish_page` (draft → live) | **2** | sanity |
| `unpublish_page` | **2** | sanity |
| `delete_page` | **3 interdit** | — |
| `create_international_variant` (hreflang) | 1 | sanity |

### 💬 Slack
| Action | Tier | MCP requis |
|--------|------|-----------|
| `send_message_draft` | 1 | slack |
| `send_message` (channel public) | **2** | slack |
| `send_dm` (DM GT ou Jean) | 1 si urgence Sophie / 2 sinon | slack |
| `create_canvas` | 1 | slack |
| `update_canvas` | 1 | slack |
| `schedule_message` | 1 | slack |

### 📓 Notion
| Action | Tier | MCP requis |
|--------|------|-----------|
| `create_page` (dans DB Suivi Semaine) | 1 | notion |
| `update_page` (propriétés ou contenu) | 1 | notion |
| `create_database_entry` | 1 | notion |
| `delete_page` | **3 interdit** | — |

### 📱 Meta Ads (Facebook + Instagram)
| Action | Tier | MCP requis |
|--------|------|-----------|
| `create_campaign_draft` (non active) | 1 | meta-ads (si dispo) |
| `create_audience_draft` | 1 | meta-ads |
| `activate_campaign` | **2** | meta-ads |
| `pause_campaign` | **2** | meta-ads |
| `budget_change` | **2** | meta-ads |

**Si MCP Meta down** : fallback = génère le CSV d'import Ads Manager dans `raw/outputs/meta-ads-import/`.

### 🎵 TikTok Ads
| Action | Tier | MCP requis |
|--------|------|-----------|
| `create_campaign_draft` | 1 | tiktok-ads (si dispo) |
| `activate_campaign` | **2** | tiktok-ads |

### 🎨 Canva
| Action | Tier | MCP requis |
|--------|------|-----------|
| `create_design_from_template` (1 design) | 1 | canva |
| `bulk_create_from_template` (N designs) | 1 | canva — **utilise bulk-generator (#67)** |
| `export_design` (PNG/PDF) | 1 | canva |

### 💳 Stripe
| Action | Tier | MCP requis |
|--------|------|-----------|
| `read_account_info` | 0 | stripe (si dispo) |
| `read_payment_status` | 0 | stripe |
| `refund_payment` | **2** | stripe |
| `cancel_subscription` | **2** | stripe |
| `create_customer` / `modify_customer` | **3 interdit** (équipe tech) | — |

### 📮 Gmail
| Action | Tier | MCP requis |
|--------|------|-----------|
| `create_draft` | 1 | gmail |
| `send_email` | **2** | gmail |
| `list_drafts` | 0 | gmail |
| `search_threads` | 0 | gmail |

---

## Logique de fallback (quand MCP down)

Pour chaque plateforme, Platform-publisher implémente 3 fallbacks cascadés :

1. **MCP dispo** : exécute via MCP
2. **MCP indispo mais fichier exportable** : génère un fichier d'import (CSV, JSON) dans `raw/outputs/{platform}-import/`
3. **MCP indispo et pas de format d'import** : écrit le payload structuré dans `raw/outputs/{platform}-drafts/pending-manual-push/` + flag GT

**Exemple Braze** :
```yaml
primitive: platform-publisher
target_platform: braze
action: create_canvas_draft
# Sophie détecte MCP Braze down
fallback_triggered: tier_2
fallback_location: raw/outputs/braze-drafts/pending-manual-push/2026-W17_newsletter.html
fallback_note: "MCP Braze down — GT push manuel requis. Fichier prêt à import."
```

---

## Audit log — toutes les publications tracées

Platform-publisher maintient `raw/outputs/execution-log.md` :

```markdown
# Execution log — platform-publisher

## 2026-04-22
- 08:15 [ads-agent] slack:send_message_draft OK id=msg-xxx
- 08:20 [crm-agent] braze:create_canvas_draft FAILED mcp-down → fallback=draft-local
- 09:02 [seo-agent] sanity:create_page_draft OK id=draft-xxx
...
```

Cet audit log est **data-sensible** (toutes les actions externes traçables). Chaque ligne a timestamp, agent appelant, plateforme, action, résultat.

---

## Intégration avec les rituels

- **Peer Review (mécanisme B)** : toute action Tier 2 via platform-publisher passe en peer review automatiquement avant exécution
- **Rollback** : chaque action Tier 1 a une `rollback_method` documentée — si GT refuse le lendemain, Pierre peut rollback
- **Monitoring coûts** : Platform-publisher track les consommations API (tokens LLM, quotas Meta, etc.) pour observability

---

## ⚠️ Limites

1. **Dépend de la dispo MCP** : certains MCPs sont instables ou absents (Braze en panne, Meta/TikTok/Canva non setup)
2. **Pas de magic** : si MCP exige un payload complexe, l'agent appelant doit le fournir correctement
3. **Pas de retry auto** : si échec, Platform-publisher flag, l'agent décide de retry ou non
4. **Quotas / rate limits** : respecte les limites API (ex: Meta = X calls/sec) via backoff

---

## Evolution roadmap

- v1.0 (now) : abstraction + fallbacks basiques
- v1.1 : tracking coûts API + quotas proactifs
- v1.2 : rollback auto sur Tier 1 (annulation facile J+1)
- v1.3 : multi-tenant (si Sophie + Pierre + Michel publient vers la même plateforme, coordination)

---

*Platform Publisher v1.0 — primitive #66 — 2026-04-17*
