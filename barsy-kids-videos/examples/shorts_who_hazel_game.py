"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game in the autumn backyard of "Papa's Leaf Raking Mix-Up! (Meet Hazel the
Squirrel)" (leaves.py). Round 1 HAZEL THE SQUIRREL (clues A FLUFFY TAIL! / AN ACORN HAT! / TWIRL TIME!) -> "Twirly-whirly...
WHOOSH!", round 2 OSCAR THE OTTER, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops.
Related video: Papa's Leaf Raking Mix-Up! (Meet Hazel the Squirrel)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import leaves as L

def hazel_sfx(mix, st): S.hazel_twirl_sfx(mix, st, 0.2); S.hazel_chitter_sfx(mix, st + 1.0, 0.1, 4)
def oscar_sfx(mix, st): S.oscar_juggle_sfx(mix, st, 0.2)

ROUNDS = [
    dict(kind="hazel", s=0.5, kw=dict(arm=150, arm_l=-150, twirl=1.0), name="HAZEL", sub="the Squirrel!", col=(200, 85, 25),
         clues=["A FLUFFY TAIL!", "AN ACORN HAT!", "TWIRL TIME!"], catch="Twirly-whirly... WHOOSH!", sfx=hazel_sfx),
    dict(kind="oscar", s=0.5, kw=dict(arm=170, arm_l=-170, juggle=1.0), name="OSCAR", sub="the Otter!", col=(10, 140, 150),
         clues=["A LONG TAIL!", "A DOTTY BANDANA!", "JUGGLE TIME!"], catch="Squeak-squeak... JUGGLE TIME!", sfx=oscar_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(45, 110, 230),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.YARD, 900, 560, 1.0), ROUNDS, chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (200, 85, 25)))
def cover_b(path): return G.cover(path, 0, ("MEET", "HAZEL!"), ((255, 255, 255), (200, 85, 25)), colored=True)
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_hazel_game", (W, H), lufs=-15)
