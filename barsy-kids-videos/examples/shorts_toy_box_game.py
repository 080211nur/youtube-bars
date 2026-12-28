"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the TOY BOX game in the toy store of "Papa's Toy Store Mix-Up!" (toystore.py).
3 toy boxes (RED/BLUE/YELLOW) shuffle over Froggy, round 2 FASTER, twist: a jack-in-the-box spring pops out ("BOING?!"),
oops = a fountain of bouncy balls, Hazel the Squirrel watches, loops.
Related video: Papa's Toy Store Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import toystore as L

def spring_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35))); top = base - 20 - 260 * k
    L.spring(d, x, top + 40, base - 10, 40)
    L.ball(d, x, top, 70, L.BALLC[0]); L.B.star(d, x, top, 30, L.YEL)
    return img
def balls_oops(img, d, x, base, u):
    q = min(1.0, u / 0.8)
    for j in range(14):
        a = math.pi * (0.1 + 0.8 * j / 13); r = 60 + 320 * q * (0.6 + 0.4 * (j % 3) / 2)
        L.ball(d, x + r * math.cos(a), base - 120 - r * math.sin(a) + 330 * q * q, 34, L.BALLC[j % 6])
def _bg():
    img = L.STORE.copy(); d = L.ImageDraw.Draw(img)
    d.rectangle([690, 30, 1230, 160], fill=(255, 236, 180))
    for yy in (40, 130):
        for xx in range(40 + 45 * ((yy // 90) % 2), 1920, 90):
            if 680 < xx < 1240: d.ellipse([xx - 10, yy - 10, xx + 10, yy + 10], fill=(255, 220, 140))
    return img
def twist_sfx(mix, st): mix.boing(st, 0.5); mix.pop(st, 0.4); mix.chime(st + 0.1, (1568.0, 2093.0, 2637.0), 0.1)

G = V.ShellGame(V.stage_bg(_bg(), 1000, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="box", cols=("RED", "BLUE", "YELLOW"),
                friend="hazel", friend_s=0.36, twist=spring_up, twist_word="BOING?!", twist_sfx=twist_sfx, oops=balls_oops,
                oops_word="BOUNCY BALLS!", table_cols=((120, 180, 245), (255, 255, 255)), chords=("C", "Am", "F", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("BOING", "?!"), ((255, 255, 255), (150, 75, 200)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_toy_box_game", (W, H), lufs=-15)
