# Étape 6 — Progression : Niveau **6e** (G7), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **45 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : collège 6e (million, division, décimaux, relatifs, puissances de 10, fractions décimales, mesures) — **provisoire**, en attente du programme béninois.
- **EN — IB MYP 2** : Mathematics (Year 2).

## Technique cumulative 6e (du fichier 03, table de référence)
DIRECT + C5 + C10 + tables ×2–9 + warizan (hérités CM2) + **soroban 7 tiges (jusqu'au million)** + **warizan ÷ multi-chiffres (÷3×1, ÷3×2, ÷4×1)** + **décimaux (virgule : lire, écrire, +/− alignés)** + **relatifs (droite graduée, |x|, opposé)** + **×10/100/1000 (bonds de tiges, virgule qui saute)** + **fractions décimales (dixièmes/centièmes)** + **mesures (conversions m·cm·mm, périmètre, aire)**. La nouveauté 6e = **la 7e tige (million) en S3**, puis **la virgule** (décimaux, S9+) et **la droite graduée** (relatifs, S12+). Le boulier reste réservé aux **entiers** : décimaux et fractions = dessins + bonds de virgule.

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (Niveau 8). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle | S1–S2 | 8–11 |
| M2 Jusqu'au million | S3–S5 | 12–17 |
| M3 La division | S6–S8 | 18–23 |
| M4 Les décimaux | S9–S11 | 24–29 |
| M5 Les relatifs | S12–S14 | 30–35 |
| M6 ×10, ×100, ×1000 | S15–S17 | 36–41 |
| M7 Fractions et décimaux | S18–S20 | 42–47 |
| M8 J'entends, je pose | S21–S23 | 48–53 |
| M9 Problèmes décimaux | S24–S26 | 54–59 |
| M10 Mesures | S27–S29 | 60–65 |
| M11 Révision et bilan | S30–S35 | 66–77 |

## Contenu détaillé (construit dans `build_6e_m1m2.py`, `build_6e_m3m4.py`, `build_6e_m4m5.py`, `build_6e_m6m7.py`, `build_6e_m8m9.py`, `build_6e_m10m11.py`)

### M1 — Passerelle (S1–S2)
- **S1 — Révisions × et ÷ (pages 8–9)** : geste **3 467** (4 tiges) ; mental 305×4, 512÷8, 378÷6… ; dictée 3 040 / 4 020 / 6 030 / 8 050 ; P1 sacs de billes (6×8, 3×8) ; problèmes tables/division/deux étapes ; défi □ × 8 = 56.
- **S2 — Compléments de 5 et de 10 (pages 10–11) — Éval /8** : geste 9 + 4 = 13 (C10) ; mental 9+4, 13−9… ; dictée opérations (« neuf plus quatre »…) ; P1 billes 9 puis 4 ; défi □ + 4 = 13 ; éval : 9+4, 8+3, 13−9, 15−7, 6+5, 12−8, 7+6, 14−5.

### M2 — Jusqu'au million (S3–S5, soroban 7 tiges)
- **S3 — Le million (pages 12–13)** : geste **3 467 000** (7 tiges : 3 millions, 4 Cm, 6 Dm, 7 M) ; mental 1M+2M, 5M−2M, 200 000×5… ; astuce « M = million » ; dictée 1 000 000 / 500 000 / 2 000 000 / 700 000 ; P1 camions de 1 000 000 feuillets (2×, 4×) ; défi □ + 2M = 4 500 000 ; problèmes décompositions + monnaie (billets de 1 000 000 FCFA).
- **S4 — Décomposer jusqu'au million (pages 14–15)** : geste **3 467 070** = 3M + 400 000 + 60 000 + 7 000 + 70 ; mental décompositions (700 000+90…) ; dictée jusqu'à « un million cinq » (1 000 005) ; P1 caisses ×1 000 000 ; défi □ + 3M = 7 520 000.
- **S5 — Le point — jusqu'au million (pages 16–17) — Éval /8** : dictée 3M–9M ; défi □ × 2 = 9 000 000 ; éval : 7M+90, 5M+60, 2M+400, 1M+230, 6M−300, 9M−700, 3M+40, 8M−50 (échanges en cascade).

### M3 — La division, warizan (S6–S8)
- **S6 — Diviser ÷3×1 (pages 18–19)** : geste **846 ÷ 2 = 423** (tige par tige) ; mental tables ÷ (63÷7…) ; dictée 912 / 806 / 720 / 615 ; P1 96 perles en 8 sacs ; problèmes 639÷3, 864÷8, deux étapes ; défi □ × 8 = 96.
- **S7 — Diviser ÷3×2 (pages 20–21)** : geste **936 ÷ 78 = 12** (table du diviseur, vérification 78×12) ; dictée milliers courts ; P1 936 cartes en 78 paquets.
- **S8 — Le point — la division (pages 22–23) — Éval /8** : geste **4 032 ÷ 6 = 672** ; éval : 846÷2, 936÷78, 875÷25, 672÷56, 4 032÷6, 621÷27, 884÷68, 855÷9.

### M4 — Les décimaux (S9–S11)
- **S9 — Les décimaux (pages 24–25)** : geste **2,45 = 2 + 0,4 + 0,05** (dixièmes/centièmes, dessins) ; astuce « 0,1 = 1 dixième » ; dictée 1,8 / 2,5 / 3,6 / 4,1 ; P1 bouteilles de 1,25 L (2×, 4×) ; problèmes L/kg (1,5+2,25 ; 2,5−1,25) ; défi □ + 0,5 = 3.
- **S10 — Additionner les décimaux (pages 26–27)** : geste « j'aligne les virgules, puis j'ajoute » ; mental 0,5+0,45, 0,75+0,25… ; P1 bidons de 1,5 L ; problème 5 − 2,25 (5,00−2,25) ; défi □ + 1,25 = 5.
- **S11 — Le point — les décimaux (pages 28–29) — Éval /8** : éval : 0,5+0,3, 2,5−1,25, 2,45+1,3, 0,6+0,45, 5−0,25, 1,15+2,85, 3,6−0,6, 1,25+1,25.

### M5 — Les relatifs (S12–S14, droite graduée)
- **S12 — Les nombres relatifs (pages 30–31)** : geste « −3 : 3 unités à gauche de zéro » ; p1 nline (−2, +5, 3) ; mental −5+3, 2−6, −6+6… ; dictée « moins trois / plus cinq »… ; problèmes températures (−3 puis +5), ascenseurs, dettes ; défi −2 + □ = 3.
- **S13 — Valeur absolue et opposé (pages 32–33)** : geste « |−8| = 8 : distance à zéro » ; mental −6+15, 0−7, −12+5… ; problèmes |−5|, opposé de −6, |−8| °C ; défi |−6| + □ = 9.
- **S14 — Le point — les relatifs (pages 34–35) — Éval /8** : éval : −3+5, −6−3, −7+12, −4−6, 6−9, −12+5, −9+4, −2−3.

### M6 — ×10, ×100, ×1000 (S15–S17)
- **S15 — ×10, ×100, ×1000 (pages 36–37)** : geste « la virgule saute 1 place à droite » (245 × 10 : chaque perle monte) ; mental 3,5×10, 2,45×100, 1,2×1000… ; P1 brins de 10 cm ; problèmes conversions ×100/×1000 (2,45 m en cm, 5,25 kg en g) ; défi □ × 10 = 245.
- **S16 — ÷10, ÷100, ÷1000 (pages 38–39)** : geste « la virgule saute 1 place à gauche » ; mental 35÷10, 245÷100… ; P1 24,5 L en 10 bidons ; conversions inverses ; défi □ ÷ 10 = 24,5.
- **S17 — Le point — puissances de 10 (pages 40–41) — Éval /8** : astuce « × droite, ÷ gauche » ; éval : 2,45×100, 245÷100, 3,7×10, 58÷1000, 0,9×100, 1250÷10, 1,2×1000, 1200÷1000.

### M7 — Fractions et décimaux (S18–S20)
- **S18 — Fractions et décimaux (pages 42–43)** : geste « 3/10 = 0,3 : même quantité, deux écritures » ; mental compléments 0,5+0,5, 1−0,25… ; hw 3/10, 25/100, 1/2, 3/4 ; P1 verres de 1/4 L (4×1/4 = 1) ; problèmes 1/2 L, 3/4 h ; défi □ + 1/2 = 1,25.
- **S19 — Comparer (pages 44–45)** : geste « place par place : 4 = 4, puis 5 > 0 » ; p1 compare 0,5 L = 1/2 L ; problèmes 0,8 vs 3/4, 0,25 vs 1/2, 0,09 vs 0,1 ; défi □ − 0,05 = 0,45.
- **S20 — Le point (pages 46–47) — Éval /8** : éval : 0,5+0,25, 1−0,5, 0,25+0,25, 1−0,25, 0,75+0,25, 1−0,1, 3/4, 1/2 (deux écritures).

### M8 — J'entends, je pose (S21–S23, écoute/anzan)
- **S21 — Écoute : décimaux (pages 48–49)** : geste **3,5** (montre 35 = 3,5 × 10) ; dictée 3,5 / 0,2 / 4,1 / 27 ; p1 cartes d'écoute 4 colonnes ; mental lié.
- **S22 — Écoute : compléments à 1 (pages 50–51)** : geste **0,35 + 0,65 = 1** (montre 35 + 65 = 100) ; dictée 0,3 / 4,1 / 0,2 / 1,3 ; défi complément décimal.
- **S23 — Le point (pages 52–53) — Éval /8** : geste **1,25** ; éval : 1,25+1,25, 2,45+1,3, 5−0,25, 0,75+0,25, 1−0,1, 1,1+1,1, 0,25×4, 4,5−2,5.

### M9 — Problèmes décimaux (S24–S26)
- **S24 — × décimal (pages 54–55)** : geste **2,35 × 3** (montre 235 × 3 = 705, puis 7,05) ; dictée 5,1 / 27 / 32 / 6,9 ; P1 cahiers à 1,25 (3 × 1,25) ; problèmes marché FCFA (1,45×2 ; 25,5÷5 ; deux étapes) ; défi □ × 4 = 9,4.
- **S25 — ÷ décimal (pages 56–57)** : geste **8,75** (montre 875 ; 875 ÷ 25 = 8,75 warizan puis virgule) ; dictée 11 / 5,5 / 6,5 / 1,1 ; problèmes partages décimaux (12,6÷3 ; 32,4÷4) ; défi □ ÷ 5 = 1,3.
- **S26 — Le point (pages 58–59) — Éval /8** : geste **11,3 = 1130 dixièmes** ; dictée 5,5 / 3,6 / 8,1 / 27 ; éval : 2,35×3, 12,6÷3, 2,5−1,25, 0,8×40, 1,45+2,55, 875÷25, 2,25×4, 1,15×4.

### M10 — Mesures (S27–S29)
- **S27 — Longueurs (pages 60–61)** : geste **2,5 m = 250 cm** (deux bonds de 100) ; mental conversions (1 km en m, 1 m en cm…) ; dictée 2,5 / 3,4 / 25 / 3,5 ; problèmes m·cm·mm ; défi □ × 100 = 450.
- **S28 — Aires et périmètres (pages 62–63)** : geste **6 × 2 : périmètre 16, aire 12** ; p1 rows « 2 × (5+3) », « 5 × 3 » ; mental P et A ; astuce « le tour ou la surface » ; défi □ + 8 = 26.
- **S29 — Le point — mesures (pages 64–65) — Éval /8** : éval : 2,5 m en cm, 250 cm en m, P 5+3+5+3, A 5×3, P carré (côté 7), A 8×5, 1 km en m, 60 mm en cm.

### M11 — Révision et bilan (S30–S35)
- **S30 — Révision million et division (pages 66–67)** : geste **3 467 030** ; dictée 3M / 900 000 / 500 000 / 1M5 ; P1 feuillets 96 ; éval S33 → non ; défi □ ÷ 6 = 672.
- **S31 — Révision décimaux et relatifs (pages 68–69)** : geste **2,45** ; p1 nline températures −3 → +6 (bilan 2) ; mental −8+16, 0−7… ; dictée 240 / 2,4 / 0,7 / 3,5 ; défi −2 + □ = 5.
- **S32 — Révision ×10 et fractions (pages 70–71)** : geste **2,45 × 100 = 245** ; b_div item symbole 0,45 … 0,5 (<) ; mental ×10/÷100… ; dictée 2450 / 1,45 / 0,75 / 3,05 ; défi □ × 10 = 75.
- **S33 — Le point — révision (pages 72–73) — Éval /8** : geste **6,25** ; éval mixte : 3 467 030 en lettres-chiffres, 846÷2, 2,45+1,3, −3+5, 1 km en m, 0,5×100, 3/4 en décimal, 936÷78.
- **S34 — Grande dictée (pages 74–75)** : geste **3 467 030 : tige par tige** ; la dictée la plus longue : 6 items (millions + décimaux + relatifs) ; p1 cartes d'écoute ; défi □ ÷ 6 = 672.
- **S35 — Bilan final (pages 76–77) — Éval /8** : geste **3 467 030 : l'année entière** ; éval : 1M+2M, 846÷2, 0,5+0,45, −2+7, 2,5×4, 4×4, 2,45+1,3, 1−0,25 ; problèmes bilan (kiosque 1,25 ; 855÷9 ; rectangle 12×5 ; 3/4 heure ; 6M+30 000).

## RÈGLE UCMAS (directive utilisateur — toutes les opérations)
**Addition / Soustraction** : formules de perles — **DIRECT**, **C5**, **C10** (+1=+5−4 …, +1=−9+10 …), combinaison C10+C5. **Relatifs** : droite graduée (marches), le boulier montre |x| par la distance à zéro.
**Multiplication au boulier** : produits partiels — ×2–9 DIRECT tige par tige ; le produit s'ajoute une tige à gauche, le chiffre traité s'efface. **×10/100/1000** : chaque perle monte d'une tige par bond (×10), la virgule saute en sens inverse pour ÷.
**Division au boulier = warizan UCMAS** : poser le dividende à droite, table du diviseur → chiffre du quotient posé à gauche, soustraction du produit. ÷ multi-chiffres (78, 25, 56) : la table du diviseur pilote chaque tige. ÷ décimal : warizan sur l'entier ×10^k, puis la virgule.
**Fractions et décimaux** : dessins (cercles, barres, grilles) et partages équitables ; 1/4 = 25/100 = 0,25 ; le boulier reste réservé aux entiers (montrer 245 pour parler de 2,45).
**Mesures** : conversions = bonds de tiges (m→cm : deux bonds de 100) ; P et A = calculs au boulier.
**Écoute (anzan)** : j'entends, je pose, le boulier calcule — puis l'image mentale.
Les lignes « COMMENT ? » et les aides citent ces formules exactes (« table de 78 : 78 × 10 = 780, reste 156 », « + 4 = + 10 − 6 », « la virgule saute à droite »).

## Règles de mise en page 6e (héritées CM2 + adaptations)
- **Accent niveau 8** : `#00AA78` (pâle `#DDF5EC`), pieds de page « Livre de l'élève · 6e » (`footer` de `carte_page`).
- **Sorobans** : 4 tiges S1–S2, **7 tiges S3–S5 et M11** (jusqu'au million, nombre fétiche 3 467 030), demos M4/M6/M9 en int (245, 235…) avec légende virgule ; geste enseignant = `GESTE_OVR` (1–35) dans `build_6e_manuel.py`.
- **b_div** = cartes d'écoute 3 colonnes (boîte 13 mm) ; **d_block** = cartes d'écoute 4 colonnes (34/38/43 mm) ; **e_block** = branche compare (<, >, =) et nline ; **p1 nline** avec légendes FR/EN sous l'axe.
- **Typographie nombres** : espaces milliers, virgule décimale via `fmt()` (floats entiers ≥ 10 000 → format entier, jamais `3e+06`) ; réponses corrigés en rouge ; items mentaux ≤ 12 caractères.
- **Évaluations** (S2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35) : 8 items « 1 pt each », bloc F « Je fais le point — Évaluation ».
- Interdits glyphes : jamais U+2192 (→), ⇄, ᵉ — remplacer par des mots (« vers la droite », « devient »).
