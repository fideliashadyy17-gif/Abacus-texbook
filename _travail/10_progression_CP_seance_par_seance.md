# Étape 10 — Progression : Niveau **CP** (G2), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **30 à 35 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : cours préparatoire (CP) — nombres 0–100, addition et soustraction **sans retenue ni emprunt**, **technique DIRECT et l'ami de 5 (C5)**, monnaie FCFA, mesures — **provisoire**, en attente du programme béninois.
- **EN — NCERT Class 2** : numbers to 100, addition and subtraction without carry/borrow, direct strategy and the friend of 5, money and measures.

## Technique cumulative CP (du fichier 03, table de référence)
DIRECT + **soroban 2 tiges (dizaines, unités — jusqu'à 99)** + **comptage 0–100 (bonds de 1, 2, 5, 10, bande des nombres)** + **décomposition dizaines+unités (0–100)** + **addition sans retenue (unités puis dizaines, aucune tige ne déborde)** + **soustraction sans emprunt (jamais sous zéro)** + **complément à 5 — C5 (amis de 5 : 1+4 et 2+3 ; ajouter : terres libres = DIRECT sinon poser le ciel 5 et retirer l'ami 5−k ; soustraire : ciel posé, retirer 5 et remettre l'ami)** + **choix de la technique (terres libres ? DIRECT : C5 — on nomme la technique avant de poser)** + **écoute/anzan (j'entends, je pose, j'écris — dictées de nombres ET de calculs)** + **monnaie FCFA (ajouter les achats, soustraire ce qu'on dépense, rendu)** + **mesures (comparer, puis soustraire des longueurs)**. Aucune retenue ni emprunt sur toute l'année ; le C5 ne sert que quand les terres ne suffisent pas — jamais de retenue posée.

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (Niveau 3). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle | S1–S2 | 8–11 |
| M2 Nombres 0-100 | S3–S5 | 12–17 |
| M3 Addition sans retenue | S6–S8 | 18–23 |
| M4 Soustraction sans retenue | S9–S11 | 24–29 |
| M5 Complément à 5 | S12–S14 | 30–35 |
| M6 C5 addition | S15–S17 | 36–41 |
| M7 C5 soustraction | S18–S20 | 42–47 |
| M8 Choix de la technique | S21–S23 | 48–53 |
| M9 Écoute / dictation | S24–S26 | 54–59 |
| M10 Applications | S27–S29 | 60–65 |
| M11 Révision et bilan | S30–S35 | 66–77 |

## Contenu détaillé (construit dans `build_cp_m1m4.py`, `build_cp_m5m8.py`, `build_cp_m9m11.py`)

Toutes les séances : bloc A découverte (3 bouliers + bande à trous), B entraînement (soroban/calc), C calcul de tête (6 items) + astuce, D dictée 4 items (bilingue, CALCULÉE), E problèmes (3, chips typés) + défi, F auto-check ou éval /8, H devoirs (8 calculs + problème), P1 paniers de 10 oranges (2 paniers). Durée 30–35 min. « + » et « − » (U+2212) posés sans retenue ni emprunt, DIRECT ou C5 selon les terres libres — vérifié par `calc_val` et les helpers `c5_add`/`c5_sub`/`dir_add`/`dir_sub`. Chaque séance a sa propre dictée, son défi et ses devoirs ; les 12 points « Je fais le point » (S2, S5, S8, S11, S14, S17, S20, S23, S26, S29, S33, S35) portent une évaluation notée /8.

### M1 — Passerelle (S1–S2)

- **S1 — Le soroban et les dizaines (pages 8–9) — geste **47** (47 : 4 dizaines et 7 unités) ; bande 1–10, trous (2, 5, 8) ; astuce « Dizaines à gauche. » ; dictée trente et un / quarante-six / vingt-quatre / quatre-vingt-dix ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Dizaines · Monnaie · Retrait ; défi « 6 dizaines et 4 unités : » = 64 ; hw_pb = 70.
- **S2 — Le point — le soroban (pages 10–11) — **Éval /8 :** geste **35** (35 : le point soroban) ; bande 1–10, trous (1, 6, 9) ; astuce « Dizaines, puis unités. » ; dictée trente-huit / cinquante-sept / douze / soixante-quinze ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Dizaines · Monnaie · Retrait ; défi « 8 dizaines et 1 unité : » = 81 ; hw_pb = 25.
  - éval : soroban=32 · soroban=71 · soroban=40 · soroban=26 · soroban=85 · soroban=14 · soroban=60 · soroban=98.
