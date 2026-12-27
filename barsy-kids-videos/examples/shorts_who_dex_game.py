"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game in the farmyard of "Papa's Farm Mix-Up!" (farmday.py).
Round 1 DEX THE DINO (clues TINY ARMS! / AN EGG HAT! / RAWR!) -> "Tiny... ROAR!", round 2 TULA THE OCTOPUS,
round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops. Related video: Papa's Farm Mix-Up! (Meet Dex the Dino)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import farmday as L

def dex_sfx(mix, st): S.dex_rawr_sfx(mix, st, 0.24, 1)
def tula_sfx(mix, st): S.tula_bloop_sfx(mix, st, 0.24, 3)

ROUNDS = [
    dict(kind="dex", s=0.7, kw=dict(arm=150, arm_l=-150, roar=1.0), name="DEX", sub="the Dino!", col=(25, 160, 110),
         clues=["TINY ARMS!", "AN EGG HAT!", "RAWR!"], catch="Tiny... ROAR!", voice="dex", sfx=dex_sfx),
    dict(kind="tula", s=0.6, kw=dict(arm=150, arm_l=-150, hug=0.8), name="TULA", sub="the Octopus!", col=(20, 140, 155),
         clues=["EIGHT ARMS!", "BLOOP-BLOOP!", "A FLOWER!"], catch="Eight arms... EIGHT HUGS!", voice="tula", sfx=tula_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(40, 140, 80),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.YARD, 1000, 520, 1.0), ROUNDS, chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (25, 160, 110)))
def cover_b(path): return G.cover(path, 0, ("MEET", "DEX!"), ((255, 255, 255), (25, 160, 110)), colored=True)
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_dex_game", (W, H), lufs=-15)
