# Étape 2 — Progression : Niveau **CM1** (G5), séance par séance — version de construction

**Date :** 2026-12-29 — **Branche :** `arena/99c379be-abacus-texbook`
**Règle :** 1 séance de **45 min** par semaine = **35 séances par niveau**. **Double page réelle :** page paire gauche, impaire droite — séance n → **pages (2n+6)–(2n+7)**.

## Références
- **FR — Référence française (provisoire)** : cycle 3, CM1 (grands nombres, 4 opérations) — **provisoire**, en attente du programme béninois.
- **EN — NCERT Class 5** : *Maths Mela*, NCF-SE 2023.

## Technique cumulative CM1 (du fichier 03, table de référence)
DIRECT + C5 + C10 + **×2–9** + **×2×1 posée** (CE1/CE2) + **÷2–9 au boulier (warizan)** + **×3×1 posée**. La nouveauté CM1 = **÷ au boulier** et **grands nombres à 5 chiffres** (dizaines de milliers → **soroban 5 tiges** introduit en S3).

## Structure : 11 modules, 35 séances (pages 8–77)
Table complète = fichier `03_progression_10_niveaux_seance_par_seance.md` (Niveau 6). **Points « Je fais le point » :** 2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 33, 35.

| Modules | Séances | Pages |
| --- | --- | --- |
| M1 Passerelle | S1–S2 | 8–11 |
| M2 Grands nombres | S3–S5 | 12–17 |
| M3 Division ÷2–9 (sens) | S6–S8 | 18–23 |
| M4 Tables de division 2–9 | S9–S11 | 24–29 |
| M5 ×3×1 posée | S12–S14 | 30–35 |
| M6 ÷ posée | S15–S17 | 36–41 |
| M7 +/− grands nombres | S18–S20 | 42–47 |
| M8 Écoute / dictée | S21–S23 | 48–53 |
| M9 Problèmes ×/÷ | S24–S26 | 54–59 |
| M10 Fractions intro | S27–S29 | 60–65 |
| M11 Révision et bilan | S30–S35 | 66–77 |

## Contenu détaillé M1 + M2 (construit dans `build_cm1_m1m2.py`)

### S1 — Révisions au soroban / Review on the soroban (pages 8–9)
- **A** : rappel perles (mini 1 tige = 7) + démonstration 4 tiges **2 037** (2 milliers, 3 dizaines, 7 unités). COMMENT ? : lire les tiges de gauche à droite.
- **B** : lire 3 bouliers 4 tiges → 2 350, 4 070, 6 030 (zéros internes).
- **C** : 6 tables × (6×7=42, 8×4=32, 9×3=27, 7×7=49, 6×8=48, 9×6=54). Astuce : 9 × 9 = 81.
- **Dictée** : 340, 1 500, 2 007, 5 050 (4 tiges).
- **E** : P1 paniers de 10 (6×10, 4×10) ; 3 problèmes : 7×8=56 ; 9×50=450 ; 8 groupes de 6 puis 5 = 53.
- **Défi** : □ × 8 = 56. **H** : 12 tables × ; problème 6 paniers de 8 = 48.
- **F** : auto-évaluation 4 items.

### S2 — Compléments de 5 et de 10 / Friends of 5 and friends of 10 (pages 10–11) — **Éval /8**
- **A** : cartes C5 (+3 = +5 −2 · −3 = −5 +2) et C10 (+4 = +10 −6 · −4 = −10 +6) + mini boulier 13 : « 9 + 4 : −6, puis +1 dizaine ».
- **B** : compléter — 9+□=13, 8+□=11, 7+□=12, 13−□=4, 11−□=3, 14−□=6.
- **C** : 9+4, 8+3, 6+5, 13−9, 15−8, 12−7. Astuce : 9 + 4 = 13 : −6, +10.
- **Dictée** : 9+4, 13−9, 6+5, 12−7 (mots).
- **E** : P1 billes 9+4 ; 3 problèmes : 9+4=13 ; 15−8=7 ; 7+8 puis −5 = 10.
- **Défi** : □ + 4 = 13. **H** : 12 calculs C5/C10 ; problème 14 − 6 = 8.
- **F** : évaluation /8 (9+4, 8+3, 13−9, 15−7, 6+5, 12−8, 7+6, 14−5).

### S3 — Les dizaines de milliers / Ten thousands (pages 12–13)
- **A** : **soroban 5 tiges** démonstration **45 230** (4 dizaines de milliers, 5 milliers, 2 centaines, 3 dizaines). COMMENT ? : la tige de gauche compte ×10 000.
- **B** : lire 3 bouliers 5 tiges → 23 070, 45 008, 60 340 (case réponse sous le boulier).
- **C** : 20 000+3 000=23 000, 40 000+5 000=45 000, 6 000+400=6 400, 30 000+500=30 500, 7 000+90=7 090, 10 000+2 000=12 000.
- **Dictée** : 20 000, 30 005, 40 000, 60 000 (5 tiges).
- **E** : P1 caisses de 10 000 feuilles (2×10 000, 4×10 000) ; 3 problèmes : 5 dizaines de milliers = 50 000 ; 2 billets de 10 000 = 20 000 ; 3×10 000 puis −5 000 = 25 000.
- **Défi** : 30 000 + □ = 45 000. **H** : 12 sommes de milliers ; problème 10 000 + 5×100 = 10 500.
- **F** : auto-évaluation 4 items.

