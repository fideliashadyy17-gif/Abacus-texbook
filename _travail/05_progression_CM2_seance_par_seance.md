# Étape 5 — Progression : Niveau **CM2** (G6), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **45 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : cycle 3, CM2 (grands nombres, 4 opérations, fractions, mesures) — **provisoire**, en attente du programme béninois.
- **EN — IB MYP 1** : Mathematics (Year 1).

## Technique cumulative CM2 (du fichier 03, table de référence)
DIRECT + C5 + C10 + **×2–9** + **×2×1 posée** + **÷2–9 (warizan)** + **×3×1** + **÷ posée** + **×2×2 posée** + **÷ avec reste**. La nouveauté CM2 = **×2×2 posée (produits partiels)**, **÷ avec reste**, **grands nombres à 6 chiffres** (centaines de mille → **soroban 6 tiges** introduit en S3), **fractions (d ≤ 12)** et **données** (tableaux, graphiques à barres).

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (Niveau 7). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle | S1–S2 | 8–11 |
| M2 Grands nombres (6 chiffres) | S3–S5 | 12–17 |
| M3 ×2×2 posée | S6–S8 | 18–23 |
| M4 ÷ posée avancée | S9–S11 | 24–29 |
| M5 +/− grands nombres | S12–S14 | 30–35 |
| M6 Fractions (d ≤ 12) | S15–S17 | 36–41 |
| M7 Mesures / monnaie FCFA | S18–S20 | 42–47 |
| M8 Écoute / dictée | S21–S23 | 48–53 |
| M9 Problèmes 4 opérations | S24–S26 | 54–59 |
| M10 Données | S27–S29 | 60–65 |
| M11 Révision et bilan | S30–S35 | 66–77 |

## Contenu détaillé M1 + M2 (construit dans `build_cm2_m1m2.py`)

### S1 — Révisions — × et ÷ / Review — × and ÷ (pages 8–9)
- **A** : rappel soroban 4 tiges, démonstration **2 037** (2 milliers, 3 dizaines, 7 unités). COMMENT ? : × en produits partiels, ÷ avec la table du diviseur — le boulier calcule.
- **B** : lire 3 bouliers 4 tiges → 2 350, 4 070, 6 030 (zéros internes).
- **C** : 305×4=1220, 512÷8=64, 378÷6=63, 25×6=150, 455÷5=91, 90÷3=30. Astuce : 512 ÷ 8 : table de 8, 64.
- **Dictée** : 3 040, 4 500, 6 200, 8 050.
- **E** : P1 sacs de 8 billes (6 sacs = 48, 3 sacs = 24) ; 3 problèmes : 7×8=56 ; 512÷8=64 ; 9 groupes de 6 puis 5 = 59.
- **Défi** : □ × 8 = 56. **H** : 12 tables et divisions ; problèmes h_pb ×10 (tables, division, deux étapes).
- **F** : auto-évaluation 4 items.

