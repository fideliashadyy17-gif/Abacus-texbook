# Étape 9 — Progression : Niveau **CI** (G1), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **25 à 30 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : cours préparatoire (CI) — initiation : nombres 0–100, addition sans retenue, soustraction sans emprunt, valeur des chiffres, comparaison/ordres, écoute 0–100, formes et symétrie (observation), monnaie FCFA — **provisoire**, en attente du programme béninois.
- **EN — NCERT Class 1** : numbers to 100, addition and subtraction without carry/borrow, place value, shapes, money.

## Technique cumulative CI (du fichier 03, table de référence)
DIRECT + **soroban 2 tiges (dizaines, unités — jusqu'à 99)** + **comptage 0–100 (bonds de 1, 2, 5, 10, bande des nombres)** + **décomposition 10+n (11–20) puis dizaines+unités (0–100)** + **addition sans retenue (unités puis dizaines, aucune tige ne déborde)** + **soustraction sans emprunt (jamais sous zéro)** + **valeur des chiffres (le 4 de 47 vaut 40)** + **comparaison et ordres (croissant, décroissant, égalités — dizaines d'abord)** + **écoute/anzan (j'entends, je pose, j'écris)** + **formes et symétrie (observation : triangle 3, carré 4, rectangle 4, étoile 5 — plier en deux)** + **monnaie FCFA (pièces de 10, compter par dizaines, rendu)**. Aucune retenue ni emprunt sur toute l'année : l'échange 10 unités = 1 dizaine se montre au boulier mais n'est jamais posé en calcul.

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (Niveau 2). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle soroban | S1–S2 | 8–11 |
| M2 De 11 à 20 | S3–S5 | 12–17 |
| M3 Jusqu'à 100 | S6–S8 | 18–23 |
| M4 Addition sans retenue | S9–S11 | 24–29 |
| M5 Soustraction sans emprunt | S12–S14 | 30–35 |
| M6 Valeur des chiffres | S15–S17 | 36–41 |
| M7 Comparaison / ordres | S18–S20 | 42–47 |
| M8 Écoute 0-100 | S21–S23 | 48–53 |
| M9 Formes et symétrie | S24–S26 | 54–59 |
| M10 Applications et monnaie | S27–S29 | 60–65 |
| M11 Révision et bilan | S30–S35 | 66–77 |

## Contenu détaillé (construit dans `build_ci_m1m4.py`, `build_ci_m5m7.py`, `build_ci_m8m11.py`)

Toutes les séances : bloc A découverte (3 bouliers + bande à trous), B entraînement (soroban/pv/calc), C calcul de tête (6 items) + astuce, D dictée 4 items (bilingue, CALCULÉE), E problèmes (3, chips typés) + défi, F auto-check ou éval /8, H devoirs (8 calculs + problème), P1 paniers de 10 mangues (2 paniers). Durée 25–30 min. « + » et « − » (U+2212) posés sans retenue ni emprunt — vérifié par `calc_val`.

### M1 — Passerelle soroban (S1–S2)
- **S1 — Le soroban et les dizaines (pages 8–9)** : geste **47** (47 : 4 dizaines et 7 unités) ; bande 1–10, trous (1, 5, 8) ; astuce « Dizaines à gauche. » ; dictée vingt-cinq / quarante / douze / quarante-sept ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Dizaines · Monnaie · Retrait ; défi « 3 dizaines : » = 30 ; hw_pb = 25.
- **S2 — Le point — le soroban (pages 10–11) — — Éval /8 : geste **35** (35 : le point soroban) ; bande 1–10, trous (2, 6, 9) ; astuce « Dizaines, puis unités. » ; dictée trente-quatre / cinquante / vingt-sept / soixante et un ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Dizaines · Monnaie · Retrait ; défi « 5 dizaines : » = 50 ; hw_pb = 4.
  - éval : soroban=23 · soroban=50 · soroban=81 · soroban=40 · soroban=35 · soroban=12 · soroban=74 · soroban=60.

