"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game in the rainy park of "Papa's Rainy Day Mix-Up! (Meet Penny the Piglet)" (rainy.py).
Round 1 PENNY THE PIGLET (clues A CURLY TAIL! / A BIG PINK NOSE! / SNIFF-SNIFF!) -> "Sniff-sniff... FOUND IT!",
round 2 SUNNY THE DUCKLING, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops.
Related video: Papa's Rainy Day Mix-Up! (Meet Penny the Piglet)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import rainy as L

def penny_sfx(mix, st): S.penny_sniff_sfx(mix, st, 0.2); S.penny_sniff_sfx(mix, st + 0.3, 0.2); S.penny_oink_sfx(mix, st + 0.8, 0.14, 2)
def sunny_sfx(mix, st): S.sunny_quack_sfx(mix, st, 0.1, 2)

ROUNDS = [
    dict(kind="penny", s=0.5, kw=dict(arm=170, arm_l=-170, sniff=1.0), name="PENNY", sub="the Piglet!", col=(220, 40, 80),
         clues=["A CURLY TAIL!", "A PINK NOSE!", "SNIFF-SNIFF!"], catch="Sniff-sniff... FOUND IT!", sfx=penny_sfx),
    dict(kind="sunny", s=0.5, kw=dict(arm=170, arm_l=-170), name="SUNNY", sub="the Duckling!", col=(225, 130, 0),
         clues=["ROUND & YELLOW!", "A SWIM RING!", "QUACK-QUACK!"], catch="Quack-quack! Hello!", sfx=sunny_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(45, 110, 230),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.PARK, 900, 560, 1.0), ROUNDS, chords=("G", "C", "D", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (220, 40, 80)))
def cover_b(path): return G.cover(path, 0, ("MEET", "PENNY!"), ((255, 255, 255), (220, 40, 80)), colored=True)
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_penny_game", (W, H), lufs=-15)
