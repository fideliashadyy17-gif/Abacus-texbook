# Étape 12 — Progression : Niveau **CE2** (G4), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **45 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : cycle 2 CE2 — sens de la multiplication, tables ×2-9, multiplication posée (2 chiffres × 1 chiffre), grands nombres 0-1000, division (inverse de ×, classe), fractions, mesures, temps, géométrie — **provisoire**, en attente du programme béninois.
- **EN — NCERT Class 4** : *Maths Mela*, NCF-SE 2023 — equal groups, tables, written multiplication, big numbers, sharing, fractions, measures, time, shapes.

## Technique cumulative CE2 (du fichier 03, table de référence)
DIRECT + C5 + C10 (révisions CE1) + **sens de × (groupes égaux)** + **tables ×2-9 (une par séance + révisions cumulées)** + **× posée (2 chiffres × 1 chiffre — sans échange puis avec échange : distributivité, échange de 10 terres = 1 dizaine)** + **grands nombres 0-1000 (mille = 10 centaines, décomposition, comparaison)** + **÷ comme partage égal / inverse exact de × (pas de ÷ au boulier)** + **fractions (moitié, tiers, quart via le partage ; parts qui s'ajoutent, le tout reste le même ; 1/2 = 2/4)** + **mesures (longueurs mm-cm-m, périmètre ; masses g-kg ; FCFA achats et rendu)** + **temps (heure, quarts, durées ; 60 min = 1 h)** + **géométrie (figures planes, angle droit, symétrie ; solides — cube 6 faces, 12 arêtes, 8 sommets ; tableaux de données)**. La multiplication reste ≤ 999 (`calc_val` : multiplicateur 2-9, multiplicande ≤ 99) ; le ÷ est exact (`a % b == 0`, quotient ≤ 999) — les helpers `mul`/`mul21`/`divq` encadrent chaque item.

## Structure : 10 modules, 35 séances (pages 8–77)
Table complète = fichier `02_progression_CE2_seance_par_seance.md` (validée). **Points « Je fais le point » :** 2, 5, 13, 16, 19, 21, 25, 29, 32, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle et révisions | S1–S2 | 8–11 |
| M2 Sens de la multiplication | S3–S5 | 12–17 |
| M3 Tables 2-9 | S6–S13 | 18–33 |
| M4 × posée (2 × 1) | S14–S16 | 34–39 |
| M5 Grands nombres | S17–S19 | 40–45 |
| M6 Division (classe) | S20–S21 | 46–49 |
| M7 Fractions | S22–S25 | 50–57 |
| M8 Mesures et monnaie | S26–S29 | 58–65 |
| M9 Temps | S30–S32 | 66–71 |
| M10 Géométrie, données, bilan | S33–S35 | 72–77 |

## Contenu détaillé (construit dans `build_ce2_m1m4.py`, `build_ce2_m5m8.py`, `build_ce2_m9m11.py`)

Toutes les séances : bloc A découverte (3 bouliers + bande à trous 0-999), B entraînement (soroban 3 tiges / calculs ×, ÷, +, − / décompositions pv), C calcul de tête (6 items) + astuce, D dictée 4 items (bilingue, CALCULÉE, mots 0-999), E problèmes (3, chips typés) + défi, F auto-check ou éval /8, H devoirs (8 items dont sorobans ≤ 999 + problème), P1 paniers de 10 oranges. Durée 45 min. Chaque réponse vérifiée par `calc_val` (+/− C10, × tables et × posée, ÷ exact) et les helpers `mul`/`mul21`/`divq`. Chaque séance a sa propre dictée, son défi et ses devoirs ; les 10 points « Je fais le point » (S2, S5, S13, S16, S19, S21, S25, S29, S32, S35) portent une évaluation notée /8.

### M1 — Passerelle et révisions (S1–S2)

- **S1 — Le soroban — révision (pages 8–9) —** geste **236** (236 : révision 3 tiges) ; bande 211–220, trous (2, 5, 8) ; astuce « Je révise tout ! » ; dictée deux cent trente-six / quatre cent cinquante / sept cent huit / quatre-vingt-neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Monnaie · Retrait ; défi « 415 − 8 : » = 407 ; hw_pb = 337.
- **S2 — Le point — révisions (pages 10–11) — **Éval /8 :**** geste **325** (325 : le point révisions) ; bande 311–320, trous (1, 6, 9) ; astuce « Tout ce que je sais ! » ; dictée quatre cent quatre-vingt-trois / deux cent soixante / quatre-vingt-onze / sept cent huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 8 dizaines et 2 unités : » = 82 ; hw_pb = 320.
  - éval : soroban=245 · 47 + 8=55 · 3c+2d+5u=325 · soroban=50 · 56 − 8=48 · 120 + 204=324 · 31 + 4=35 · soroban=815.

### M2 — Sens de la multiplication (S3–S5)

- **S3 — La multiplication — groupes égaux (pages 12–13) —** geste **12** (5 × 2 = 12 : groupes égaux) ; bande 41–50, trous (0, 4, 7) ; astuce « Groupes égaux. » ; dictée douze / vingt-quatre / trente-six / dix-huit ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Groupes · Monnaie ; défi « 6 × 3 : » = 18 ; hw_pb = 12.
- **S4 — Groupes égaux — problèmes (pages 14–15) —** geste **12** (6 × 4 = 24 : problèmes ×) ; bande 51–60, trous (2, 6, 9) ; astuce « Groupes, puis ×. » ; dictée huit / quinze / vingt et un / vingt-huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 7 × 4 : » = 28 ; hw_pb = 20.
- **S5 — Le point — le sens de × (pages 16–17) — **Éval /8 :**** geste **30** (30 : le point sens de ×) ; bande 61–70, trous (1, 3, 8) ; astuce « Groupes égaux ! » ; dictée neuf / douze / vingt / vingt-quatre ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 5 × 5 : » = 25 ; hw_pb = 30.
  - éval : soroban=12 · 3 × 3=9 · 8 × 2=16 · 1c+2d+0u=120 · soroban=30 · 5 × 4=20 · 20 − 6=14 · soroban=24.

### M3 — Tables 2-9 (S6–S13)

- **S6 — La table de 2 (pages 18–19) —** geste **14** (7 × 2 = 14 : table de 2) ; bande 21–30, trous (0, 5, 8) ; astuce « De 2 en 2. » ; dictée deux / quatre / six / huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 8 × 2 : » = 16 ; hw_pb = 18.
- **S7 — La table de 3 (pages 20–21) —** geste **21** (7 × 3 = 21 : table de 3) ; bande 31–40, trous (2, 4, 7) ; astuce « De 3 en 3. » ; dictée trois / six / neuf / douze ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 9 × 3 : » = 27 ; hw_pb = 21.
- **S8 — La table de 4 (pages 22–23) —** geste **24** (6 × 4 = 24 : table de 4) ; bande 71–80, trous (1, 5, 9) ; astuce « De 4 en 4. » ; dictée quatre / huit / douze / seize ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 6 × 4 : » = 24 ; hw_pb = 40.
- **S9 — La table de 5 (pages 24–25) —** geste **35** (7 × 5 = 35 : table de 5) ; bande 81–90, trous (0, 4, 8) ; astuce « Finit par 0 ou 5. » ; dictée cinq / dix / quinze / vingt ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 7 × 5 : » = 35 ; hw_pb = 45.
- **S10 — La table de 6 (pages 26–27) —** geste **48** (8 × 6 = 48 : table de 6) ; bande 91–100, trous (2, 6, 9) ; astuce « De 6 en 6. » ; dictée six / douze / dix-huit / vingt-quatre ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 8 × 6 : » = 48 ; hw_pb = 36.
- **S11 — La table de 7 (pages 28–29) —** geste **42** (6 × 7 = 42 : table de 7) ; bande 101–110, trous (1, 3, 7) ; astuce « De 7 en 7. » ; dictée sept / quatorze / vingt et un / vingt-huit ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 6 × 7 : » = 42 ; hw_pb = 70.
- **S12 — La table de 8 (pages 30–31) —** geste **64** (8 × 8 = 64 : table de 8) ; bande 111–120, trous (0, 4, 9) ; astuce « De 8 en 8. » ; dictée huit / seize / vingt-quatre / trente-deux ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 9 × 8 : » = 72 ; hw_pb = 72.
- **S13 — Le point — les tables (pages 32–33) — **Éval /8 :**** geste **81** (9 × 9 = 81 : le point tables) ; bande 121–130, trous (1, 5, 8) ; astuce « Toutes les tables ! » ; dictée neuf / dix-huit / vingt-sept / trente-six ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 7 × 9 : » = 63 ; hw_pb = 90.
  - éval : soroban=36 · 7 × 8=56 · 6 × 9=54 · 2c+3d+4u=234 · soroban=90 · 8 × 9=72 · 5 × 8=40 · soroban=72.

### M4 — × posée (2 × 1) (S14–S16)

- **S14 — La multiplication posée — sans retenue (pages 34–35) —** geste **69** (23 × 3 = 69 : × posée sans échange) ; bande 131–140, trous (2, 6, 9) ; astuce « Dizaines, puis unités. » ; dictée soixante-neuf / quatre-vingt-huit / soixante-deux / quarante-six ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 23 × 3 : » = 69 ; hw_pb = 39.
- **S15 — La multiplication posée — l'échange (pages 36–37) —** geste **161** (23 × 7 = 161 : × posée avec échange) ; bande 141–150, trous (0, 5, 8) ; astuce « Échange 10 terres = 1 dizaine. » ; dictée cent soixante et un / deux cent quatre / quatre-vingt-seize / deux cent cinquante ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 23 × 7 : » = 161 ; hw_pb = 161.
- **S16 — Le point — la multiplication posée (pages 38–39) — **Éval /8 :**** geste **161** (23 × 7 = 161 : le point × posée) ; bande 151–160, trous (1, 3, 7) ; astuce « Dizaines, puis unités. » ; dictée soixante-neuf / cent soixante et un / deux cent quatre / quatre-vingt-treize ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 34 × 6 : » = 204 ; hw_pb = 84.
  - éval : soroban=69 · 23 × 3=69 · 14 × 2=28 · 1c+6d+1u=161 · soroban=204 · 23 × 7=161 · 31 × 3=93 · soroban=96.

### M5 — Grands nombres (S17–S19)

- **S17 — Mille — et au-delà (pages 40–41) —** geste **999** (999 : mille = 10 centaines) ; bande 991–1000, trous (2, 5, 9) ; astuce « Mille = 10 centaines. » ; dictée neuf cent quatre-vingt-onze / neuf cent quatre-vingt-dix-neuf / neuf cent quatre-vingt-dix / neuf cent neuf ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Monnaie · Deux étapes ; défi « Le nombre après 999 : » = 1000 ; hw_pb = 1000.
- **S18 — Décompose les grands nombres (pages 42–43) —** geste **483** (483 = 400 + 80 + 3) ; bande 161–170, trous (0, 4, 8) ; astuce « Le rang décide. » ; dictée quatre cent quatre-vingt-trois / deux cent six / sept cent dix-neuf / neuf cent quatre-vingt-dix-neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Valeur · Deux étapes ; défi « 3 centaines, 5 dizaines et 2 unités : » = 352 ; hw_pb = 350.
- **S19 — Le point — les grands nombres (pages 44–45) — **Éval /8 :**** geste **705** (705 : le point grands nombres) ; bande 171–180, trous (2, 5, 9) ; astuce « Le rang décide ! » ; dictée neuf cent quatre-vingt-dix-neuf / sept cent cinq / six cent neuf / neuf cent quatre-vingt-dix ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 10 centaines : » = 1000 ; hw_pb = 890.
  - éval : soroban=999 · 7c+0d+5u=705 · 990 − 90=900 · soroban=609 · 890 − 100=790 · 5c+6d+0u=560 · 10 × 9=90 · soroban=990.

### M6 — Division (classe) (S20–S21)

- **S20 — Le sens de ÷ — partage égal (pages 46–47) —** geste **6** (12 ÷ 2 = 6 : partage égal) ; bande 181–190, trous (0, 3, 6) ; astuce « Le ÷ pense ×. » ; dictée douze / six / vingt / quatre ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Partage · Partage · Deux étapes ; défi « 20 ÷ 4 : » = 5 ; hw_pb = 6.
- **S21 — Le point — ÷ inverse de × (pages 48–49) — **Éval /8 :**** geste **24** (24 : le point ÷ inverse de ×) ; bande 191–200, trous (1, 5, 8) ; astuce « Le ÷ pense × ! » ; dictée vingt-quatre / six / neuf / quarante ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Partage · Partage · Deux étapes ; défi « 18 ÷ 6 : » = 3 ; hw_pb = 3.
  - éval : soroban=24 · 12 ÷ 2=6 · 6 × 4=24 · 27 ÷ 3=9 · 2c+4d+0u=240 · soroban=60 · 45 ÷ 9=5 · 5 × 8=40.

### M7 — Fractions (S22–S25)

- **S22 — Les fractions — moitié, tiers, quart (pages 50–51) —** geste **5** (10 ÷ 2 = 5 : la moitié) ; bande 201–210, trous (2, 6, 9) ; astuce « 1/2, 1/3, 1/4 : on partage. » ; dictée dix / neuf / huit / douze ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Fraction · Fraction · Fraction ; défi « 12 ÷ 4 : » = 3 ; hw_pb = 3.
- **S23 — Fractions d'une longueur ; égalités (pages 52–53) —** geste **8** (16 ÷ 2 = 8 : fractions de longueur) ; bande 221–230, trous (1, 4, 7) ; astuce « 2 quarts = 1 moitié. » ; dictée seize / huit / douze / vingt ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Fraction · Fraction · Deux étapes ; défi « 16 ÷ 2 : » = 8 ; hw_pb = 8.
- **S24 — Fractions — plus et moins (pages 54–55) —** geste **3** (2 quarts + 1 quart = 3 quarts) ; bande 231–240, trous (1, 5, 9) ; astuce « Les parts, pas le tout. » ; dictée deux / trois / quatre / huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Fraction · Fraction · Fraction ; défi « 18 ÷ 2 : » = 9 ; hw_pb = 6.
- **S25 — Le point — les fractions (pages 56–57) — **Éval /8 :**** geste **9** (18 ÷ 2 = 9 : le point fractions) ; bande 241–250, trous (0, 4, 8) ; astuce « On partage, on ajoute ! » ; dictée quinze / trois / cinq / neuf ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Fraction · Fraction · Fraction ; défi « 15 ÷ 3 : » = 5 ; hw_pb = 5.
  - éval : 10 ÷ 2=5 · 12 ÷ 3=4 · 9 ÷ 3=3 · soroban=12 · 8 ÷ 4=2 · 4 × 3=12 · 1c+2d+0u=120 · soroban=16.

### M8 — Mesures et monnaie (S26–S29)

- **S26 — Longueurs — mm, cm, m ; périmètre (pages 58–59) —** geste **300** (3 × 100 mm = 300 mm : périmètre) ; bande 251–260, trous (2, 4, 7) ; astuce « M, cm, mm : le rang décide. » ; dictée cinq cent cinquante / trois cents / cent / soixante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Périmètre · Longueur · Deux étapes ; défi « 140 − 40 : » = 100 ; hw_pb = 300.
- **S27 — Masses et contenances — g, kg, L (pages 60–61) —** geste **750** (500 g + 250 g = 750 g) ; bande 261–270, trous (1, 3, 8) ; astuce « 1 kg = 1000 g. » ; dictée sept cent cinquante / cinq cents / deux cent cinquante / cent ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Masses · Masses · Deux étapes ; défi « 750 − 500 : » = 250 ; hw_pb = 250.
- **S28 — Monnaie FCFA — achats et rendu (pages 62–63) —** geste **350** (200 + 150 = 350 FCFA) ; bande 271–280, trous (0, 3, 6) ; astuce « FCFA : entier, sans centimes. » ; dictée trois cent cinquante / trois cents / cent cinquante / cent ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Monnaie · Rendu · Deux étapes ; défi « 50 × 2 : » = 100 ; hw_pb = 125.
- **S29 — Le point — mesures et monnaie (pages 64–65) — **Éval /8 :**** geste **500** (500 : le point mesures et monnaie) ; bande 281–290, trous (1, 6, 9) ; astuce « Le rang décide ! » ; dictée cent / trois cents / cinq cent cinquante / sept cent cinquante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Masses · Monnaie · Deux étapes ; défi « 900 − 500 : » = 400 ; hw_pb = 200.
  - éval : 250 + 300=550 · 25 × 4=100 · 450 − 150=300 · soroban=500 · 50 × 2=100 · 120 − 20=100 · 3c+5d+0u=350 · soroban=750.

### M9 — Temps (S30–S32)

- **S30 — L'heure — lecture (pages 66–67) —** geste **45** (3 quarts d'heure = 45 min) ; bande 291–300, trous (2, 5, 7) ; astuce « 60 minutes dans 1 heure. » ; dictée soixante / quarante-cinq / trente / quinze ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Temps · Temps · Deux étapes ; défi « 30 + 15 : » = 45 ; hw_pb = 45.
- **S31 — Durées — combien de minutes ? (pages 68–69) —** geste **60** (45 + 15 = 60 min = 1 h) ; bande 301–310, trous (0, 4, 7) ; astuce « J'arrive à 60 = 1 h. » ; dictée quarante / soixante / vingt-cinq / six ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Durée · Durée · Deux étapes ; défi « 45 + 15 : » = 60 ; hw_pb = 30.
- **S32 — Le point — le temps (pages 70–71) — **Éval /8 :**** geste **60** (60 : le point temps) ; bande 311–320, trous (1, 3, 8) ; astuce « 60 min = 1 h ! » ; dictée quarante-cinq / soixante / quinze / trente ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Temps · Temps · Deux étapes ; défi « Un quart d'heure, en minutes : » = 15 ; hw_pb = 75.
  - éval : 30 + 15=45 · 60 − 15=45 · 10 × 6=60 · soroban=45 · 25 + 35=60 · 45 + 15=60 · 12 ÷ 2=6 · soroban=60.

