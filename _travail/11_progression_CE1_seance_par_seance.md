# Étape 11 — Progression : Niveau **CE1** (G3), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **35 à 40 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : CE1 — nombres 0–1000, addition et soustraction **sans retenue puis avec retenue sur l'unité (échange de 10)**, **technique DIRECT, l'ami de 5 (C5) et l'échange de 10 (C10)**, monnaie FCFA, mesures — **provisoire**, en attente du programme béninois.
- **EN — NCERT Class 3** : numbers to 1000, addition and subtraction with regrouping on the ones only, direct strategy, friend of 5 and the exchange of ten, money and measures.

## Technique cumulative CE1 (du fichier 03, table de référence)
DIRECT + **soroban 3 tiges (centaines, dizaines, unités — jusqu'à 999, aperçu 1000)** + **comptage 0–1000 (bonds de 1, 10, 100, bande des nombres)** + **décomposition centaines+dizaines+unités (0–999, pv « Xc + Yd + Zu »)** + **addition sans retenue (tige par tige, aucune tige ne déborde)** + **soustraction sans emprunt (jamais sous zéro)** + **amis de 10 (1+9 … 5+5 ; 10+k, 10−k, 12−4)** + **C10 addition (terres pleines : +10 puis retirer 10−k)** + **C10 soustraction (unité < k : −10 puis remettre 10−k)** + **choix de la technique (terres libres ? DIRECT ; ami de 5 ? C5 ; sinon C10 — on nomme la technique avant de poser)** + **écoute/anzan (dictées de nombres ET de calculs, échange préparé)** + **monnaie FCFA (ajouter les achats, soustraire ce qu'on dépense)** + **mesures (comparer, puis soustraire)**. La retenue/emprunt ne touche que l'unité (échange de 10 terres = 1 dizaine) — **jamais en cascade** sur toute l'année ; les helpers `c10_add`/`c10_sub` refusent tout cas hors règle (assertions).

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (Niveau 4). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle | S1–S2 | 8–11 |
| M2 Nombres 0-1000 | S3–S5 | 12–17 |
| M3 Addition sans retenue | S6–S8 | 18–23 |
| M4 Soustraction sans emprunt | S9–S11 | 24–29 |
| M5 Complément à 10 | S12–S14 | 30–35 |
| M6 C10 addition | S15–S17 | 36–41 |
| M7 C10 soustraction | S18–S20 | 42–47 |
| M8 Choix / retenues | S21–S23 | 48–53 |
| M9 Écoute / dictation | S24–S26 | 54–59 |
| M10 Applications | S27–S29 | 60–65 |
| M11 Révision et bilan | S30–S35 | 66–77 |

## Contenu détaillé (construit dans `build_ce1_m1m4.py`, `build_ce1_m5m8.py`, `build_ce1_m9m11.py`)

Toutes les séances : bloc A découverte (3 bouliers + bande à trous 0-999), B entraînement (soroban 3 tiges / calculs C10 / pv « Xc + Yd + Zu »), C calcul de tête (6 items) + astuce, D dictée 4 items (bilingue, CALCULÉE, mots 0-999), E problèmes (3, chips typés) + défi, F auto-check ou éval /8, H devoirs (8 calculs dont des sorobans ≤ 999 + problème), P1 paniers de 10 oranges. Durée 35–40 min. « + » et « − » (U+2212) vérifiés par `calc_val` (mode C10, bornes 0-1000) et les helpers `dir3_add`/`dir3_sub` (sans retenue) et `c10_add`/`c10_sub` (échange obligatoire). Chaque séance a sa propre dictée, son défi et ses devoirs ; les 12 points « Je fais le point » (S2, S5, S8, S11, S14, S17, S20, S23, S26, S29, S33, S35) portent une évaluation notée /8.

### M1 — Passerelle (S1–S2)

