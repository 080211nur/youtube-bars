"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the CUP game in the bakery of "Papa's Bakery Mix-Up!" (bakery.py).
3 muffin cups (RED/BLUE/YELLOW) shuffle over Froggy, round 2 FASTER, twist: a giant cupcake pops out ("A CUPCAKE?!"),
oops = a fountain of rainbow sprinkles, Oscar the Otter watches, loops.
Related video: Papa's Bakery Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import bakery as L

def cupcake_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    L.cupcake(d, x, base - 10 - 70 * k, 1.3, L.CUPC[0], True)
    return img
def sprinkles_oops(img, d, x, base, u):
    q = min(1.0, u / 0.8)
    for j in range(40):
        a = math.pi * (0.08 + 0.84 * j / 39); r = 50 + 300 * q * (0.6 + 0.4 * (j % 3) / 2)
        px, py = x + r * math.cos(a), base - 120 - r * math.sin(a) + 320 * q * q
        d.line([(px - 12, py), (px + 12, py + 5)], fill=L.RC[j % 6], width=10)
def twist_sfx(mix, st): mix.boing(st, 0.4); mix.chime(st + 0.1, (1568.0, 2093.0, 2637.0), 0.1)

G = V.ShellGame(V.stage_bg(L.SHOP, 1100, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="cup", cols=("RED", "BLUE", "YELLOW"),
                friend="oscar", friend_s=0.36, twist=cupcake_up, twist_word="A CUPCAKE?!", twist_sfx=twist_sfx, oops=sprinkles_oops,
                oops_word="POP! SPRINKLES!", table_cols=((240, 150, 160), (255, 255, 255)), chords=("C", "Am", "F", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("A CUPCAKE", "?!"), ((255, 255, 255), (230, 60, 110)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_cupcake_cup_game", (W, H), lufs=-15)
