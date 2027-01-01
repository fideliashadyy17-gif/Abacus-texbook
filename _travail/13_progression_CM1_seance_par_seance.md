# Étape 13 — Progression : Niveau **CM1** (G5), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **45 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : cycle 3 CM1 — grands nombres jusqu'à 10 000 (lecture-dictée jusqu'à 99 999 à l'oral), division au boulier (sens du partage, tables de ÷, ÷ posée exacte 2÷1 et 3÷1), multiplication posée 3 chiffres × 1 chiffre, addition-soustraction des grands nombres (retenues, emprunts), écoute/dictée d'opérations, problèmes × et ÷ à une ou deux étapes, fractions (moitié, tiers, quart d'un nombre) — **provisoire**, en attente du programme béninois.
- **EN — NCERT Class 5** : *Maths Mela*, NCF-SE 2023 — large numbers, multiplication and division, fractions as equal shares, word problems, listening and mental maths.

## Technique cumulative CM1 (du fichier 03, table de référence)
DIRECT + C5 + C10 + ×2-9 + × posée (2×1) (révisions CE2) + **soroban 4 tiges (0-9999 ; grands nombres, décomposition m-c-d-u, zéros gardiens)** + **÷ au boulier (sens du partage : distribuer 1 par 1 ; ÷ = inverse de × ; tables de division ÷2-÷9)** + **× posée 3 chiffres × 1 chiffre (unités d'abord, retenue qui voyage, zéros gardiens — `MUL3`)** + **÷ posée exacte 2÷1 puis 3÷1 (centaines d'abord, penser ×, vérifier par ×)** + **+ et − des grands nombres (retenues et emprunts tige par tige)** + **j'écoute (dictée de nombres à 4 chiffres et d'opérations)** + **problèmes « en tout » (×) et « part » (÷), deux étapes** + **fractions d'un nombre (moitié, tiers, quart = parts égales via ÷)**. Bornes du gabarit : × posée ≤ 999 × 9 (`MUL3`, produit ≤ 9999) ; ÷ exact `a % b == 0`, quotient ≤ 999 (`divq`) — les dividends à 4 chiffres ronds (6400 ÷ 2) sont calculés en dur et vérifiés par assertion. La bande continue jusqu'à 10 000 ; 100 000 reste **hors boulier** (bande/cartes « classe », à l'oral).

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (validée). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35 (12 évaluations notées /8).

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle à 4 tiges | S1–S2 | 8–11 |
| M2 Grands nombres 0-9999 | S3–S5 | 12–17 |
| M3 Le sens de ÷ | S6–S8 | 18–23 |
| M4 Tables de division 2-9 | S9–S11 | 24–29 |
| M5 × posée (3 × 1) | S12–S14 | 30–35 |
| M6 ÷ posée (2÷1, 3÷1) | S15–S17 | 36–41 |
| M7 + et − grands nombres | S18–S20 | 42–47 |
| M8 J'écoute | S21–S23 | 48–53 |
| M9 Problèmes × et ÷ | S24–S26 | 54–59 |
| M10 Fractions | S27–S29 | 60–65 |
| M11 Révision et bilans | S30–S35 | 66–77 |

## Contenu détaillé (construit dans `build_cm1_m1m4.py`, `build_cm1_m5m8.py`, `build_cm1_m9m11.py`)

Toutes les séances : bloc A découverte (3 bouliers + bande à trous), B entraînement (soroban 4 tiges / calculs ×, ÷, +, − / décompositions pv m-c-d-u), C calcul de tête (6 items) + astuce, D dictée 4 items (bilingue, CALCULÉE, mots 0-9999), E problèmes (3, chips typés) + défi, F auto-check ou éval /8, H devoirs (8 items dont sorobans ≤ 9999 + problème), P1 paniers de 10 oranges. Durée 45 min. Chaque réponse vérifiée par `calc_val` (×, ÷, +, −), `pv_val`, `mul3`, `divq` et assertions dédiées ; chaque séance a sa propre dictée, son défi et ses devoirs (unicité 35/35) ; les 12 points « Je fais le point » portent une évaluation notée /8.

### M1 — Passerelle à 4 tiges (S1–S2)

- **S1 — Le soroban à quatre tiges (pages 8–9) —** geste **2435** (2435 : révision 4 tiges) ; bande 211–220, trous (2, 5, 8) ; astuce « Milliers d'abord. » ; dictée deux mille quatre cent trente-cinq / trois mille cinquante / mille deux cent seize / neuf cent quatre-vingt-sept ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Monnaie · Retrait ; défi « 6 × 7, puis × 10 : » = 420 ; hw_pb = 3230.
- **S2 — Le point — révisions (pages 10–11) — **Éval /8 :**** geste **3210** (3210 : le point révisions) ; bande 311–320, trous (1, 6, 9) ; astuce « Tout ce que je sais ! » ; dictée quatre mille huit cent trente / deux mille six cents / quatre-vingt-onze / sept mille huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 8 milliers et 5 unités : » = 8005 ; hw_pb = 3020.
  - éval : soroban=2435 · 1230 + 2450=3680 · 7 × 8=56 · 1c+4d+2u=142 · soroban=3050 · 3000 − 1000=2000 · 6 × 9=54 · soroban=1216.

### M2 — Grands nombres 0-9999 (S3–S5)

- **S3 — Les grands nombres (pages 12–13) —** geste **4215** (4215 : milliers d'abord) ; bande 4211–4220, trous (0, 4, 7) ; astuce « Milliers, puis centaines. » ; dictée quatre mille deux cent quinze / cinq mille / six mille trois cent vingt / dix mille ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Grands nombres · Monnaie · Deux étapes ; défi « Le nombre après 9999 : » = 10000 ; hw_pb = 3000.
- **S4 — Valeur des chiffres (pages 14–15) —** geste **3050** (3050 : le zéro garde la place) ; bande 6311–6320, trous (2, 6, 9) ; astuce « Le rang décide. » ; dictée deux mille quatre cent trente-cinq / trois mille cinquante / sept mille quatre cent huit / neuf mille neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Valeur · Deux étapes ; défi « 5 milliers, 2 centaines et 3 unités : » = 5203 ; hw_pb = 4050.
- **S5 — Le point — les grands nombres (pages 16–17) — **Éval /8 :**** geste **6320** (6320 : le point grands nombres) ; bande 5411–5420, trous (1, 3, 8) ; astuce « Le rang décide ! » ; dictée cinq mille cinq / sept mille cinquante / six mille quatre-vingt-douze / neuf mille neuf cents ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Monnaie · Deux étapes ; défi « 10 milliers : » = 10000 ; hw_pb = 8090.
  - éval : soroban=9999 · 9900 − 900=9000 · 7c+0d+5u=705 · soroban=6092 · 8900 − 1000=7900 · 5c+6d+0u=560 · 5000 + 600=5600 · soroban=9900.

### M3 — Le sens de ÷ (S6–S8)

- **S6 — Le sens de ÷ — partage égal (pages 18–19) —** geste **6** (12 ÷ 2 = 6 : partage égal) ; bande 21–30, trous (0, 5, 8) ; astuce « Le ÷ partage. » ; dictée douze / six / vingt / cinq ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Partage · Partage · Deux étapes ; défi « 20 ÷ 4 : » = 5 ; hw_pb = 6.
- **S7 — ÷ — l'inverse de × (pages 20–21) —** geste **7** (42 ÷ 6 = 7 : l'inverse de ×) ; bande 31–40, trous (2, 4, 7) ; astuce « Le ÷ pense ×. » ; dictée quarante-deux / sept / cinquante-six / huit ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Partage · Partage · Deux étapes ; défi « 72 ÷ 8 : » = 9 ; hw_pb = 6.
- **S8 — Le point — le sens de ÷ (pages 22–23) — **Éval /8 :**** geste **24** (24 : le point sens de ÷) ; bande 41–50, trous (1, 5, 9) ; astuce « Le ÷ partage ! » ; dictée vingt-quatre / six / neuf / quarante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Partage · Partage · Deux étapes ; défi « 18 ÷ 6 : » = 3 ; hw_pb = 3.
  - éval : 12 ÷ 2=6 · 6 × 4=24 · 27 ÷ 3=9 · soroban=2435 · 45 ÷ 9=5 · 2c+4d+0u=240 · 56 ÷ 8=7 · 5 × 8=40.

### M4 — Tables de division 2-9 (S9–S11)

- **S9 — Tables de division 2-5 (pages 24–25) —** geste **5** (10 ÷ 2 = 5 : table de ÷2) ; bande 51–60, trous (0, 4, 8) ; astuce « De 2 en 2, de 5 en 5. » ; dictée cinq / dix / quatre / vingt ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Division · Division · Deux étapes ; défi « 25 ÷ 5 : » = 5 ; hw_pb = 6.
- **S10 — Tables de division 6-9 (pages 26–27) —** geste **7** (42 ÷ 6 = 7 : table de ÷6) ; bande 61–70, trous (2, 6, 9) ; astuce « De 6 en 6, de 9 en 9. » ; dictée sept / quarante-deux / huit / cinquante-six ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Division · Division · Deux étapes ; défi « 81 ÷ 9 : » = 9 ; hw_pb = 7.
- **S11 — Le point — les tables de ÷ (pages 28–29) — **Éval /8 :**** geste **9** (81 ÷ 9 = 9 : le point tables de ÷) ; bande 71–80, trous (1, 3, 7) ; astuce « Toutes les tables de ÷ ! » ; dictée trente-six / neuf / soixante-douze / huit ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Division · Division · Deux étapes ; défi « 96 ÷ 8 : » = 12 ; hw_pb = 12.
  - éval : soroban=2435 · 12 ÷ 2=6 · 15 ÷ 3=5 · 42 ÷ 6=7 · soroban=3050 · 56 ÷ 8=7 · 63 ÷ 9=7 · 6 × 7=42.

### M5 — × posée (3 × 1) (S12–S14)

- **S12 — × posée : 3 chiffres × 1 chiffre (pages 30–31) —** geste **492** (123 × 4 = 492 : × posée 3×1) ; bande 811–820, trous (1, 5, 9) ; astuce « Unités d'abord ! » ; dictée quatre cent quatre-vingt-douze / huit cent vingt / trois mille cinquante / quatre mille neuf cent vingt ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Paquets · Paquets · Deux étapes ; défi « 999 × 9 : » = 8991 ; hw_pb = 492.
- **S13 — × posée — le zéro garde la place (pages 32–33) —** geste **820** (205 × 4 = 820 : le zéro garde la place) ; bande 911–920, trous (0, 4, 8) ; astuce « Le zéro garde la place. » ; dictée huit cent vingt / trois mille quatre-vingts / cinq cents / neuf mille neuf cent quatre-vingt-dix ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Zéros · Zéros · Deux étapes ; défi « 900 × 9 : » = 8100 ; hw_pb = 820.
- **S14 — Le point — ×3×1 (pages 34–35) — **Éval /8 :**** geste **1521** (507 × 3 = 1521 : le point ×3×1) ; bande 1011–1020, trous (2, 6, 9) ; astuce « Unités d'abord ! » ; dictée mille cinq cent vingt et un / cinq mille soixante-dix / trois mille cent cinquante / sept cents ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Paquets · Zéros · Deux étapes ; défi « Le plus petit ×3×1 avec 999 : » = 1998 ; hw_pb = 900.
  - éval : 123 × 4=492 · 205 × 4=820 · soroban=3050 · 4m+0c+7d+0u=4070 · 340 × 2=680 · 112 × 8=896 · 507 × 3=1521 · soroban=2435.

### M6 — ÷ posée (2÷1, 3÷1) (S15–S17)

- **S15 — ÷ posée : 2 chiffres ÷ 1 chiffre (pages 36–37) —** geste **12** (84 ÷ 7 = 12 : ÷ posée 2×1) ; bande 1111–1120, trous (1, 3, 7) ; astuce « Je pense ×. » ; dictée douze / quatre-vingt-quatre / treize / cinquante et un ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Division · Division · Deux étapes ; défi « 95 ÷ 5 : » = 19 ; hw_pb = 12.
- **S16 — ÷ posée : 3 chiffres ÷ 1 chiffre (pages 38–39) —** geste **213** (639 ÷ 3 = 213 : ÷ posée 3×1) ; bande 1211–1220, trous (0, 5, 8) ; astuce « Centaines d'abord ! » ; dictée deux cent treize / six cent trente-neuf / cent un / huit cent quarante-huit ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Division · Division · Deux étapes ; défi « 7200 ÷ 8 : » = 900 ; hw_pb = 213.
- **S17 — Le point — ÷ posée (pages 40–41) — **Éval /8 :**** geste **212** (848 ÷ 4 = 212 : le point ÷ posée) ; bande 1311–1320, trous (2, 4, 7) ; astuce « Je pense × ! » ; dictée deux cent cinquante-deux / neuf cents / soixante-seize / cinq mille quarante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Division · Division · Deux étapes ; défi « 8100 ÷ 9 : » = 900 ; hw_pb = 13.
  - éval : 84 ÷ 7=12 · 639 ÷ 3=213 · soroban=3050 · 96 ÷ 8=12 · 2c+1d+3u=213 · 848 ÷ 4=212 · 51 ÷ 3=17 · soroban=2435.

### M7 — + et − grands nombres (S18–S20)

- **S18 — Additionner les grands nombres (pages 42–43) —** geste **5300** (3450 + 1850 = 5300 : addition) ; bande 1411–1420, trous (1, 5, 9) ; astuce « Tige par tige ! » ; dictée cinq mille trois cents / trois mille quatre cent cinquante / cinq mille huit cent quatre-vingt-dix-neuf / mille deux cent trente-quatre ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Réunion · Deux étapes ; défi « 6320 + 1480 : » = 7800 ; hw_pb = 5300.
- **S19 — Soustraire les grands nombres (pages 44–45) —** geste **3150** (5000 − 1850 = 3150 : soustraction) ; bande 1511–1520, trous (0, 4, 8) ; astuce « J'emprunte tige par tige. » ; dictée trois mille cent cinquante / cinq mille / quatre mille huit cent quarante / mille neuf cent quatre-vingt-dix-neuf ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Monnaie · Retrait · Deux étapes ; défi « 10000 − 1850 : » = 8150 ; hw_pb = 3150.
- **S20 — Le point — + et − grands (pages 46–47) — **Éval /8 :**** geste **5555** (1234 + 4321 = 5555 : le point + et −) ; bande 1611–1620, trous (2, 6, 9) ; astuce « Tige par tige ! » ; dictée sept mille huit cents / deux mille cinq cent un / mille deux cent trente-quatre / neuf mille ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Réunion · Monnaie · Deux étapes ; défi « 10000 − 1480 : » = 8520 ; hw_pb = 5859.
  - éval : 3450 + 1850=5300 · 5000 − 1850=3150 · soroban=1234 · 1234 + 4321=5555 · 6320 − 1480=4840 · 7m+8c+0d+0u=7800 · 9999 − 999=9000 · soroban=2435.

### M8 — J'écoute (S21–S23)

- **S21 — J'écoute — les grands nombres (pages 48–49) —** geste **9009** (9009 : le zéro garde la place) ; bande 1711–1720, trous (1, 3, 7) ; astuce « Le zéro garde la place. » ; dictée neuf mille neuf / huit mille soixante-dix / quatre mille quarante / trois mille sept ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Écoute · Écoute · Deux étapes ; défi « 9009 + 991 : » = 10000 ; hw_pb = 9.
- **S22 — J'écoute — les opérations (pages 50–51) —** geste **42** (6 × 7 = 42 : j'écoute, je calcule) ; bande 1811–1820, trous (0, 5, 8) ; astuce « J'écoute, puis je calcule. » ; dictée quarante-deux / douze / trois mille cent cinquante / deux cent treize ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Écoute · Écoute · Deux étapes ; défi « 999 × 9, puis − 8991 : » = 0 ; hw_pb = 12.
- **S23 — Le point — j'écoute (pages 52–53) — **Éval /8 :**** geste **213** (639 ÷ 3 = 213 : le point j'écoute) ; bande 1911–1920, trous (2, 4, 7) ; astuce « J'écoute, puis je calcule ! » ; dictée quatre cent quatre-vingt-douze / deux cent treize / neuf mille neuf / cinq mille ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Écoute · Écoute · Deux étapes ; défi « Dix mille − un : » = 9999 ; hw_pb = 101.
  - éval : 123 × 4=492 · 639 ÷ 3=213 · 5000 − 1850=3150 · soroban=9009 · 205 × 4=820 · 3450 + 1850=5300 · 848 ÷ 4=212 · soroban=2435.

