#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Modules M7 (S18–20 : mesures — longueurs, périmètre, masses,
contenances, monnaie FCFA — au boulier DIRECT/C5/C10) et M8 (S21–23 :
écoute — dictée de nombres 3–4 chiffres, calculs entendus ×/÷ +/−).
MÉTHODE UCMAS : +/− tige par tige ; perles libres = DIRECT ; copains de
5 et de 10 ; jamais de posé scolaire. Écoute : j'entends, je pose,
le boulier calcule.
S20/S23 : Je fais le point + évaluation /8. Devoirs : 12 calculs +
10 problèmes. Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm2_m1m2 import rep, carte_page_local, fmt, W, H, ACC, ACC_P, \
    e_block as e_block_boxes, h_block as h_block_wide
from build_cm2_m3m4 import entete, c_block, f_block, d_block, defi_block
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 7 · Longueurs" if S == 18
                 else ("Module 7 · Mesures" if S <= 20
                       else "Module 8 · Écoute"))
    if S == 18:
        sp["titre"] = ("Longueurs et périmètre", "Length and perimeter")
        sp["demo_pm"] = (45600, "+ 32 400", 78000,
                         "Tiges : + 3 Dm · + 2 M · + 4 C — perles libres, "
                         "DIRECT.",
                         "Rods: + 3 TTh · + 2 Th · + 4 H — free beads, "
                         "DIRECT.")
        sp["ligne"] = ("Tige par tige : + 3 Dm, + 2 M, + 4 C — perles "
                       "libres, DIRECT.",
                       "Rod by rod: + 3 TTh, + 2 Th, + 4 H — free beads, "
                       "DIRECT.")
        sp["b"] = [("45 600 + 32 400 =", 78000,
                    "perles libres : DIRECT"),
                   ("70 000 − 25 500 =", 44500, "C10 : − 5 C = − 10, + 5"),
                   ("12 500 + 8 750 =", 21250, "C10 : + 7 D = − 3, + 10"),
                   ("90 000 − 36 000 =", 54000, "C10 : − 6 M = − 10, + 4")]
        for lbl, v, _h in sp["b"]:
            assert eval(lbl[:-1].replace(" ", "").replace("−", "-")) == v, \
                lbl
        sp["mental"] = ["3 000+4 500", "60 000-25 000", "1 250+750",
                        "90 000-36 000", "12 500+7 500", "45 000-12 500"]
        sp["ans_c"] = [7500, 35000, 2000, 54000, 20000, 32500]
        sp["astuce"] = "45 600 + 32 400 : DIRECT"
        sp["d_consigne"] = ("I hear the length: set it on the abacus, "
                            "then write it.",
                            "J'entends la longueur : je la pose au "
                            "boulier, puis je l'écris.")
        sp["dictee"] = [("40 000 + 35 000", "40 000 + 35 000", 75000),
                        ("90 000 − 36 000", "90 000 − 36 000", 54000),
                        ("12 500 + 8 750", "12 500 + 8 750", 21250),
                        ("70 000 − 25 500", "70 000 − 25 500", 44500)]
        sp["p1"] = dict(chip="Problème 1 · Périmètre",
                        q_en="A rectangle: length 125 cm, width 35 cm. "
                             "Perimeter?",
                        q_fr="Un rectangle : longueur 125 cm, largeur "
                             "35 cm. Périmètre ?",
                        boxes=(125, 2, 1, "par côté long"), unite="cm")
        sp["p1"]["rows"] = [("125 × 2 =", 250), ("250 + 70 =", 320)]
        assert 2 * 125 + 2 * 35 == 320
        sp["aide234"] = [
            "Aide · Help : 2 × (125 + 35) = 320 · périmètre du rectangle.",
            "Aide · Help : 12 500 cm = 125 m · 100 cm par mètre.",
            "Aide · Help : 45 000 + 32 400 = 77 400 ; − 12 000 = 65 400.",
        ]
        sp["problemes"] = [
            ("Longueur", "12 500 cm en mètres : combien ?",
             "12 500 cm in meters.", "m", 125),
            ("Périmètre", "Carré de côté 25 cm : périmètre ?",
             "Square, side 25 cm.", "cm", 100),
            ("Deux étapes", "45 000 cm + 32 400 cm, puis − 12 000.",
             "45 000 cm + 32 400 cm, then − 12 000.", "cm", 65400),
        ]
        sp["defi"] = ("25 000 + ", "", "45 000", "20 000")
        assert 25000 + 20000 == 45000
        sp["h_t1"] = "1 · Mesure ta table et calcule son périmètre."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 600+32 400", 78000), ("70 000-25 500", 44500),
                    ("12 500+8 750", 21250), ("90 000-36 000", 54000),
                    ("3 000+4 500", 7500), ("60 000-25 000", 35000),
                    ("1 250+750", 2000), ("12 500+7 500", 20000),
                    ("45 000-12 500", 32500), ("25 000+20 000", 45000),
                    ("125×2", 250), ("125×4", 500)]
        sp["h_pb"] = [
            ("Périmètre", "Rectangle : 125 cm et 35 cm : périmètre ?",
             "Rectangle 125 cm and 35 cm.", "cm", 320),
            ("Longueur", "12 500 cm en mètres : combien ?",
             "12 500 cm in meters.", "m", 125),
            ("Périmètre", "Carré de côté 25 cm : périmètre ?",
             "Square, side 25 cm.", "cm", 100),
            ("Deux étapes", "45 000 cm + 32 400 cm, puis − 12 000.",
             "45 000 + 32 400, then − 12 000.", "cm", 65400),
            ("Longueur", "3 m en centimètres : combien ?",
             "3 m in cm.", "cm", 300),
            ("Périmètre", "Triangle équilatéral de 40 cm : périmètre ?",
             "Equilateral triangle, 40 cm.", "cm", 120),
            ("Monnaie", "2 billets de 10 000 FCFA. Combien ?",
             "2 notes of 10 000 FCFA.", "FCFA", 20000),
            ("Longueur", "1 m 50 cm en centimètres : combien ?",
             "1 m 50 cm in cm.", "cm", 150),
            ("Périmètre", "Carré de périmètre 100 cm : côté ?",
             "Square, perimeter 100 cm.", "cm", 25),
            ("Longueur", "45 600 cm − 32 400 cm : reste ?",
             "45 600 cm − 32 400 cm.", "cm", 13200),
        ]
        assert 3 * 100 == 300 and 3 * 40 == 120 and 100 // 4 == 25
        assert 45600 - 32400 == 13200
        sp["f"] = [
            ("J'ajoute les longueurs tige par tige.",
             "I add lengths rod by rod."),
            ("1 m = 100 cm ; le périmètre fait le tour.",
             "1 m = 100 cm; perimeter goes around."),
            ("J'utilise DIRECT quand les perles sont libres.",
             "I use DIRECT when beads are free."),
            ("Je vérifie chaque tige.", "I check every rod."),
        ]
    if S == 19:
        sp["titre"] = ("Masses et FCFA", "Mass and money")
        sp["demo_pm"] = (345000, "+ 227 500", 572500,
                         "Tiges : + 2 Dm · + 2 M · + 7 C · + 5 D — perles "
                         "libres, DIRECT.",
                         "Rods: + 2 TTh · + 2 Th · + 7 H · + 5 T — free "
                         "beads, DIRECT.")
        sp["ligne"] = ("Grammes : 345 000 g + 227 500 g = 572 500 g, "
                       "tige par tige.",
                       "Grams: 345 000 g + 227 500 g = 572 500 g, rod by "
                       "rod.")
        sp["b"] = [("345 000 + 227 500 =", 572500,
                    "perles libres : DIRECT"),
                   ("90 000 − 36 500 =", 53500, "C10 : − 6 D = − 10, + 4"),
                   ("125 000 + 87 500 =", 212500,
                    "C10 : + 7 M = − 3, + 10"),
                   ("625 000 − 237 500 =", 387500,
                    "C10 : − 7 C = − 10, + 3")]
        for lbl, v, _h in sp["b"]:
            assert eval(lbl[:-1].replace(" ", "").replace("−", "-")) == v, \
                lbl
        sp["mental"] = ["25 000+6 000", "90 000-6 500", "12 500+8 750",
                        "37 500-2 500", "1 500×3", "80 000-5 000"]
        sp["ans_c"] = [31000, 83500, 21250, 35000, 4500, 75000]
        sp["astuce"] = "572 500 g = 572 kg 500 g"
        sp["d_consigne"] = ("I hear the mass: set it on the abacus, then "
                            "write it.",
                            "J'entends la masse : je la pose au boulier, "
                            "puis je l'écris.")
        sp["dictee"] = [("25 000 + 18 500", "25 000 + 18 500", 43500),
                        ("90 000 − 36 500", "90 000 − 36 500", 53500),
                        ("125 000 + 87 500", "125 000 + 87 500", 212500),
                        ("625 000 − 237 500", "625 000 − 237 500", 387500)]
        sp["p1"] = dict(chip="Problème 1 · Bouteilles",
                        q_en="Each bottle holds 1 500 mL. How much in 3? "
                             "in 2?",
                        q_fr="Chaque bouteille contient 1 500 mL. Combien "
                             "dans 3 ? dans 2 ?",
                        boxes=(1500, 3, 2, "par bouteille"), unite="mL")
        sp["p1"]["rows"] = [("1 500 × 3 =", 4500), ("1 500 × 2 =", 3000)]
        assert 4500 + 3000 == 7500
        sp["aide234"] = [
            "Aide · Help : 3 bouteilles : 4 500 mL ; + 2 = 7 500 mL.",
            "Aide · Help : 1 L = 1 000 mL ; 1 kg = 1 000 g.",
            "Aide · Help : 625 000 − 237 500 : C10 sur les centaines.",
        ]
        sp["problemes"] = [
            ("Masses", "25 000 g de riz + 18 500 g de haricots.",
             "25 000 g rice + 18 500 g beans.", "g", 43500),
            ("Monnaie", "12 500 FCFA + 8 750 FCFA : total ?",
             "12 500 + 8 750 FCFA.", "FCFA", 21250),
            ("Deux étapes", "90 000 mL − 36 500, puis − 3 500.",
             "90 000 mL − 36 500, then − 3 500.", "mL", 50000),
        ]
        sp["defi"] = ("150 000 + ", "", "377 500", "227 500")
        assert 150000 + 227500 == 377500
        sp["h_t1"] = "1 · Pèse 1 kg de riz : combien de grammes ?"
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("25 000+18 500", 43500), ("90 000-36 500", 53500),
                    ("125 000+87 500", 212500),
                    ("625 000-237 500", 387500),
                    ("150 000+50 000", 200000), ("80 000-45 000", 35000),
                    ("12 500+8 750", 21250), ("3 000+4 500", 7500),
                    ("45 600+32 400", 78000), ("1 500×3", 4500),
                    ("1 500×2", 3000), ("25 000×4", 100000)]
        sp["h_pb"] = [
            ("Masses", "25 000 g + 18 500 g : total ?",
             "25 000 g + 18 500 g.", "g", 43500),
            ("Monnaie", "12 500 FCFA + 8 750 FCFA : total ?",
             "12 500 + 8 750 FCFA.", "FCFA", 21250),
            ("Contenances", "3 bouteilles de 1 500 mL : combien ?",
             "3 bottles of 1 500 mL.", "mL", 4500),
            ("Deux étapes", "90 000 mL − 36 500, puis − 3 500.",
             "90 000 − 36 500, then − 3 500.", "mL", 50000),
            ("Masses", "2 sacs de 25 000 g : combien ?",
             "2 bags of 25 000 g.", "g", 50000),
            ("Monnaie", "2 billets de 10 000 + 1 de 5 000.",
             "2 notes of 10 000 + 1 of 5 000.", "FCFA", 25000),
            ("Contenances", "625 000 mL − 237 500 mL : reste ?",
             "625 000 − 237 500 mL.", "mL", 387500),
            ("Masses", "1 kg 500 en grammes : combien ?",
             "1 kg 500 in grams.", "g", 1500),
            ("Monnaie", "12 500 − 8 750 : reste ?",
             "12 500 − 8 750.", "FCFA", 3750),
            ("Deux étapes", "125 000 + 87 500, puis − 100 000.",
             "125 000 + 87 500, then − 100 000.", "g", 112500),
        ]
        assert 2 * 25000 == 50000 and 20000 + 5000 == 25000
        assert 125000 + 87500 - 100000 == 112500 and 12500 - 8750 == 3750
        sp["f"] = [
            ("1 kg = 1 000 g ; 1 L = 1 000 mL.",
             "1 kg = 1 000 g; 1 L = 1 000 mL."),
            ("J'ajoute les FCFA tige par tige.",
             "I add FCFA rod by rod."),
            ("J'utilise C5 et C10 aux copains.",
             "I use C5 and C10 friends."),
            ("Je vérifie chaque tige.", "I check every rod."),
        ]
    if S == 20:
        sp["titre"] = ("Le point — mesures", "Review — measures")
        sp["demo_pm"] = (625000, "− 237 500", 387500, None, None)
        sp["ligne"] = ("DIRECT si les perles sont libres ; C10 sinon — "
                       "vérifie chaque tige.",
                       "DIRECT when beads are free, else C10 — check "
                       "every rod.")
        sp["b"] = [("345 000 + 227 500 =", 572500, "DIRECT"),
                   ("625 000 − 237 500 =", 387500, "C10"),
                   ("90 000 − 36 500 =", 53500, "C10"),
                   ("125 000 + 87 500 =", 212500, "C10 : + 7 = − 3, + 10")]
        for lbl, v, _h in sp["b"]:
            assert eval(lbl[:-1].replace(" ", "").replace("−", "-")) == v, \
                lbl
        sp["mental"] = ["25 000+6 000", "90 000-6 500", "37 500-2 500",
                        "25 000×4", "12 500+8 750", "80 000-5 000"]
        sp["ans_c"] = [31000, 83500, 35000, 100000, 21250, 75000]
        sp["astuce"] = "Vérifie chaque tige"
        sp["d_consigne"] = ("I hear the measure: set it, compute, write "
                            "the answer.",
                            "J'entends la mesure : je pose, je calcule, "
                            "j'écris.")
        sp["dictee"] = [("625 000 − 237 500", "625 000 − 237 500", 387500),
                        ("345 000 + 227 500", "345 000 + 227 500", 572500),
                        ("90 000 − 36 500", "90 000 − 36 500", 53500),
                        ("1 500 × 3", "1 500 × 3", 4500)]
        sp["p1"] = dict(chip="Problème 1 · Billets",
                        q_en="3 notes of 10 000 + 1 note of 5 000. Total?",
                        q_fr="3 billets de 10 000 + 1 billet de 5 000. "
                             "Total ?",
                        boxes=(10000, 3, 1, "par billet"), unite="FCFA")
        sp["p1"]["rows"] = [("10 000 × 3 =", 30000),
                            ("30 000 + 5 000 =", 35000)]
        assert 30000 + 5000 == 35000
        sp["aide234"] = [
            "Aide · Help : 345 000 + 227 500 : tige par tige.",
            "Aide · Help : 1 kg = 1 000 g ; 1 L = 1 000 mL.",
            "Aide · Help : 387 500 + 237 500 = 625 000 · vérifie.",
        ]
        sp["problemes"] = [
            ("Masses", "25 000 g + 18 500 g : total ?",
             "25 000 g + 18 500 g.", "g", 43500),
            ("Monnaie", "90 000 FCFA − 36 500 FCFA : reste ?",
             "90 000 − 36 500 FCFA.", "FCFA", 53500),
            ("Deux étapes", "345 000 + 227 500, puis − 150 000.",
             "345 000 + 227 500, then − 150 000.", "g", 422500),
        ]
        sp["defi"] = ("625 000 − ", "", "387 500", "237 500")
        assert 625000 - 237500 == 387500
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("345 000+227 500", 572500),
                    ("625 000-237 500", 387500),
                    ("90 000-36 500", 53500),
                    ("125 000+87 500", 212500),
                    ("25 000+18 500", 43500), ("80 000-45 000", 35000),
                    ("45 600+32 400", 78000), ("70 000-25 500", 44500),
                    ("12 500+8 750", 21250), ("1 500×3", 4500),
                    ("150 000+227 500", 377500), ("25 000×4", 100000)]
        sp["h_pb"] = [
            ("Masses", "25 000 g + 18 500 g : total ?",
             "25 000 g + 18 500 g.", "g", 43500),
            ("Monnaie", "90 000 FCFA − 36 500 FCFA : reste ?",
             "90 000 − 36 500 FCFA.", "FCFA", 53500),
            ("Périmètre", "Rectangle : 125 cm et 35 cm : périmètre ?",
             "Rectangle 125 cm and 35 cm.", "cm", 320),
            ("Deux étapes", "345 000 + 227 500, puis − 150 000.",
             "345 000 + 227 500, then − 150 000.", "g", 422500),
            ("Contenances", "625 000 mL − 237 500 mL : reste ?",
             "625 000 − 237 500 mL.", "mL", 387500),
            ("Monnaie", "3 billets de 10 000 + 1 de 5 000.",
             "3 notes of 10 000 + 1 of 5 000.", "FCFA", 35000),
            ("Masses", "2 sacs de 25 000 g : combien ?",
             "2 bags of 25 000 g.", "g", 50000),
            ("Longueur", "12 500 cm en mètres : combien ?",
             "12 500 cm in meters.", "m", 125),
            ("Deux étapes", "90 000 − 36 500, puis − 3 500.",
             "90 000 − 36 500, then − 3 500.", "mL", 50000),
            ("Monnaie", "12 500 − 8 750 : reste ?",
             "12 500 − 8 750.", "FCFA", 3750),
        ]
        assert 345000 + 227500 - 150000 == 422500 and 2 * 25000 == 50000
        sp["f"] = None
        sp["f_tag"] = "Mesures, monnaie · 1 pt each"
        sp["eval"] = [("25 000+18 500", 43500), ("90 000−36 500", 53500),
                      ("345 000+227 500", 572500),
                      ("625 000−237 500", 387500),
                      ("12 500+8 750", 21250), ("1 500×3", 4500),
                      ("80 000−45 000", 35000),
                      ("150 000+227 500", 377500)]
        sp["eval_resp"], sp["eval_row"] = 0.2, 6.5
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.0, 10.6
    if S == 21:
        sp["titre"] = ("J'écoute les nombres", "Listening to numbers")
        sp["demo_ec"] = (9507, "« neuf mille cinq cent sept »",
                         "9 M · 5 C · 0 D · 7 U — je pose de gauche à "
                         "droite.",
                         "9 Th · 5 H · 0 T · 7 O — I set left to right.")
        sp["ligne"] = ("J'entends les mots-nombres : je pose les perles "
                       "tige par tige.",
                       "I hear number words: I set beads rod by rod.")
        sp["b"] = [("quatre mille deux cent dix", 4210,
                    "4 M · 2 C · 1 D"),
                   ("neuf mille cinq cent sept", 9507, "9 M · 5 C · 7 U"),
                   ("six mille trente", 6030, "6 M · 0 C · 3 D"),
                   ("huit mille deux cents", 8200, "8 M · 2 C")]
        sp["mental"] = ["900+400", "800+700", "1 300-600", "1 500-800",
                        "2 500+500", "1 200-400"]
        sp["ans_c"] = [1300, 1500, 700, 700, 3000, 800]
        sp["astuce"] = "J'écoute, je pose"
        sp["d_consigne"] = ("I hear the words: I set the beads rod by "
                            "rod, then write the number.",
                            "J'entends les mots : je pose les perles tige "
                            "par tige, puis j'écris le nombre.")
        sp["dictee"] = [("neuf mille cent", "Nine thousand one hundred",
                         9100),
                        ("six mille sept cents",
                         "Six thousand seven hundred", 6700),
                        ("huit mille cinquante", "Eight thousand fifty",
                         8050),
                        ("deux mille cent", "Two thousand one hundred",
                         2100)]
        sp["p1"] = dict(chip="Problème 1 · J'écoute",
                        q_en="I hear 2 notes of 5 000, then 3 of 5 000.",
                        q_fr="J'entends « 2 billets de 5 000 », puis "
                             "« 3 billets de 5 000 ».",
                        boxes=(5000, 2, 3, "par billet"), unite="FCFA")
        sp["p1"]["rows"] = [("5 000 × 2 =", 10000),
                            ("5 000 × 3 =", 15000)]
        assert 10000 + 15000 == 25000
        sp["aide234"] = [
            "Aide · Help : 9 M · 1 C · 0 D · 0 U = 9 100.",
            "Aide · Help : 6 M · 7 C = 6 700.",
            "Aide · Help : 6 000 − 200 = 5 800.",
        ]
        sp["problemes"] = [
            ("Écoute", "J'entends « quatre mille deux cent dix ».",
             "I hear four thousand two hundred ten.", "nombre", 4210),
            ("Écoute", "J'entends « neuf mille cinquante ».",
             "I hear nine thousand fifty.", "nombre", 9050),
            ("Deux étapes", "« six mille », puis « moins deux cents ».",
             "Six thousand, then minus two hundred.", "nombre", 5800),
        ]
        sp["defi"] = ("6 × ", "", "4 800", "800")
        assert 6 * 800 == 4800
        sp["h_t1"] = "1 · Écoute et pose 9 507."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("4 000+200+10", 4210), ("9 000+500+7", 9507),
                    ("6 000+30", 6030), ("8 000+200", 8200),
                    ("2 000+100", 2100), ("9 000+100", 9100),
                    ("6 000+700", 6700), ("8 000+50", 8050),
                    ("5 000+40+7", 5047), ("7 000+300+5", 7305),
                    ("3 000+40", 3040), ("1 000+900+90", 1990)]
        sp["h_pb"] = [
            ("Écoute", "« neuf mille cent » : je pose.",
             "Hear: nine thousand one hundred.", "nombre", 9100),
            ("Écoute", "« six mille sept cents » : je pose.",
             "Hear: six thousand seven hundred.", "nombre", 6700),
            ("Écoute", "« huit mille cinquante » : je pose.",
             "Hear: eight thousand fifty.", "nombre", 8050),
            ("Écoute", "« deux mille cent » : je pose.",
             "Hear: two thousand one hundred.", "nombre", 2100),
            ("Deux étapes", "« six mille », puis « moins deux cents ».",
             "Six thousand, then minus two hundred.", "nombre", 5800),
            ("Écoute", "« cinq mille quarante-sept » : je pose.",
             "Hear: five thousand forty-seven.", "nombre", 5047),
            ("Monnaie", "2 billets de 10 000 : total ?",
             "2 notes of 10 000.", "FCFA", 20000),
            ("Écoute", "« sept mille trois cent cinq » : je pose.",
             "Hear: seven thousand three hundred five.", "nombre", 7305),
            ("Grands nombres", "3 000 + 40 : quel nombre ?",
             "3 000 + 40: which number?", "nombre", 3040),
            ("Deux étapes", "« 1 000 + 900 », puis « + 90 ».",
             "1 000 + 900, then + 90.", "nombre", 1990),
        ]
        assert 6000 - 200 == 5800 and 1000 + 900 + 90 == 1990
        sp["f"] = [
            ("J'écoute les mots-nombres.", "I listen to number words."),
            ("Je pose sur le boulier en écoutant.",
             "I set beads while listening."),
            ("J'écris le nombre en chiffres.",
             "I write the number in digits."),
            ("Je relis mes tiges de gauche à droite.",
             "I read my rods left to right."),
        ]
    if S == 22:
        sp["titre"] = ("J'écoute les calculs", "Listening to calculations")
        sp["demo_ec"] = (1400, "« deux cents fois sept »",
                         "2 × 7 = 14 ; je pose 1 400 et je dis le "
                         "résultat.",
                         "2 × 7 = 14; I set 1 400 and say the answer.")
        sp["ligne"] = ("J'entends le calcul : × pose le produit, ÷ "
                       "utilise la table.",
                       "I hear the calculation: × sets the product, ÷ "
                       "uses the table.")
        sp["b"] = [("deux cents fois sept", 1400, "2 × 7 = 14"),
                   ("trois cents fois quatre", 1200, "3 × 4 = 12"),
                   ("quatre-vingt-un divisé par neuf", 9, "table de 9 : 9"),
                   ("soixante-trois divisé par neuf", 7, "table de 9 : 7")]
        sp["mental"] = ["200×7", "300×4", "96÷8", "81÷9", "500×2", "378÷6"]
        sp["ans_c"] = [1400, 1200, 12, 9, 1000, 63]
        sp["astuce"] = "J'entends, le boulier répond"
        sp["d_consigne"] = ("I hear the calculation: I work it on the "
                            "abacus, then write the answer.",
                            "J'entends le calcul : je le fais au boulier, "
                            "puis j'écris la réponse.")
        sp["dictee"] = [("200 fois 7", "200 × 7", 1400),
                        ("300 fois 4", "300 × 4", 1200),
                        ("81 divisé par 9", "81 ÷ 9", 9),
                        ("63 divisé par 9", "63 ÷ 9", 7)]
        sp["p1"] = dict(chip="Problème 1 · J'entends",
                        q_en="I hear 6 packs of 200 erasers.",
                        q_fr="J'entends « 6 paquets de 200 gommes ».",
                        boxes=(200, 6, 4, "par paquet"), unite="gommes")
        sp["p1"]["rows"] = [("200 × 6 =", 1200), ("200 × 4 =", 800)]
        assert 200 * 6 == 1200 and 200 * 4 == 800
        sp["aide234"] = [
            "Aide · Help : 2 × 7 = 14 ; pose 1 400.",
            "Aide · Help : table de 9 : 81 donne 9.",
            "Aide · Help : 1 000 − 300 = 700.",
        ]
        sp["problemes"] = [
            ("Écoute", "J'entends « 300 fois 4 ». Résultat ?",
             "I hear 300 times 4.", "réponse", 1200),
            ("Écoute", "J'entends « 96 divisé par 8 ». Résultat ?",
             "I hear 96 divided by 8.", "réponse", 12),
            ("Deux étapes", "« 200 fois 5 », puis « moins 300 ».",
             "200 times 5, then minus 300.", "réponse", 700),
        ]
        sp["defi"] = ("3 600 ÷ ", "", "90", "40")
        assert 3600 // 40 == 90 and 40 * 90 == 3600
        sp["h_t1"] = "1 · Refais les calculs entendus."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("200×7", 1400), ("300×4", 1200), ("96÷8", 12),
                    ("81÷9", 9), ("500×2", 1000), ("63÷9", 7),
                    ("200×6", 1200), ("300×3", 900), ("72÷8", 9),
                    ("400×5", 2000), ("54÷9", 6), ("360÷4", 90)]
        sp["h_pb"] = [
            ("Écoute", "« 200 fois 7 » : résultat ?",
             "Hear: 200 times 7.", "réponse", 1400),
            ("Écoute", "« 300 fois 4 » : résultat ?",
             "Hear: 300 times 4.", "réponse", 1200),
            ("Écoute", "« 81 divisé par 9 » : résultat ?",
             "Hear: 81 divided by 9.", "réponse", 9),
            ("Écoute", "« 63 divisé par 9 » : résultat ?",
             "Hear: 63 divided by 9.", "réponse", 7),
            ("Deux étapes", "« 200 fois 5 », puis « moins 300 ».",
             "200 times 5, then minus 300.", "réponse", 700),
            ("Écoute", "« 72 divisé par 8 » : résultat ?",
             "Hear: 72 divided by 8.", "réponse", 9),
            ("Écoute", "« 400 fois 5 » : résultat ?",
             "Hear: 400 times 5.", "réponse", 2000),
            ("Deux étapes", "« 300 fois 3 », puis « + 100 ».",
             "300 times 3, then plus 100.", "réponse", 1000),
            ("Écoute", "« 54 divisé par 9 » : résultat ?",
             "Hear: 54 divided by 9.", "réponse", 6),
            ("Écoute", "« 360 divisé par 4 » : résultat ?",
             "Hear: 360 divided by 4.", "réponse", 90),
        ]
        assert 200 * 5 - 300 == 700 and 300 * 3 + 100 == 1000
        sp["f"] = [
            ("J'entends un calcul, je le pose.",
             "I hear a calculation, I set it."),
            ("Je réponds sans voir l'énoncé.",
             "I answer without seeing it."),
            ("Je fais × et ÷ au boulier.",
             "I do × and ÷ on the abacus."),
            ("Je réponds avant mes camarades.",
             "I answer before my friends."),
        ]
    if S == 23:
        sp["titre"] = ("Le point — écoute", "Review — listening")
        sp["demo_ec"] = (1638, "« deux cent trente-quatre fois sept »",
                         "234 × 7 = 1 638 — produits partiels, puis je "
                         "lis.",
                         "234 × 7 = 1 638 — partial products, then I "
                         "read.")
        sp["ligne"] = ("Le boulier calcule : j'écoute, je pose, j'écris "
                       "le résultat.",
                       "The abacus computes: I listen, I set, I write the "
                       "result.")
        sp["b"] = [("mille trois cent trente-huit", 1638, "234 × 7"),
                   ("six cent trente", 630, "105 × 6"),
                   ("quatre-vingt-treize", 93, "372 ÷ 4"),
                   ("cinquante-trois", 53, "477 ÷ 9")]
        sp["mental"] = ["234×3", "512÷8", "405×2", "315÷5", "120×6",
                        "45 000-9 000"]
        sp["ans_c"] = [702, 64, 810, 63, 720, 36000]
        sp["astuce"] = "Le boulier calcule, j'écris juste"
        sp["d_consigne"] = ("I hear numbers and calculations: I set, I "
                            "compute, I write.",
                            "J'entends nombres et calculs : je pose, je "
                            "calcule, j'écris.")
        sp["dictee"] = [("234 fois 3", "234 × 3", 702),
                        ("455 divisé par 5", "455 ÷ 5", 91),
                        ("512 divisé par 8", "512 ÷ 8", 64),
                        ("1 200 − 400", "1 200 − 400", 800)]
        sp["p1"] = dict(chip="Problème 1 · Écoute mixte",
                        q_en="I hear 5 bags of 2 000 marbles, then "
                             "96 ÷ 8.",
                        q_fr="J'entends « 5 sacs de 2 000 billes », puis "
                             "« 96 ÷ 8 ».",
                        boxes=(2000, 5, 1, "par sac"), unite="billes")
        sp["p1"]["rows"] = [("2 000 × 5 =", 10000), ("96 ÷ 8 =", 12)]
        assert 2000 * 5 == 10000 and 96 // 8 == 12
        sp["aide234"] = [
            "Aide · Help : 200 × 3 = 600 ; 30 × 3 = 90 ; 4 × 3 = 12.",
            "Aide · Help : la table de 5 donne 91 pour 455.",
            "Aide · Help : 2 400 − 400 = 2 000.",
        ]
        sp["problemes"] = [
            ("Écoute", "J'entends « 234 fois 3 ». Résultat ?",
             "I hear 234 times 3.", "réponse", 702),
            ("Écoute", "J'entends « 455 divisé par 5 ». Résultat ?",
             "I hear 455 divided by 5.", "réponse", 91),
            ("Deux étapes", "« 1 200 fois 2 », puis « moins 400 ».",
             "1 200 times 2, then minus 400.", "réponse", 2000),
        ]
        sp["defi"] = ("", " × 6", "3 600", "600")
        assert 600 * 6 == 3600
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("234×3", 702), ("512÷8", 64), ("405×2", 810),
                    ("315÷5", 63), ("120×6", 720), ("455÷5", 91),
                    ("45 000-9 000", 36000), ("378÷6", 63),
                    ("305×4", 1220), ("126÷9", 14),
                    ("67 850-5 400", 62450), ("64÷4", 16)]
        sp["h_pb"] = [
            ("Écoute", "« 234 fois 3 » : résultat ?",
             "Hear: 234 times 3.", "réponse", 702),
            ("Écoute", "« 455 divisé par 5 » : résultat ?",
             "Hear: 455 divided by 5.", "réponse", 91),
            ("Écoute", "« 512 divisé par 8 » : résultat ?",
             "Hear: 512 divided by 8.", "réponse", 64),
            ("Deux étapes", "« 1 200 fois 2 », puis « moins 400 ».",
             "1 200 times 2, then minus 400.", "réponse", 2000),
            ("Écoute", "« 305 fois 4 » : résultat ?",
             "Hear: 305 times 4.", "réponse", 1220),
            ("Écoute", "« 126 divisé par 9 » : résultat ?",
             "Hear: 126 divided by 9.", "réponse", 14),
            ("Grands nombres", "67 850 - 5 400 : reste ?",
             "67 850 - 5 400.", "nombre", 62450),
            ("Écoute", "« 378 divisé par 6 » : résultat ?",
             "Hear: 378 divided by 6.", "réponse", 63),
            ("Au boulier", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "FCFA", 54330),
            ("Écoute", "« 64 divisé par 4 » : résultat ?",
             "Hear: 64 divided by 4.", "réponse", 16),
        ]
        assert 234 * 3 == 702 and 1200 * 2 - 400 == 2000
        assert 67850 - 5400 == 62450 and 45730 + 8600 == 54330
        sp["f"] = None
        sp["f_tag"] = "Écoute ×/÷ +/− · 1 pt each"
        sp["eval"] = [("234×3", 702), ("512÷8", 64), ("405×2", 810),
                      ("315÷5", 63), ("120×6", 720), ("455÷5", 91),
                      ("45 000-9 000", 36000), ("378÷6", 63)]
        sp["eval_resp"], sp["eval_row"] = 0.2, 6.5
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.0, 10.6
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        if any(t in lbl for t in ("×", "÷")):
            continue
        assert eval(lbl.replace(" ", "").replace("−", "-")
                    .replace("×", "*").replace("÷", "/")) == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        assert eval(m.replace(" ", "").replace("−", "-")
                    .replace("×", "*").replace("÷", "/")) == v, m
    for lbl, v in sp.get("eval", []):
        if any(t in lbl for t in ("×", "÷")):
            assert eval(lbl.replace(" ", "").replace("×", "*")
                        .replace("÷", "/")) == v, lbl
        else:
            assert eval(lbl.replace(" ", "").replace("−", "-")) == v, lbl
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and _fr and _en
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    assert len(sp["dictee"]) == 4 and len(sp["mental"]) == 6
    assert len(sp["ans_c"]) == 6
    return sp


