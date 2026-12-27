"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game in the aquarium hall of "Papa's Aquarium Mix-Up!" (aquarium.py).
Round 1 TULA THE OCTOPUS (clues EIGHT ARMS! / BLOOP-BLOOP! / A FLOWER!) -> "Eight arms... EIGHT HUGS!", round 2 ZIGGY THE
ZEBRA, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops. Related video: Papa's Aquarium Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import aquarium as L
from PIL import ImageDraw

def tula_sfx(mix, st): S.tula_bloop_sfx(mix, st, 0.24, 3)
def ziggy_sfx(mix, st): S.ziggy_zoom_sfx(mix, st, 0.22, 0.7)

ROUNDS = [
    dict(kind="tula", s=0.6, kw=dict(arm=150, arm_l=-150, hug=0.8), name="TULA", sub="the Octopus!", col=(20, 140, 155),
         clues=["EIGHT ARMS!", "BLOOP-BLOOP!", "A FLOWER!"], catch="Eight arms... EIGHT HUGS!", voice="tula", sfx=tula_sfx),
    dict(kind="ziggy", s=0.95, kw=dict(arm=60, arm_l=-60), name="ZIGGY", sub="the Zebra!", col=(95, 165, 20),
         clues=["STRIPES!", "ZIG-ZAG!", "SO FAST!"], catch="Zig-zag... ZOOM!", voice="ziggy", sfx=ziggy_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(40, 140, 80),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
_hall = L.HALL.copy(); L.tank_life(ImageDraw.Draw(_hall), 1.3)
G = V.ShadowGame(V.stage_bg(_hall, 1100, 520, 1.0), ROUNDS, chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (20, 140, 155)))
def cover_b(path): return G.cover(path, 0, ("MEET", "TULA!"), ((255, 255, 255), (20, 140, 155)), colored=True)
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_tula_game", (W, H), lufs=-15)
