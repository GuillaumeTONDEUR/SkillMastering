# Routes Mapping — TC + Funnels Devis (2026-04-22)

> Mapping exhaustif pour `seo-qat-writer` — injecter automatiquement les bons refs Sanity dans chaque MD produit.

## Process d'identification

À partir du mot-clé principal ou du slug :
1. **Identifier le Topical Cluster (TC)** via keyword → slug TC
2. **Identifier la route Devis (Funnel)** via thème précis
3. **Injecter dans le frontmatter MD** : `tc_slug`, `tc_label`, `tc_route_ref`, `devis_route_ref`, `devis_url`

---

## 📍 Topical Clusters (10 principaux)

| TC slug | Label FR | _ref | URL publique |
|---------|----------|------|--------------|
| `bathroom` | Salle de Bains | `3f337f98-4aa7-4c83-aa7c-9c6db5abc362` | /content/bathroom |
| `kitchen` | Cuisine | `4ad2d86d-4535-417f-be59-bdf2c74c6107` | /content/kitchen |
| `plumbing-heating` | Plomberie & Chauffage | `e23d47d3-4e25-47c3-890c-ef308cc96f40` | /content/plumbing-heating |
| `carpentry` | Menuiseries | `e61428ea-593f-47a6-bff9-2c67295602d0` | /content/carpentry |
| `moving` | Déménagement | `114b352e-ea5e-45bc-a04c-5b08b19e86e3` | /content/moving |
| `electricity` | Électricité | `5f14afec-8c3b-45b3-ae7a-1c8fa4e509cc` | /content/electricity |
| `outdoor` | Extérieur | `f0925df6-6f68-4e30-8fb4-ae7fb19decbb` | /content/outdoor |
| `floor-wall` | Sol & Mur | `cedd3163-e9d4-46f8-8398-7ac9f83a5762` | /content/floor-wall |
| `gardening` | Jardinage | `0c261229-9111-4be3-87c6-7623088f61be` | /content/gardening |
| `furniture-decoration` | Mobilier & Décoration | `46a813b4-36cd-42c4-a3d0-a8b42752af17` | /content/furniture-decoration |

**Meta route Article** (breadcrumb) : `2dd6e29c-94c4-4ded-9078-3323e45e99bc` → /content/article

---

## 📍 Routes Devis Funnel (113 routes actives)

### Bathroom (TC: bathroom)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Bathroom | `c7d190fd-7ca7-4992-b4c1-509189ffbfaf` | /posting/bathroom-installation/start |
| Funnel Bathroom furniture | `ebd9676f-1aae-4459-94bf-341fd1d09fcf` | /posting/bathroom-furniture/start |
| Funnel Shower wall | `9ce9ed17-7274-42ce-98ce-af683b6e6827` | /posting/bathroom-element-assembly/start |
| Funnel Floor toilet | `1bed454e-f269-48d8-928d-3ce34420e407` | /posting/toilet-installation/start |
| Funnel Flush | `234c073c-7194-4095-ac7d-59626d470d96` | /posting/flush-repair/start |

### Plumbing-Heating (TC: plumbing-heating)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Plumbing | `b877ed5f-b303-48d5-88be-7495605fc85e` | /posting/small-plumbing-work/start |
| Funnel Pipelines | `1aede1a7-dbd5-41b5-8f5e-7c096eb8660f` | /posting/plumbing-installation/start |
| Funnel Water heater | `ea5e8685-eda9-499d-aba7-e9859981a332` | /posting/water-heater/start |
| Funnel Boiler/heating | `b7333277-ea42-4056-8c83-e38dc95bdd9a` | /posting/boiler-heating/start |
| Funnel Heating | `f67452ed-a97e-4b01-aca7-ef251562e7bd` | /posting/heater-towel-dryer/start |
| Funnel Radiators/towel dryers | `9e1b745a-76c8-4f09-8887-a548fdff17a4` | /posting/heater-towel-dryer/start |
| Funnel VMC | `a6110bcd-8c18-41e6-adc1-36d7c2e786f8` | /posting/VMC/start |
| Funnel Leak | `4b5c1dca-cd6c-4a5a-b5e7-b21b887bcc7d` | /posting/leak-repair/start |
| Funnel Sealant | `8bf33dde-691a-4929-a0f5-f4850b4d02c3` | /posting/reseal/start |
| Funnel Cleaning (pipes) | `37e9cb4a-839a-40e9-8243-3427afa4264b` | /posting/pipe-maintenance/start |

