# Étape 8 — Progression : Niveau **4e** (G9), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **45 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : collège 4e (décimaux avancés et millièmes, ×/÷ décimaux, opérations mixtes et priorités, puissances de 10 et grands nombres, fractions et équivalences décimales, algèbre — expressions et équations simples —, monnaie FCFA décimale, données et pourcentages intro) — **provisoire**, en attente du programme béninois.
- **EN — IB MYP 4** : Mathematics (Year 4).

## Technique cumulative 4e (du fichier 03, table de référence)
DIRECT + C5 + C10 + tables ×2–9 + warizan (hérités CM2) + **soroban 7 tiges (jusqu'au million)** + **warizan ÷ multi-chiffres (÷3×1, ÷3×2, ÷4×1)** + **décimaux (virgule : lire, écrire, +/− alignés)** + **produits partiels (×3×2, ×4×2)** + **fractions (même dénominateur, fraction d'un nombre)** + **règle de trois** + **mesures (conversions, périmètre, aire)** + **soroban 8 tiges (dizaines de millions, jusqu'à 99 999 999)** — tout l'héritage 6e-5e — plus **les millièmes (0,125, amis des millièmes)** en S3, **les ×/÷ décimaux posés (virgule comptée en crans)** en S6-S7, **les priorités et les calculs multi-étapes** en S9-S10, **les fractions-équivalences décimales (3/4 = 0,75)** en S15-S16, **l'algèbre (substitution et équations « opération contraire »)** en S18-S19, **la monnaie FCFA (billets, rendu, sans centimes)** et **les pourcentages 50/25/10** en S27-S28. Pas de nouvelle technique boulier en 4e : les décimaux et fractions se dessinent, l'algèbre se vérifie en remplaçant.

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (Niveau 10). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle | S1–S2 | 8–11 |
| M2 Décimaux avancés | S3–S5 | 12–17 |
| M3 ×/÷ décimaux | S6–S8 | 18–23 |
| M4 Opérations mixtes | S9–S11 | 24–29 |
| M5 Grands nombres/puissances | S12–S14 | 30–35 |
| M6 Fractions/décimaux | S15–S17 | 36–41 |
| M7 Algèbre | S18–S20 | 42–47 |
| M8 Écoute | S21–S23 | 48–53 |
| M9 Problèmes complexes | S24–S26 | 54–59 |
| M10 Monnaie/données | S27–S29 | 60–65 |
| M11 Révision et bilan | S30–S35 | 66–77 |

## Contenu détaillé (construit dans `build_4e_m1m2.py`, `build_4e_m3m4.py`, `build_4e_m5m6.py`, `build_4e_m7m8.py`, `build_4e_m9m10.py`, `build_4e_m11.py`)

### M1 — Passerelle (S1–S2)
- **S1 — Révisions — ÷/× et décimaux (pages 8–9)** : geste **34670370** (8 tiges de rappel) ; mental 875÷25, 9600÷8, 2 345×36, 3M−300, 0,35+0,65, 1−0,25 ; dictée 3 000 000 / 12 000 / 0,5 / 9 000 000 ; P1 caisses de 1 000 000 feuillets (×5, ×2) ; problèmes division/millièmes/deux étapes ; défi □ × 27 = 9 342.
- **S2 — Le point — révisions (pages 10–11) — Éval /8** : geste 34670370 ; éval : 875÷25, 96000÷8, 2345×36, 12000−800, 0,35+0,65, 1−0,25, 346×27, −24+30.

### M2 — Décimaux avancés : les millièmes (S3–S5)
- **S3 — Les millièmes (pages 12–13)** : geste **0,125** (125 millièmes : 1 dixième, 2 centièmes, 5 millièmes) ; mental 0,125+0,875, 0,25+0,75, 1−0,125… ; astuce « les amis des millièmes font 1000 » ; dictée 0,125 / 0,5 / 2,045 / 0,875 ; P1 fioles de 0,125 L (×8 = 1 L) ; problèmes millièmes/compléments/deux étapes ; défi 0,875 + □ = 1.
- **S4 — Millièmes — + et − (pages 14–15)** : geste **0,875 + 0,125 = 1** ; mental 0,375+0,625, 1−0,625… ; dictée 0,625 / 1,375 / 0,05 / 2,004 ; P1 flacons de 0,375 L ; problèmes millièmes/monnaie/trois étapes ; défi 0,625 + □ = 1.
- **S5 — Le point — les millièmes (pages 16–17) — Éval /8** : geste 0,125 ; éval : 0,125+0,875, 0,5+0,5, 1−0,125, 2,045+0,955, 1−0,875, 0,25+0,75, 0,625+0,375, 2,5−0,5.

### M3 — ×/÷ décimaux (S6–S8)
- **S6 — Multiplier les décimaux (pages 18–19)** : geste **2,5 × 3 = 7,5** (pose 25 × 3 = 75, puis la virgule : 1 cran) ; mental 2,5×3, 0,25×12, 1,25×4… ; astuce « 25 × 3 = 75, puis la virgule » ; dictée 7,5 / 0,75 / 2,5 / 5,25 ; P1 sachets de 2,5 kg (×3, ×6) ; problèmes virgule/décimaux/deux étapes ; défi 2,5 × □ = 7,5.
- **S7 — Diviser les décimaux (pages 20–21)** : geste **7,5 ÷ 3 = 2,5** (75 ÷ 3 = 25, la virgule revient) ; mental 7,5÷3, 0,45÷9, 2,4÷6… ; dictée 2,5 / 0,05 / 1,25 / 0,4 ; P1 bouteilles de 0,75 L partagées en 3 ; problèmes division/complément/trois étapes ; défi □ ÷ 3 = 2,5.
- **S8 — Le point — ×/÷ décimaux (pages 22–23) — Éval /8** : geste 2,5 × 3 = 7,5 ; éval : 2,5×4, 7,5÷3, 0,25×12, 1,5÷3, 2,5×100, 0,45×10, 0,125×8, 3,75÷3.

### M4 — Opérations mixtes (S9–S11)
- **S9 — Opérations mixtes (pages 24–25)** : geste **346 × 27 + 35 = 9 377** (la × d'abord) ; mental 346×27, +35, 45×24−300… ; astuce « × et ÷ d'abord » ; dictée 9 377 / 1 080 / 780 / 48 ; P1 cartons de 45 crayons (×8, −300) ; problèmes mixtes/règle de trois/trois étapes ; défi 346 × 27 + □ = 9 377.
- **S10 — Calculs multi-étapes (pages 26–27)** : geste **(15 000 ÷ 3) × 5 = 25 000** (parenthèses d'abord) ; mental 15 000÷3, ×5, 96 000÷8−800… ; dictée 25 000 / 11 200 / 9 342 / 848 ; P1 liasses de 100 000 FCFA (÷3, ×5) ; problèmes parenthèses/règle de trois/trois étapes ; défi (15 000 ÷ 3) × □ = 25 000.
- **S11 — Le point — opérations mixtes (pages 28–29) — Éval /8** : geste 9 377 ; éval : 346×27+35, 45×24−300, (15 000÷3)×5, 96 000÷8−800, 12×4+800, 25×400−1000, 1080÷3+120, 2×(5+3)−6.

### M5 — Grands nombres / puissances de 10 (S12–S14)
- **S12 — ×/÷ par 10, 100, 1000 (pages 30–31)** : geste **346 × 100 = 34 600** (chaque cran = un zéro) ; mental 346×100, 45÷10, 0,45×100… ; astuce « bonds à droite, virgule qui saute » ; dictée 34 600 / 4,5 / 45 000 / 0,45 ; P1 paquets de 10 000 cartes (×10, ×100) ; problèmes bonds/virgule/deux étapes ; défi 346 × □ = 346 000.
- **S13 — Grands nombres, ordres (pages 32–33)** : geste **60M + 340 = 60 000 340** (8 tiges) ; mental 9 DM+9, 60M+340, 8M+250… ; astuce « une tige par rang : 8 tiges » ; dictée 90 000 009 / 60 000 340 / 8 000 250 / 25 000 000 ; P1 liasses de 1 000 000 (×9, +9) ; problèmes 8 tiges/monnaie/trois étapes ; défi 9 DM + □ = 90 000 009.
- **S14 — Le point — ×10 et grands nombres (pages 34–35) — Éval /8** : geste 90 000 009 ; éval : 346×100, 45×1000, 60M+340, 9DM+9, 8M+250, 0,45×100, 12 500÷100, 25 000 000÷10.

### M6 — Fractions/décimaux (S15–S17)
- **S15 — Fractions, équivalences (pages 36–37)** : geste **3/4 = 0,75** (la barre en 4 parts, 3 pleines) ; mental 1/2 de 12, 3/4 de 12, 1/4+3/4… ; astuce « ÷ le dénominateur, × le numérateur » ; dictée 0,75 / 0,5 / 9 / 0,25 ; P1 barres de 12 perles (3/4, 1/4) ; problèmes équivalences/fractions/trois étapes ; défi 3/4 + □ = 1.
- **S16 — Opérations fractions (pages 38–39)** : geste **3/8 + 2/8 = 5/8** (même dénominateur) ; mental 3/8+2/8, 7/8−3/8, 1/4 de 20… ; astuce « le dénominateur ne bouge pas » ; dictée 5/8 / 4/8 / 15 / 0,625 ; P1 colliers de 24 perles (3/8, 2/8) ; problèmes fractions/même déno/trois étapes ; défi 5/8 + □ = 1.
- **S17 — Le point — les fractions (pages 40–41) — Éval /8** : geste 5/8 ; éval : 3/8+2/8, 7/8−3/8, 3/4 de 12, 1/2 de 18, 1/4+3/4, 5/8−1/8, 3/4=□ (décimal), 1/2 de 9 000.

### M7 — Algèbre (S18–S20)
- **S18 — Expressions, calculs numériques (pages 42–43)** : geste **a = 5 : 2 × a = 10** ; mental n×5=45, n+12=20, n−6=14… ; astuce « n = la valeur cachée » ; dictée 9 / 8 / 45 / 100 ; P1 paniers de mangues (96 ÷ 8) ; problèmes équation/expressions/trois étapes ; défi n × 5 = 45 · n = □.
- **S19 — Équations numériques (pages 44–45)** : geste **n × 5 = 45 : n = 9** (opération contraire) ; mental n×4=36, n+18=30, n−9=21… ; astuce « garde l'équilibre » ; dictée 9 / 30 / 45 / 100 ; P1 liasses de feuillets (3 000 ÷ 6) ; problèmes équations/monnaie/trois étapes ; défi n ÷ 8 = 1 500 · n = □.
- **S20 — Le point — l'algèbre (pages 46–47) — Éval /8** : geste n = 9 ; éval : n×5=45, n+12=20, n−6=14, n×3=27, n+25=50, n÷4=8, n×6=54, n÷5=12.

### M8 — Écoute (S21–S23)
- **S21 — J'entends — décimaux et calculs (pages 48–49)** : geste **340 000** (j'entends, je pose) ; dictée D : 340 000 / 0,45 / 1,25 / 2 500 ; P1 liasses de 100 000 FCFA (×3, ×5) ; problèmes 45 000+55 000 / 0,45+0,55 / 340 000−25 000 ; défi 340 000 + □ = 365 000.
- **S22 — J'entends — ×/÷ et oral (pages 50–51)** : geste **45 × 24 = 1 080** ; dictée D : 45×24 / 15 000÷3 / 96 000÷8 / 12×4+800 ; P1 livres à 15 000 pour 3 (règle de trois) ; problèmes 3 livres=15 000 / 45×24−300 / 96 000÷8−800 ; défi 12 × 4 + □ = 848.
- **S23 — Le point — l'écoute (pages 52–53) — Éval /8** : geste 12 800 ; éval : 12 000+800, 0,35+0,65, 12 000−800, 1−0,25, 960+40, 0,25+0,75, 1 200+800, 1−0,45.

### M9 — Problèmes complexes (S24–S26)
- **S24 — Problèmes décimaux complexes (pages 54–55)** : geste **0,25 × 12 + 0,5 = 3,5** (deux étapes au boulier) ; mental 0,25×12, 2,5×3, 0,125×8… ; astuce « une étape à la fois » ; dictée 3,5 / 6,75 / 2,75 / 0,5 ; P1 livres à 1,25 FCFA (×3, −0,75) ; problèmes décimaux/décimaux/trois étapes ; défi 0,25 × 12 + □ = 3,5.
- **S25 — Problèmes mixtes 2–3 étapes (pages 56–57)** : geste **45 × 24 − 300 = 780** (étape par étape) ; mental 45×24−300, 15 000÷3×5, 96 000÷8−800… ; astuce « 3 étapes ? 3 bouliers ! » ; dictée 1 080 / 11 200 / 25 000 / 480 ; P1 paquets de 45 crayons (×8, −300) ; problèmes mixtes/règle de trois/trois étapes ; défi 96 000 ÷ 8 − □ = 11 200.
- **S26 — Le point — les problèmes (pages 58–59) — Éval /8** : geste 780 ; éval : 45×24−300, 1080−300, 15 000÷3, 5000×5, 12×4+800, 60÷4+25, 2×(5+3), 360÷6.

### M10 — Monnaie / données (S27–S29)
- **S27 — Monnaie FCFA, achats (pages 60–61)** : geste **13 000 = 2 × 5 000 + 3 × 1 000** (billets tige par tige) ; mental 2×5 000+3×1 000, 10 000−4×2 500… ; astuce « pose les billets » ; dictée 13 000 / 10 000 / 8 500 / 25 000 ; P1 sacs de riz et bouteilles d'huile (2×5 000, 3×1 000) ; problèmes achats/rendu/règle de trois ; défi 3 × 2 500 + 2 × □ = 8 500.
- **S28 — Données, tableaux, % intro (pages 62–63)** : geste **50 % de 8 000 = 4 000** (la moitié) ; mental 50% de 8 000, 25% de 8 000, 10% de 8 000… ; astuce « 50 % = ÷ 2 » ; dictée 4 000 / 2 000 / 800 / 1 200 ; P1 ventes lun-mar-mer (2 000 + 3 000 + 1 000, la moitié) ; problèmes pourcentages/données/pourcentages ; défi 50 % de □ = 4 000.
- **S29 — Le point — monnaie et données (pages 64–65) — Éval /8** : geste 4 000 ; éval : 2×5 000+3×1 000, 10 000−4×2 500, 50% de 8 000, 25% de 8 000, 10% de 8 000, 50% de 2 500, 15 000÷3×5, 10% de 12 000.

### M11 — Révision et bilan (S30–S35)
- **S30 — Révision — ×/÷ décimaux (pages 66–67)** : geste **2,5 × 3 = 7,5 · 7,5 ÷ 3 = 2,5** ; mental 2,5×3, 7,5÷3, 0,25×12… ; dictée 2,5 / 3M / 750 / 12 500 ; P1 verres de 0,25 L (×4, ×8) ; problèmes virgule/division/deux étapes ; défi 2,5 × □ = 7,5.
- **S31 — Révision — opérations mixtes (pages 68–69)** : geste **(15 000 ÷ 3) × 5 = 25 000** ; mental 45×24, 15 000÷3, 96 000÷8… ; dictée 25 000 / 11 200 / 80 000 / 500 ; P1 livres à 15 000 pour 3 ; problèmes mixtes/règle de trois/trois étapes ; défi (15 000 ÷ 3) × □ = 25 000.
- **S32 — Révision — algèbre et données (pages 70–71)** : geste **n × 5 = 45 : n = 9 · 50 % de 8 000 = 4 000** ; mental n×6=54, 50% de 8 000, n−25=50… ; dictée 9 / 4 000 / 500 / 3M ; P1 ventes lun-mar-mer (total, moitié) ; problèmes équation/pourcentage/équation ; défi n × □ = 45.
- **S33 — Le bilan 1 (pages 72–73) — Éval /8** : geste **45 × 24 − 300 = 780** ; éval : 45×24, 1080−300, n×5=45, 15 000÷3×5, 0,25×12, 1−0,125, 50% de 8 000, 12 000−800.
- **S34 — Dictée finale (pages 74–75)** : geste **90 000 009** ; mental 9 DM+9, 0,35+0,65, 12 000−800, 45 000+55 000… ; astuce « une tige par chiffre » ; dictée D : 3M / 0,5 / 2 012 / 1M ; P1 bouteilles de 0,5 L (×6, −0,25) ; problèmes 340 000+25 000 / 45 000+55 000 / 1−0,25 ; défi 90 000 009 + □ = 90 000 010.
- **S35 — Bilan final — Je fais le point (pages 76–77) — Éval /8** : geste **9 600 ÷ 8 = 1 200** ; éval : 9 600÷8, 0,35+0,65, n×6=54, 45×24−300, 0,25×12, 25% de 8 000, 15 000÷3×5, 12 000−800.

## Livrables (commits de la collection 4e)
- **Leçons** : `build_4e_m1m2.py` (S1-5), `build_4e_m3m4.py` (S6-11), `build_4e_m5m6.py` (S12-17), `build_4e_m7m8.py` (S18-23), `build_4e_m9m10.py` (S24-29), `build_4e_m11.py` (S30-35) → 70 PDFs `4e_S01`…`4e_S35` × eleve/corrige, NUL=0.
- **Devoirs** : `build_4e_devoirs.py` → 70 fiches `4e_Sxx_devoirs{,_corrige}.pdf`, contenu identique au bloc H, NUL=0.
- **Couverture + livre** : `build_4e_cover.py` + `build_4e_livre.py` → `4e_couverture_{recto,verso,complete}.pdf` + `4e_livre_complet.pdf` (78 pages, signets modules+séances), NUL=0.
- **Manuel enseignant** : `build_4e_manuel.py` (35 doubles pages guide+corrige) + `build_4e_livre_enseignant.py` → `4e_Sxx_manuel.pdf` + `4e_manuel_enseignant_complet.pdf` (79 pages, page MYP 4), NUL=0.
- **Vérifications** : chaque réponse CALCULÉE puis vérifiée par assertion (`calc()`/`vcalc()`, `proche()` pour les floats) ; décimaux à virgule (`fmt`) ; flèches →/↔ interdites (Nunito, NUL) ; QC visuel PNG avant chaque commit.