### M2 — De 11 à 20 (S3–S5)
- **S3 — Nombres de 11 à 20 (pages 12–13)** : geste **15** (15 = 10 + 5 : une dizaine et 5 unités) ; bande 11–20, trous (1, 4, 8) ; astuce « 10, puis les unités. » ; dictée quinze / vingt / onze / dix-huit ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Comptage · Monnaie · Retrait ; défi « 1 dizaine et 5 unités : » = 15 ; hw_pb = 17.
- **S4 — Décomposer et comparer (pages 14–15)** : geste **13** (13 et 18 : comparer) ; bande 11–20, trous (0, 5, 9) ; astuce « Décompose, puis compare. » ; dictée seize / douze / vingt / dix-neuf ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Comparaison · Monnaie · Retrait ; défi « 1 dizaine et 9 unités : » = 19 ; hw_pb = 3.
- **S5 — Le point — 11 à 20 (pages 16–17) — — Éval /8 : geste **20** (20 : une dizaine pleine, le point 11-20) ; bande 11–20, trous (2, 4, 7) ; astuce « Dizaine, puis unités. » ; dictée treize / dix-sept / vingt / quinze ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Comptage · Monnaie · Retrait ; défi « 2 dizaines : » = 20 ; hw_pb = 14.
  - éval : soroban=12 · soroban=20 · soroban=15 · soroban=18 · soroban=17 · soroban=11 · soroban=19 · soroban=14.

### M3 — Jusqu'à 100 (S6–S8)
- **S6 — Nombres jusqu'à 100 (pages 18–19)** : geste **45** (45 : jusqu'à 100) ; bande 21–30, trous (1, 5, 9) ; astuce « De 10 en 10 jusqu'à 100. » ; dictée trente-cinq / cinquante / soixante-trois / quatre-vingts ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Dizaines · Monnaie · Retrait ; défi « 7 dizaines : » = 70 ; hw_pb = 70.
- **S7 — Dizaines et unités (pages 20–21)** : geste **47** (47 = 40 + 7 : dizaines et unités) ; bande 41–50, trous (0, 3, 8) ; astuce « Compte les dizaines d'abord. » ; dictée cinquante-deux / quarante / vingt-sept / quatre-vingt-cinq ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Valeur · Monnaie · Retrait ; défi « 6 dizaines et 2 unités : » = 62 ; hw_pb = 48.
- **S8 — Le point — jusqu'à 100 (pages 22–23) — — Éval /8 : geste **90** (90 : le point 0-100) ; bande 51–60, trous (2, 6, 9) ; astuce « Dizaines, puis unités. » ; dictée soixante-huit / quatre-vingt-dix / quarante-quatre / vingt-six ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Valeur · Monnaie · Retrait ; défi « 9 dizaines et 9 unités : » = 99 ; hw_pb = 100.
  - éval : soroban=45 · soroban=70 · soroban=32 · soroban=89 · soroban=56 · soroban=99 · soroban=63 · soroban=27.

### M4 — Addition sans retenue (S9–S11)
- **S9 — Additionner sans retenue (pages 24–25)** : geste **59** (34 + 25 = 59 : sans retenue) ; bande 61–70, trous (1, 4, 7) ; astuce « Dizaines ensemble. » ; dictée quarante-cinq / douze / cinquante-neuf / trente ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 40 + 30 : » = 70 ; hw_pb = 77.
- **S10 — Additions variées (pages 26–27)** : geste **80** (50 + 30 = 80 : le point addition) ; bande 71–80, trous (0, 5, 8) ; astuce « Sépare dizaines et unités. » ; dictée vingt-sept / soixante-trois / cinquante / quatre-vingt-huit ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 25 + 34 : » = 59 ; hw_pb = 59.
- **S11 — Le point — l'addition (pages 28–29) — — Éval /8 : geste **77** (12 + 34 = 46 ; 41 + 25 = 66…) ; bande 81–90, trous (2, 4, 9) ; astuce « Dizaines ensemble. » ; dictée trente-six / soixante-quatorze / cinquante / quatre-vingt-douze ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 52 + 27 : » = 79 ; hw_pb = 79.
  - éval : soroban=43 · 23 + 45=68 · soroban=81 · 12 + 6=18 · soroban=30 · 54 + 25=79 · soroban=68 · 31 + 15=46.