### S4 — Décomposer les grands nombres / Decomposing big numbers (pages 14–15)
- **A** : démonstration 5 tiges **56 070** = 50 000 + 6 000 + 70. COMMENT ? : chaque tige vaut 10 fois la suivante.
- **B** : compléter 6 décompositions (50 000+6 000+70 = 56 070 ; 20 000+3 000+400 ; 60 000+340 ; 9 000+800+7 ; 45 000+200 ; 10 000+230).
- **C** : 50 000+6 000=56 000, 9 000+800=9 800, 10 000+2 000=12 000, 7 000+90=7 090, 30 000+500=30 500, 4 000+60=4 060.
- **Dictée** : 45 000, 23 000, 60 000, 10 500.
- **E** : P1 boîtes de 1 000 craies (5×1 000, 3×1 000) ; 3 problèmes : 20 000+4 000+60 = 24 060 ; 10 000+3×1 000 = 13 000 ; 45 000+500 puis −300 = 45 200.
- **Défi** : □ + 300 = 45 500. **H** : 12 décompositions ; problème 2×10 000 + 4×500 = 22 000.
- **F** : auto-évaluation 4 items.

### S5 — Le point — grands nombres / Review — big numbers (pages 16–17) — **Éval /8**
- **A** : carte récap 45 230 = 40 000 + 5 000 + 200 + 30 + boulier 5 tiges.
- **B** : 4 items mixtes (50 000+6 000+70 = □ ; 60 340 = 60 000+300+□ ; chiffre des milliers de 45 230 ; 9 000+800+7).
- **C** : 40 000+5 000, 7 000+300, 56 000+70, 10 000+900, 23 000+400, 60 000+40.
- **Dictée** : 30 000, 50 000, 70 000, 90 000.
- **E** : P1 caisses de 10 000 (3×10 000, 5×10 000) ; 3 problèmes : 23 400 = 20 000 + □ (3 400) ; 4×10 000 + 2 000 = 42 000 ; 50 000+4 000 puis −6 000 = 48 000.
- **Défi** : □ + 5 000 = 45 000. **H** : 12 sommes ; problème 3×10 000 + 2×1 000 = 32 000.
- **F** : évaluation /8 (87 000+640, 45 000+200, 10 000+230, 60 000+340, 9 000+807, 70 000+90, 23 000+400, 56 000+70).

## RÈGLE UCMAS (directive utilisateur — toutes les opérations)
**Addition / Soustraction** : toujours par formules de perles — **DIRECT** (perles libres), **C5 / copains de 5** (+1=+5−4 … +4=+5−1 ; −1=−5+4 …), **C10 / copains de 10** (+1=−9+10 … +9=−1+10 ; −1=−10+9 …), combinaison C10+C5 si besoin. Jamais de calcul posé scolaire comme méthode primaire.
**Multiplication au boulier** : produits partiels accumulés — chaque chiffre du multiplicande × multiplicateur, le produit est **ajouté une tige à gauche**, puis le chiffre traité est **effacé** (le boulier CALCULE).
**Division au boulier = warizan UCMAS** : **poser le dividende à droite** ; la **table de × du diviseur** donne le chiffre du quotient ; **poser ce chiffre à gauche** (tige voisine) ; **soustraire** le produit du dividende. Le boulier CALCULE la division.
Les lignes « COMMENT ? » et les aides des problèmes citent ces formules exactes (ex. « + 4 = + 10 − 6 », « table de 3 : 4 ; pose 4 à gauche, soustrais 12 »).

## Règles de mise en page CM1 (héritées CE2 + adaptations)
- **Accent niveau 6** : `#8250BE` (pâle `#EFE6F7`), pieds de page « Livre de l'élève · CM1 » (paramètre `footer` de `carte_page`).
- **Grille H 4×3** (12 calculs) au lieu de 6×2 : étiquettes de grands nombres plus larges.
- **Sorobans** : 4 tiges S1–S2 (jusqu'à 9 999), **5 tiges S3+** (jusqu'à 99 999) ; case réponse **sous** les bouliers 5 tiges du bloc B.
- **Typographie nombres** : espace simple comme séparateur de milliers (« 45 230 ») ; réponses en rouge formatées par `fmt()`.
- Interdits glyphes inchangés : jamais U+2192, ⇒, ⅓, □ U+25A1, ᵉ U+1D49 dans `text()`.