- **S1 — Le soroban à trois tiges (pages 8–9) —** geste **245** (245 : centaines, dizaines, unités) ; bande 91–100, trous (2, 5, 8) ; astuce « Centaines d'abord. » ; dictée cent quarante-cinq / deux cent trente / quatre-vingt-huit / trois cent sept ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Monnaie · Retrait ; défi « 2 centaines, 4 dizaines et 5 unités : » = 245 ; hw_pb = 337.
- **S2 — Le point — le soroban 0-999 (pages 10–11) — **Éval /8 :**** geste **307** (307 : le point soroban 0-999) ; bande 91–100, trous (1, 6, 9) ; astuce « Centaines, puis dizaines. » ; dictée trois cent quatre-vingt-deux / cinq cent cinq / soixante-quatorze / neuf cent quarante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Monnaie · Retrait ; défi « 7 centaines et 5 unités : » = 705 ; hw_pb = 205.
  - éval : soroban=245 · 230 + 54=284 · 1c+4d+2u=142 · soroban=307 · 96 − 43=53 · 2c+0d+8u=208 · 150 + 200=350 · soroban=520.

### M2 — Nombres 0-1000 (S3–S5)

- **S3 — La suite jusqu'à 1000 (pages 12–13) —** geste **999** (999 : la suite jusqu'à 1000) ; bande 991–1000, trous (0, 4, 9) ; astuce « De 100 en 100. » ; dictée neuf cent quatre-vingt-dix-neuf / cinq cent cinq / trois cent quarante / sept cent soixante ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Suite · Monnaie · Deux étapes ; défi « 900, puis de 100 en 100 : » = 1000 ; hw_pb = 900.
- **S4 — Centaines, dizaines, unités (pages 14–15) —** geste **483** (483 = 400 + 80 + 3) ; bande 101–110, trous (2, 6, 9) ; astuce « Le rang décide. » ; dictée quatre cent quatre-vingt-trois / deux cent soixante / sept cent cinq / cent quatre-vingt-dix-huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Monnaie · Retrait ; défi « 3 centaines, 4 dizaines et 2 unités : » = 342 ; hw_pb = 460.
- **S5 — Le point — jusqu'à 1000 (pages 16–17) — **Éval /8 :**** geste **640** (640 : le point jusqu'à 1000) ; bande 101–110, trous (1, 3, 8) ; astuce « Le rang décide. » ; dictée cinq cent soixante-sept / huit cent trois / quatre cent cinquante / quatre-vingt-douze ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 9 centaines, 9 dizaines et 9 unités : » = 999 ; hw_pb = 620.
  - éval : 4c+6d+2u=462 · soroban=305 · 7c+0d+0u=700 · 520 − 500=20 · soroban=748 · 310 − 10=300 · 6c+0d+9u=609 · 8c+6d+0u=860.

### M3 — Addition sans retenue (S6–S8)

- **S6 — Additionner sans retenue (pages 18–19) —** geste **59** (34 + 25 = 59 : sans retenue) ; bande 21–30, trous (0, 5, 8) ; astuce « Tige par tige. » ; dictée cinquante-neuf / quatre-vingt-sept / quarante-six / trois cent vingt-quatre ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 123 + 456 : » = 579 ; hw_pb = 376.
- **S7 — Additions à trois chiffres (pages 20–21) —** geste **338** (213 + 125 = 338 : 3 chiffres) ; bande 121–130, trous (2, 4, 7) ; astuce « Centaines ensemble. » ; dictée trois cent trente-six / quatre cent soixante-huit / trois cent soixante-cinq / huit cent trente ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 215 + 263 : » = 478 ; hw_pb = 358.
- **S8 — Le point — l'addition (pages 22–23) — **Éval /8 :**** geste **347** (132 + 215 = 347 : le point) ; bande 121–130, trous (1, 5, 9) ; astuce « Tige par tige. » ; dictée trois cent quarante-sept / trois cent quatre-vingt-quatorze / trois cent quarante-huit / soixante-dix-neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 304 + 195 : » = 499 ; hw_pb = 376.
  - éval : soroban=213 · 132 + 215=347 · 44 + 35=79 · soroban=506 · 410 + 58=468 · 52 + 36=88 · 600 + 230=830 · soroban=347.

### M4 — Soustraction sans emprunt (S9–S11)

