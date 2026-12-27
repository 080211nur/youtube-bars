"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game in the backyard of "Papa's Treehouse Mix-Up!" (treehouse.py).
Round 1 SUNNY THE DUCKLING (clues ROUND AND YELLOW! / A SWIM RING! / QUACK-QUACK!) -> "Quack-quack... SPLISH-SPLASH!",
round 2 OLLIE THE OWL, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops.
Related video: Papa's Treehouse Mix-Up! (Meet Sunny the Duckling)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import treehouse as L

def sunny_sfx(mix, st): S.sunny_quack_sfx(mix, st, 0.1, 2); S.sunny_splash_sfx(mix, st + 0.9, 0.25)
def ollie_sfx(mix, st): S.ollie_hoot_sfx(mix, st, 0.22, 2)

ROUNDS = [
    dict(kind="sunny", s=0.5, kw=dict(arm=170, arm_l=-170, splash=1.0), name="SUNNY", sub="the Duckling!", col=(225, 130, 0),
         clues=["ROUND & YELLOW!", "A SWIM RING!", "QUACK-QUACK!"], catch="Quack-quack... SPLISH-SPLASH!", sfx=sunny_sfx),
    dict(kind="ollie", s=0.45, kw=dict(arm=150, arm_l=-150), name="OLLIE", sub="the Owl!", col=(150, 95, 55),
         clues=["BIG EYES!", "FEATHERS!", "HOO-HOO!"], catch="Hoo-hoo! Hello!", sfx=ollie_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(45, 110, 230),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.YARD, 700, 560, 1.0), ROUNDS, chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (225, 130, 0)))
def cover_b(path): return G.cover(path, 0, ("MEET", "SUNNY!"), ((255, 255, 255), (225, 130, 0)), colored=True)
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_sunny_game", (W, H), lufs=-15)