### S2 — Compléments de 5 et de 10 / Friends of 5 and friends of 10 (pages 10–11) — **Éval /8**
- **A** : cartes C5/C10 + démonstration « 9 + 4 : pas assez de perles — retire 6 (l'ami), ajoute 1 dizaine ».
- **B** : compléter — 9+□=13, 8+□=11, 7+□=12, 13−□=4, 11−□=3, 14−□=6.
- **C** : 9+4, 8+3, 6+5, 13−9, 15−8, 12−7. Astuce : 9 + 4 = 13 : − 6, + 10.
- **Dictée** : « neuf plus quatre », « treize moins neuf », « six plus cinq », « douze moins sept » (mots).
- **E** : P1 billes 9+4 ; 3 problèmes : 9+4=13 ; 15−8=7 ; 7+8 puis −5 = 10.
- **Défi** : □ + 4 = 13. **H** : 12 calculs C5/C10 ; problèmes ×10.
- **F** : évaluation /8 (9+4, 8+3, 13−9, 15−7, 6+5, 12−8, 7+6, 14−5).

### S3 — Les centaines de mille / Hundred thousands (pages 12–13)
- **A** : **soroban 6 tiges**, démonstration **456 030** (4 centaines de mille, 5 dizaines de mille, 6 milliers, 3 dizaines). COMMENT ? : la nouvelle tige compte les centaines de mille (× 100 000) — dix centaines de mille = **1 million**.
- **B** : lire 3 bouliers 6 tiges → 235 070, 406 008, 603 400 (case réponse sous le boulier).
- **C** : 200 000+30 000=230 000, 400 000+50 000=450 000, 60 000+400=60 400, 300 000+5 000=305 000, 700 000+90=700 090, 100 000+20 000=120 000.
- **Dictée** : 200 000, 300 005, 400 000, 600 000 (6 tiges).
- **E** : P1 caisses de 100 000 feuilles (2×100 000 = 200 000, 4×100 000 = 400 000) ; 3 problèmes : 5 centaines de mille = 500 000 ; 2 billets de 100 000 = 200 000 ; 3×100 000 puis −50 000 = 250 000.
- **Défi** : 300 000 + □ = 450 000. **H** : 12 sommes de centaines de mille ; problèmes ×10.
- **F** : auto-évaluation 4 items.

### S4 — Décomposer les grands nombres / Decomposing big numbers (pages 14–15)
- **A** : démonstration 6 tiges **456 070** = 400 000 + 50 000 + 6 000 + 70. COMMENT ? : un nombre est la somme de ses places.
- **B** : compléter 6 décompositions (400 000+50 000+70 = 450 070 ; 200 000+30 000+400 = 230 400 ; 600 000+340 = 600 340 ; 90 000+800+7 = 90 807 ; 450 000+200 = 450 200 ; 100 000+230 = 100 230).
- **C** : 400 000+50 000=450 000, 90 000+800=90 800, 100 000+20 000=120 000, 70 000+90=70 090, 300 000+500=300 500, 40 000+60=40 060.
- **Dictée** : 100 000, 230 000, 600 000, 100 005.
- **E** : P1 boîtes de 10 000 craies (5×10 000 = 50 000, 3×10 000 = 30 000) ; 3 problèmes : 200 000+40 000+60 = 240 060 ; 1 billet de 100 000 et 3 de 10 000 = 130 000 ; 450 000+500 puis −300 = 450 200.
- **Défi** : □ + 3 000 = 455 000. **H** : 12 décompositions ; problèmes ×10.
- **F** : auto-évaluation 4 items.

### S5 — Le point — grands nombres / Review — big numbers (pages 16–17) — **Éval /8**
- **A** : carte récap **456 030 = 400 000 + 50 000 + 6 000 + 30** + boulier 6 tiges.
- **B** : 4 items mixtes (400 000+50 000+70 = □ ; 600 340 = 600 000+300+□ ; chiffre des dizaines de 456 030 ; 90 000+800+7).
- **C** : 400 000+50 000, 70 000+300, 456 000+70, 100 000+900, 230 000+400, 600 000+40.
- **Dictée** : 300 000, 500 000, 700 000, 900 000.
- **E** : P1 caisses de 100 000 (3×100 000 = 300 000, 5×100 000 = 500 000) ; 3 problèmes : 230 400 = 200 000 + □ (30 400) ; 4 billets de 100 000 et 1 de 20 000 = 420 000 ; 456 070−6 000 = 450 070.
- **Défi** : □ + 50 000 = 450 000. **H** : 12 sommes ; problèmes ×10.
- **F** : évaluation /8 (870 000+640, 450 000+200, 100 000+230, 600 000+340, 90 000+807, 700 000+90, 230 000+400, 560 000+70).

## RÈGLE UCMAS (directive utilisateur — toutes les opérations)
**Addition / Soustraction** : toujours par formules de perles — **DIRECT** (perles libres), **C5 / copains de 5** (+1=+5−4 … +4=+5−1 ; −1=−5+4 …), **C10 / copains de 10** (+1=−9+10 … +9=−1+10 ; −1=−10+9 …), combinaison C10+C5 si besoin. Jamais de calcul posé scolaire comme méthode primaire.
**Multiplication au boulier** : produits partiels accumulés — chaque chiffre du multiplicande × multiplicateur, le produit est **ajouté une tige à gauche**, puis le chiffre traité est **effacé** (le boulier CALCULE). ×2×2 = deux produits partiels (dizaines puis unités du multiplicateur).
**Division au boulier = warizan UCMAS** : **poser le dividende à droite** ; la **table de × du diviseur** donne le chiffre du quotient ; **poser ce chiffre à gauche** (tige voisine) ; **soustraire** le produit du dividende. ÷ avec reste : ce qui demeure sur la tige de droite = **le reste**.
**Fractions** : dessins (cercles, barres, grilles) et partages équitables ; 1/3 de 12 = 12 ÷ 3 au boulier (boulier réservé aux entiers).
**Données** : une ligne de tableau = un jour ; une barre = une valeur — les calculs (totaux, différences) se font au boulier.
**Écoute** : j'entends, je pose, le boulier calcule.
Les lignes « COMMENT ? » et les aides des problèmes citent ces formules exactes (ex. « + 8 = − 2, + 10 », « table de 6 : 9 ; pose 9 à gauche, soustrais 54 »).

## Règles de mise en page CM2 (héritées CM1 + adaptations)
- **Accent niveau 7** : `#465AAA` (pâle `#E6EAF6`), pieds de page « Livre de l'élève · CM2 » (paramètre `footer` de `carte_page`).
- **Sorobans** : 4 tiges S1–S2 (jusqu'à 9 999), **6 tiges S3+** (jusqu'à 999 999) ; démonstrations mesures M7–M9 en **52 × 12,5 mm** ; case réponse **sous** les bouliers 6 tiges du bloc B.
- **Grille H 4×3** (12 calculs), problèmes h_pb sur 2 colonnes de 5 avec aides « Aide · Help ».
- **Bloc B 2×2** (pills 19,4 mm) dès M7 ; **b_rows** (problèmes avec chip type + unité) en M9 ; **b_block_2x2 données** (lecture tableau/graphique) en M10.
- **Typographie nombres** : espace simple comme séparateur de milliers (« 456 030 ») ; réponses en rouge formatées par `fmt()` ; **items mentaux ≤ 12 caractères** (chevauchement réponse rouge).
- **Évaluations** (S2, S5, S8, S11, S14, S17, S20, S23, S26, S29, S33, S35) : 8 items « 1 pt each », bloc F « Je fais le point — Évaluation », cases 6,0 mm, pas d'auto-évaluation.
- Interdits glyphes inchangés : jamais U+2192, ⇒, □ U+25A1, ᵉ U+1D49 dans `text()`.
