# Étape 14 — Progression : Niveau **CM2** (G6 / IB MYP 1), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **45 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : cycle 3 CM2 — grands nombres jusqu'au **million à l'oral** (le boulier reste à 4 tiges, 0-9999 ; 10 000, 100 000 et 1 000 000 se disent et s'écrivent hors boulier), multiplication posée **2 chiffres × 2 chiffres** (produits partiels, zéros gardiens), division posée **avec reste** (quotient et reste, reste < diviseur), addition-soustraction des grands nombres (retenues, emprunts), fractions **d ≤ 12** (prendre N/D de M ; + et − de même dénominateur), mesures (1 m = 100 cm, périmètre du carré, 1 kg = 1000 g, litres) et monnaie **FCFA** (total, rendu), écoute/dictée de nombres à 3-4 chiffres et d'opérations, problèmes aux **4 opérations à 2-3 étapes** (reste compris), données (tableaux, graphiques en barres) — **provisoire**, en attente du programme béninois.
- **EN — IB MYP 1** (Mathematics, année 1 du Peabody) : number and operations (multi-digit ×, ÷ with remainders), fractions, measures (metric), money (FCFA), data (tables, bar graphs), word problems — équivalent international **Grade 6** (ni NCERT ni MYP 2).

## Technique cumulative CM2 (du fichier 03, table de référence)
DIRECT + C5 + C10 + ×2-9 + × posée (2×1) + × posée (3×1) + ÷ posée exacte + soroban 4 tiges 0-9999 (révisions CM1) + **× posée 2 chiffres × 2 chiffres** (`MUL22` : 2ᵉ opérande ≤ 99, 1ᵉʳ ≤ 99, produit ≤ 9999 — pas de ×3×2 avant la 6ᵉ) + **÷ posée avec reste** (`÷r` : reste **non nul**, affiché « q r r », ex. « 12 r 4 » ; reste < diviseur) + **le million à l'oral** (10 000 = dix mille ; 10 dizaines de mille = 100 000 ; 10 centaines de mille = 1 000 000 — dit, lu, écrit ; jamais montré au boulier) + **fractions d ≤ 12** (« N/D de M » ; + et − de même dénominateur, le dénominateur ne change pas) + **mesures et FCFA** (1 m = 100 cm ; périmètre du carré = côté × 4 ; 1 kg = 1000 g ; litres ; total et rendu de monnaie) + **j'écoute 3-4 chiffres** + **problèmes 2-3 étapes** aux 4 opérations (reste compris) + **données** (lire un tableau, lire un graphique en barres, total/différence/le plus grand). Les dividends à 4 chiffres ronds restent calculés en dur et vérifiés par assertion quand `divq` plafonne (quotient ≤ 999).

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (validée). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35 (12 évaluations notées /8).

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle à 4 tiges | S1–S2 | 8–11 |
| M2 Grands nombres, vers le million (à l'oral) | S3–S5 | 12–17 |
| M3 × posée 2 chiffres × 2 chiffres | S6–S8 | 18–23 |
| M4 ÷ posée avancée : 2÷1 en révision + ÷ avec reste | S9–S11 | 24–29 |
| M5 + et − des grands nombres | S12–S14 | 30–35 |
| M6 Fractions d ≤ 12, + et − même dénominateur | S15–S17 | 36–41 |
| M7 Mesures : longueurs/périmètre, masses/contenances, FCFA | S18–S20 | 42–47 |
| M8 J'écoute : nombres à 3-4 chiffres et opérations | S21–S23 | 48–53 |
| M9 Problèmes : 4 opérations, 2-3 étapes, reste compris | S24–S26 | 54–59 |
| M10 Données : tableaux et graphiques simples | S27–S29 | 60–65 |
| M11 Révision générale et bilans | S30–S35 | 66–77 |

## Contenu détaillé (construit dans `build_cm2_m1m4.py`, `build_cm2_m5m8.py`, `build_cm2_m9m11.py`)

Toutes les séances : bloc A découverte (3 bouliers + bande à trous), B entraînement (soroban 4 tiges / calculs ×2×2, ÷ avec reste, +, − / décompositions pv), C calcul de tête (6 items) + astuce, D dictée 4 items (bilingue, CALCULÉE, mots 0-9999), E problèmes (3, chips typés) + défi, F auto-check ou éval /8, H devoirs (8 items + problème), P1 paniers de 10 oranges. Durée 45 min. Chaque réponse vérifiée par `calc_val` (×, ÷, ÷r, +, −), `pv_val`, `mul3`, `divq`, `mul22`, `divr`, `frac_de`, `frac_add`, `frac_sub` et assertions dédiées ; chaque séance a sa propre dictée, son défi et ses devoirs (unicité 35/35) ; les 12 points « Je fais le point » portent une évaluation notée /8.

### M1 — Passerelle à 4 tiges (S1–S2)

- **S1 — Le soroban — révision ×/÷ (pages 8–9) —** geste **3140** (3140 : révision 4 tiges) ; bande 3211–3220, trous (1, 4, 7) ; astuce « La technique d'abord ! » ; dictée trois mille cent quarante / cinq mille vingt / neuf cent vingt / mille quatre cent cinq ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes En tout · Partage · Deux étapes ; défi « 999 × 9 : » = 8991 ; hw_pb = 720.
- **S2 — Le point — révisions (pages 10–11) — **Éval /8 —** geste **3210** (3210 : le point révisions) ; bande 3221–3230, trous (0, 5, 9) ; astuce « Tout ce que je sais ! » ; dictée neuf mille neuf / huit mille soixante-dix / deux cent treize / quatre cent quatre-vingt-douze ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes En tout · Partage · Deux étapes ; défi « Moitié de 9010 : » = 4555 ; hw_pb = 69.
  - éval : soroban=2435 · 123 × 4=492 · 639 ÷ 3=213 · 2m + 4c + 3d + 5u=2435 · 3450 + 1850=5300 · 5000 − 1850=3150 · 8 × 9=72 · soroban=9009.

### M2 — Grands nombres, vers le million (à l'oral) (S3–S5)

- **S3 — Les grands nombres — vers le million (pages 12–13) —** geste **9999** (de 9999 à 10 000 : dix mille !) ; bande 3231–3240, trous (2, 6, 8) ; astuce « Milliers d'abord ! » ; dictée cinq mille / trois mille sept / six mille trois cent vingt / neuf mille neuf cent quatre-vingt-dix-neuf ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Millions · Millions · Deux étapes ; défi « Le nombre après 9999 : » = 10000 ; hw_pb = 10000.
- **S4 — Valeur des chiffres, ordres (pages 14–15) —** geste **5204** (5204 : milliers d'abord) ; bande 3241–3250, trous (1, 3, 8) ; astuce « Le rang décide. » ; dictée cinq mille deux cent quatre / trois mille cinquante / sept mille quatre cent huit / neuf mille neuf ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Ordre · Deux étapes ; défi « 5 milliers, 4 unités : » = 5004 ; hw_pb = 5020.
- **S5 — Le point — les grands nombres (pages 16–17) — **Éval /8 —** geste **5004** (5004 : le point grands nombres) ; bande 3251–3260, trous (0, 4, 7) ; astuce « Le rang décide ! » ; dictée neuf mille neuf / sept mille cinquante / six mille quatre-vingt-douze / cinq mille quatre ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Valeur · Ordre · Deux étapes ; défi « Dix mille : » = 10000 ; hw_pb = 8090.
  - éval : soroban=9009 · 9900 − 900=9000 · 7c + 0d + 5u=705 · soroban=6092 · 8900 − 1000=7900 · 5c + 6d + 0u=560 · 5000 + 600=5600 · soroban=9900.

### M3 — × posée 2 chiffres × 2 chiffres (S6–S8)

- **S6 — × posée : 2 chiffres × 2 chiffres (pages 18–19) —** geste **3015** (45 × 67 = 3015 : produits partiels) ; bande 3261–3270, trous (2, 5, 9) ; astuce « Produits partiels, puis j'ajoute. » ; dictée trois mille quinze / deux mille sept cents / trois cent quinze / soixante-sept ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Paquets · Paquets · Deux étapes ; défi « 99 × 99 : » = 9801 ; hw_pb = 1768.
- **S7 — ×2×2 — produits partiels et zéros (pages 20–21) —** geste **920** (40 × 23 = 920 : le zéro aide) ; bande 3271–3280, trous (1, 6, 8) ; astuce « Le zéro aide ! » ; dictée neuf cent vingt / mille sept cents / trois mille quatre-vingts / quarante-cinq ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Zéros · Zéros · Deux étapes ; défi « 90 × 90 : » = 8100 ; hw_pb = 1150.
- **S8 — Le point — ×2×2 (pages 22–23) — **Éval /8 —** geste **782** (23 × 34 = 782 : le point ×2×2) ; bande 3281–3290, trous (0, 3, 7) ; astuce « Produits partiels ! » ; dictée sept cent quatre-vingt-deux / neuf cent vingt / trois mille quinze / mille sept cents ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Paquets · Zéros · Deux étapes ; défi « Le plus petit ×2×2 avec 45 et 67 : » = 2335 ; hw_pb = 2700.
  - éval : 23 × 34=782 · 45 × 67=3015 · 40 × 23=920 · soroban=2435 · 56 × 21=1176 · 205 × 4=820 · 2m + 4c + 3d + 5u=2435 · 123 × 4=492.

### M4 — ÷ posée avancée : 2÷1 en révision + ÷ avec reste (S9–S11)

- **S9 — ÷ posée : 2 chiffres ÷ 1 chiffre (pages 24–25) —** geste **12** (84 ÷ 7 = 12 : je pense ×) ; bande 3291–3300, trous (2, 4, 9) ; astuce « Je pense ×. » ; dictée douze / quatre-vingt-quatre / treize / cinquante et un ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Division · Division · Deux étapes ; défi « 95 ÷ 5 : » = 19 ; hw_pb = 17.
- **S10 — ÷ avec reste (pages 26–27) —** geste **12** (64 ÷ 5 = 12 r 4 : le reste) ; bande 3301–3310, trous (1, 5, 8) ; astuce « Le reste < le diviseur. » ; dictée douze / quatre / soixante-quatre / sept ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Reste · Reste · Deux étapes ; défi « Reste de 100 ÷ 7 : » = 2 ; hw_pb = 4.
- **S11 — Le point — ÷ posée et reste (pages 28–29) — **Éval /8 —** geste **213** (639 ÷ 3 = 213 : le point ÷ posée) ; bande 3311–3320, trous (0, 6, 9) ; astuce « Je pense × ! » ; dictée deux cent cinquante-deux / neuf cents / soixante-seize / cinq mille quarante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Division · Reste · Deux étapes ; défi « 8100 ÷ 9 : » = 900 ; hw_pb = 1.
  - éval : 84 ÷ 7=12 · 639 ÷ 3=213 · 64 ÷ 5=12 r 4 · soroban=2435 · 96 ÷ 8=12 · 47 ÷ 6=7 r 5 · 2c + 1d + 3u=213 · 85 ÷ 4=21 r 1.

### M5 — + et − des grands nombres (S12–S14)

- **S12 — Addition posée : grands nombres (pages 30–31) —** geste **5300** (3450 + 1850 = 5300 : retenue) ; bande 3411–3420, trous (1, 5, 9) ; astuce « Unités d'abord, je retiens. » ; dictée cinq mille trois cents / mille huit cent cinquante / cinq mille huit cent quatre-vingt-dix-neuf / deux mille quatre cent cinquante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Total · Total · Deux étapes ; défi « 9999 − 1850 : » = 8149 ; hw_pb = 5300.
- **S13 — Soustraction posée : grands nombres (pages 32–33) —** geste **3150** (5000 − 1850 = 3150 : emprunt) ; bande 3511–3520, trous (0, 4, 8) ; astuce « J'emprunte tige par tige. » ; dictée trois mille cent cinquante / neuf cent vingt / huit mille cent neuf / deux mille sept cent dix-huit ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Rendu · Reste · Deux étapes ; défi « 9009 − 900 : » = 8109 ; hw_pb = 4840.
- **S14 — Le point — + et − posés (pages 34–35) — **Éval /8 —** geste **5899** (4623 + 1276 = 5899 : le point + et −) ; bande 3611–3620, trous (2, 6, 9) ; astuce « Retenue, emprunt — je sais ! » ; dictée trois mille sept cent dix / cinq cent trente-cinq / trois mille / six mille six cents ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Total · Rendu · Deux étapes ; défi « 4623 + 1276 : » = 5899 ; hw_pb = 3450.
  - éval : soroban=2435 · 3450 + 1850=5300 · 5000 − 1850=3150 · 2m + 4c + 3d + 5u=2435 · soroban=9009 · 4623 + 1276=5899 · 9000 − 2718=6282 · 64 ÷ 5=12 r 4.

### M6 — Fractions d ≤ 12, + et − même dénominateur (S15–S17)

- **S15 — Fractions : prendre une part (pages 36–37) —** geste **12** (2/3 de 18 = 12 : partager, prendre) ; bande 3711–3720, trous (1, 3, 7) ; astuce « Je partage, puis je prends. » ; dictée deux mille cent quarante-quatre / soixante et onze / vingt-cinq / mille soixante-douze ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Fraction · Fraction · Deux étapes ; défi « 3/5 de 300 : » = 180 ; hw_pb = 25.
- **S16 — Fractions : + et − même dénominateur (pages 38–39) —** geste **90** (1/5 de 450 = 90 : partager d'abord) ; bande 3811–3820, trous (0, 5, 8) ; astuce « Je compte les parts. » ; dictée deux cent treize / quatre cent cinquante / soixante / cent ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Fraction · Fraction · Deux étapes ; défi « 7/10 de 400 : » = 280 ; hw_pb = 71.
- **S17 — Le point — fractions (pages 40–41) — **Éval /8 —** geste **270** (3/5 de 450 = 270 : le point fractions) ; bande 3911–3920, trous (2, 4, 7) ; astuce « Je partage, je compte. » ; dictée deux cent soixante-dix / cinquante / deux cent treize / six cent quarante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Fraction · Fraction · Deux étapes ; défi « 2/3 de 960 : » = 640 ; hw_pb = 160.
  - éval : soroban=2435 · 45 × 67=3015 · 64 ÷ 5=12 r 4 · 3m + 2c + 0d + 5u=3205 · 3450 + 1850=5300 · 5000 − 1850=3150 · soroban=9009 · 8 × 9=72.

### M7 — Mesures : longueurs/périmètre, masses/contenances, FCFA (S18–S20)

- **S18 — Longueurs et périmètre (pages 42–43) —** geste **100** (25 × 4 = 100 : périmètre du carré) ; bande 4011–4020, trous (1, 5, 9) ; astuce « 4 côtés égaux : × 4. » ; dictée trois cents / cent / deux cent vingt-cinq / quarante-cinq ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Longueur · Périmètre · Deux étapes ; défi « Périmètre d'un carré de 125 m : » = 500 ; hw_pb = 45.
- **S19 — Masses et contenances (pages 44–45) —** geste **15** (5 × 3 = 15 kg : les masses) ; bande 4111–4120, trous (0, 4, 8) ; astuce « kg, g, L — je convertis. » ; dictée quinze / dix / douze / six ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Masse · Contenance · Deux étapes ; défi « 2 bidons de 25 L : » = 50 ; hw_pb = 6.
- **S20 — Le point — mesures et FCFA (pages 46–47) — **Éval /8 —** geste **650** (1000 − 350 = 650 : le rendu) ; bande 4211–4220, trous (2, 6, 9) ; astuce « Total, puis rendu. » ; dictée cinq cents / six cent cinquante / huit cent cinquante / quatre cent cinquante ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Achat · Rendu · Deux étapes ; défi « 4 cahiers à 275 FCFA : » = 1100 ; hw_pb = 450.
  - éval : soroban=2435 · 3450 + 1850=5300 · 7000 − 3500=3500 · 3m + 2c + 0d + 5u=3205 · soroban=9009 · 6320 − 1480=4840 · 8 × 9=72 · 64 ÷ 5=12 r 4.

### M8 — J'écoute : nombres à 3-4 chiffres et opérations (S21–S23)

- **S21 — J'écoute : nombres à 3-4 chiffres (pages 48–49) —** geste **2435** (2435 : j'écoute, j'écris) ; bande 4311–4320, trous (1, 3, 7) ; astuce « Milliers d'abord, j'écris. » ; dictée deux mille quatre cent trente-cinq / neuf mille neuf / trois mille six cent quatre-vingts / cinq mille deux cent quatre ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Écoute · Écoute · Deux étapes ; défi « J'entends « 9009 ». Combien : » = 9009 ; hw_pb = 5204.
- **S22 — J'écoute : opérations (pages 50–51) —** geste **3015** (45 × 67 = 3015 : j'écoute, je pose) ; bande 4411–4420, trous (0, 5, 8) ; astuce « J'écoute, puis je pose. » ; dictée trois mille quinze / quatre / sept cents / neuf cent vingt ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Écoute · Écoute · Deux étapes ; défi « 45 × 67, puis − 1015 : » = 2000 ; hw_pb = 920.
- **S23 — Le point — j'écoute (pages 52–53) — **Éval /8 —** geste **213** (639 ÷ 3 = 213 : le point j'écoute) ; bande 4511–4520, trous (2, 4, 7) ; astuce « J'écoute et je calcule ! » ; dictée deux cent treize / un / cent douze / deux mille quatre cent trente-cinq ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Écoute · Écoute · Deux étapes ; défi « 73 ÷ 8. Reste : » = 1 ; hw_pb = 12.
  - éval : soroban=3015 · 45 × 67=3015 · 64 ÷ 5=12 r 4 · 3m + 0c + 1d + 5u=3015 · 3450 + 1850=5300 · 5000 − 1850=3150 · soroban=2435 · 639 ÷ 3=213.

### M9 — Problèmes : 4 opérations, 2-3 étapes, reste compris (S24–S26)

- **S24 — Problèmes : 2 étapes ×/÷ (pages 54–55) —** geste **1050** (750 + 300 = 1050 : 2 étapes) ; bande 4611–4620, trous (1, 5, 9) ; astuce « Une étape à la fois. » ; dictée mille cinquante / soixante / cent / deux cent treize ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Achats · Partage · Deux étapes ; défi « 84 ÷ 7, puis + 88 : » = 100 ; hw_pb = 213.
- **S25 — Problèmes : le reste (pages 56–57) —** geste **1** (85 ÷ 4 = 21 r 1 : le reste) ; bande 4711–4720, trous (0, 4, 8) ; astuce « Le reste < le diviseur. » ; dictée un / trois / cent deux / deux ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Reste · Reste · Deux étapes ; défi « 99 ÷ 4. Reste : » = 3 ; hw_pb = 2.
- **S26 — Le point — problèmes (pages 58–59) — **Éval /8 —** geste **1900** (19 × 100 = 1900 : le point problèmes) ; bande 4811–4820, trous (2, 6, 9) ; astuce « Je lis, je pose, je calcule. » ; dictée mille cinq cents / mille neuf cents / trois cent soixante-quatre / sept cent quatre-vingt-deux ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Achats · Partage · Deux étapes ; défi « 95 ÷ 5, puis × 2 : » = 38 ; hw_pb = 1500.
  - éval : soroban=2435 · 23 × 34=782 · 85 ÷ 4=21 r 1 · 5m + 2c + 0d + 4u=5204 · 4623 + 1276=5899 · 7000 − 3500=3500 · soroban=9009 · 639 ÷ 3=213.

### M10 — Données : tableaux et graphiques simples (S27–S29)

- **S27 — Données : lire un tableau (pages 60–61) —** geste **360** (120 + 150 + 90 = 360 : le tableau) ; bande 4911–4920, trous (1, 3, 7) ; astuce « Je lis les cases. » ; dictée deux cent soixante-dix / trois cent soixante / cent cinquante / quatre-vingt-dix ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Tableau · Tableau · Tableau ; défi « 120 + 150 + 90 : » = 360 ; hw_pb = 340.
- **S28 — Données : lire un graphique (pages 62–63) —** geste **1200** (500 + 700 = 1200 : le graphique) ; bande 5011–5020, trous (0, 5, 8) ; astuce « Je compare les barres. » ; dictée mille deux cents / quatre cents / mille cent / mille cinq cents ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Graphique · Graphique · Deux étapes ; défi « 500 + 700 + 300 : » = 1500 ; hw_pb = 950.
- **S29 — Le point — données (pages 64–65) — **Éval /8 —** geste **50** (24 + 26 = 50 : le point données) ; bande 5111–5120, trous (2, 4, 7) ; astuce « Les données d'abord ! » ; dictée cinquante / deux cents / cent quatre-vingts / quinze ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Tableau · Graphique · Deux étapes ; défi « 700 − 300 : » = 400 ; hw_pb = 15.
  - éval : soroban=5204 · 500 + 700=1200 · 2m + 4c + 3d + 5u=2435 · 700 − 300=400 · soroban=9009 · 45 × 67=3015 · 64 ÷ 5=12 r 4 · 3m + 2c + 0d + 5u=3205.

### M11 — Révision générale et bilans (S30–S35)

- **S30 — Révision : la multiplication (pages 66–67) —** geste **782** (23 × 34 = 782 : révision ×) ; bande 5211–5220, trous (1, 5, 9) ; astuce « Produits partiels ! » ; dictée huit cent vingt / trois mille / quatre cents / sept cent cinquante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Paquets · Zéros · Deux étapes ; défi « 205 × 4 : » = 820 ; hw_pb = 750.
- **S31 — Révision : la division (pages 68–69) —** geste **19** (76 ÷ 4 = 19 : révision ÷) ; bande 5311–5320, trous (0, 4, 8) ; astuce « Je pense ×. » ; dictée dix-neuf / sept / neuf cents / treize ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Partage · Reste · Deux étapes ; défi « 76 ÷ 4 : » = 19 ; hw_pb = 13.
- **S32 — Révision : +, − et fractions (pages 70–71) —** geste **5600** (4250 + 1350 = 5600 : révision + et −) ; bande 5411–5420, trous (2, 6, 9) ; astuce « Même dénominateur. » ; dictée cinq mille six cents / vingt / mille / deux cent soixante-dix ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Total · Fraction · Deux étapes ; défi « 3/4 de 400 : » = 300 ; hw_pb = 270.
- **S33 — Bilan 1 — tout le CM2 (pages 72–73) — **Éval /8 —** geste **2435** (2435 : le bilan 1) ; bande 5511–5520, trous (1, 3, 7) ; astuce « Tout ce que je sais ! » ; dictée mille / mille deux cents / deux mille quatre cent cinquante / six cent quarante ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Révision · Révision · Révision ; défi « 45 × 67, puis − 2015 : » = 1000 ; hw_pb = 640.
  - éval : soroban=3007 · 45 × 67=3015 · 5000 − 1850=3150 · 2m + 4c + 3d + 5u=2435 · 64 ÷ 5=12 r 4 · 4623 + 1276=5899 · soroban=9009 · 639 ÷ 3=213.
- **S34 — Révision : mesures et écoute (pages 74–75) —** geste **140** (35 × 4 = 140 : révision mesures) ; bande 5611–5620, trous (0, 5, 8) ; astuce « Je convertis, j'écoute. » ; dictée cent quarante / trois cent soixante-quinze / sept cent quatre-vingt-deux / soixante-quinze ; P1 paniers de 10 oranges (10 + 10 + 10 =30) ; problèmes Périmètre · Rendu · Écoute ; défi « Périmètre d'un carré de 35 m : » = 140 ; hw_pb = 75.
- **S35 — Bilan 2 — vers la 6e (pages 76–77) — **Éval /8 —** geste **9999** (9999 : le bilan final !) ; bande 5711–5720, trous (2, 4, 7) ; astuce « Je suis prêt pour la 6e ! » ; dictée cent / neuf cents / trois cent trente-trois / deux mille quatre cent trente-cinq ; P1 paniers de 10 oranges (10 + 10 =20) ; problèmes Vers la 6e · Vers la 6e · Vers la 6e ; défi « 99 × 99, puis − 9701 : » = 100 ; hw_pb = 333.
  - éval : soroban=2435 · 45 × 67=3015 · 64 ÷ 5=12 r 4 · 5000 − 1850=3150 · 2m + 1c + 3d + 0u=2130 · 4623 + 1276=5899 · soroban=9009 · 8 × 9=72.

## Livrables (commits de la collection CM2)
- `d1c1de1` gabarit CM2-ready (`MUL22` ×2×2, `÷r` « q r r », parseurs fractions et quotient/reste) ; `5e51ced` garde « : » cmp CI ; `3d35ffd` leçons M1-M4 et M5-M8 (S1-23) ; `b86500b` M9-M11 (S24-35) ; `abc2c9e` devoirs 35 fiches + manuel 35 doubles pages (réponses rouges, dictée, éval, refs Grade 6 / IB MYP 1) ; `4bf1c0e` couverture + livre 78 p./53 signets. Leçons : 70 PDFs (élève + corrigé) NUL=0 ; total collection CM2 : **179 PDFs NUL=0** (175 séances/fiches + 3 couvertures + livre) ; unicité défis/hw_pb/dictées 35/35 ; 12 évaluations /8.