### M2 — Nombres 0-100 (S3–S5)

- **S3 — La suite jusqu'à 100 (pages 12–13) — geste **99** (99 : la suite jusqu'à 100) ; bande 11–20, trous (0, 4, 7) ; astuce « De 10 en 10 jusqu'à 100. » ; dictée quarante et un / vingt-neuf / soixante-six / quatre-vingt-quatre ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Suite · Monnaie · Retrait ; défi « 10, 20, 30, puis : » = 40 ; hw_pb = 36.
- **S4 — Dizaines et unités (pages 14–15) — geste **52** (52 = 50 + 2 : dizaines et unités) ; bande 11–20, trous (2, 6, 9) ; astuce « Dizaines, puis unités. » ; dictée soixante-trois / dix-sept / quatre-vingts / quarante-cinq ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Valeur · Monnaie · Retrait ; défi « 9 dizaines et 3 unités : » = 93 ; hw_pb = 38.
- **S5 — Le point — jusqu'à 100 (pages 16–17) — **Éval /8 :** geste **60** (60 : le point jusqu'à 100) ; bande 11–20, trous (1, 3, 8) ; astuce « Dizaines, puis unités. » ; dictée quarante-six / vingt-neuf / quatre-vingt-deux / cinquante-cinq ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Valeur · Comparaison · Retrait ; défi « 8 dizaines et 6 unités : » = 86 ; hw_pb = 71.
  - éval : soroban=15 · 6d+3u=63 · soroban=40 · 29 − 20=9 · 9d+0u=90 · soroban=74 · 30 + 8=38 · 2d+7u=27.
### M3 — Addition sans retenue (S6–S8)

- **S6 — Additionner sans retenue (pages 18–19) — geste **59** (34 + 25 = 59 : sans retenue) ; bande 21–30, trous (0, 5, 8) ; astuce « Dizaines ensemble. » ; dictée soixante-huit / trente-quatre / cinquante-deux / seize ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 36 + 53 : » = 89 ; hw_pb = 58.
- **S7 — Additions variées (pages 20–21) — geste **80** (50 + 30 = 80 : additions variées) ; bande 41–50, trous (2, 4, 7) ; astuce « Dizaines ensemble. » ; dictée soixante-dix-sept / quarante-cinq / vingt-neuf / quatre-vingt-huit ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 47 + 32 : » = 79 ; hw_pb = 89.
- **S8 — Le point — l'addition (pages 22–23) — **Éval /8 :** geste **77** (12 + 65 = 77 : le point addition) ; bande 51–60, trous (1, 5, 9) ; astuce « Dizaines ensemble. » ; dictée soixante-quatre / trente-neuf / quatre-vingt-deux / dix-sept ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 28 + 61 : » = 89 ; hw_pb = 79.
  - éval : 23 + 45=68 · soroban=56 · 41 + 32=73 · 14 + 24=38 · soroban=70 · 33 + 54=87 · 52 + 16=68 · soroban=28.
### M4 — Soustraction sans retenue (S9–S11)

- **S9 — Soustraire sans emprunt (pages 24–25) — geste **22** (45 − 23 = 22 : sans emprunt) ; bande 61–70, trous (0, 4, 8) ; astuce « Dizaines ensemble. » ; dictée cinquante-neuf / vingt-sept / quatre-vingt-trois / quarante-cinq ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 99−57 : » = 42 ; hw_pb = 43.
- **S10 — Soustractions variées (pages 26–27) — geste **51** (96 − 45 = 51 : soustractions variées) ; bande 71–80, trous (2, 6, 9) ; astuce « Sépare dizaines et unités. » ; dictée soixante-dix-huit / cinquante-deux / dix-neuf / quatre-vingt-seize ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 76 − 32 : » = 44 ; hw_pb = 54.
- **S11 — Le point — la soustraction (pages 28–29) — **Éval /8 :** geste **54** (78 − 24 = 54 : le point) ; bande 81–90, trous (1, 3, 7) ; astuce « Dizaines ensemble. » ; dictée cinquante-quatre / quatre-vingt-huit / vingt-trois / quatre-vingt-dix-sept ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 85 − 42 : » = 43 ; hw_pb = 32.
  - éval : soroban=45 · 78 − 24=54 · soroban=96 · 88 − 42=46 · soroban=23 · 97 − 34=63 · 59 − 27=32 · 76 − 31=45.
### M5 — Complément à 5 (S12–S14)