### Electricity (TC: electricity)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Electrical terminals | `ba5ca4e6-0ede-4331-b26f-c9f49d72193f` | /posting/electricity/start |
| Funnel Sockets / switches | `a1c48e33-d743-43c2-a22d-9a22f4ed46b8` | /posting/sockets-switches/start |
| Funnel Alarm | `8264d923-bc2b-4dc3-afb2-3275a5d524ad` | /posting/alarm/start |
| Funnel Intercom | `84dec62f-efc8-428a-ac0e-00bb8d6239ed` | /posting/intercom/start |
| Funnel Home automation | (drafts.46d71cb9) | /posting/home-automation/start |

### Kitchen (TC: kitchen)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Ikea kitchen renewal | `99737cc4-ebfb-4211-907f-20d43b6fcc98` | /posting/kitchen-renewal/start |
| Funnel Kitchen removal | `8353db5f-0f86-49e7-8f34-26ca86bace84` | /posting/kitchen-removal/start |
| Funnel Worktop | `8fad2f14-a452-47f0-b7bf-88f220686703` | /posting/countertop-installation/start |
| Funnel Backsplash | `a34436dc-b000-43b7-b9cc-d20406968f1b` | /posting/credence/start |

### Carpentry (TC: carpentry)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Interior door | `c132f08d-1a53-4dfe-800b-b47fd93dde71` | /posting/interior-door/start |
| Funnel Exterior door | `2cd85100-e82d-4f8f-ab7e-cfc669d7c545` | /posting/exterior-door/start |
| Funnel Stairs | `d4e7d144-0f1c-4f61-ab63-9ab78c0f1410` | /posting/stairs/start |
| Funnel Skirting boards | `3e918c81-1f2b-41f3-838b-3ab8be378b89` | /posting/plinth/start |
| Funnel Carpentry repair | `fe36e808-e363-4f6a-8140-5502d67d9c3a` | /posting/woodwork-fixing/start |
| Funnel door-handle-installation | `ee62310d-46ba-4872-83de-e915090c1c6d` | /posting/door-handle-installation/start |
| Funnel Plasterboard | `333b79e0-a3e4-4d8d-9d91-9af7de6eba7a` | /posting/plasterboard/start |
| Funnel Plastering | `89da6c70-b5a3-4101-b767-1cf3cc3d2098` | /posting/plastering/start |

### Floor-Wall (TC: floor-wall)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Tiling | `f032e17c-e7ea-4fc0-8968-dff004665d07` | /posting/tiling/start |
| Funnel Tiling removal | `ea3362ea-751e-46fe-8dfc-e32d6aa48a8e` | /posting/remove-tiling/start |
| Funnel Parquet | `ee734306-1dc3-4ce9-a6ec-c8d1b1a538b1` | /posting/wooden-flooring/start |
| Funnel Lino / Vinyl | `83e38070-fb1a-4c53-ad22-bcc994532e0d` | /posting/vinyl-flooring/start |
| Funnel Carpet | `7df9b00e-9240-4d53-938d-432796b243ed` | /posting/carpeting/start |
| Funnel Floor removal | `f7b06e77-8645-4e8d-9caa-ad7e87aa9be6` | /posting/remove-flooring/start |
| Funnel Leveling | `c8f112e5-b23b-4fd2-9c82-45cbb7a3681d` | /posting/floor-leveling/start |
| Funnel floor-sanding | `ea252f4a-4148-40c6-8dfd-b8111638bcd1` | /posting/floor-sanding/start |
| Funnel Polished concrete | `52af7658-ee35-427f-a5cf-efdd020991a0` | /posting/cast-flooring/start |
| Funnel Paint | `7f75f9dd-667d-4861-af17-6e13d09fafe4` | /posting/indoor-painting/start |