### M5 — Soustraction sans emprunt (S12–S14)
- **S12 — Soustraire sans emprunt (pages 30–31)** : geste **22** (45 − 23 = 22 : sans emprunt) ; bande 21–30, trous (1, 5, 8) ; astuce « Dizaines ensemble. » ; dictée cinquante-cinq / vingt-trois / quarante-quatre / trente ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 68 − 45 : » = 23 ; hw_pb = 34.
- **S13 — Soustractions variées (pages 32–33)** : geste **51** (96 − 45 = 51 : le point soustraction) ; bande 41–50, trous (2, 6, 9) ; astuce « Dizaines ensemble. » ; dictée soixante-deux / trente-cinq / quarante-sept / quatre-vingt-dix ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 77 − 34 : » = 43 ; hw_pb = 44.
- **S14 — Le point — la soustraction (pages 34–35) — — Éval /8 : geste **54** (78 − 24 = 54 : le point) ; bande 61–70, trous (0, 4, 8) ; astuce « Dizaines ensemble. » ; dictée cinquante-quatre / trente et un / quatre-vingt-six / soixante-dix ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 79 − 36 : » = 43 ; hw_pb = 43.
  - éval : soroban=46 · 78 − 24=54 · soroban=50 · 56 − 31=25 · soroban=12 · 69 − 37=32 · soroban=85 · 90 − 60=30.

### M6 — Valeur des chiffres (S15–S17)
- **S15 — Valeur des chiffres (pages 36–37)** : geste **47** (47 : le 4 vaut 40) ; bande 81–90, trous (1, 4, 7) ; astuce « Dizaines, puis unités. » ; dictée quarante-sept / cinquante-deux / quatre-vingt-dix / quinze ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Valeur · Monnaie · Retrait ; défi « 7 dizaines et 4 unités : » = 74 ; hw_pb = 53.
- **S16 — Écrire et comparer (pages 38–39)** : geste **83** (83 > 38 : plus de dizaines) ; bande 11–20, trous (2, 5, 9) ; astuce « Compte les dizaines. » ; dictée trente-huit / cinquante-quatre / vingt-six / quatre-vingt-dix ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Comparaison · Monnaie · Deux étapes ; défi « + grand : 29 ou 92 : » = 92 ; hw_pb = 41.
- **S17 — Le point — la valeur (pages 40–41) — — Éval /8 : geste **70** (7 dizaines = 70 : le point valeur) ; bande 31–40, trous (0, 3, 8) ; astuce « Dizaines, puis unités. » ; dictée soixante-quatorze / vingt-huit / soixante / quatre-vingt-quinze ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Valeur · Comparaison · Retrait ; défi « 5 dizaines et 8 unités : » = 58 ; hw_pb = 65.
  - éval : soroban=35 · 6d+2u=62 · soroban=70 · 48 − 15=33 · 9d+0u=90 · soroban=24 · 67 − 23=44 · 8d+6u=86.

### M7 — Comparaison / ordres (S18–S20)
- **S18 — Ordre croissant (pages 42–43)** : geste **45** (9, 2, 45 : ranger) ; bande 41–50, trous (1, 6, 9) ; astuce « Petit, moyen, grand. » ; dictée quarante-cinq / cinquante-quatre / vingt et un / quatre-vingt-huit ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Ordre · Monnaie · Deux étapes ; défi « + grand : 12/21/45 : » = 45 ; hw_pb = 52.
- **S19 — Comparaison et égalités (pages 44–45)** : geste **60** (60 = 60 : égalité) ; bande 61–70, trous (2, 4, 7) ; astuce « Dizaines d'abord. » ; dictée trente-neuf / quatre-vingt-treize / soixante / vingt-sept ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Égalité · Comparaison · Deux étapes ; défi « + petit : 36 ou 63 : » = 36 ; hw_pb = 36.
- **S20 — Le point — comparer (pages 46–47) — — Éval /8 : geste **62** (62 > 26 : le point comparer) ; bande 71–80, trous (0, 5, 8) ; astuce « Dizaines d'abord. » ; dictée soixante-six / vingt-neuf / cinquante-trois / quatre-vingt-dix-sept ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Ordre · Égalité · Deux étapes ; défi « + grand : 34/43/52 : » = 52 ; hw_pb = 42.
  - éval : soroban=53 · 66 − 42=24 · soroban=18 · 35 + 24=59 · soroban=90 · 74 − 31=43 · soroban=42 · 20 + 68=88.