- **S9 — Soustraire sans emprunt (pages 24–25) —** geste **22** (45 − 23 = 22 : sans emprunt) ; bande 61–70, trous (0, 4, 8) ; astuce « Chiffre à chiffre. » ; dictée cinquante-quatre / deux cent cinquante-trois / soixante-seize / trois cent quarante-deux ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 879 − 456 : » = 423 ; hw_pb = 324.
- **S10 — Soustractions à trois chiffres (pages 26–27) —** geste **543** (879 − 306 = 573 : 3 chiffres) ; bande 321–330, trous (2, 6, 9) ; astuce « Centaines ensemble. » ; dictée quatre cent trente-trois / cinq cent cinquante / cinq cent douze / quatre cent quatre-vingt-quatorze ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 999 − 545 : » = 454 ; hw_pb = 455.
- **S11 — Le point — la soustraction (pages 28–29) — **Éval /8 :**** geste **553** (756 − 203 = 553 : le point) ; bande 321–330, trous (1, 3, 7) ; astuce « Chiffre à chiffre. » ; dictée cinq cent cinquante-trois / quarante-trois / deux cent trente-cinq / cinq cent trente ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Retrait · Monnaie · Deux étapes ; défi « 999 − 626 : » = 373 ; hw_pb = 325.
  - éval : soroban=879 · 756 − 203=553 · 96 − 42=54 · soroban=235 · 968 − 425=543 · 78 − 24=54 · 648 − 215=433 · soroban=454.

### M5 — Complément à 10 (S12–S14)

- **S12 — Les amis de 10 (pages 30–31) —** geste **10** (1 + 9 = 10 : les amis de 10) ; bande 11–20, trous (2, 5, 8) ; astuce « Amis de 10 : 1+9…5+5. » ; dictée dix / quarante-six / deux cent quinze / huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Amis · Monnaie · Retrait ; défi « 7 et son ami de 10 : » = 10 ; hw_pb = 5.
- **S13 — Dix, plus et moins (pages 32–33) —** geste **19** (19 = 10 + 9 : dix, plus et moins) ; bande 41–50, trous (1, 6, 9) ; astuce « La dizaine d'abord. » ; dictée seize / sept / cent vingt / dix-neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Amis · Monnaie · Deux étapes ; défi « 10 + 6, puis − 10 : » = 6 ; hw_pb = 8.
- **S14 — Le point — les amis de 10 (pages 34–35) — **Éval /8 :**** geste **17** (8 + 9 = 17 : le point — amis de 10) ; bande 41–50, trous (0, 4, 8) ; astuce « Amis de 10 : 1+9…5+5. » ; dictée neuf / dix / cent cinquante / dix-sept ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Amis · Monnaie · Deux étapes ; défi « 3 et son ami, puis + 10 : » = 13 ; hw_pb = 1.
  - éval : 10 − 6=4 · 7 + 3=10 · 14 − 5=9 · 10 − 2=8 · 5 + 5=10 · 18 − 9=9 · 10 + 8=18 · 10 − 9=1.

### M6 — C10 addition (S15–S17)

- **S15 — Ajouter 9, 8, 7, 6 — la retenue C10 (pages 36–37) —** geste **75** (68 + 7 : échange 10 terres = 1 dizaine) ; bande 51–60, trous (2, 6, 9) ; astuce « Ami de 10, puis continue. » ; dictée soixante-quinze / soixante-quatre / quarante-cinq / cent trente-quatre ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes C10 · Monnaie · Deux étapes ; défi « 87 + 9 : » = 96 ; hw_pb = 64.
- **S16 — Additions C10 à deux chiffres (pages 38–39) —** geste **55** (47 + 8 = 55 : addition C10) ; bande 161–170, trous (1, 3, 8) ; astuce « Dizaines, puis échange. » ; dictée quarante-trois / cent trente-sept / soixante-treize / trois cent treize ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes C10 · Monnaie · Deux étapes ; défi « 158 + 7 : » = 165 ; hw_pb = 245.
- **S17 — Le point — l'addition C10 (pages 40–41) — **Éval /8 :**** geste **64** (56 + 8 = 64 : le point C10) ; bande 161–170, trous (0, 5, 9) ; astuce « Ami de 10, puis continue. » ; dictée cinquante-trois / soixante-seize / quatre-vingt-treize / deux cent cinquante-deux ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes C10 · Monnaie · Deux étapes ; défi « 97 + 8 : » = 105 ; hw_pb = 55.
  - éval : 68 + 7=75 · 47 + 8=55 · soroban=245 · 35 + 9=44 · 128 + 9=137 · 56 + 8=64 · 306 + 7=313 · soroban=137.

