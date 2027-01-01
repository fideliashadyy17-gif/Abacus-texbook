# Méthodologie boulier intégrée — référence de la collection AICB

Document de travail (audit pédagogique + règles de fabrication). Toutes les
explications sont une reformulation originale ; les sources publiques listées
ont servi à VÉRIFIER l'exactitude des techniques, pas à être copiées.

## 1. Sources de vérification (consultées le 29/12/2025)

- abacus.vedaavi.com/learn/small-friend-formulas/ — table copains de 5 (+n = +5 − p, −n = −5 + p), règle « on traverse 5 ».
- abacuspro.in/learn/big-friend-formulas/ — copains de 10 (+n = +10 − p), formules familiales +6…+9 = +10 −5 +1…4.
- beadbop.com/guides/abacus-small-friends-big-friends — mêmes tables, contre-vérification.
- safeguard.sh — soroban 1:4, 4 types de gestes (direct, complément de 5, complément de 10, mixte), pouce/index.
- scienceinsights.org — remise à zéro, saisie de gauche à droite, report visible.
- kodomo-soroban-center.com — anzan : 3 étapes (boulier réel → doigts dans l'air → tête seulement), allers-retours normaux.
- edupoint.id — multiplication : chaque produit chiffre à chiffre est posé à sa valeur positionnelle ; tables mémorisées préalable.
- mthelm85.github.io/soroban — règle de placement du produit (digit place k × j → tige k+j).
- ucmasup.com — structure de niveaux UCMAS (fondation → bases → multiplication/division → anzan seul).

Terminologie retenue (originale, cohérente avec la progression de la collection) :
**copains de 5 (C5)** = 1+4, 2+3 ; **copains de 10 (C10)** = 1+9, 2+8, 3+7, 4+6, 5+5.

## 2. Règles vérifiées (à respecter dans TOUTES les séances)

1. Soroban 1:4 : 1 perle du ciel (=5), 4 perles de terre (=1). Une perle ne
   compte que si elle touche la poutre. Chaque tige = 1 chiffre 0–9.
2. Lecture/écriture de GAUCHE à DROITE (dizaines puis unités), comme le nombre écrit.
3. Geste : pouce = perles de terre vers le haut (ajouter) ; index = perles de
   terre vers le bas (enlever) ET perle du ciel dans les deux sens ; 6–9 se
   posent d'une pincée simultanée.
4. Quatre gestes possibles pour ajouter/enlever n sur une tige :
   - DIRECT : les perles nécessaires sont libres.
   - C5 (copain de 5) : le résultat TRAVERSE 5 sur la tige → +n = +5 − p(n),
     −n = −5 + p(n), avec p = copain de 5 de n.
   - C10 (copain de 10) : la tige DÉBORDE (résultat > 9 ou < 0) →
     +n = +10 − p(n) (1 perle de terre sur la tige de gauche, puis on enlève
     le copain sur la tige courante) ; −n = −10 + p(n).
   - COMBINÉ (CM1+, hors CE2) : +6…+9 = +10 −5 +1…4 quand l'étape « enlever »
     du C10 est elle-même impossible.
5. Échange : 10 perles de terre d'une tige = 1 perle de terre de la tige de
   gauche — le report est un geste visible, jamais mémorisé aveuglément.
6. Anzan (boulier mental), 3 étapes STRICTES : (1) boulier réel ; (2) même
   calcul, yeux fermés puis doigts « dans l'air » ; (3) tête seulement.
   Transition autorisée quand DIRECT+C5+C10 sont automatiques. Revenir au
   boulier réel quand l'image fléchit = normal, pas un échec.
7. Multiplication : requiert les tables mémorisées ; chaque produit partiel
   est ajouté à SA valeur positionnelle (2×4=8 sur la tige des dizaines,
   3×4=12 → 1 diz. + 2 unités) ; CE2 = ×2–9 et × posée 2×1, pas de ÷ avant CM1.

## 3. Matrice notion ↔ boulier (limites explicites)

| Notion | Boulier ? | Comment |
|---|---|---|
| Reconnaître les nombres | oui | motif de perles = image du chiffre ; lecture 1 s |
| Valeur positionnelle | oui (outil roi) | 1 tige = 1 rang ; zéro = tige vide visible |
| Grands/petits nombres | oui | longueur du nombre = nombre de tiges utilisées |
| Addition / soustraction | oui | DIRECT, C5, C10 (règles §2.4) |
| Multiplication | oui (CE2 : ×2–9, 2×1) | sauts répétés puis produit posé par rang |
| Division | CM1 seulement | hors CE2 — ne pas forcer |
| Fractions | NON en manipulation directe | le boulier ne représente pas le continu ; utiliser plis, disques, barres ; le boulier reste utile pour COMPTER les parties égales |
| Décimaux | limité | convention de tige unité décalée (CM1/CM2), jamais en CE2 |
| Géométrie, mesures, données | NON | autres outils ; le boulier sert aux calculs associés |
| Problèmes mots | oui pour CALCULER seulement | comprendre → représenter au boulier → calculer → vérifier la question ; le boulier ne modélise pas le sens |

## 4. Matrice d'intégration par bloc (gabarit des doubles pages)

| Bloc | Stages visés | Intégration obligatoire |
|---|---|---|
| A Je découvre | 1–3 | démonstration du geste exact (formules affichées : DIRECT, +5 −1, +10 −6), échange 10↔1 montré, bande de comptage |
| B Je m'entraîne | 2–3 | lecture dizaines puis unités ; montrer (=poser) un nombre ; suites sans regarder |
| C Je calcule de tête | 4–5 | calcul rapide ; puis boulier mental (yeux fermés, perles dans la tête) |
| D J'écoute | 3–5 | routine 1-2-3 : montre au boulier → écris → refais dans ta tête ; dictée ×2, 20 s/item |
| E Je résous | 3–4 | routine comprendre → montrer → calculer → vérifier ; aide boulier par problème (formule exacte) |
| F Je fais le point | 1–6 | critères incluant le geste ET l'image mentale |

Stages (mission) : 1 découvrir le boulier physique · 2 valeurs des perles et
rangs · 3 opérations de base · 4 calculs plus complexes · 5 vitesse et
précision · 6 passage au boulier mental. Un bloc ne présente JAMAIS une
technique dont les prérequis ne sont pas acquis (ex. pas de C10 avant le
DIRECT, pas d'anzan autonome avant que C5/C10 soient automatiques).

## 5. Erreurs fréquentes (référentiel)

1. Lire la perle du ciel comme 1 (ou l'oublier) → rappel : elle vaut 5 et touche la poutre.
2. Compter des perles qui ne touchent pas la poutre.
3. Saut oral (…12, 17…) → repasser par la bande de comptage en pointant.
4. × lu comme + → revenir aux groupes égaux avant de réciter.
5. Oublier l'échange (tige pleine) → verbaliser « 10 unités = 1 dizaine » en montrant.
6. Commencer la lecture par les unités → toujours gauche → droite.
7. Image mentale floue → alterner boulier réel / yeux fermés / doigts dans l'air (normal).

## 6. Contrôle qualité de l'intégration (fait sur S9)

- Formules du geste vérifiées par assertions : 4+5−1=8, 8+10−6=12, 12+5−1=16.
- Aides boulier des problèmes vérifiées : 9+3×9=36 (chaque saut +10−1),
  7+10−3=14, 14+10−3=21, puis 21+7 direct (tige 1+7=8, perles suffisantes),
  3+3+3+3+2=14 avec dernier saut +10−7.
- Illustrations = procédures : les sorobans du geste montrent les états
  exacts 4, 8, 12, 16 ; les flèches de perles actives sont dessinées.
- Cohérence manuel ↔ élève : mêmes formules, même routine 1-2-3 (D),
  même vocabulaire copains de 5 / copains de 10.
- À chaque nouvelle séance : rejouer §2.4 sur les nombres de la séance et
  écrire les assertions correspondantes AVANT de dessiner.


## 7. Division au boulier (warizan) — vérifiée le 29/12/2025 (M6, S20–21)

**Sources** : totton.idirect.com/soroban/Quotient/ (Kojima, placement des
quotients) ; sumomath.com « How to do basic division on the abacus »
(soustractions successives jusqu'à dividende nul) ; deck UCMAS-type
(swiflearn.slides.com, règles 1–4 de placement) ; Decimals.pdf de
l'Abacus Handbook (Kato, N = chiffres dividende − (chiffres diviseur + 1)).

**Règles intégrées aux pages élève (CE2)** :
1. Poser le DIVIDENDE à droite (2D÷1D : tige des unités −1) ; le quotient
   se construit À GAUCHE (jamais à droite).
2. Placement du chiffre du quotient : 1er chiffre du dividende ≥ diviseur
   → SAUTER une tige à gauche ; sinon → tige juste à gauche.
   (36÷2 : 3 ≥ 2 → 2 tiges ; 36÷4 : 3 < 4 → 1 tige.)
3. Chaque chiffre du quotient vient de la TABLE DE × (combien de fois le
   diviseur), puis on SOUSTRAIT diviseur × chiffre du dividende restant,
   tige par tige — pas de soustraction répétée du diviseur.
4. On lit de gauche à droite ; vérification possible : quotient × diviseur
   reconstitue le dividende sur les tiges d'origine.
5. Exemples canoniques des pages : 12÷3 (3<12 ? non : 1<3 → tige voisine)
   → 4 ; 84÷4 : 8≥4 → 2 en sautant une tige, puis 4≥4 → 1 → 21.

**Erreurs élèves relevées** : quotient posé à droite ; quotient écrit
avant de poser le dividende ; saut de tige alors que 1er chiffre <
diviseur ; chiffres du quotient écrits dans le désordre (24 pour 21).
