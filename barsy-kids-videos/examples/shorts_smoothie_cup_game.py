"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the CUP game in the kitchen of "Papa's Smoothie Mix-Up!" (smoothie.py).
3 cups (PINK/PURPLE/ORANGE) shuffle over Froggy, round 2 FASTER, twist: a big berry smoothie pops out ("A SMOOTHIE?!"),
oops = a purple berry splat, Sunny the Duckling watches, loops.
Related video: Papa's Smoothie Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import smoothie as L

def smoothie_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    L.cup(d, x, base - 10 - 120 * k, 0.9, L.BERRY)
    return img
def berry_oops(img, d, x, base, u):
    q = min(1.0, u / 0.8)
    for j in range(12):
        a = math.pi * (0.1 + 0.8 * j / 11); r = 60 + 260 * q
        px, py = x + r * math.cos(a), base - 120 - r * math.sin(a) + 300 * q * q
        L.berry(d, px, py, 24, [L.BERRY, L.RED, (70, 90, 200)][j % 3])
def twist_sfx(mix, st): mix.boing(st, 0.4); mix.chime(st + 0.1, (1568.0, 2093.0, 2637.0), 0.1)

G = V.ShellGame(V.stage_bg(L.KITCHEN, 900, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="cup", cols=("PINK", "PURPLE", "ORANGE"),
                friend="sunny", friend_s=0.36, twist=smoothie_up, twist_word="A SMOOTHIE?!", twist_sfx=twist_sfx, oops=berry_oops,
                oops_word="SPLAT! BERRIES!", table_cols=((250, 140, 120), (255, 255, 255)), chords=("G", "C", "D", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("A SMOOTHIE", "?!"), ((255, 255, 255), (170, 90, 200)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_smoothie_cup_game", (W, H), lufs=-15)