### M7 — C10 soustraction (S18–S20)

- **S18 — Enlever 9, 8, 7, 6 — C10 (pages 42–43) —** geste **44** (52 − 8 : échange 1 dizaine = 10 terres) ; bande 71–80, trous (2, 4, 7) ; astuce « Échange 1 dizaine, puis retire. » ; dictée quarante-quatre / vingt-quatre / cinquante-quatre / trois cent trois ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes C10 · Monnaie · Deux étapes ; défi « 61 − 7 : » = 54 ; hw_pb = 55.
- **S19 — Soustractions C10 à deux chiffres (pages 44–45) —** geste **237** (245 − 8 = 237 : soustraction C10) ; bande 281–290, trous (1, 6, 8) ; astuce « Centaines posées, échange. » ; dictée vingt-sept / deux cent quatre-vingt-quinze / soixante-dix-huit / cent dix-neuf ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes C10 · Monnaie · Deux étapes ; défi « 316 − 9 : » = 307 ; hw_pb = 114.
- **S20 — Le point — la soustraction C10 (pages 46–47) — **Éval /8 :**** geste **54** (63 − 9 = 54 : le point C10) ; bande 281–290, trous (0, 3, 9) ; astuce « Échange 1 dizaine, puis retire. » ; dictée trente-six / soixante-six / quarante-quatre / trois cent vingt-deux ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes C10 · Monnaie · Deux étapes ; défi « 144 − 9 : » = 135 ; hw_pb = 74.
  - éval : 52 − 8=44 · 73 − 9=64 · soroban=245 · 41 − 6=35 · 314 − 9=305 · 85 − 8=77 · 125 − 6=119 · soroban=295.

### M8 — Choix / retenues (S21–S23)

- **S21 — Choisir la bonne technique (pages 48–49) —** geste **56** (47 + 9 = 56 : choisir la technique) ; bande 31–40, trous (2, 5, 7) ; astuce « DIRECT, ami de 5 ou de 10. » ; dictée soixante-huit / quatre-vingt-treize / cinquante-cinq / cent quarante-six ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Choix · C10 · Deux étapes ; défi « 56 + 9 : » = 65 ; hw_pb = 43.
- **S22 — Retenues et emprunts simples (pages 50–51) —** geste **145** (137 + 8 = 145 : retenues simples) ; bande 451–460, trous (1, 4, 8) ; astuce « Un échange à la fois. » ; dictée cent quarante-cinq / deux cent quinze / deux cent quatre-vingt-dix-neuf / cent soixante-cinq ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Retenue · Emprunt · Deux étapes ; défi « 267 − 9 : » = 258 ; hw_pb = 133.
- **S23 — Le point — choisir la technique (pages 52–53) — **Éval /8 :**** geste **93** (52 + 41 = 93 : le point) ; bande 451–460, trous (0, 6, 9) ; astuce « DIRECT, ami de 5 ou de 10. » ; dictée quatre-vingt-treize / soixante-neuf / quarante-trois / deux cent quarante-huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Choix · C10 · Deux étapes ; défi « 38 + 9 : » = 47 ; hw_pb = 53.
  - éval : 68 + 7=75 · 32 + 45=77 · 63 − 9=54 · 31 + 4=35 · 314 − 9=305 · 97 − 45=52 · 128 + 9=137 · 57 − 4=53.

### M9 — Écoute / dictation (S24–S26)