- **S12 — Les amis de 5 (pages 30–31) — geste **5** (1 + 4 = 5 : les amis de 5) ; bande 21–30, trous (1, 5, 8) ; astuce « Amis de 5 : 1+4, 2+3. » ; dictée cinq / quatorze / vingt-trois / cinquante ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Amis · Monnaie · Retrait ; défi « 3 et son ami : » = 5 ; hw_pb = 5.
- **S13 — Cinq, plus et moins (pages 32–33) — geste **9** (9 = 5 + 4 : cinq, plus et moins) ; bande 41–50, trous (2, 6, 9) ; astuce « Cinq d'abord. » ; dictée quinze / cinquante-deux / quarante / vingt-sept ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Amis · Monnaie · Deux étapes ; défi « 5 + 3, puis − 4 : » = 4 ; hw_pb = 6.
- **S14 — Le point — les amis de 5 (pages 34–35) — **Éval /8 :** geste **7** (7 : le point — les amis de 5) ; bande 61–70, trous (0, 4, 8) ; astuce « Amis de 5 ! » ; dictée trente-cinq / vingt / cinquante-cinq / quarante-quatre ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Amis · Monnaie · Deux étapes ; défi « 4 + 1, puis + 5 : » = 10 ; hw_pb = 10.
  - éval : 2 + 3=5 · 5 + 1=6 · 5 − 4=1 · 4 + 1=5 · 5 − 2=3 · 5 + 3=8 · 1 + 4=5 · 5 − 1=4.
### M6 — C5 addition (S15–S17)

- **S15 — Ajouter 1, 2, 3, 4 — la perle du ciel (pages 36–37) — geste **6** (3 + 2 : ciel 5, ami 1, résultat 6) ; bande 11–20, trous (1, 4, 7) ; astuce « Pose 5, retire l'ami. » ; dictée vingt-six / trente-huit / quarante et un / dix-sept ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes C5 · Monnaie · Deux étapes ; défi « 42 + 3 : » = 45 ; hw_pb = 38.
- **S16 — Additions C5 à deux chiffres (pages 38–39) — geste **65** (23 + 42 = 65 : addition C5) ; bande 31–40, trous (2, 5, 9) ; astuce « Dizaines ensemble, unités C5. » ; dictée cinquante-sept / quarante-six / soixante-huit / trente-neuf ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes C5 · Monnaie · Deux étapes ; défi « 36 + 23 : » = 59 ; hw_pb = 57.
- **S17 — Le point — l'addition C5 (pages 40–41) — **Éval /8 :** geste **56** (14 + 42 = 56 : le point C5) ; bande 51–60, trous (0, 3, 8) ; astuce « Pose 5, retire l'ami. » ; dictée quarante-huit / vingt-cinq / soixante-dix-neuf / trente-trois ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes C5 · Monnaie · Deux étapes ; défi « 53 + 4 : » = 57 ; hw_pb = 35.
  - éval : 23 + 3=26 · 42 + 4=46 · 31 + 4=35 · 14 + 2=16 · 22 + 4=26 · 33 + 3=36 · 42 + 3=45 · 12 + 3=15.
### M7 — C5 soustraction (S18–S20)

