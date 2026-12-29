# Étape 1 — Audit corrigé de l'ancienne collection AICB (éd. 2026)

**Date :** 2026-12-29
**Branche :** `arena/97193d7b-abacus-texbook` (dérivée de `main` @ a68f69c)
**Source :** `OAK File.zip` (présent, 22,4 MB)

---

## 0. Vérifications préalables

| Vérification | Résultat |
| --- | --- |
| Connexion GitHub | Connecteur GitHub non disponible dans cet environnement ; `git` et `gh` sont authentifiés (utilisateur `fideliashadyy17-gif`). Dépôt `fideliashadyy17-gif/Abacus-texbook` déjà cloné et utilisé. |
| `OAK_File.zip` | **Présent** (22 393 020 octets). Extraction dans `_travail/ancienne_collection/`. |
| Logo Oak (vert) | Récupéré depuis `oisbenin.bj` (fichier `wp-content/uploads/2025/06/Green-Logo-scaled.png`). Image verte unique sur fond transparent, 2560 × 1214. **Code vert exact : `#008968` (RGB 0, 137, 104)**. Sauvegardé en `_travail/logos/oak_logo_green.png`. |
| Logo AICB | **En attente** — besoin du fichier en bonne qualité fourni par vous. |

## 1. Inventaire et comptage des PDF

**48 PDF**, organisés en 8 dossiers. Les 57 entrées du zip comprenaient 9 dossiers ; le compte réel de fichiers PDF est **48** (confirmé par `unzip -l` et `find -name "*.pdf"`). Votre comptage de 48 est correct ; ma première mention de « 57 fichiers » était une erreur confondant entrées du zip et PDF.

| Dossier | Niveau(s) | Fichiers |
| --- | --- | --- |
| KG TO G1 Six files | KG (Maternelle 2) | Practice EN + FR, Teacher Manual EN + FR, Assessment EN + FR (6) |
| G2 TO G3 | G2–G3 | Practice EN + FR, TM EN + FR, Assessment EN + FR (6) |
| G4 | G4 (CE2) | Practice EN + FR, TM EN + FR, Assessment EN + FR (6) |
| G5 | G5 (CM1) | Practice EN + FR, TM EN + FR, Assessment EN + FR (6) |
| G6 | G6 (CM2) | Practice EN + FR, TM EN + FR, Assessment EN + FR (6) |
| G 7 | G7 (6e) | Practice EN + FR, TM EN + FR, Assessment EN + FR (6) |
| G8 | G8 (5e) | Practice EN + FR, TM EN + FR, Assessment EN + FR (6) |
| G9 | G9 (4e) | Practice EN + FR, TM EN + FR, Assessment EN + FR (6) |

**Gap :** aucun livre pour G1 (CI) ; G2 et G3 sont fusionnés. La nouvelle édition doit créer G1 et séparer G2 et G3 (10 niveaux × 2 livres = 20 livres).

## 2. Vérification des dictées par programme de simulation soroban

**Méthode.** Chaque séance contient un script de dictée (« EXACT LISTENING SCRIPT », 8 items) dans le manuel enseignant. J'ai extrait chaque item, simulé le calcul chiffre par chiffre sur un boulier 1:4, et classé chaque mouvement par technique nommée : **DIRECT**, **COMPLÉMENT À 5 (C5)**, **COMPLÉMENT À 10 (C10)**. Une dictée est invalide si elle exige une technique non encore enseignée au point de la progression considérée.

**Résultats (clés de réponse : 0 écart — toutes les clés sont arithmétiquement correctes ; le problème est purement technique).**

### F0 (Fondation, G2–G3) — scope : DIRECT uniquement
- **144 items de dictée** (modules 2 et 3).
- **108 items exigent une technique non enseignée** (C5 ou C10). **→ Votre contrôle de 108/144 est confirmé exactement.**
- Détail : 85 items exigent C10, 55 exigent C5 (certains exigent les deux). Module 2 : 54/80 ; module 3 : 54/64.