### M10 — Géométrie, données, bilan (S33–S35)

- **S33 — Figures planes — angles, symétrie (pages 72–73) —** geste **8** (2 carrés = 8 côtés) ; bande 321–330, trous (0, 5, 9) ; astuce « Je plis pour la symétrie. » ; dictée trois / quatre / cinq / neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Figures · Figures · Deux étapes ; défi « Carré + losange, côtés : » = 8 ; hw_pb = 8.
- **S34 — Solides et données (pages 74–75) —** geste **18** (cube : 6 faces + 12 arêtes) ; bande 331–340, trous (2, 4, 8) ; astuce « Faces, arêtes, sommets. » ; dictée six / douze / huit / dix-huit ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Solides · Solides · Données ; défi « Faces + arêtes du cube : » = 18 ; hw_pb = 18.
- **S35 — Bilan final — l'année CE2 (pages 76–77) — **Éval /8 :**** geste **999** (999 : le bilan final) ; bande 991–1000, trous (0, 3, 7) ; astuce « Tout ensemble ! » ; dictée neuf cent quatre-vingt-dix-neuf / quarante-deux / soixante-neuf / neuf cent quatre-vingt-dix ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Groupes · Monnaie · Deux étapes ; défi « 7 × 8 : » = 56 ; hw_pb = 96.
  - éval : soroban=999 · 6 × 7=42 · 18 ÷ 3=6 · 23 × 3=69 · 95 − 6=89 · 1c+0d+0u=100 · 45 ÷ 9=5 · soroban=990.