- **S18 — Enlever 1, 2, 3, 4 — C5 (pages 42–43) — geste **34** (47 − 13 : retire 5, remets l'ami) ; bande 71–80, trous (1, 6, 9) ; astuce « Retire 5, remets l'ami. » ; dictée trente-six / cinquante-quatre / cinquante-huit / vingt et un ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes C5 · Monnaie · Deux étapes ; défi « 69 − 4 : » = 65 ; hw_pb = 44.
- **S19 — Soustractions C5 à deux chiffres (pages 44–45) — geste **44** (78 − 34 = 44 : soustraction C5) ; bande 91–100, trous (2, 4, 7) ; astuce « Dizaines ensemble, unités C5. » ; dictée soixante-sept / vingt-neuf / quatre-vingt-trois / cinquante-quatre ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes C5 · Monnaie · Deux étapes ; défi « 97 − 42 : » = 55 ; hw_pb = 63.
- **S20 — Le point — la soustraction C5 (pages 46–47) — **Éval /8 :** geste **54** (96 − 42 = 54 : le point C5) ; bande 11–20, trous (0, 5, 8) ; astuce « Retire 5, remets l'ami. » ; dictée soixante-seize / quarante-neuf / quatre-vingt-dix / trente-deux ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes C5 · Monnaie · Deux étapes ; défi « 98 − 43 : » = 55 ; hw_pb = 53.
  - éval : 38 − 4=34 · 46 − 2=44 · 57 − 4=53 · 65 − 3=62 · 28 − 4=24 · 66 − 4=62 · 46 − 2=44 · 78 − 4=74.
### M8 — Choix de la technique (S21–S23)

- **S21 — Choisir la bonne technique (pages 48–49) — geste **23** (21 + 2 = 23 : DIRECT) ; bande 31–40, trous (2, 6, 9) ; astuce « DIRECT ou ami de 5. » ; dictée cinquante-neuf / quatre-vingt-deux / trente et un / quarante-six ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Choix · Monnaie · Deux étapes ; défi « 36 + 52 : » = 88 ; hw_pb = 78.
- **S22 — Mélanges plus et moins (pages 50–51) — geste **35** (31 + 4 = 35 : ami de 5) ; bande 51–60, trous (1, 5, 8) ; astuce « DIRECT ou ami de 5. » ; dictée trente-cinq / soixante-quatre / vingt-sept / quatre-vingt-onze ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Choix · Monnaie · Deux étapes ; défi « 62 + 3 : » = 65 ; hw_pb = 77.
- **S23 — Le point — choisir la technique (pages 52–53) — **Éval /8 :** geste **93** (52 + 41 = 93 : le point) ; bande 71–80, trous (0, 4, 7) ; astuce « DIRECT ou ami de 5. » ; dictée quatre-vingt-treize / quarante-quatre / vingt-sept / quatre-vingt-cinq ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Choix · Monnaie · Deux étapes ; défi « 42 + 34 : » = 76 ; hw_pb = 93.
  - éval : soroban=23 · 34 + 45=79 · soroban=93 · 31 + 4=35 · soroban=60 · 78 − 34=44 · 87 − 43=44 · 66 − 21=45.
### M9 — Écoute / dictation (S24–S26)

- **S24 — J'entends — nombres (pages 54–55) — geste **62** (62 : j'entends, je pose) ; bande 11–20, trous (1, 5, 8) ; astuce « J'entends, je pose. » ; dictée quarante-cinq / quatre-vingt-sept / douze / vingt-neuf ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 7 dizaines et 2 unités : » = 72 ; hw_pb = 46.
- **S25 — J'entends — calculs C5 (pages 56–57) — geste **89** (89 : j'entends, j'écris) ; bande 31–40, trous (2, 6, 9) ; astuce « J'entends, je calcule. » ; dictée vingt-six / soixante-trois / cinquante / soixante-quatorze ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 44 + 4 : » = 48 ; hw_pb = 38.
- **S26 — Le point — l'écoute (pages 58–59) — **Éval /8 :** geste **50** (50 : le point écoute — éval /8) ; bande 51–60, trous (0, 4, 7) ; astuce « J'entends, je pose. » ; dictée soixante-dix-huit / trente-quatre / quatre-vingt-onze / cinquante-trois ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 6 dizaines et 5 unités : » = 65 ; hw_pb = 29.
  - éval : soroban=62 · 23 + 4=27 · 46 − 3=43 · 31 + 25=56 · soroban=50 · 68 − 4=64 · 42 + 3=45 · soroban=89.
### M10 — Applications (S27–S29)

- **S27 — Problèmes — plus ou moins (pages 60–61) — geste **57** (34 + 23 = 57 crayons) ; bande 71–80, trous (1, 3, 8) ; astuce « Choisis + ou −. » ; dictée cinquante-sept / trente-deux / quatre-vingt-quatre / quarante-cinq ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Réunion · Retrait · Deux étapes ; défi « 35 + 44 : » = 79 ; hw_pb = 77.
- **S28 — Monnaie et mesures (pages 62–63) — geste **44** (78 − 34 = 44 FCFA) ; bande 91–100, trous (2, 5, 9) ; astuce « FCFA : entier, sans centimes. » ; dictée soixante-seize / quarante-huit / quatre-vingt-quinze / vingt-trois ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Monnaie · Monnaie · Mesures ; défi « 68 − 24 : » = 44 ; hw_pb = 79.
- **S29 — Le point — les applications (pages 64–65) — **Éval /8 :** geste **66** (33 + 33 = 66 : le point) ; bande 11–20, trous (0, 6, 8) ; astuce « Choisis + ou −. » ; dictée soixante-neuf / vingt-cinq / quatre-vingt-dix / trente-sept ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Monnaie · Réunion · Deux étapes ; défi « 83 − 41 : » = 42 ; hw_pb = 79.
  - éval : 23 + 34=57 · 57 − 23=34 · 44 + 32=76 · 88 − 4=84 · 31 + 4=35 · 56 − 21=35 · 78 − 24=54 · 42 + 3=45.