### M9 — Problèmes × et ÷ (S24–S26)

- **S24 — Problèmes — tout multiplier (pages 54–55) —** geste **492** (123 × 4 = 492 : problème « en tout ») ; bande 2011–2020, trous (2, 6, 9) ; astuce « Cherche le « en tout ». » ; dictée quatre cent quatre-vingt-douze / six cent quatre-vingts / neuf mille deux cents / trois cent quarante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes En tout · En tout · Deux étapes ; défi « 213 × 4 : » = 852 ; hw_pb = 1224.
- **S25 — Problèmes — tout partager (pages 56–57) —** geste **213** (639 ÷ 3 = 213 : problème « part ») ; bande 2111–2120, trous (1, 4, 8) ; astuce « Cherche la « part ». » ; dictée deux cent treize / douze / quatre mille deux cent quatre-vingt-dix / dix-sept ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Partage · Partage · Deux étapes ; défi « 76 ÷ 4 : » = 19 ; hw_pb = 15.
- **S26 — Le point — problèmes (pages 58–59) — **Éval /8 :**** geste **212** (848 ÷ 4 = 212 : le point problèmes) ; bande 2211–2220, trous (0, 3, 7) ; astuce « « En tout » ou « part » ? » ; dictée sept cent soixante / deux cent treize / quatre cent vingt-quatre / deux mille quatre cent trente-cinq ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes En tout · Partage · Deux étapes ; défi « Moitié de 2436 : » = 1218 ; hw_pb = 768.
  - éval : 123 × 4=492 · 639 ÷ 3=213 · 305 × 3=915 · soroban=424 · 96 ÷ 8=12 · 213 × 4=852 · 2m+4c+3d+5u=2435 · 848 ÷ 4=212.