### Outdoor (TC: outdoor)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Garage door | `f1c669d4-651c-4aa9-85d1-e16785bdfaa2` | /posting/garage-door/start |
| Funnel Motorized garage door | `8d561c6e-cdbe-4954-9b14-2cebc651cce6` | /posting/motorized-garage-door/start |
| Funnel Portal | `fff3b839-58df-4143-a3b7-6d21639993a5` | /posting/gate/start |
| Funnel Motorized gate | `b1380d6b-0935-492d-bbe1-aea7272253b3` | /posting/motorized-gate/start |
| Funnel Shutter | `cde674e1-b4bb-49f8-b3cf-33019c5d349e` | /posting/shutter/start |
| Funnel Motorized shutter | `a5410ea0-8325-480f-b1fb-0dddd6be1291` | /posting/motorized-shutter/start |
| Funnel Blinds | `0bf5a882-de29-4b4d-95b5-d68740080686` | /posting/blinds/start |
| Funnel Electric blind | `a7d71d6c-6788-4654-9c7b-14a71d5bdab1` | /posting/electrical-blinds/start |
| Funnel Awning blind | `978d51c9-1fd0-450b-a9b5-f7df6ada1034` | /posting/awning/start |
| Funnel Exterior slabs | `11fe5373-fb44-4456-8ee8-432d3e99f78c` | /posting/exterior-paving/start |
| Funnel Wooden terrace | `8ba71a9f-71b2-4775-84d7-444f06a55f3f` | /posting/wooden-deck/start |
| Funnel Above ground pool | `d8d332c5-dbf2-42c4-a4ff-35a3fb13047e` | /posting/above-ground-pool/start |
| Funnel Carport | `9acc17e4-6635-4989-a893-a9bf76a3dc98` | /posting/carport/start |
| Funnel Greenhouse | `8580b355-d468-4011-b186-5ff473e963ac` | /posting/greenhouse/start |
| Funnel Railing/Guardrail | `f9794537-67ae-44d1-b72e-b00db6bc259c` | /posting/railing/start |
| Funnel Air conditioning | `51bd0f84-a4e6-4a21-aedd-1b98ae264953` | /posting/air-conditioning/start |
| Funnel Thermal insulation | `bcd8bf90-84f5-4e44-926e-6bcdbfa376db` | /posting/thermal-insulation/start |
| Funnel Locksmith | `bedb1546-5dc5-45c5-b815-0d7da9f3bbef` | /posting/locksmithing/start |
| Funnel Pet door | `aa582ee5-0113-4dc5-b221-dfd8af6d76fc` | /posting/pet-door/start |

### Gardening (TC: gardening)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Green spaces | `4823a20f-b688-4b77-b657-978607201f09` | /posting/green-space-maintenance/start |
| Funnel Hedges | `834d7d26-2745-4aa2-a6f6-f5570508e63b` | /posting/hedge-trimming/start |
| Funnel Mow | `d1267fdc-64ad-491d-9ee6-6e28a49c2a66` | /posting/lawn-mowing/start |
| Funnel Vegetable garden | `cead62f2-7b74-4277-b38f-2340776d3f2b` | /posting/vegetable-garden-planting/start |
| Funnel Flowers | `cafad45c-cc33-4a27-a759-cc6b935c2ada` | /posting/flowers-planting/start |
| Funnel automatic-watering | `889cf49a-2c16-4a61-8f65-0deecee376a7` | /posting/automatic-watering/start |
| Funnel outdoor-furniture-assembly | `f5cdca67-a019-406f-8a92-eff52e8ab59d` | /posting/outdoor-furniture-assembly/start |

### Moving (TC: moving)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Loading or unloading | `8a82d41e-3435-4629-8914-c763c0f4b81e` | /posting/moving-loading-unloading/start |
| Funnel Delivery | `b9481342-85c0-4083-a9a6-d724c697648f` | /posting/delivery/start |