### M11 — Révision et bilan (S30–S35)

- **S30 — Révision — nombres et addition (pages 66–67) — geste **92** (92 = 9 dizaines et 2 unités) ; bande 31–40, trous (1, 4, 7) ; astuce « Tout ensemble ! » ; dictée quatre-vingt-treize / quarante-six / vingt-huit / soixante ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Valeur · Réunion · Deux étapes ; défi « 7 dizaines et 9 unités : » = 79 ; hw_pb = 62.
- **S31 — Révision — soustraction et C5 (pages 68–69) — geste **79** (43 + 36 = 79 : révision) ; bande 51–60, trous (2, 5, 9) ; astuce « Retire 5, remets l'ami. » ; dictée cinquante-sept / quatre-vingt-quatre / douze / quatre-vingt-quinze ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 99 − 34 : » = 65 ; hw_pb = 43.
- **S32 — Révision — choix de la technique (pages 70–71) — geste **44** (78 − 34 = 44 : révision) ; bande 71–80, trous (0, 3, 8) ; astuce « DIRECT ou ami de 5. » ; dictée soixante-six / trente-neuf / quatre-vingt-deux / quarante-sept ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Choix · Monnaie · Deux étapes ; défi « 36 + 43 : » = 79 ; hw_pb = 76.
- **S33 — Bilan 1 — tout ensemble (pages 72–73) — **Éval /8 :** geste **71** (7 dizaines et 1 unité : bilan 1) ; bande 91–100, trous (2, 6, 9) ; astuce « Tout ensemble ! » ; dictée soixante et onze / trente-huit / quatre-vingt-quinze / quarante ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 8 dizaines et 5 unités : » = 85 ; hw_pb = 52.
  - éval : soroban=71 · 23 + 3=26 · 46 − 4=42 · 32 + 45=77 · soroban=90 · 87 − 43=44 · 44 + 3=47 · 56 − 31=25.
- **S34 — Dictée finale (pages 74–75) — geste **38** (38 : dictée) ; bande 11–20, trous (1, 5, 8) ; astuce « J'entends, je pose. » ; dictée quarante-neuf / quatre-vingt-six / vingt-sept / soixante-trois ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 6 dizaines et 8 unités : » = 68 ; hw_pb = 49.
- **S35 — Bilan final — l'année CP (pages 76–77) — **Éval /8 :** geste **63** (63 : le bilan final) ; bande 31–40, trous (0, 4, 7) ; astuce « Tout ensemble ! » ; dictée soixante-trois / quarante-sept / quatre-vingt-onze / trente-huit ; P1 paniers de 10 oranges (10 + 10 = 20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 7 dizaines et 2 unités, + 20 : » = 92 ; hw_pb = 38.
  - éval : soroban=63 · 34 + 3=37 · 67 − 23=44 · 45 + 32=77 · soroban=40 · 96 − 42=54 · 23 + 42=65 · 66 − 21=45.

## Livrables (commits de la collection CP)
- **Leçons** : `build_cp_m1m4.py` (S1-11), `build_cp_m5m8.py` (S12-23), `build_cp_m9m11.py` (S24-35) → 70 PDFs `CP_S01`…`CP_S35` × eleve/corrige, NUL=0 ; gabarit partagé `build_kg_m1m2.py` paramétré `prefix="CP", niv=3` (jaune #E6B428) ; helpers C5 `c5_add`/`c5_sub` et direct `dir_add`/`dir_sub` (assertions sur les unités, `b % 10`) ; correctif branches distinctes S10/S11/S22/S23 avec évals /8, défis et hw_pb rendus uniques (`debbc2a`).
- **Couverture + livre** : `build_cp_cover.py` + `build_cp_livre.py` → `CP_couverture_{recto,verso,complete}.pdf` + `CP_livre_complet.pdf` (78 pages, signets modules+séances), NUL=0.
- **Manuel enseignant** : `build_cp_manuel.py` → 35 doubles pages `CP_Sxx_manuel.pdf` (guide : objectif, matériel, geste 2 tiges, déroulé 30-35 min, erreurs/remèdes ; miroir : pages élève corrigées jaune CP + dictée calculée + éval /8), NUL=0.
- **Vérifications** : chaque réponse CALCULÉE puis vérifiée par assertion (`calc_val` sans retenue/emprunt + retrait C5, helpers C5 sur les unités, `MOTS_FR/EN` 0-99, pv, bandes, chips ≤ 35 mm) ; flèches → interdites (Nunito, NUL) — remplacées par « : » dans les aides C5 ; QC visuel PNG avant chaque commit.

