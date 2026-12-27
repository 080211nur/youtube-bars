"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the BOX game at the post office of "Papa's Post Office Mix-Up!" (postoffice.py).
3 boxes (RED/BLUE/YELLOW) shuffle over Froggy, round 2 FASTER, twist: a box full of cookies pops out ("COOKIES?!"),
oops = a fountain of letters, Penny the Piglet watches, loops.
Related video: Papa's Post Office Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import postoffice as L

def cookies_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    L.gift_box(d, x, base - 10 - 60 * k, 0.6, L.KRAFT, False, 0.0, True, 1.0)
    return img
def letters_oops(img, d, x, base, u):
    q = min(1.0, u / 0.8)
    for j in range(10):
        a = math.pi * (0.1 + 0.8 * j / 9); r = 60 + 280 * q
        L.envelope(d, x + r * math.cos(a), base - 120 - r * math.sin(a) + 300 * q * q, 0.8, q * 4 + j,
                   [(255, 255, 255), (255, 240, 200), (220, 240, 255)][j % 3])
def twist_sfx(mix, st): mix.boing(st, 0.4); mix.chime(st + 0.1, (1568.0, 2093.0, 2637.0), 0.1)

G = V.ShellGame(V.stage_bg(L.ROOM, 1100, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="box", cols=("RED", "BLUE", "YELLOW"),
                friend="penny", friend_s=0.36, twist=cookies_up, twist_word="COOKIES?!", twist_sfx=twist_sfx, oops=letters_oops,
                oops_word="WHOOSH! LETTERS!", table_cols=((50, 95, 190), (255, 255, 255)), chords=("C", "G", "Am", "F"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("COOKIES", "?!"), ((255, 255, 255), (225, 130, 0)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_mail_box_game", (W, H), lufs=-15)
