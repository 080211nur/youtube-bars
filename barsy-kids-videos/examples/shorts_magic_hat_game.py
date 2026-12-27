"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the MAGIC HAT game on the living-room stage of "Papa's Magic Show
Mix-Up!" (magic.py). 3 top hats (RED/BLUE/YELLOW band) shuffle over Froggy, round 2 FASTER, twist: a BUNNY pops out of a
hat ("A BUNNY?!"), oops = POOF! smoke, Cammy the Chameleon watches, Froggy ends on Papa's head, loops.
Related video: Papa's Magic Show Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import magic as L

def bunny_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    L.bunny(d, x, base - 120 - 200 * k, 1.6, 0.0, wink=u > 0.8)
    L.sparkles(d, x, base - 330, min(1.0, u / 0.9), 10, 260, 3)
    return img
def poof_oops(img, d, x, base, u): L.poof(d, x, base - 160, min(1.0, u / 0.8), 230)
def twist_sfx(mix, st): mix.boing(st, 0.4); mix.chime(st + 0.1, (1568.0, 2093.0, 2637.0), 0.1)

G = V.ShellGame(V.stage_bg(L.ROOM, 1100, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="hat", cols=("RED", "BLUE", "YELLOW"),
                friend="cammy", friend_s=0.42, twist=bunny_up, twist_word="A BUNNY?!", twist_sfx=twist_sfx, oops=poof_oops,
                oops_word="POOF! EMPTY!", table_cols=((150, 75, 200), (255, 255, 255)), chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("A BUNNY", "?!"), ((255, 255, 255), (240, 100, 160)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_magic_hat_game", (W, H), lufs=-15)