## Livrables (commits de la collection CE2)
- **Leçons** : `build_ce2_m1m4.py` (S1-11), `build_ce2_m5m8.py` (S12-23), `build_ce2_m9m11.py` (S24-35) → 70 PDFs `CE2_S01`…`CE2_S35` × eleve/corrige, NUL=0 ; gabarit partagé `build_kg_m1m2.py` **étendu additivement** (`calc_val` × : multiplicateur 2-9, multiplicande ≤ 99, produit ≤ 999 ; `calc_val` ÷ : partage exact ; parseur chips ×/÷ ; verifier b_items calc ×/÷) paramétré `prefix="CE2", niv=5` (rose #D24678) ; helpers `mul` (a ≤ 10 × k 2-9), `mul21` (2 chiffres × 1 chiffre, `sr` sans échange), `divq` (partage exact) ; évals /8 en S2/S5/S13/S16/S19/S21/S25/S29/S32/S35 avec mix soroban/calc/pv/shape.
- **Couverture + livre** : `build_ce2_cover.py` + `build_ce2_livre.py` (builders legacy remplacés par la dérivation doc-02) → `CE2_couverture_{recto,verso,complete}.pdf` + `CE2_livre_complet.pdf` (78 pages, badge CE2 · GRADE 4 rose, soroban 3 tiges 426, boîte des 10 modules, verso « Dix pages… 45 minutes », signets modules+séances), NUL=0.
- **Manuel enseignant** : `build_ce2_manuel.py` → 35 doubles pages `CE2_Sxx_manuel.pdf` (guide : objectif, matériel par module, geste 3 tiges — tables, × posée avec échange, partages, fractions —, déroulé 45 min, erreurs/remèdes ; miroir : pages élève corrigées rose CE2 + dictée calculée + éval /8 ; titre et références auto-shrink), NUL=0.
- **Vérifications** : chaque réponse CALCULÉE puis vérifiée par assertion (`calc_val` +/− C10 / × / ÷ + helpers mul/mul21/divq, MOTS_FR/EN 0-999, éval kinds soroban/calc/pv/shape, chips ≤ 35 mm) ; KG/CI/CP/CE1 rebuilts après l'extension du gabarit — NUL=0 ; flèches → interdites (Nunito, NUL) ; unicité cross-modules des défis/hw_pb/dictées sur les 35 séances ; QC visuel PNG avant chaque commit.