- **S24 — J'entends — nombres (pages 54–55) —** geste **62** (62 : j'entends, je pose) ; bande 501–510, trous (2, 5, 8) ; astuce « J'entends, je pose. » ; dictée soixante-deux / trois cent cinq / sept cent quarante-huit / quatre-vingt-neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 6 centaines et 2 unités : » = 602 ; hw_pb = 520.
- **S25 — J'entends — calculs C10 (pages 56–57) —** geste **64** (56 + 8 = 64 : j'entends, je calcule) ; bande 611–620, trous (1, 6, 9) ; astuce « J'entends, je calcule. » ; dictée soixante-quatre / trente-six / cent quarante-six / deux cent quatre-vingt-dix-huit ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 125 + 9 : » = 134 ; hw_pb = 67.
- **S26 — Le point — l'écoute (pages 58–59) — **Éval /8 :**** geste **50** (50 : le point écoute — éval /8) ; bande 611–620, trous (0, 4, 7) ; astuce « J'entends, je pose. » ; dictée quatre-vingt-treize / quatre cent sept / deux cent soixante / soixante-huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Écoute · Monnaie · Deux étapes ; défi « Écoute : 9 centaines, 1 dizaine : » = 910 ; hw_pb = 705.
  - éval : soroban=62 · 23 + 4=27 · 46 − 3=43 · 3c+1d+5u=315 · soroban=50 · 56 + 8=64 · 42 + 3=45 · soroban=815.

### M10 — Applications (S27–S29)

- **S27 — Problèmes — plus ou moins (pages 60–61) —** geste **57** (34 + 23 = 57 crayons) ; bande 721–730, trous (2, 6, 9) ; astuce « Choisis + ou −. » ; dictée soixante-dix-neuf / quarante-quatre / trois cent soixante-huit / soixante-dix-huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Retrait · Deux étapes ; défi « 134 + 58 ? » = 192 ; hw_pb = 145.
- **S28 — Mesures et monnaie (pages 62–63) —** geste **69** (78 − 9 = 69 FCFA) ; bande 831–840, trous (1, 3, 8) ; astuce « FCFA : entier, sans centimes. » ; dictée quarante-quatre / cent dix / soixante-dix-sept / quatre-vingt-onze ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Monnaie · Monnaie · Mesures ; défi « 250 FCFA − 40 FCFA : » = 210 ; hw_pb = 48.
- **S29 — Le point — les applications (pages 64–65) — **Éval /8 :**** geste **67** (59 + 8 = 67 : le point) ; bande 831–840, trous (0, 5, 9) ; astuce « Choisis + ou −. » ; dictée cinquante-sept / trente-quatre / soixante-neuf / trois cent quatre-vingt-dix ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Monnaie · Retrait · Deux étapes ; défi « 66 FCFA − 8 FCFA : » = 58 ; hw_pb = 89.
  - éval : 132 + 214=346 · 756 − 203=553 · 59 + 8=67 · 23 + 34=57 · 78 − 9=69 · 57 − 23=34 · 305 + 62=367 · 88 − 42=46.

### M11 — Révision et bilan (S30–S35)

- **S30 — Révision — amis de 5 et de 10 (pages 66–67) —** geste **8** (10 − 2 = 8 : amis de 5 et 10) ; bande 91–100, trous (2, 4, 7) ; astuce « Ami de 5, ami de 10. » ; dictée quatre-vingt-douze / cent quarante-cinq / sept / trois cent huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Amis · C5 · Deux étapes ; défi « 9 et son ami de 10 : » = 10 ; hw_pb = 2.
- **S31 — Révision — C10 (pages 68–69) —** geste **296** (304 − 8 = 296 : révision C10) ; bande 201–210, trous (1, 6, 8) ; astuce « Échange 1 dizaine. » ; dictée soixante-sept / soixante-quatre / deux cent quatre-vingt-seize / quarante-cinq ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes C10 · C10 · Deux étapes ; défi « 156 − 9 : » = 147 ; hw_pb = 57.
- **S32 — Révision — retenues et sans retenue (pages 70–71) —** geste **324** (120 + 204 = 324 : révision) ; bande 561–570, trous (0, 3, 9) ; astuce « DIRECT, ami de 5 ou de 10. » ; dictée soixante-huit / quarante / soixante-cinq / soixante-dix-huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Choix · C10 · Deux étapes ; défi « 44 + 9 : » = 53 ; hw_pb = 338.
- **S33 — Bilan 1 — tout ensemble (pages 72–73) — **Éval /8 :**** geste **71** (7 dizaines et 1 unité : bilan 1) ; bande 901–910, trous (2, 5, 7) ; astuce « Tout ensemble ! » ; dictée soixante et onze / huit cent quarante-cinq / deux cent trente-six / soixante-dix-huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 8 centaines et 5 unités : » = 805 ; hw_pb = 302.
  - éval : soroban=71 · 23 + 3=26 · 46 − 4=42 · 32 + 45=77 · soroban=90 · 87 − 9=78 · 44 + 3=47 · 68 + 7=75.