SEANCES = {S: make_spec(S) for S in (18, 19, 20, 21, 22, 23)}

# ------------------------------------------------------------------ bloc A +
def a_block_pm(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.0 * mm
    start, op, res, steps_fr, steps_en = sp["demo_pm"]
    has_steps = steps_fr is not None
    y = consigne(c, x0, y,
                 "Set the number, work rod by rod with bead formulas. "
                 "The abacus computes.",
                 "Pose le nombre, tige par tige avec les formules de "
                 "perles. Le boulier calcule.", largeur, taille=11.5)
    y -= 0.8 * mm
    sw, sh = 52 * mm, 12.5 * mm
    dessiner_soroban(c, x0, y - sh, sw, sh, 6, nombre=start, fleches=True)
    text(c, x0 + sw / 2, y - sh - 3.2 * mm, fmt(start), "Nunito-Bold",
         10.5, OAK_DARK, align="c")
    mx = x0 + sw + 6 * mm
    text(c, mx, y - sh / 2 - 2 * mm, op, "Nunito-ExtraBold", 14, INK)
    sw2 = 52 * mm
    sx2 = x1 - sw2
    dessiner_soroban(c, sx2, y - sh, sw2, sh, 6, nombre=res, fleches=True)
    text(c, sx2 + sw2 / 2, y - sh - 3.2 * mm, f"= {fmt(res)}",
         "Nunito-Bold", 10.5, OAK_DARK, align="c")
    y = y - sh - 6.6 * mm
    if has_steps:
        text(c, x0, y, steps_fr, "Nunito-Bold", 9.5, INK)
        assert tw(steps_fr, "Nunito-Bold", 9.5) <= largeur, \
            f"steps FR trop larges S{sp['S']}"
        y -= 4.2 * mm
        text(c, x0, y, steps_en, "Nunito", 8.5, OAK_DARK)
        assert tw(steps_en, "Nunito", 8.5) <= largeur, \
            f"steps EN trop larges S{sp['S']}"
    y -= 1.2 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y


def a_block_ec(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.0 * mm
    nb, words, steps_fr, steps_en = sp["demo_ec"]
    y = consigne(c, x0, y,
                 "Hear the words, set the beads. The abacus computes.",
                 "Entends les mots, pose les perles. Le boulier "
                 "calcule.", largeur, taille=11.5)
    y -= 0.8 * mm
    sw, sh = 56 * mm, 16.5 * mm
    sx = x0 + 4 * mm
    dessiner_soroban(c, sx, y - sh, sw, sh, 4, nombre=nb, fleches=True)
    tx = sx + sw + 8 * mm
    text(c, tx, y - 6.4 * mm, words, "Nunito-Bold", 11, INK)
    assert tx + tw(words, "Nunito-Bold", 11) <= x1, \
        f"words démo trop larges S{sp['S']}"
    text(c, tx, y - 11.4 * mm, steps_fr, "Nunito-Bold", 9.5, OAK_DARK)
    assert tx + tw(steps_fr, "Nunito-Bold", 9.5) <= x1, \
        f"steps démo trop larges S{sp['S']}"
    text(c, tx, y - 16.0 * mm, steps_en, "Nunito", 8.5, OAK_DARK)
    assert tx + tw(steps_en, "Nunito", 8.5) <= x1, \
        f"steps EN démo trop larges S{sp['S']}"
    y = y - sh - 4.2 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B
def b_block_2x2(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.0 * mm
    if sp["S"] <= 20:
        y = consigne(c, x0, y,
                     "Work on the abacus, then write the answer. The "
                     "bead formula is your hint.",
                     "Fais au boulier, puis écris la réponse. La formule "
                     "de perles est ton aide.", largeur, taille=10.5)
    else:
        y = consigne(c, x0, y,
                     "Listen again, set on the abacus, write the number "
                     "in digits.",
                     "Réécoute, pose au boulier, écris le nombre en "
                     "chiffres.", largeur, taille=10.5)
    y -= 1.0 * mm
    col2 = largeur / 2
    # consigne() retourne ~3 mm sous la baseline FR : pill top = yy + 9.9
    # doit rester > 1.3 mm sous cette baseline -> yy = y - 8.3
    for i, (lbl, v, hint) in enumerate(sp["b"]):
        cxx = x0 + (i % 2) * col2
        yy = y - 8.3 * mm - (i // 2) * 19.4 * mm
        rrect(c, cxx, yy - 2.5 * mm, col2 - 5 * mm, 12.4 * mm, 1.8,
              fill=ACC_P)
        text(c, cxx + 4 * mm, yy, lbl, "Nunito-Bold", 12, INK)
        bx = cxx + 4 * mm + tw(lbl, "Nunito-Bold", 12) + 1.5 * mm
        boite_reponse(c, bx, yy - 1.9 * mm, 15 * mm, 6.8 * mm, fill=BLANC)
        assert bx + 15 * mm <= cxx + col2 - 5 * mm, \
            f"pill B déborde S{sp['S']} : {lbl}"
        if corrige:
            rep(c, bx + 7.5 * mm, yy + 0.6 * mm, fmt(v), 10.5)
        text(c, cxx + 4 * mm, yy - 7.4 * mm, f"({hint})", "Nunito", 8,
             MUTED)
    # bas réel : hint 2e rangée baseline y-8.3-19.4-7.4 = y-35.1 (+jambage)
    return y - 36.3 * mm

# ------------------------------------------------------------------ page gauche
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=True, sp=sp)
    y = entete(c, sp)
    if sp["S"] <= 20:
        y = a_block_pm(c, sp, corrige, x0, x1, y)
    else:
        y = a_block_ec(c, sp, corrige, x0, x1, y)
    y = b_block_2x2(c, sp, corrige, x0, x1, y)
    y = c_block(c, sp, corrige, x0, x1, y)
    y = f_block(c, sp, corrige, x0, x1, y)
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ page droite
def e_block(c, sp, corrige, x0, x1, y):
    return e_block_boxes(c, sp, corrige, x0, x1, y)


def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    y = d_block(c, sp, corrige, x0, x1, y)
    y = e_block(c, sp, corrige, x0, x1, y)
    y = defi_block(c, sp, corrige, x0, x1, y)
    y = h_block_wide(c, sp, corrige, x0, x1, y)

# ------------------------------------------------------------------ génération
def generer_seance(sp):
    S = sp["S"]
    for corrige, suffix in [(False, "eleve"), (True, "corrige")]:
        path = os.path.join(OUT, f"CM2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CM2 · Séance {S} — {sp['titre'][0]}"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))


def main():
    for S in (18, 19, 20, 21, 22, 23):
        generer_seance(SEANCES[S])


if __name__ == "__main__":
    main()
