"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game on the race hill of "Papa's Box Car Race Mix-Up! (Meet Pom the Panda)"
(boxcar.py). Round 1 POM THE PANDA (clues BLACK AND WHITE! / A YELLOW HAT! / ROLY-POLY ROLL!) -> "Roly-poly... HI!",
round 2 HAZEL THE SQUIRREL, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops.
Related video: Papa's Box Car Race Mix-Up! (Meet Pom the Panda)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import boxcar as L

def pom_sfx(mix, st): S.pom_roll_sfx(mix, st, 0.2); S.pom_boing_sfx(mix, st + 0.8, 0.2); S.pom_giggle_sfx(mix, st + 1.2, 0.1, 3)
def hazel_sfx(mix, st): S.hazel_twirl_sfx(mix, st, 0.2); S.hazel_chitter_sfx(mix, st + 1.0, 0.1, 4)

ROUNDS = [
    dict(kind="pom", s=0.5, kw=dict(arm=170, arm_l=-170), name="POM", sub="the Panda!", col=(40, 40, 50),
         clues=["BLACK AND WHITE!", "A YELLOW HAT!", "ROLY-POLY ROLL!"], catch="Roly-poly... HI!", sfx=pom_sfx),
    dict(kind="hazel", s=0.5, kw=dict(arm=150, arm_l=-150, twirl=1.0), name="HAZEL", sub="the Squirrel!", col=(200, 85, 25),
         clues=["A FLUFFY TAIL!", "AN ACORN HAT!", "TWIRL TIME!"], catch="Twirly-whirly... WHOOSH!", sfx=hazel_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(45, 110, 230),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.HILL, 900, 560, 1.0), ROUNDS, chords=("G", "C", "D", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (40, 40, 50)))
def cover_b(path): return G.cover(path, 0, ("MEET", "POM!"), ((255, 255, 255), (40, 40, 50)), colored=True)
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_pom_game", (W, H), lufs=-15)