### M10 — Fractions (S27–S29)

- **S27 — La moitié (pages 60–61) —** geste **12** (24 ÷ 2 = 12 : la moitié) ; bande 2311–2320, trous (2, 5, 9) ; astuce « Partage en 2 parts égales. » ; dictée douze / vingt-quatre / deux mille cent quarante-cinq / quatre cent cinquante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Moitié · Moitié · Deux étapes ; défi « Moitié de 9998 : » = 4999 ; hw_pb = 320.
- **S28 — Tiers et quarts (pages 62–63) —** geste **6** (18 ÷ 3 = 6 : le tiers) ; bande 2411–2420, trous (1, 4, 8) ; astuce « En 3 ou en 4 parts égales. » ; dictée six / cinq / dix-huit / vingt ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Tiers · Quart · Deux étapes ; défi « Tiers de 9009 : » = 3003 ; hw_pb = 240.
- **S29 — Le point — fractions (pages 64–65) — **Éval /8 :**** geste **213** (639 ÷ 3 = 213 : le point fractions) ; bande 2511–2520, trous (0, 3, 7) ; astuce « Parts égales ! » ; dictée deux cent treize / deux cent vingt-cinq / vingt-quatre / quatre cent cinquante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Moitié · Quart · Deux étapes ; défi « Moitié de 6000 + quart de 800 : » = 3200 ; hw_pb = 321.
  - éval : 24 ÷ 2=12 · 96 ÷ 3=32 · 848 ÷ 4=212 · soroban=213 · 480 ÷ 2=240 · 639 ÷ 3=213 · 2c+2d+5u=225 · 900 ÷ 4=225.