### M8 — Écoute 0-100 (S21–S23)
- **S21 — J'écoute les dizaines (pages 48–49)** : geste **30** (30 : j'entends, je pose) ; bande 91–100, trous (1, 5, 8) ; astuce « Écoute, puis écris. » ; dictée dix / trente / cinquante / quatre-vingt-dix ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Dizaines · Monnaie · Deux étapes ; défi « 6 dizaines + 3 dizaines : » = 90 ; hw_pb = 70.
- **S22 — Écoute et écris (pages 50–51)** : geste **47** (47 : j'entends, j'écris) ; bande 21–30, trous (2, 6, 9) ; astuce « Dizaines d'abord. » ; dictée quarante-sept / vingt-cinq / soixante-trois / quatre-vingt-huit ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 5 dizaines et 9 unités : » = 59 ; hw_pb = 46.
- **S23 — Le point — écouter (pages 52–53) — — Éval /8 : geste **91** (91 : le point écoute) ; bande 51–60, trous (0, 4, 7) ; astuce « Écoute, puis écris. » ; dictée cinquante et un / quatre-vingt-quatre / seize / quatre-vingt-treize ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 8 dizaines et 1 unité : » = 81 ; hw_pb = 37.
  - éval : soroban=91 · soroban=40 · soroban=17 · soroban=85 · soroban=32 · soroban=60 · soroban=78 · soroban=24.

### M9 — Formes et symétrie (S24–S26)
- **S24 — Formes et côtés (pages 54–55)** : geste **33** (3, 4, 5 : les côtés) ; bande 11–20, trous (1, 4, 8) ; astuce « Compte les côtés. » ; dictée trente-trois / quarante-quatre / cinquante-cinq / quarante-cinq ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Côtés · Formes · Deux étapes ; défi « Triangle + carré, côtés : » = 7 ; hw_pb = 7.
- **S25 — Symétrie — observation (pages 56–57)** : geste **64** (46 et 64 : symétrie) ; bande 61–70, trous (2, 5, 9) ; astuce « Compte les côtés. » ; dictée soixante-quatre / quarante-six / quatre-vingt-deux / vingt-huit ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Symétrie · Côtés · Deux étapes ; défi « Carré + rectangle, côtés : » = 8 ; hw_pb = 8.
- **S26 — Le point — formes (pages 58–59) — — Éval /8 : geste **45** (triangle, carré, étoile : le point) ; bande 31–40, trous (0, 3, 8) ; astuce « Compte les côtés. » ; dictée trente-six / soixante-trois / vingt-neuf / quatre-vingt-douze ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Côtés · Symétrie · Deux étapes ; défi « 2 carrés + 1 triangle, côtés : » = 11 ; hw_pb = 9.
  - éval : triangle=3 · soroban=45 · carré=4 · 56 − 21=35 · étoile=5 · soroban=80 · 34 + 25=59 · rectangle=4.

### M10 — Applications et monnaie (S27–S29)
- **S27 — La monnaie — FCFA (pages 60–61)** : geste **60** (6 pièces de 10 = 60 FCFA) ; bande 41–50, trous (2, 6, 9) ; astuce « Dizaines ensemble. » ; dictée soixante / trente / cinquante / vingt ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Monnaie · Monnaie · Deux étapes ; défi « 7 pièces de 10 FCFA : » = 70 ; hw_pb = 80.
- **S28 — Applications — la classe (pages 62–63)** : geste **57** (34 + 23 = 57 crayons) ; bande 71–80, trous (1, 5, 8) ; astuce « Dizaines ensemble. » ; dictée soixante-douze / quarante-cinq / dix-huit / trente-neuf ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Classe · Monnaie · Deux étapes ; défi « 27 crayons + 45 crayons : » = 72 ; hw_pb = 78.
- **S29 — Le point — applications (pages 64–65) — — Éval /8 : geste **68** (45 + 23 = 68 : le point) ; bande 21–30, trous (0, 4, 7) ; astuce « Dizaines ensemble. » ; dictée cinquante-cinq / quatre-vingt-dix / vingt-sept / quatre-vingt-deux ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Monnaie · Classe · Deux étapes ; défi « 63 FCFA − 31 FCFA : » = 32 ; hw_pb = 59.
  - éval : 45 − 12=33 · 23 + 34=57 · 60 − 40=20 · 17 + 22=39 · 88 − 35=53 · 40 + 28=68 · 75 − 42=33 · 51 + 26=77.

