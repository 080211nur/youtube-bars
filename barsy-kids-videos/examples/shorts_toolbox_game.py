"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the BUCKET game in the fix-it room of "Papa's Fix-It Mix-Up!" (fixit.py).
3 buckets (RED/BLUE/YELLOW) shuffle over Froggy, round 2 FASTER, twist: a little toolbox pops out ("A TOOLBOX?!"),
oops = a water splash, Poppy the Llama watches, loops.
Related video: Papa's Fix-It Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import fixit as L

def box_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    L.toolbox(d, x, base - 20 - 150 * k, 0.9, open_=min(1.0, u))
    return img
def splash_oops(img, d, x, base, u):
    q = min(1.0, u / 0.8)
    for j in range(12):
        a = math.pi * (0.1 + 0.8 * j / 11); r = 60 + 260 * q
        px, py = x + r * math.cos(a), base - 120 - r * math.sin(a) + 300 * q * q
        d.ellipse([px - 20, py - 28, px + 20, py + 28], fill=(110, 190, 255), outline=V.OUTL, width=4)
def twist_sfx(mix, st): mix.boing(st, 0.4); mix.chime(st + 0.1, (1568.0, 2093.0, 2637.0), 0.1)

G = V.ShellGame(V.stage_bg(L.ROOM, 960, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="bucket", cols=("RED", "BLUE", "YELLOW"),
                friend="poppy", friend_s=0.36, twist=box_up, twist_word="A TOOLBOX?!", twist_sfx=twist_sfx, oops=splash_oops,
                oops_word="SPLASH! WATER!", table_cols=((240, 150, 50), (255, 255, 255)), chords=("G", "C", "D", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("A TOOLBOX", "?!"), ((255, 255, 255), (255, 140, 40)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_toolbox_game", (W, H), lufs=-15)