### M11 — Révision et bilans (S30–S35)

- **S30 — Révision — grands nombres (pages 66–67) —** geste **9999** (9999 : le plus grand à 4 chiffres) ; bande 2611–2620, trous (2, 6, 9) ; astuce « Tout ce que je sais ! » ; dictée deux mille quatre cent trente-cinq / neuf mille neuf / cinq mille cinq / huit mille soixante-dix ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Écoute · Deux étapes ; défi « Le plus grand nombre à 4 chiffres : » = 9999 ; hw_pb = 5055.
- **S31 — Révision — toutes les opérations (pages 68–69) —** geste **492** (123 × 4 = 492 : révision opérations) ; bande 2711–2720, trous (1, 5, 8) ; astuce « La technique d'abord ! » ; dictée quatre cent quatre-vingt-douze / deux cent treize / cinq mille trois cents / trois cent vingt et un ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes En tout · Partage · Deux étapes ; défi « 5000 − 4999 : » = 1 ; hw_pb = 3200.
- **S32 — Révision — j'écoute et fractions (pages 70–71) —** geste **9009** (9009 : révision écoute) ; bande 2811–2820, trous (0, 4, 7) ; astuce « J'écoute, puis je partage. » ; dictée neuf mille neuf / quarante-huit / quatre cent cinquante / deux cent treize ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Écoute · Quart · Deux étapes ; défi « Moitié de 4998 : » = 2499 ; hw_pb = 12.
- **S33 — Bilan 1 — tout le CM1 (pages 72–73) — **Éval /8 :**** geste **2435** (2435 : le bilan 1) ; bande 2911–2920, trous (2, 5, 9) ; astuce « Tout le CM1 ! » ; dictée deux mille quatre cent trente-cinq / deux cent treize / cinq mille trois cents / neuf mille neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes En tout · Partage · Deux étapes ; défi « Moitié de 9010 : » = 4555 ; hw_pb = 160.
  - éval : soroban=2435 · 205 × 4=820 · 848 ÷ 4=212 · 3450 + 1850=5300 · 5000 − 1850=3150 · 96 ÷ 3=32 · 213 × 4=852 · soroban=9009.