### M11 — Révision et bilan (S30–S35)
- **S30 — Révision — bouliers et bandes (pages 66–67)** : geste **92** (92 = 9 dizaines et 2 unités) ; bande 81–90, trous (2, 5, 9) ; astuce « Dizaines d'abord. » ; dictée quatre-vingt-trois / cinquante-six / quatre-vingt-douze / trente ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 8 dizaines et 5 unités : » = 85 ; hw_pb = 63.
- **S31 — Révision — calculs (pages 68–69)** : geste **79** (43 + 36 = 79 : révision) ; bande 11–20, trous (1, 6, 9) ; astuce « Dizaines ensemble. » ; dictée quarante-huit / soixante et onze / quatorze / quatre-vingt-six ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Addition · Retrait · Deux étapes ; défi « 52 + 36, puis − 20 : » = 68 ; hw_pb = 89.
- **S32 — Révision — formes et monnaie (pages 70–71)** : geste **10** (2 triangles + 1 carré = 10 côtés) ; bande 51–60, trous (0, 3, 8) ; astuce « Compte les côtés. » ; dictée soixante-cinq / trente-sept / quatre-vingts / dix-neuf ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Côtés · Monnaie · Deux étapes ; défi « 2 étoiles + 1 triangle, côtés : » = 13 ; hw_pb = 9.
- **S33 — Bilan 1 — tout ensemble (pages 72–73) — — Éval /8 : geste **74** (7 dizaines et 4 unités : bilan) ; bande 91–100, trous (2, 4, 7) ; astuce « Tout ensemble ! » ; dictée soixante-deux / trente-cinq / quatre-vingt-quatorze / quarante-sept ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 3 dizaines et 6 unités, + 40 : » = 76 ; hw_pb = 52.
  - éval : soroban=62 · 45 − 23=22 · 7d+4u=74 · carré=4 · soroban=90 · 36 + 41=77 · 5d+8u=58 · 74 − 50=24.
- **S34 — Révision — problèmes et dictées (pages 74–75)** : geste **38** (38 : dictée) ; bande 21–30, trous (1, 5, 9) ; astuce « Dizaines d'abord. » ; dictée vingt-neuf / soixante-seize / cinquante / quatre-vingt-treize ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 6 dizaines et 8 unités : » = 68 ; hw_pb = 24.
- **S35 — Bilan 2 — l'année CI (pages 76–77) — — Éval /8 : geste **47** (47 : le bilan final) ; bande 41–50, trous (0, 6, 8) ; astuce « Tout ensemble ! » ; dictée quarante-sept / quatre-vingt-treize / cinquante-huit / quatre-vingt-un ; P1 paniers de 10 mangues (10 + 10 = 20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 7 dizaines et 2 unités, + 20 : » = 92 ; hw_pb = 38.
  - éval : soroban=47 · 58 − 34=24 · 9d+3u=93 · 27 + 52=79 · soroban=70 · triangle=3 · 96 − 54=42 · 1d+9u=19.

## Livrables (commits de la collection CI)
- **Leçons** : `build_ci_m1m4.py` (S1-11), `build_ci_m5m7.py` (S12-20), `build_ci_m8m11.py` (S21-35) → 70 PDFs `CI_S01`…`CI_S35` × eleve/corrige, NUL=0 ; gabarit partagé `build_kg_m1m2.py` paramétré `prefix="CI", niv=2` (bleu #3C82DC).
- **Couverture + livre** : `build_ci_cover.py` + `build_ci_livre.py` → `CI_couverture_{recto,verso,complete}.pdf` + `CI_livre_complet.pdf` (78 pages, signets modules+séances), NUL=0.
- **Manuel enseignant** : `build_ci_manuel.py` → 35 doubles pages `CI_Sxx_manuel.pdf` (guide : objectif, matériel, geste 2 tiges, déroulé 25-30 min, erreurs/remèdes ; miroir : pages élève corrigées bleu CI + dictée calculée + éval /8), NUL=0.
- **Vérifications** : chaque réponse CALCULÉE puis vérifiée par assertion (`calc_val` sans retenue/emprunt, `MOTS_FR/EN` 0-99, pv, COTES, bandes, chips ≤ 35 mm) ; flèches → interdites (Nunito, NUL) ; QC visuel PNG avant chaque commit ; KG rebuilde sans régression après chaque patch gabarit.
