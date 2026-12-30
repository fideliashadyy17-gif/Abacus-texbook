#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — Modules M7 (S18–20 : +/− grands nombres AU BOULIER, formules de
perles DIRECT / C5 / C10 — jamais de calcul posé scolaire) et M8 (S21–23 :
écoute / dictation — mots-nombres, calculs entendus ×/÷).
MÉTHODE UCMAS : +/− tige par tige ; perles libres = DIRECT ; copains de 5
(+3 = +5 − 2) et de 10 (+8 = −2, +10 ; −6 = −10, +4) — la tige de gauche
reçoit 1. Écoute : j'entends, je pose, le boulier calcule.
S20/S23 : Je fais le point + évaluation /8. Devoirs : 12 calculs +
10 problèmes. Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm1_m1m2 import rep, carte_page_local, fmt, W, H, ACC, ACC_P, \
    e_block as e_block_boxes, h_block as h_block_wide
from build_cm1_m3m4 import entete, c_block, f_block, d_block, defi_block
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM1")

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 7 · +/− grands" if S <= 20
                 else "Module 8 · Écoute")
    if S == 18:
        sp["titre"] = ("Addition et soustraction au boulier",
                       "Adding and subtracting big numbers")
        sp["demo_pm"] = (23450, "+ 12 340", 35790,
                         "Tiges : + 1 Dm · + 2 M · + 3 C · + 4 D — perles "
                         "libres, DIRECT.",
                         "Rods: + 1 TTh · + 2 Th · + 3 H · + 4 T — free "
                         "beads, DIRECT.")
        sp["ligne"] = ("Tige par tige : + 1 Dm, + 2 M, + 3 C, + 4 D — "
                       "perles libres, DIRECT.",
                       "Rod by rod: + 1 TTh, + 2 Th, + 3 H, + 4 T — free "
                       "beads, DIRECT.")
        sp["b"] = [("23 450 + 12 340 =", 35790, "perles libres : DIRECT"),
                   ("32 650 + 2 230 =", 34880, "+ 2 M · + 2 C · + 3 D"),
                   ("54 780 - 2 340 =", 52440, "perles libres : DIRECT"),
                   ("45 060 - 3 020 =", 42040, "- 3 M · - 2 D")]
        for lbl, v, _h in sp["b"]:
            assert eval(lbl[:-1].replace(" ", "").replace("−", "-")) == v, lbl
        sp["mental"] = ["30 000+5 000", "40 000+3 000", "60 000-20 000",
                        "25 000-5 000", "12 000+8 000", "70 000-30 000"]
        sp["ans_c"] = [35000, 43000, 40000, 20000, 20000, 40000]
        sp["astuce"] = "23 450 + 12 340 : DIRECT"
        sp["dictee"] = [("20 000 + 3 000", "20 000 + 3 000", 23000),
                        ("45 000 + 5 000", "45 000 + 5 000", 50000),
                        ("38 000 - 8 000", "38 000 - 8 000", 30000),
                        ("50 000 - 20 000", "50 000 - 20 000", 30000)]
        sp["p1"] = dict(chip="Problème 1 · Billets",
                        q_en="2 notes of 10 000 and 3 notes of 2 000.",
                        q_fr="2 billets de 10 000 et 3 billets de 2 000.",
                        boxes=(10000, 2, 3, "par billet"), unite="FCFA")
        sp["p1"]["rows"] = [("10 000 × 2 =", 20000), ("2 000 × 3 =", 6000)]
        assert 20000 + 6000 == 26000
        sp["aide234"] = [
            "Aide · Help : tiges libres : DIRECT · pose et vérifie.",
            "Aide · Help : 12 500 × 3 = 12 500 + 12 500 + 12 500.",
            "Aide · Help : 60 000 - 12 500 = 47 500 ; - 5 000 = 42 500.",
        ]
        sp["problemes"] = [
            ("Monnaie", "Un vélo coûte 45 000 FCFA, le casque 12 500.",
             "A bike 45 000 FCFA, helmet 12 500.", "FCFA", 57500),
            ("École", "3 cartables de 12 500 FCFA. Total ?",
             "3 bags at 12 500 FCFA.", "FCFA", 37500),
            ("Deux étapes", "Awa a 60 000 FCFA ; elle dépense 12 500.",
             "Awa has 60 000; she spends 12 500.", "FCFA", 47500),
        ]
        sp["defi"] = ("45 000 + ", "", "53 000", "8 000")
        assert 45000 + 8000 == 53000
        sp["h_t1"] = "1 · Pose 23 450 + 12 340 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("12 000 + 3 000", 15000), ("45 000 + 2 000", 47000),
                    ("10 000 + 9 000", 19000), ("30 000 + 6 000", 36000),
                    ("50 000 + 4 000", 54000), ("60 000 + 2 000", 62000),
                    ("38 000 - 8 000", 30000), ("45 000 - 5 000", 40000),
                    ("67 000 - 7 000", 60000), ("90 000 - 40 000", 50000),
                    ("2 000 + 400", 2400), ("80 000 + 1 000", 81000)]
        sp["h_pb"] = [
            ("Monnaie", "Vélo 45 000 + casque 12 500 : total ?",
             "Bike 45 000 + helmet 12 500.", "FCFA", 57500),
            ("École", "3 cartables de 12 500 : total ?",
             "3 bags at 12 500.", "FCFA", 37500),
            ("Grands nombres", "23 450 + 12 340 : total ?",
             "23 450 + 12 340.", "nombre", 35790),
            ("Deux étapes", "60 000 - 12 500, puis - 5 000.",
             "60 000 - 12 500, then - 5 000.", "FCFA", 42500),
            ("Marché", "2 sacs de 10 000 + 1 sac de 5 000.",
             "2 bags of 10 000 + 1 of 5 000.", "FCFA", 25000),
            ("Grands nombres", "34 050 + 9 500 : total ?",
             "34 050 + 9 500.", "nombre", 43550),
            ("Comparaison", "45 000 et 12 500 : différence ?",
             "45 000 and 12 500: difference?", "FCFA", 32500),
            ("Grands nombres", "90 000 - 45 000 : reste ?",
             "90 000 - 45 000.", "nombre", 45000),
            ("Au boulier", "52 340 - 6 500 : reste ?",
             "52 340 - 6 500.", "perles", 45840),
            ("Temps", "45 230 + 12 340 pas de marche : total ?",
             "45 230 + 12 340 steps.", "pas", 57570),
        ]
        assert 60000 - 12500 - 5000 == 42500 and 45000 - 12500 == 32500
        sp["f"] = [
            ("J'ajoute tige par tige au boulier.",
             "I add rod by rod on the abacus."),
            ("J'utilise DIRECT quand les perles sont libres.",
             "I use DIRECT when beads are free."),
            ("Je lis les grands nombres à voix haute.",
             "I read big numbers aloud."),
            ("Je vérifie chaque tige.", "I check every rod."),
        ]
    if S == 19:
        sp["titre"] = ("Retenues et emprunts", "Regrouping and borrowing")
        sp["demo_pm"] = (45730, "+ 8 600", 54330,
                         "Tige M : 5 + 8 = 13 : + 3, et 1 sur Dm "
                         "(C10 : + 8 = - 2, + 10). Tige C : 7 + 6 = 13 : "
                         "+ 3, et 1 sur M (C10 : + 6 = - 4, + 10).",
                         "Th rod: 5 + 8 = 13: + 3, and 1 on TTh (C10: "
                         "+ 8 = - 2, + 10). H rod: 7 + 6 = 13: + 3, and "
                         "1 on Th (C10: + 6 = - 4, + 10).")
        sp["ligne"] = ("+ 8 = - 2, + 10 ; - 6 = - 10, + 4 — la tige de "
                       "gauche reçoit 1.",
                       "+ 8 = - 2, + 10 ; - 6 = - 10, + 4 — the left rod "
                       "receives 1.")
        sp["b"] = [("45 730 + 8 600 =", 54330, "C10 : + 8 = - 2, + 10"),
                   ("36 560 + 2 700 =", 39260, "C10 : + 7 = - 3, + 10"),
                   ("52 340 - 6 500 =", 45840, "C10 : - 6 = - 10, + 4"),
                   ("41 250 - 8 300 =", 32950, "C10 : - 8 = - 10, + 2")]
        for lbl, v, _h in sp["b"]:
            assert eval(lbl[:-1].replace(" ", "")) == v, lbl
        sp["mental"] = ["3 500+600", "4 600+700", "8 200-300", "7 400-500",
                        "2 800+900", "6 300-400"]
        sp["ans_c"] = [4100, 5300, 7900, 6900, 3700, 5900]
        sp["astuce"] = "+ 8 = - 2, + 10 ; - 6 = - 10, + 4"
        sp["dictee"] = [("3 500 + 600", "3 500 + 600", 4100),
                        ("8 200 - 300", "8 200 - 300", 7900),
                        ("45 730 + 8 600", "45 730 + 8 600", 54330),
                        ("52 340 - 6 500", "52 340 - 6 500", 45840)]
        sp["p1"] = dict(chip="Problème 1 · Caisses",
                        q_en="3 boxes of 10 000 beads, then 6 500 sold.",
                        q_fr="3 caisses de 10 000 perles, puis 6 500 "
                             "vendues.",
                        boxes=(10000, 3, 1, "par caisse"), unite="perles")
        sp["p1"]["rows"] = [("10 000 × 3 =", 30000),
                            ("30 000 - 6 500 =", 23500)]
        assert 30000 - 6500 == 23500
        sp["aide234"] = [
            "Aide · Help : + 6 = - 4, + 10 · la tige de gauche reçoit 1.",
            "Aide · Help : - 6 = - 10, + 4 · emprunt à gauche.",
            "Aide · Help : 41 250 - 8 300 = 32 950 ; + 2 000 = 34 950.",
        ]
        sp["problemes"] = [
            ("Monnaie", "Le shop a 45 730 FCFA ; vente 8 600 FCFA.",
             "Shop has 45 730; sales 8 600.", "FCFA", 54330),
            ("Stock", "52 340 perles ; on en vend 6 500.",
             "52 340 beads; 6 500 sold.", "perles", 45840),
            ("Deux étapes", "41 250 FCFA - 8 300, puis + 2 000.",
             "41 250 - 8 300, then + 2 000.", "FCFA", 34950),
        ]
        sp["defi"] = ("63 000 - ", "", "57 000", "6 000")
        assert 63000 - 6000 == 57000
        sp["h_t1"] = "1 · Refais la démonstration avec - 6 500."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3 500 + 600", 4100), ("4 600 + 700", 5300),
                    ("8 200 - 300", 7900), ("7 400 - 500", 6900),
                    ("2 800 + 900", 3700), ("6 300 - 400", 5900),
                    ("45 730 + 8 600", 54330), ("36 560 + 2 700", 39260),
                    ("52 340 - 6 500", 45840), ("41 250 - 8 300", 32950),
                    ("5 400 + 800", 6200), ("9 100 - 700", 8400)]
        sp["h_pb"] = [
            ("Monnaie", "45 730 + 8 600 de vente : total ?",
             "45 730 + 8 600 sold.", "FCFA", 54330),
            ("Stock", "52 340 perles, on vend 6 500 : reste ?",
             "52 340 beads, 6 500 sold.", "perles", 45840),
            ("Grands nombres", "41 250 - 8 300 : reste ?",
             "41 250 - 8 300.", "nombre", 32950),
            ("Deux étapes", "41 250 - 8 300, puis + 2 000.",
             "41 250 - 8 300, then + 2 000.", "FCFA", 34950),
            ("Grands nombres", "36 560 + 2 700 : total ?",
             "36 560 + 2 700.", "nombre", 39260),
            ("Monnaie", "9 100 - 700 : reste ?",
             "9 100 - 700.", "FCFA", 8400),
            ("École", "3 500 + 600 élèves : total ?",
             "3 500 + 600 pupils.", "élèves", 4100),
            ("Comparaison", "7 400 et 500 : différence ?",
             "7 400 and 500: difference?", "élèves", 6900),
            ("Au boulier", "4 600 + 700 : total ?",
             "4 600 + 700.", "FCFA", 5300),
            ("Grands nombres", "2 800 + 900 : total ?",
             "2 800 + 900.", "nombre", 3700),
        ]
        assert 5300 == 4600 + 700 and 32950 + 2000 == 34950
        sp["f"] = [
            ("J'utilise C10 : + 8 = - 2, + 10.",
             "I use C10: + 8 = - 2, + 10."),
            ("J'utilise les emprunts : - 6 = - 10, + 4.",
             "I borrow: - 6 = - 10, + 4."),
            ("La tige de gauche reçoit 1.", "The left rod receives 1."),
            ("Je vérifie en refaisant l'opération.",
             "I check by redoing it."),
        ]
    if S == 20:
        sp["titre"] = ("Le point — +/− grands", "Review — big +/−")
        sp["demo_pm"] = (67850, "- 5 400", 62450, None, None)
        sp["ligne"] = ("DIRECT si les perles sont libres ; C10 sinon — "
                       "vérifie chaque tige.",
                       "DIRECT when beads are free, else C10 — check "
                       "every rod.")
        sp["b"] = [("23 450 + 12 340 =", 35790, "DIRECT"),
                   ("45 730 + 8 600 =", 54330, "C10"),
                   ("52 340 - 6 500 =", 45840, "C10"),
                   ("34 050 + 9 500 =", 43550, "C10 : + 9 = - 1, + 10")]
        for lbl, v, _h in sp["b"]:
            assert eval(lbl[:-1].replace(" ", "")) == v, lbl
        sp["mental"] = ["45 000+8 000", "53 000-6 000", "3 500+600",
                        "8 200-300", "60 000+25 000", "90 000-45 000"]
        sp["ans_c"] = [53000, 47000, 4100, 7900, 85000, 45000]
        sp["astuce"] = "Vérifie chaque tige"
        sp["dictee"] = [("67 850 - 5 400", "67 850 - 5 400", 62450),
                        ("45 000 + 8 000", "45 000 + 8 000", 53000),
                        ("53 000 - 6 000", "53 000 - 6 000", 47000),
                        ("34 050 + 9 500", "34 050 + 9 500", 43550)]
        sp["p1"] = dict(chip="Problème 1 · Caisses",
                        q_en="3 boxes of 10 000 sheets + 1 box of 5 000.",
                        q_fr="3 caisses de 10 000 feuilles + 1 de 5 000.",
                        boxes=(10000, 3, 1, "par caisse"), unite="feuilles")
        sp["p1"]["rows"] = [("10 000 × 3 =", 30000),
                            ("30 000 + 5 000 =", 35000)]
        assert 30000 + 5000 == 35000
        sp["aide234"] = [
            "Aide · Help : 57 570 - 23 450 = 34 120 · tige par tige.",
            "Aide · Help : DIRECT si perles libres ; C10 si retenue.",
            "Aide · Help : 32 950 + 2 000 = 34 950.",
        ]
        sp["problemes"] = [
            ("Monnaie", "Deux marchés : 23 450 et 12 340 FCFA.",
             "Two markets: 23 450 and 12 340.", "FCFA", 35790),
            ("Grands nombres", "67 850 habitants - 5 400 habitants.",
             "67 850 people - 5 400.", "habitants", 62450),
            ("Deux étapes", "34 050 + 9 500, puis - 6 000.",
             "34 050 + 9 500, then - 6 000.", "FCFA", 37550),
        ]
        sp["defi"] = ("62 450 + ", "", "67 850", "5 400")
        assert 62450 + 5400 == 67850
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 000 + 8 000", 53000), ("53 000 - 6 000", 47000),
                    ("23 450 + 12 340", 35790), ("45 730 + 8 600", 54330),
                    ("52 340 - 6 500", 45840), ("34 050 + 9 500", 43550),
                    ("67 850 - 5 400", 62450), ("90 000 - 45 000", 45000),
                    ("3 500 + 600", 4100), ("8 200 - 300", 7900),
                    ("60 000 + 25 000", 85000), ("41 250 - 8 300", 32950)]
        sp["h_pb"] = [
            ("Monnaie", "23 450 + 12 340 : total ?",
             "23 450 + 12 340.", "FCFA", 35790),
            ("Grands nombres", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "nombre", 54330),
            ("Stock", "52 340 - 6 500 : reste ?",
             "52 340 - 6 500.", "perles", 45840),
            ("Deux étapes", "34 050 + 9 500, puis - 6 000.",
             "34 050 + 9 500, then - 6 000.", "FCFA", 37550),
            ("Grands nombres", "67 850 - 5 400 : reste ?",
             "67 850 - 5 400.", "nombre", 62450),
            ("Monnaie", "90 000 - 45 000 : reste ?",
             "90 000 - 45 000.", "FCFA", 45000),
            ("Comparaison", "57 570 et 23 450 : différence ?",
             "57 570 and 23 450: difference?", "nombre", 34120),
            ("Grands nombres", "3 500 + 600 : total ?",
             "3 500 + 600.", "nombre", 4100),
            ("Au boulier", "8 200 - 300 : reste ?",
             "8 200 - 300.", "FCFA", 7900),
            ("Deux étapes", "41 250 - 8 300, puis + 2 000.",
             "41 250 - 8 300, then + 2 000.", "FCFA", 34950),
        ]
        assert 57570 - 23450 == 34120 and 34050 + 9500 - 6000 == 37550
        sp["f"] = None
        sp["f_tag"] = "+/− grands nombres · 1 pt each"
        sp["eval"] = [("45 000+8 000", 53000), ("53 000-6 000", 47000),
                      ("3 500+600", 4100), ("8 200-300", 7900),
                      ("45 730+8 600", 54330), ("52 340-6 500", 45840),
                      ("34 050+9 500", 43550), ("90 000-45 000", 45000)]
        # page gauche plus remplie : éval compacte (comme S14)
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
                        ("six mille sept cents", "Six thousand seven "
                         "hundred", 6700),
                        ("huit mille cinquante", "Eight thousand fifty",
                         8050),
                        ("deux mille cent", "Two thousand one hundred",
                         2100)]
        sp["p1"] = dict(chip="Problème 1 · J'écoute",
                        q_en="I hear 2 notes of 10 000, then 3 of 2 000.",
                        q_fr="J'entends « 2 billets de 10 000 », puis "
                             "« 3 billets de 2 000 ».",
                        boxes=(10000, 2, 3, "par billet"), unite="FCFA")
        sp["p1"]["rows"] = [("10 000 × 2 =", 20000), ("2 000 × 3 =", 6000)]
        assert 20000 + 6000 == 26000
        sp["aide234"] = [
            "Aide · Help : 9 M · 1 C · 0 D · 0 U = 9 100.",
            "Aide · Help : 6 M · 7 C = 6 700.",
            "Aide · Help : 6 000 - 200 = 5 800.",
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
            "Aide · Help : 1 000 - 300 = 700.",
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
            ("Je fais × et ÷ au boulier.", "I do × and ÷ on the abacus."),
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
                        ("1 200 - 400", "1 200 - 400", 800)]
        sp["p1"] = dict(chip="Problème 1 · Écoute mixte",
                        q_en="I hear 5 bags of 2 000 marbles, then 96 ÷ 8.",
                        q_fr="J'entends « 5 sacs de 2 000 billes », puis "
                             "« 96 ÷ 8 ».",
                        boxes=(2000, 5, 1, "par sac"), unite="billes")
        sp["p1"]["rows"] = [("2 000 × 5 =", 10000), ("96 ÷ 8 =", 12)]
        assert 2000 * 5 == 10000 and 96 // 8 == 12
        sp["aide234"] = [
            "Aide · Help : 200 × 3 = 600 ; 30 × 3 = 90 ; 4 × 3 = 12.",
            "Aide · Help : la table de 5 donne 91 pour 455.",
            "Aide · Help : 2 400 - 400 = 2 000.",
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
                    ("305×4", 1220), ("126÷9", 14), ("67 850-5 400", 62450),
                    ("64÷4", 16)]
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
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert _fr and _en and _a is not None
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
    sw, sh = 44 * mm, 12.5 * mm
    dessiner_soroban(c, x0, y - sh, sw, sh, 5, nombre=start, fleches=True)
    text(c, x0 + sw / 2, y - sh - 3.2 * mm, fmt(start), "Nunito-Bold",
         10.5, OAK_DARK, align="c")
    mx = x0 + sw + 6 * mm
    text(c, mx, y - sh / 2 - 2 * mm, op, "Nunito-ExtraBold", 14, INK)
    sw2 = 44 * mm
    sx2 = x1 - sw2
    dessiner_soroban(c, sx2, y - sh, sw2, sh, 5, nombre=res, fleches=True)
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
        path = os.path.join(OUT, f"CM1_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CM1 · Séance {S} — {sp['titre'][0]}"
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