- **S34 — Révision — problèmes de tous les jours (pages 74–75) —** geste **505** (495 + 10 = 505 : révision problèmes) ; bande 3011–3020, trous (1, 4, 8) ; astuce « Je choisis l'opération ! » ; dictée sept cent quatre-vingts / deux cent douze / trois mille deux cents / deux cent quarante ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes En tout · Partage · Deux étapes ; défi « Moitié de 990 + quart de 40 : » = 505 ; hw_pb = 451.
- **S35 — Bilan final — prêt pour le CM2 ! (pages 76–77) — **Éval /8 :**** geste **9999** (9999 : le bilan final !) ; bande 3111–3120, trous (0, 3, 7) ; astuce « Je vois les perles ! » ; dictée deux mille quatre cent trente-cinq / neuf mille neuf / quatre cent quatre-vingt-douze / trois mille trois ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes En tout · Partage · Deux étapes ; défi « Moitié de 8000 + quart de 800 : » = 4200 ; hw_pb = 2145.
  - éval : 123 × 4=492 · 639 ÷ 3=213 · 5000 − 1850=3150 · 3450 + 1850=5300 · 96 ÷ 3=32 · 213 × 4=852 · 848 ÷ 4=212 · 24 ÷ 2=12.

## Livrables (commits de la collection CM1)
- `d8d58f2` gabarit CM1-ready (MOTS 0-99999, pv 4 composantes, MUL3) ; `5312c1b` leçons M1-M4 (S1-11) ; `b27e1ae` M5-M8 (S12-23) ; `043b8e8` M9-M11 (S24-35) ; `0cd8e17` couverture + livre 78 p./53 signets (+ fix livre CE2) ; `d1f0b7d` manuel de l'enseignant 35 doubles pages ; `043b8e8`… leçons CM1 : 70 PDFs (élève + corrigé) NUL=0 ; unicité défis/hw_pb/dictées 35/35 ; 12 évaluations /8.