- **S34 — Dictée finale (pages 74–75) —** geste **38** (38 : dictée finale) ; bande 671–680, trous (1, 4, 8) ; astuce « J'entends, je pose. » ; dictée trente-huit / six cent dix-neuf / deux cent cinquante / trente-cinq ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Écoute · C10 · Deux étapes ; défi « Écoute : 4 centaines et 8 unités : » = 408 ; hw_pb = 307.
- **S35 — Bilan final — l'année CE1 (pages 76–77) — **Éval /8 :**** geste **63** (63 : le bilan final) ; bande 991–1000, trous (0, 6, 9) ; astuce « Tout ensemble ! » ; dictée soixante-trois / quatre cent huit / neuf cent sept / vingt-sept ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 7 dizaines et 2 unités, + 20 : » = 92 ; hw_pb = 630.
  - éval : soroban=63 · 31 + 4=35 · 213 + 125=338 · 45 + 32=77 · soroban=40 · 74 − 9=65 · 120 + 204=324 · 66 − 21=45.

## Livrables (commits de la collection CE1)
- **Leçons** : `build_ce1_m1m4.py` (S1-11), `build_ce1_m5m8.py` (S12-23), `build_ce1_m9m11.py` (S24-35) → 70 PDFs `CE1_S01`…`CE1_S35` × eleve/corrige, NUL=0 ; gabarit partagé `build_kg_m1m2.py` **étendu additivement** (mots 0-999, `TIGES=3`, `C10` dans `calc_val`, pv triples « Xc + Yd + Zu », rendus soroban ≤ 999, setTitle « AICB · {prefix} ») paramétré `prefix="CE1", niv=4` (teal #00A0A0) ; helpers `dir3_add`/`dir3_sub` (asserts chiffre-à-chiffre, sans retenue) et `c10_add`/`c10_sub` (échange de 10 obligatoire, jamais en cascade ; `c10_sub` exige dizaines ≥ 1) ; C5 réutilisé de CP (`c5_add`/`c5_sub`) ; évals /8 en S2/S5/S8/S11/S14/S17/S20/S23/S26/S29/S33/S35 avec mix soroban/calc/pv.
- **Couverture + livre** : `build_ce1_cover.py` + `build_ce1_livre.py` → `CE1_couverture_{recto,verso,complete}.pdf` + `CE1_livre_complet.pdf` (78 pages, badge CE1 · GRADE 3, soroban 3 tiges 253, sommaire harmonisé, signets modules+séances), NUL=0.
- **Manuel enseignant** : `build_ce1_manuel.py` → 35 doubles pages `CE1_Sxx_manuel.pdf` (guide : objectif 0-1000, matériel, geste 3 tiges avec échanges C10, déroulé 35-40 min, erreurs/remèdes ; miroir : pages élève corrigées teal CE1 + dictée calculée + éval /8), NUL=0.
- **Vérifications** : chaque réponse CALCULÉE puis vérifiée par assertion (`calc_val` mode C10 bornes LIM+1=1000 + helpers dir3/c10, MOTS_FR/EN 0-999, éval kinds soroban/calc/pv, chips ≤ 35 mm) ; KG/CI/CP rebuilts après l'extension du gabarit — 245 PDFs inchangés, NUL=0 ; flèches → interdites (Nunito, NUL) — remplacées par « : » dans les aides C10 ; unicité cross-modules des défis/hw_pb/dictées sur les 35 séances ; QC visuel PNG avant chaque commit.

