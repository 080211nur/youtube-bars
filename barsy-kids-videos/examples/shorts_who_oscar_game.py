"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game at the lake of "Papa's Canoe Trip Mix-Up! (Meet Oscar the Otter)"
(canoe.py). Round 1 OSCAR THE OTTER (clues A LONG TAIL! / A DOTTY BANDANA! / JUGGLE TIME!) -> "Squeak-squeak... JUGGLE TIME!",
round 2 PENNY THE PIGLET, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops.
Related video: Papa's Canoe Trip Mix-Up! (Meet Oscar the Otter)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import canoe as L

def oscar_sfx(mix, st): S.oscar_juggle_sfx(mix, st, 0.2)
def penny_sfx(mix, st): S.penny_sniff_sfx(mix, st, 0.2); S.penny_oink_sfx(mix, st + 0.6, 0.14, 2)

ROUNDS = [
    dict(kind="oscar", s=0.5, kw=dict(arm=170, arm_l=-170, juggle=1.0), name="OSCAR", sub="the Otter!", col=(10, 140, 150),
         clues=["A LONG TAIL!", "A DOTTY BANDANA!", "JUGGLE TIME!"], catch="Squeak-squeak... JUGGLE TIME!", sfx=oscar_sfx),
    dict(kind="penny", s=0.5, kw=dict(arm=170, arm_l=-170, sniff=1.0), name="PENNY", sub="the Piglet!", col=(220, 40, 80),
         clues=["A CURLY TAIL!", "A PINK NOSE!", "SNIFF-SNIFF!"], catch="Sniff-sniff... FOUND IT!", sfx=penny_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(45, 110, 230),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.make_lake(True), 900, 560, 1.0), ROUNDS, chords=("G", "C", "D", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (10, 140, 150)))
def cover_b(path): return G.cover(path, 0, ("MEET", "OSCAR!"), ((255, 255, 255), (10, 140, 150)), colored=True)
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_oscar_game", (W, H), lufs=-15)
