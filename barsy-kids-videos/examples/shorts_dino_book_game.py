"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? Book game — 3 giant RED / GREEN / PURPLE books stand on a wooden table in
the library of "Papa's Library Mix-Up!" (library.py). Round 1 fair (Papa lifts the wrong book: OOPS, a sock!), round 2
FASTER: Froggy sneaks onto Papa's head, the middle book is a POP-UP DINO book: ROAR!, "On PAPA'S head!", subscribe
nudge, loops. Related video: Papa's Library Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import batch_kit as K
import vgame_kit as V
import library as L
B = K.B; OUTL = B.OUTL

def dino_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, (u - 0.1) / 0.5)))
    T = Image.new("RGBA", (900, 760), (0, 0, 0, 0)); L.popup_dino(ImageDraw.Draw(T), 450, 700, k, u)
    T = T.resize((740, 625), Image.LANCZOS); img.paste(T, (int(x - 370), int(base - 600)), T)
    return img
def sock(img, d, x, base, u):
    pts = [(x - 40, base - 150), (x + 10, base - 150), (x + 10, base - 50), (x + 70, base - 40), (x + 70, base), (x - 40, base)]
    d.polygon(pts, fill=(255, 120, 160), outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=6)
    for k in range(3): d.line([(x - 40, base - 130 + 18 * k), (x + 10, base - 130 + 18 * k)], fill=(255, 255, 255), width=6)
def twist_sfx(mix, st): L.roar(mix, st + 0.2, 0.4); mix.boing(st, 0.5)

G = V.ShellGame(V.stage_bg(L.LIB, 960, 540, 1.0), title=("WHERE IS", "FROGGY?"), kind="book", cols=("RED", "GREEN", "PURPLE"),
                twist=dino_up, twist_word="ROAR! A DINO!", twist_sfx=twist_sfx, oops=sock, oops_word="OOPS! A SOCK!",
                table_cols=((190, 130, 80), (160, 105, 60)), chords=("Am", "F", "C", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.8, ("ROAR!", "A DINO?!"), ((255, 255, 255), (232, 52, 52)))
def cover_b(path): return G.cover(path, G.Q1 + 0.6, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_dino_book_game", (W, H), lufs=-15)
