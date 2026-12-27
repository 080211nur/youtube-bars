"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game at the lake of "Papa's Fishing Trip Mix-Up!" (fishing.py).
Round 1 CAMMY THE CHAMELEON (clues CURLY TAIL! / BIG EYES! / BLINK-BLINK!) -> "Blink-blink... COLOR SWITCH!",
round 2 DEX THE DINO, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops.
Related video: Papa's Fishing Trip Mix-Up! (Meet Cammy the Chameleon)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import fishing as L

def cammy_sfx(mix, st): S.cammy_switch_sfx(mix, st, 0.24)
def dex_sfx(mix, st): S.dex_rawr_sfx(mix, st, 0.24, 1)

ROUNDS = [
    dict(kind="cammy", s=0.62, kw=dict(arm=150, arm_l=-150), name="CAMMY", sub="the Chameleon!", col=(150, 60, 190),
         clues=["CURLY TAIL!", "BIG EYES!", "BLINK-BLINK!"], catch="Blink-blink... COLOR SWITCH!", voice="cammy", sfx=cammy_sfx),
    dict(kind="dex", s=0.7, kw=dict(arm=150, arm_l=-150, roar=1.0), name="DEX", sub="the Dino!", col=(25, 160, 110),
         clues=["TINY ARMS!", "AN EGG HAT!", "RAWR!"], catch="Tiny... ROAR!", voice="dex", sfx=dex_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(45, 110, 230),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.LAKE, 960, 520, 1.0), ROUNDS, chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (150, 60, 190)))
def cover_b(path): return G.cover(path, 0, ("MEET", "CAMMY!"), ((255, 255, 255), (150, 60, 190)), colored=True)
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_cammy_game", (W, H), lufs=-15)