### C1 (Core, G4) — scope : M01/M02 = DIRECT + C5 ; M03 = DIRECT + C5 + C10
- **288 items de dictée** (3 modules × 12 séances × 8 items).
- **126 items exigent une technique non enseignée** au moment de la séance (tous dans M01 et M02, où C10 n'est pas encore enseigné). **Module 3 : 0 violation** (C10 y est autorisé).
- **189 items sur 288 exigent un complément à 10** quel que soit le module. **→ Votre contrôle de 189/288 correspond au décompte « tout C1 » du complément à 10.**
- Interprétation : votre chiffre de 189 est justifié si l'on considère que C10 n'est pas autorisé dans C1 (scope strict). Si l'on suit la progression telle que décrite (C10 enseigné en M03), les violations sont 126/288. Dans tous les cas, **le phénomène est massif et confirmé** : la majorité des dictées de F0 et C1 exigent des techniques non encore enseignées.

**Conclusion :** je confirme votre contrôle. Aucune dictée de l'ancienne collection n'est conservée sans vérification ; dans la nouvelle édition, chaque dictée sera générée et vérifiée par le simulateur avant insertion, et aucune technique non enseignée ne sera autorisée, y compris aux étapes intermédiaires.

## 3. Vérification FR/EN fichier par fichier

**Méthode.** Comparaison des expressions arithmétiques (nombres + opérateurs, invariants à la traduction) par multiensemble sur chaque livre, puis vérification des exceptions.

**Copies identiques (le livret FR est une traduction mot à mot du livret EN, mêmes exercices dans le même ordre) :**

| Niveau | Livre | Fichier EN | Fichier FR |
| --- | --- | --- | --- |
| KG | Student Practice Book | `AICB_KG_Foundation_Student_Practice_Book_EN.pdf` | `AICB_KG_Foundation_Student_Practice_Book_FR.pdf` |
| F0 (G2–G3) | Teacher Manual | `10A_AICB_F0_Foundation_Continuation_Teacher_Manual.pdf` | `10A_AICB_F0_Foundation_Continuation_Teacher_Manual Fr.pdf` |
| F0 (G2–G3) | Student Practice Book | `20A_AICB_F0_Foundation_Continuation_Student_Practice_Book.pdf` | `20A_AICB_F0_Foundation_Continuation_Student_Practice_Book Fe.pdf` |
| F0 (G2–G3) | Assessment Book | `30A_AICB_F0_Foundation_Continuation_Assessment_Book.pdf` | `30A_AICB_F0_Fondation_Livret_Evaluation_FR.pdf` |
| C1 (G4) | Teacher Manual | `10B_AICB_C1_Core_Teacher_Manual.pdf` | `10B_AICB_C1_Core_Teacher_Manual Fr.pdf` |
| C1 (G4) | Student Practice Book | `20B_AICB_C1_Core_Student_Practice_Book.pdf` | `20B_AICB_C1_Core_Student_Practice_Book FR.pdf` |
| **C1 (G4)** | **Assessment Book** | **`30B_AICB_C1_Core_Assessment_Book.pdf`** | **`30B_AICB_C1_Core_Assessment_Book Fr.pdf`** |
| B2A (G5) | Teacher Manual | `10C_AICB_B2A_Bridge_A_Teacher_Manual.pdf` | `10C_AICB_B2A_Bridge_A_Teacher_Manual Fr.pdf` |
| B2A (G5) | Student Practice Book | `20C_AICB_B2A_Bridge_A_Student_Practice_Book.pdf` | `20C_AICB_B2A_Bridge_A_Student_Practice_Book Fr.pdf` |
| B2A (G5) | Assessment Book | `30C_AICB_B2A_Bridge_A_Assessment_Book.pdf` | `30C_AICB_B2A_Bridge_A_Assessment_Book.pdf` |
| B2B (G6) | Teacher Manual | `10D_AICB_B2B_Bridge_B_Teacher_Manual.pdf` | `10D_AICB_B2B_Bridge_B_Teacher_Manual Fr.pdf` |
| B2B (G6) | Student Practice Book | `20D_AICB_B2B_Bridge_B_Student_Practice_Book.pdf` | `20D_AICB_B2B_Bridge_B_Student_Practice_Book Fr.pdf` |
| B2B (G6) | Assessment Book | `30D_AICB_B2B_Bridge_B_Assessment_Book.pdf` | `30D_AICB_B2B_Bridge_B_Assessment_Book.pdf` |
| F4A (G7) | Teacher Manual | `10E_AICB_F4A_Fluency_A_Teacher_Manual.pdf` | `10E_AICB_F4A_Fluency_A_Teacher_Manual Fr.pdf` |
| F4A (G7) | Student Practice Book | `20E_AICB_F4A_Fluency_A_Student_Practice_Book.pdf` | `20E_AICB_F4A_Fluency_A_Student_Practice_Book Fr.pdf` |
| F4A (G7) | Assessment Book | `30E_AICB_F4A_Fluency_A_Assessment_Book.pdf` | `30E_AICB_F4A_Aisance_A_Livret_Evaluation_FR.pdf` |
| F4B (G8) | Teacher Manual | `10F_AICB_F4B_Fluency_B_Teacher_Manual.pdf` | `10F_AICB_F4B_Fluency_B_Teacher_Manual Fr.pdf` |
| F4B (G8) | Student Practice Book | `20F_AICB_F4B_Fluency_B_Student_Practice_Book.pdf` | `20F_AICB_F4B_Fluency_B_Student_Practice_Book Fr.pdf` |
| F4B (G8) | Assessment Book | `30F_AICB_F4B_Fluency_B_Assessment_Book.pdf` | `30F_AICB_F4B_Aisance_B_Livret_Evaluation_FR.pdf` |
| M6A (G9) | Teacher Manual | `10G_AICB_M6A_Mastery_A_Teacher_Manual.pdf` | `10G_AICB_M6A_Mastery_A_Teacher_Manual Fr.pdf` |
| M6A (G9) | Student Practice Book | `20G_AICB_M6A_Mastery_A_Student_Practice_Book.pdf` | `20G_AICB_M6A_Mastery_A_Student_Practice_Book Fr.pdf` |
| M6A (G9) | Assessment Book | `30G_AICB_M6A_Mastery_A_Assessment_Book.pdf` | `30G_AICB_M6A_Maitrise_A_Livret_Evaluation_FR.pdf` |

**Exceptions (pas des copies identiques) :**
- **KG Teacher Manual** (`AICB_KG_Foundation_Teacher_Manual_EN/FR.pdf`) : le FR omet 21 expressions arithmétiques présentes dans l'EN (soustractions simples). Même nombre de pages (82), mais contenu différent.
- **KG Assessment Book** (`AICB_KG_Foundation_Assessment_Book_EN.pdf` / `_FR.pdf`) : nombre de pages différent (68 EN vs 73 FR) et 2 expressions EN absentes du FR.

**Conclusion :** sur 24 paires, **22 sont des copies identiques** (traduction mot à mot du même exercice). **Le livret d'évaluation C1 est bien une copie**, comme vous l'avez souligné. La nouvelle édition supprime ce défaut : chaque livre est un seul livre bilingue, avec un contenu rédactionnel propre, non une traduction mot à mot.

## 4. Corrigés — « Teacher Answer Key »

**Le « Teacher Answer Key » n'existe pas dans le zip.**
- Mentionné dans **22 livres** (manuels enseignants pages 4/30/56 ; livrets d'élève pages 3/30/57 ; livrets d'évaluation pages 1/2/5/12/19).
- Exemple (30B C1 Assessment Book, p.1) : « Learner response book • secure scripts and verified answers are in the controlled Teacher Answer Key ».
- **Aucun fichier Answer Key** dans `OAK File.zip` (les 48 PDF sont tous répertoriés ci-dessus).

**Conclusion :** le défaut « corrigés annoncés mais absents » est confirmé. Dans la nouvelle édition, **chaque corrigé est intégré** : réponses en rouge sur la réduction de la page élève dans le manuel, et barème + corrigé de la page « Je fais le point » dans le manuel.

## 5. Techniques à conserver — incluant multiplication, division, décimaux

Outre les techniques déjà identifiées (addition/soustraction directes, complément à 5, complément à 10), **la multiplication, la division et les décimaux sont bien présentes et à conserver** :

| Technique | Présence confirmée dans l'ancienne collection |
| --- | --- |
| Addition / soustraction directes | F0, C1, B2A, B2B, F4A, F4B, M6A |
| Complément à 5 (+k = +5 − (5−k) ; −k = −5 + (5−k)) | C1, B2A, B2B, F4A, F4B |
| Complément à 10 (+k = +10 − (10−k) ; −k = −10 + (10−k)) | C1 (M03), F4A, F4B, M6A |
| **Multiplication** (produits partiels, alignement par place) | F4B (G8) : 401 occurrences ; M6A (G9) : 375 occurrences |
| **Division** (quotient, reste, division euclidienne) | C1 (G4) : 219 ; B2A/B2B/F4A : 146 ; F4B : 550 ; M6A : 220 |
| **Décimaux** (addition/soustraction décimales, lecture, monnaie) | C1 (G4) : 72 ; B2A/B2B/F4A : 48 ; M6A (G9) : 580 |

**Conclusion :** la nouvelle édition conserve toutes ces techniques, organisées par niveau et vérifiées par le simulateur (multiplications, divisions, décimaux inclus).

## 6. Programme béninois — couverture 6e, 5e, 4e

Correction de ma note précédente : **le programme béninois couvre aussi la 6e, la 5e et la 4e**, en parallèle de MYP 1 à 4.

- **KG à CM1 (Maternelle 2 – G5)** : programme béninois (français) + programme indien NCERT/CBSE en anglais.
- **CM2 à 4e (G6 – G9)** : **programme béninois** (français) **et** **IB MYP 1 à MYP 4** (anglais), avec G6 = MYP 1, G9 = MYP 4.

**Sources (consultées le 2026-12-29) :**

| Programme | Source | Titre / année | Lien | Statut |
| --- | --- | --- | --- | --- |
| Programme béninois (maternelle, primaire, collège) | Ministère de l'Éducation du Bénin | Cursus officiel (CI, CP, CE1, CE2, CM1, CM2, 6e, 5e, 4e) ; DPPD MEMP 2022–2024 | http://www.education.benin.bj/index.php/orientation/enseignement-primaire/cursus ; https://budgetbenin.bj/wp-content/uploads/2021/06/DPPD-INITIAL-MEMP-2022-2024.pdf | Disponible (cursus). **Incertain :** les documents chapitre par chapitre complets du Bénin ne sont pas librement consultables en ligne ; contenu retenu sur base du socle commun et des guides pédagogiques publics. |
| Programme indien (NCERT/CBSE) — anglais | NCERT (ncert.nic.in) | Class 5 : **Maths Mela** (NCF-SE 2023, éd. 2026-27) | https://www.learncbse.net/ncert-books/class-5/maths/ | Disponible : 15 chapitres. |
| IB MYP 1 à MYP 4 — anglais | IB (ibo.org) | MYP Mathematics framework (nombre, algèbre, géométrie/trigonométrie, statistiques/probabilités) ; critères A–D | https://www.ibo.org/programmes/middle-years-programme/curriculum/mathematics/ | **Incertain :** l'IB ne publie pas un programme year-by-year (chaque école écrit ses unités) ; guide MYP réservé. Contenu retenu sur le framework public + topic maps publics MYP 1 (G6) à MYP 4 (G9). |

Aucun contenu de programme n'est inventé ; les incertitudes sont signalées et seront précisées dans le tableau de progression (étape 2).

## 7. Durée des séances — adaptée à l'âge (pas 90 min partout)

L'ancienne collection imposait **90 minutes** pour C1 et **75 minutes** pour F0, quel que soit l'âge. Correction : **proposer une durée adaptée à l'âge**, avec une progression.

**Proposition de durées :**

| Niveau | Classe | Durée de séance proposée | Raisonnement |
| --- | --- | --- | --- |
| KG | Maternelle 2 | **20–25 min** | Concentration courte ; séances courtes et fréquentes |
| CI | G1 | **25–30 min** | Premier contact structuré avec le boulier |
| CP | G2 | **30–35 min** | Acquisition des bases |
| CE1 | G3 | **35–40 min** | Consolidation |
| CE2 | G4 | **40–45 min** | Maîtrise des compléments |
| CM1 | G5 | **45–50 min** | Approfondissement |
| CM2 | G6 | **50–55 min** | Transition vers le collège |
| 6e | G7 | **55–60 min** | Adaptation au rythme du collège |
| 5e | G8 | **60–70 min** | Techniques avancées (multiplication) |
| 4e | G9 | **70–80 min** | Maîtrise complète |

La durée reste un cadre : l'enseignant ajuste à l'élève, et la qualité (précision du geste) prime sur la quantité. La nouvelle édition indique la durée recommandée en haut de chaque double page, sans l'imposer rigidement.

## 8. Ce qu'on garde / corrige / supprime (récapitulatif corrigé)

**Garde :**
- Routine sain : déclarer le départ → vérifier l'état des billes → règle → mouvement → gel → lecture → enregistrement → contrôle.
- Techniques : addition/soustraction directes, **complément à 5**, **complément à 10**, **multiplication**, **division**, **décimaux**.
- Bandes de niveau (SUPPORT/CORE/EXTENSION/DÉFI) et test d'entrée pour placer l'élève au bon niveau de boulier.
- Scripts de dictée contrôlés (réécrits et vérifiés) et déroulement minuté adapté à l'âge.

**Corrige :**
1. **Dictées** : aucune conservée sans vérification ; chaque dictée de la nouvelle édition est générée et vérifiée par le simulateur.
2. **Français** : remplacer tous les termes fautifs (« DÉPÔT » → **POSITION DE DÉPART** ; « HEURE » → **TEMPS** ; « AUDIENCE » → **ÉCOUTE** ; « PENSER » → **RÉFLÉCHIR** ; « 1 physique :4 soroban » → **boulier 1:4**).
3. **Copies FR/EN** : remplacer les 22 copies par un livre bilingue unique avec contenu propre.
4. **Corrigés** : intégrer systématiquement les réponses et le barème (l'Answer Key n'existant pas).
5. **Répétitions** : alléger par des contextes variés et un vrai progrès.

**Supprime :**
- Les livrets d'évaluation séparés (évaluation intégrée à la page « Je fais le point »).
- Le système de « class companion » en livret séparé (mathématiques intégrées au livre).
- Le « Complete Library Edition » (chaque niveau autonome, module passerelle intégré).
- Les paris parallèles EN/FR (remplacés par le format bilingue).

## 9. Défauts à surveiller (liste de contrôle de la nouvelle édition)

- [ ] Aucune dictée utilisant une technique non enseignée (direct, complément à 5, complément à 10), y compris aux étapes intermédiaires.
- [ ] Français naturel et exact ; glossaire EN–FR.
- [ ] Un seul livre bilingue par niveau (pas deux livrets).
- [ ] Corrigés présents et complets.
- [ ] Leçons et exercices variés.
- [ ] Titre de couverture lisible en noir et blanc.
- [ ] Illustrations de couverture : boulier reconnaissable (pas « jeu de plateau »).
- [ ] Montants en F CFA crédibles et unités correctes.

## 10. Prochaine étape

Étape 2 : **tableau de progression** des 10 niveaux — pour chaque module et séance : technique autorisée, notion de mathématiques, ordre retenu, pages. Présentation en attendant votre accord.

**À valider avant de continuer :**
1. Audit corrigé ci-dessus — OK ou ajustements ?
2. **Logo Oak** (`_travail/logos/oak_logo_green.png`, vert `#008968`) — validé ?
3. **Logo AICB** — à fournir en bonne qualité.
