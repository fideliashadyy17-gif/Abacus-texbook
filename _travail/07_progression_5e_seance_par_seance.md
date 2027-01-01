# Étape 7 — Progression : Niveau **5e** (G8), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **45 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : collège 5e (grands nombres et dizaines de millions, division et multiplication posées, relatifs, fractions, puissances de 10, règles de trois, mesures et conversions) — **provisoire**, en attente du programme béninois.
- **EN — IB MYP 3** : Mathematics (Year 3).

## Technique cumulative 5e (du fichier 03, table de référence)
DIRECT + C5 + C10 + tables ×2–9 + warizan (hérités CM2) + **soroban 7 tiges (jusqu'au million)** + **warizan ÷ multi-chiffres (÷3×1, ÷3×2, ÷4×1)** + **décimaux (virgule : lire, écrire, +/− alignés)** + **relatifs (droite graduée, |x|, opposé)** + **×10/100/1000 (bonds de tiges, virgule qui saute)** + **fractions décimales (dixièmes/centièmes)** + **mesures (conversions m·cm·mm, périmètre, aire)** — tout l'héritage 6e — plus **soroban 8 tiges (dizaines de millions, jusqu'à 99 999 999)**, **multiplication posée en produits partiels (×3×2, ×4×2)**, **fractions (même dénominateur, fraction d'un nombre)**, **règle de trois (le prix d'un d'abord)** et **conversions kg·g, km·m, L·cL**. La nouveauté 5e = **la 8e tige (dizaines de millions) en S3**, **les produits partiels** (S9+) et **les fractions** (S15+). Le boulier reste réservé aux **entiers** : décimaux et fractions = dessins + bonds de virgule.

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (Niveau 9). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle | S1–S2 | 8–11 |
| M2 Dizaines de millions | S3–S5 | 12–17 |
| M3 Division avancée | S6–S8 | 18–23 |
| M4 Multiplication posée | S9–S11 | 24–29 |
| M5 Relatifs | S12–S14 | 30–35 |
| M6 Fractions | S15–S17 | 36–41 |
| M7 ×10, ×100, ×1000 | S18–S20 | 42–47 |
| M8 Écoute | S21–S23 | 48–53 |
| M9 Problèmes | S24–S26 | 54–59 |
| M10 Mesures | S27–S29 | 60–65 |
| M11 Révision et bilan | S30–S35 | 66–77 |

## Contenu détaillé (construit dans `build_5e_m1m2.py`, `build_5e_m3m4.py`, `build_5e_m5m6.py`, `build_5e_m7m8.py`, `build_5e_m9m10.py`, `build_5e_m10m11.py`)

### M1 — Passerelle (S1–S2)
- **S1 — Révisions — million et ÷ (pages 8–9)** : geste **3 467 000** (7 tiges : 3 millions, 4 Cm, 6 Dm, 7 M) ; mental 846÷2, 936÷78, 4 032÷6, 1M+2M, 875÷25, 5M−2M ; dictée 3 000 000 / 1 000 005 / 5 000 000 / 9 000 000 ; P1 camions de 1 000 000 feuillets (×3, ×5) ; problèmes division/division/millions ; défi □ × 8 = 96.
- **S2 — Compléments à 1 (pages 10–11) — Éval /8** : geste **0,35 + 0,65 = 1** (montre 35 + 65 = 100, centièmes amis) ; mental 0,5+0,5, 0,35+0,65, 1−0,25, 0,4+0,6… ; dictée 0,5 / 0,2 / 0,7 / 1,5 ; P1 verres de 0,25 L (×4, ×8) ; problèmes complément/mesure/deux étapes ; défi 0,5 + □ = 1 ; éval : 0,35+0,65, 0,5+0,5, 1−0,25, 1−0,5, 0,4+0,6, 0,25+0,75, 1−0,75, 1−0,1.

### M2 — Dizaines de millions (S3–S5, soroban 8 tiges)
- **S3 — Les dizaines de millions (pages 12–13)** : geste **34 670 370** (8 tiges : 3 DM, 4 M, 6 Cm, 7 Dm) ; mental 12M+6M, 30M−10M, 25M+5M, 34M−4M, 10M+90… ; astuce « la 8e tige compte les dizaines de millions » ; dictée 10 000 000 / 25 000 000 / 10 000 005 / 30 000 000 ; P1 navires de 10 000 000 feuillets (×2, ×3) ; problèmes millions/monnaie/deux étapes ; défi □ + 2M = 12 000 000.
- **S4 — Décomposer — 8 tiges (pages 14–15)** : geste **34 670 370 = 30 000 000 + 4 000 000 + 600 000 + 70 000 + 300 + 70** ; mental 30M−10M, 60M+340, 50 000+60… ; dictée 10M / 30M / 50M / 60M ; P1 caisses de 10 000 000 feuillets (×5, ×2) ; problèmes décomposition/monnaie/deux étapes ; défi □ + 3M = 75 200 000.
- **S5 — Le point — grands nombres (pages 16–17) — Éval /8** : geste 34 670 370 ; mental 12M+6M, 60M+340, 9M+1M… ; dictée 10M / 20M / 30M / 40M ; P1 navires ×3, ×5 ; défi □ × 2 = 90 000 000 ; éval : 16M+400, 11M+60, 20M+70, 30M−300, 22M+500, 5M+800, 60M−40, 9M+500 (échanges en cascade).

### M3 — Division avancée (S6–S8)
- **S6 — Diviser — grands nombres (pages 18–19)** : geste **34 670 370 ÷ 5 = 6 934 074** (la table de 5, tige par tige depuis la gauche) ; mental 34 560÷8, 9 600÷8, 2 400÷6, 455÷5… ; dictée 15M / 20M / 30M / 50 000 ; P1 navires ×6, ×5 ; problèmes division/monnaie/deux étapes ; défi □ × 8 = 96 000 096 (12 000 012).
- **S7 — Diviser ÷ 2 chiffres (pages 20–21)** : geste **96 000 000 ÷ 32 = 3 000 000** (la table de 32 pilote : 32 × 3 = 96) ; mental 936÷78, 875÷25, 672÷56, 884÷68, 621÷27, 928÷29 ; dictée 3 000 000 / 60 000 / 30 000 / 2 012 ; P1 sacs de 25 perles (×96, ×32) ; défi □ × 32 = 96 000 000.
- **S8 — Le point — la division (pages 22–23) — Éval /8** : geste 96 000 096 ÷ 8 = 12 000 012 ; mental 96÷8, 34 560÷8, 455÷5… ; dictée 9M / 6M / 12 000 / 5 000 ; P1 camions ×8, ×6 ; défi □ × 25 = 34 670 000 ; éval : 9 600÷8, 455÷5, 672÷56, 936÷78, 875÷25, 9 600÷8, 63÷7, 512÷8.

### M4 — Multiplication posée (S9–S11, produits partiels)
- **S9 — La multiplication ×3×2 (pages 24–25)** : geste **346 × 27 = 9 342** (346 × 20, puis 346 × 7 ; les deux produits partiels s'ajoutent) ; mental 230×3, 450×2, 305×4, 1 200×3, 2 500×4… ; dictée 20 000 / 30 000 / 12 000 / 40 000 ; P1 paquets de 27 cartes (×12, ×20) ; problèmes produits partiels/monnaie/deux étapes ; défi □ × 27 = 9 342.
- **S10 — La multiplication ×4×2 (pages 26–27)** : geste **2 345 × 36 = 84 420** (2 345 × 30, puis 2 345 × 6) ; mental 1 200×4, 2 300×3, 120×60, 1100×7, 45×200… ; dictée 20 000 / 80 000 / 30 000 / 10 000 ; P1 cartons de 36 crayons (×25, ×40) ; défi □ × 36 = 84 420.
- **S11 — Le point — la multiplication (pages 28–29) — Éval /8** : geste 2 345 × 36 ; mental 346×27, 305×24, 25×400… ; dictée 9 000 / 14 400 / 6 000 / 100 000 ; P1 caisses de 1 000 cahiers (×24, ×36) ; défi □ × 45 = 54 000 ; éval : 346×27, 234×36, 123×45, 305×24, 250×36, 120×45, 25×400, 456×23.

### M5 — Relatifs (S12–S14, droite graduée)
- **S12 — Somme de relatifs (pages 30–31)** : geste **−12 + 20 = +8** (8 à droite de zéro : 20 − 12) ; mental −12+20, −15−15, 24−40, −18+18, −7−9, 16−30 ; dictée −12 / +20 / −16 / +30 ; P1 droite : part de −12, avance de 20 / recule de 4 ; problèmes température/ascenseur/jeu ; défi −12 + □ = 8.
- **S13 — Valeur absolue et opposé (pages 32–33)** : geste **|−24| = 24** (distance à zéro, toujours positive) ; mental 24−0, 0+16, 0−12… ; dictée −24 / +16 / −30 / +40 ; P1 droite : −24 + 30, puis |−24| + |−16| ; problèmes valeur absolue/opposé/distance ; défi |−30| + □ = 42.
- **S14 — Le point — les relatifs (pages 34–35) — Éval /8** : geste −24 + 30 = +6 ; mental −12+20, 24−40, −7−9… ; dictée −12 / +20 / −30 / +40 ; P1 droite : −24 + 32 / recule de 20 ; problèmes température/profondeur (−4 m prévu)/deux étapes ; défi −24 + □ = 8 ; éval : −24+32, −24−20, −45+15, 50−80, 45−0, 0+30, 16+9, −16−16.

### M6 — Fractions (S15–S17)
- **S15 — Ajouter des fractions (pages 36–37)** : geste **3/8 + 2/8 = 5/8** (barres de fractions : même dénominateur, j'ajoute les numérateurs) ; mental 0,5+0,5, 1−0,25, 0,75+0,25, 0,5+0,25… ; dictée 0,5 / 0,25 / 0,2 / 1,5 ; P1 barre de 10 parts : 3/10 + 4/10 ; problèmes fraction/fraction/deux étapes ; défi 0,75 + □ = 1.
- **S16 — Fraction d'un nombre (pages 38–39)** : geste **1/4 de 12 = 12 ÷ 4 = 3** (÷ le dénominateur, puis × le numérateur) ; mental 1/2 de 8, 1/4 de 12, 3/4 de 8, 1/3 de 15… ; dictée 3/4 / 1/2 / 0,4 / 1/4 ; P1 paniers de mangues : 12 en 4 paniers égaux ; défi 1/4 de □ = 3.
- **S17 — Le point — les fractions (pages 40–41) — Éval /8** : geste 3/4 de 12 = 9 ; mental 1/4 de 12, 3/4 de 8, 1/2 de 18… ; dictée 3/4 / 1/2 / 1/4 / 0,7 ; P1 paniers ×4, puis 3/4 de 12 ; défi 3/4 de □ = 9 ; éval : 1/4 de 12, 3/4 de 8, 1/2 de 16, 1/3 de 15, 2/3 de 15, 1/5 de 20, 3/4 de 12, 1/2 de 24.

### M7 — ×10, ×100, ×1000 (S18–S20)
- **S18 — Multiplier par 10, 100, 1000 (pages 42–43)** : geste **346 × 100 = 34 600** (chaque perle monte d'une tige par bond ; ×100 = deux bonds) ; mental 23×10, 40×100, 7×1000, 250×10… ; dictée 20 000 / 100 000 / 300 000 / 2 000 000 ; P1 cartons de 24 crayons (×10, ×100) ; problèmes ×10/×100/deux étapes ; défi □ × 100 = 2 400.
- **S19 — Multiplier les décimaux (pages 44–45)** : geste **0,35 × 100 = 35** (la virgule saute 2 places à droite : montre 35 sur la tige) ; mental 0,35×10, 0,25×100, 1,5×10, 0,05×100… ; dictée 0,2 / 0,5 / 1,5 / 0,8 ; P1 verres de 0,25 L (×10, ×100) ; problèmes virgule/virgule/deux étapes ; défi 0,35 × □ = 35.
- **S20 — Le point — ×10, ×100, ×1000 (pages 46–47) — Éval /8** : geste 12 × 1000 = 12 000 ; mental 23×10, 0,35×10, 0,05×100… ; dictée 100 000 / 2 500 / 0,5 / 3 000 000 ; P1 liasses de 500 feuillets (×10, ×100) ; défi □ × 10 = 450 ; éval : 23×10, 40×100, 0,25×10, 7×1000, 0,5×100, 250×10, 0,05×10, 45×100.

### M8 — Écoute (S21–S23, j'entends · je pose)
- **S21 — J'entends — grands nombres (pages 48–49)** : geste **34 670 370 : j'entends, je pose** (tige par tige, l'item est lu 2 fois) ; mental 45 000+55 000, 340 000+25 000, 300 000+40 000… ; dictée 300 000 / 500 000 / 1 000 000 / 700 000 ; P1 liasses de 100 000 FCFA (×3, ×5) ; défi □ + 40 000 = 340 000 ; anzan : cacher le boulier et refaire le calcul les yeux fermés.
- **S22 — J'entends — décimaux (pages 50–51)** : geste **0,35 + 0,65 = 1** (les amis des centièmes font un entier) ; mental 0,35+0,65, 0,45+0,55, 0,2+0,8, 1−0,45… ; dictée 0,4 / 0,6 / 1,2 / 0,9 ; P1 verres de 0,5 L (×2, ×4) ; défi 0,25 + □ = 1.
- **S23 — Le point — l'écoute (pages 52–53) — Éval /8** : geste 2 500 000 : je pose, je lis ; mental 45 000+55 000, 0,35+0,65, 96 000+4 000… ; dictée 300 000 / 0,5 / 1 000 000 / 0,2 ; P1 sacs de 250 000 billes (×2, ×4) ; défi □ + 65 000 = 365 000 ; éval : 12 000+800, 0,35+0,65, 12 000−800, 1−0,25, 960+40, 0,25+0,75, 1 200+800, 1−0,45.

### M9 — Problèmes (S24–S26)
- **S24 — Problèmes — deux étapes (pages 54–55)** : geste **45 × 24 − 300 = 780** (× d'abord, puis − ; chaque étape se pose au boulier) ; mental 12×4, 60÷4, 45×2, 96÷8, 360÷6… ; dictée 45 / 12 000 / 100 000 / 25 000 ; P1 cartons de 24 crayons (×4, ×6) ; problèmes deux étapes/partage/deux étapes ; défi 1080 − □ = 780.
- **S25 — La règle de trois (pages 56–57)** : geste **15 000 ÷ 3 × 5 = 25 000** (le prix d'un d'abord : ÷, puis ×) ; mental 15 000÷3, 24 000÷6, 5 000×5, 36 000÷4… ; dictée 5 000 / 25 000 / 4 000 / 32 000 ; P1 livres : 3 pour 15 000 FCFA, et 5 ? ; problèmes règle de trois/règle de trois/partage ; défi □ × 5 = 25 000.
- **S26 — Le point — les problèmes (pages 58–59) — Éval /8** : geste 45 × 24 − 300 = 780 ; mental 45×24, 1080−300, 15 000÷3… ; dictée 11 000 / 700 / 7 000 / 25 000 ; P1 cartons ×4, ×5 ; défi □ × 24 = 1080 ; éval : 45×24, 1080−300, 15 000÷3, 5000×5, 12×4+800, 60÷4+25, 2×(5+3), 360÷6.

### M10 — Mesures (S27–S29)
- **S27 — Périmètre et aire (pages 60–61)** : geste **5 × 3 = 15 : aire** (A = L × l ; P = 2 × (L + l) — 2 × (5+3) = 16) ; mental 5×3, 2×(5+3), 8×2, 7×4… ; dictée 15 / 16 / 28 / 54 ; P1 rectangle 5 cm × 3 cm : aire ? périmètre ? ; problèmes aire/périmètre/aire ; défi 2 × (5 + □) = 16.
- **S28 — Conversions (pages 62–63)** : geste **5 kg = 5 000 g** (× 1000 au boulier ; chaque cran = un zéro) ; mental 5×1000, 12×1000, 7×100, 45×10… ; dictée 5 000 / 12 000 / 700 / 25 000 ; P1 sachets de 500 g (×3, ×2) ; problèmes masse/longueur/contenance ; défi 7 × □ = 700.
- **S29 — Le point — les mesures (pages 64–65) — Éval /8** : geste 5 kg = 5 000 g ; mental 5×1000, 2×(5+3), 1080−300… ; dictée 5 000 / 12 000 / 700 / 1 000 ; P1 sacs de 1 000 g (×5, ×2) ; défi □ × 1000 = 5 000 ; éval : 5×1000, 12×1000, 7×100, 45×10, 2×(5+3), 25×1000, 9×100, 125×10.

### M11 — Révision et bilan (S30–S35)
- **S30 — Révision — grands nombres (pages 66–67)** : geste **34 670 370 : décomposition** (lecture 8 tiges + décomposer) ; mental 45 000+25 000, 96 000−3 000, 3 400+600… ; dictée 3 000 000 / 40 000 / 700 / 12 000 ; P1 liasses de 100 000 FCFA (×4, ×5) ; problèmes écoute/division/deux étapes ; défi □ + 25 000 = 34 695 000 (34 670 000).
- **S31 — Révision — ÷ et × (pages 68–69)** : geste **96 000 096 ÷ 8 = 12 000 012** (warizan + vérification × ; produits partiels) ; mental 9 600÷8, 875÷25, 346×27, 2 345×36, 672÷56… ; dictée 2 012 / 80 000 / 3 000 000 / 500 ; P1 navires de 5 000 feuillets (×8, ×25) ; problèmes division/produits partiels/deux étapes ; défi □ × 8 = 96 000 096.
- **S32 — Révision — décimaux (pages 70–71)** : geste **0,25 + 0,75 = 1** (compléments à 1 + virgule décalée) ; mental 0,25+0,75, 1−0,45, 0,5×10, 0,25×100, 0,4+0,6… ; dictée 0,5 / 0,2 / 1,5 / 0,8 ; P1 verres de 0,25 L (×4, ×8) ; problèmes complément/virgule/deux étapes ; défi 0,35 + □ = 1.
- **S33 — Le bilan 1 (pages 72–73) — Éval /8** : geste 34 670 370 ÷ 5 = 6 934 074 ; mental 45 000+25 000, 9 600÷8, 346×27… ; dictée 3 000 000 / 40 000 / 2 012 / 500 ; P1 sacs de 250 000 billes (×2, ×4) ; défi □ + 25 000 = 34 695 000 ; éval mixte : 45×24, 1080−300, 9 600÷8, 875÷25, 346×27, 936÷78, 12 000−800, 2 345×36.
- **S34 — Révision — problèmes et mesures (pages 74–75)** : geste **5 × 3 = 15 : aire** (règle de trois + aire + conversions) ; mental 2×(5+3), 15 000÷3, 5×3, 45×24, 7×100… ; dictée 5 000 / 12 000 / 700 / 15 000 ; P1 livres : 3 pour 15 000 FCFA, et 5 ? ; problèmes règle de trois/aire/masse ; défi 2 × (5 + □) = 16.
- **S35 — Grande révision — bilan 2 (pages 76–77) — Éval /8** : geste **96 000 096 ÷ 8 : l'année entière** ; mental 96÷8, 0,25+0,75, 45×24, 5×1000, 2×(5+3)… ; dictée 3 000 000 / 0,5 / 12 000 / 1 000 000 ; P1 verres de 0,25 L (×4, ×8) ; problèmes division/complément/règle de trois ; défi □ + 800 = 848 ; éval : 9 600÷8, 0,25+0,75, 45×24, 5×1000, 2×(5+3), 0,45×10, 12 000−800, 5000×5.

## Livrables 5e (tous construits et QC NUL = 0)
- **35 doubles pages leçons** : `build_5e_m1m2.py` (M1–M2), `build_5e_m3m4.py` (M3–M4), `build_5e_m5m6.py` (M5–M6), `build_5e_m7m8.py` (M7–M8), `build_5e_m9m10.py` (M9–M10), `build_5e_m10m11.py` (M10–M11).
- **70 fiches devoirs** : `build_5e_devoirs.py` (2 versions par séance : fiche + fiche corrigée).
- **Couverture + livre complet** : `build_5e_cover.py`, `build_5e_livre.py` → `5e_livre_complet.pdf` (78 pages).
- **Manuel de l'enseignant** : `build_5e_manuel.py` (35 doubles pages : guide pédagogique PED + pages élève corrigées + script de dictée) ; geste enseignant = `GESTE_OVR` (S1–S35) avec soroban 8 tiges ; → `5e_manuel_enseignant_complet.pdf` (79 pages, `build_5e_livre_enseignant.py`).

## RÈGLE UCMAS (directive utilisateur — toutes les opérations)
**Addition / Soustraction** : formules de perles — **DIRECT**, **C5**, **C10** (+1=+5−4 …, +1=−9+10 …), combinaison C10+C5. **Relatifs** : droite graduée (marches), le boulier montre |x| par la distance à zéro ; le signe du plus fort décide.
**Multiplication au boulier** : **produits partiels** — ×3×2 et ×4×2 : on multiplie par les dizaines puis par les unités (346 × 27 = 346 × 20, puis 346 × 7), chaque produit partiel se pose une tige à gauche, puis on additionne. **×10/100/1000** : chaque perle monte d'un bond par zéro ; pour les décimaux, la virgule saute en sens inverse du nombre de zéros.
**Division au boulier = warizan UCMAS** : poser le dividende à droite, table du diviseur → chiffre du quotient posé à gauche, soustraction du produit. ÷ grands nombres (34 670 370 ÷ 5) : la table pilote chaque tige depuis la gauche ; ÷ 2 chiffres (96 000 000 ÷ 32) : la table du diviseur pose le chiffre (32 × 3 = 96) ; toujours vérifier par ×.
**Fractions et décimaux** : dessins (barres de fractions, partages équitables) ; même dénominateur → j'ajoute les numérateurs ; fraction d'un nombre → ÷ le dénominateur, × le numérateur ; 1/4 de 12 = 12 ÷ 4 = 3 ; compléments à 1 en centièmes (0,35 + 0,65 = 1) ; le boulier reste réservé aux entiers.
**Problèmes** : deux étapes (chaque étape se pose) ; **règle de trois** : le prix d'un d'abord (÷, puis ×).
**Mesures** : conversions = bonds de tiges (kg→g : × 1000 ; km→m : × 1000 ; L→cL : × 100) ; A = L × l et P = 2 × (L + l) se calculent au boulier.
**Écoute (anzan)** : j'entends, je pose, le boulier lit — l'item est lu 2 fois, puis l'image mentale les yeux fermés.
Les lignes « COMMENT ? » et les aides citent ces formules exactes (« la table de 32 : 32 × 3 = 96 », « 346 × 20, puis 346 × 7 », « ÷ 4, puis × 3 », « la virgule saute à droite », « le prix d'un d'abord »).

## Règles de mise en page 5e (héritées 6e + adaptations)
- **Accent niveau 9** : `#C8821E` ambre (pâle `#F8EDD8`), pieds de page « Livre de l'élève · 5e » / « Manuel de l'enseignant · 5e » (`footer` de `carte_page`).
- **Sorobans** : 4 tiges (valeurs < 10 000), 6 tiges (≥ 10 000), 7 tiges (≥ 1M), **8 tiges (≥ 10M : S3–S6, S21, S30–S31, S35)** — nombre fétiche 34 670 370 ; gestes S8/S31/S35 = 96 000 096 → 12 000 012 ; geste enseignant = `GESTE_OVR` (1–35) dans `build_5e_manuel.py` (assert int ≤ 99 999 999, soroban 62 mm pour 8 tiges).
- **h_block hw** : boîte 14 mm → label ≤ ~13–15 caractères ; **f_block eval** : label ≤ ~12 caractères ; **h_pb** : « Le nombre ? » / « Find it. » (jamais « Manquant … Quel est le nombre ? » — chevauche la boîte unité).
- **a_block S27** (aire/périmètre) : interligne 4,5 mm, hauteur 21 mm (label sous la consigne).
- **b_div** = cartes d'écoute 3 colonnes ; **d_block** = cartes d'écoute 4 colonnes ; **e_block** = nline (relatifs) et compare ; **p1 nline** avec légendes FR/EN sous l'axe.
- **Typographie nombres** : espaces milliers, virgule décimale via `fmt()` (floats entiers ≥ 10 000 → format entier, jamais `3e+06`) ; réponses corrigés en rouge ; items mentaux ≤ 12 caractères.
- **Évaluations** (S2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35) : 8 items « 1 pt each », bloc F « Je fais le point — Évaluation ».
- Interdits glyphes : jamais U+2192 (→), ⇄, ᵉ — remplacer par des mots (« vers la droite », « devient »). NUL = 0 exigé sur tous les PDFs.