### Furniture-Decoration (TC: furniture-decoration)
| Route slug | _ref | posting URL |
|------------|------|-------------|
| Funnel Assembly | `fa6f6b16-174b-42f5-944f-3c850cc8e07b` | /posting/furniture-assembly/start |
| Funnel IKEA furniture assembly | `c7462dc2-41c7-4e51-b68f-65ab86ff6b34` | /posting/ikea-furniture-assembly/start |
| Funnel Custom furniture | `da00523b-25db-4b64-9551-71345f4b6d3e` | /posting/custom-made-furniture/start |
| Funnel Dressing room | `6d4a4321-f03a-4f52-8e3a-c3ed401c7b7b` | /posting/dressing/start |
| Funnel Skytta dressing | `f4d529c3-a63b-40b2-aafb-f940af84d6b7` | /posting/skytta-dressing/start |
| Funnel Curtain rod | `96878dfa-c07e-4a65-bce3-350a862f9460` | /posting/curtain-rod/start |
| Funnel Masonry | `f0f8db15-700c-4010-9149-28633efddb37` | /posting/small-masonry-work/start |

---

## 🔍 Logique d'auto-détection TC depuis mot-clé

Pour chaque nouveau mot-clé, `seo-qat-writer` doit :

1. **Scanner le mot-clé** pour identifier le TC par keywords :
   - `salle de bain`, `SDB`, `douche`, `baignoire`, `WC`, `toilette`, `lavabo`, `vasque` → `bathroom`
   - `cuisine`, `plan de travail`, `crédence`, `hotte`, `plaque cuisson` → `kitchen`
   - `plombier`, `plomberie`, `chauffe-eau`, `chauffage`, `radiateur`, `VMC`, `fuite` → `plumbing-heating`
   - `électricien`, `électricité`, `prise`, `interrupteur`, `tableau élec`, `norme NF C`, `alarme`, `domotique` → `electricity`
   - `menuiserie`, `porte intérieure`, `escalier`, `plinthe`, `placo` → `carpentry`
   - `carrelage`, `parquet`, `sol`, `lino`, `vinyle`, `moquette`, `peinture intérieur` → `floor-wall`
   - `terrasse`, `portail`, `volet`, `store`, `clôture`, `piscine`, `véranda`, `garage` → `outdoor`
   - `jardin`, `pelouse`, `haie`, `arrosage`, `potager`, `fleurs`, `paysagiste` → `gardening`
   - `déménagement`, `livraison`, `transport`, `porter` → `moving`
   - `meuble`, `dressing`, `IKEA`, `montage`, `fixation` → `furniture-decoration`

2. **Puis affiner le funnel** en cherchant le sous-thème le plus précis :
   - `devis salle de bain` → Funnel Bathroom (`c7d190fd-...`)
   - `prix plombier` → Funnel Plumbing (`b877ed5f-...`)
   - `prix chauffe-eau` → Funnel Water heater (`ea5e8685-...`)
   - `prix électricien` → Funnel Electrical terminals (`ba5ca4e6-...`)
   - `montage dressing` → Funnel Dressing room (`6d4a4321-...`)
   - `prix pose cuisine` → Funnel Ikea kitchen renewal (`99737cc4-...`) ou autre selon angle

3. **En cas d'ambiguïté** : demander à l'utilisateur via AskUserQuestion.

---

## 📝 Output attendu dans le frontmatter MD

Après identification auto, le MD doit contenir :

```yaml
---
date: 2026-04-22
type: prix
slug: /content/devis-salle-de-bain
mot_cle_principal: devis salle de bain

# FIX v8 — injection auto par seo-qat-writer
tc_slug: bathroom
tc_label: Salle de Bains
tc_route_ref: 3f337f98-4aa7-4c83-aa7c-9c6db5abc362
devis_route_ref: c7d190fd-7ca7-4992-b4c1-509189ffbfaf
devis_posting_url: /posting/bathroom-installation/start
devis_cta_title: "Demander un devis pour la rénovation"  # à adapter par thème

# (autres champs habituels)
hub: https://www.needhelp.com/content/bathroom
cta: "Obtenir un devis gratuit → /posting/bathroom-installation/start"
---
```

---

*Mis à jour 2026-04-22 suite v8 validé GT — réutilisable pour tous les articles SEO futurs*
