"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the GIANT GUMDROP game in the dining room of "Papa's Gingerbread House
Mix-Up!" (gingerbread.py). 3 giant gumdrops (RED/GREEN/BLUE) shuffle over Froggy, round 2 FASTER, twist: a little
gingerbread house pops out ("A HOUSE?!"), oops = a marshmallow shower, Fizz the Firefly watches, loops.
Related video: Papa's Gingerbread House Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import gingerbread as L

def house_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    L.ghouse(d, x, base - 40 - 160 * k, 0.75, gum=10, glow=min(1.0, u))
    return img
def marsh_oops(img, d, x, base, u):
    for j in range(10):
        L.marsh(d, x - 200 + 45 * j, base - 520 + min(1.0, u / 0.8) * (300 + 40 * math.sin(j * 2)), 30)
def twist_sfx(mix, st): mix.boing(st, 0.4); mix.chime(st + 0.1, (1568.0, 2093.0, 2637.0), 0.1)

G = V.ShellGame(V.stage_bg(L.ROOM, 1000, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="gumdrop", cols=("RED", "GREEN", "BLUE"),
                friend="fizz", friend_s=0.42, twist=house_up, twist_word="A HOUSE?!", twist_sfx=twist_sfx, oops=marsh_oops,
                oops_word="PLOP! MARSHMALLOWS!", table_cols=((70, 160, 100), (255, 255, 255)), chords=("G", "C", "D", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("A HOUSE", "?!"), ((255, 255, 255), (255, 140, 40)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_gumdrop_game", (W, H), lufs=-15)
