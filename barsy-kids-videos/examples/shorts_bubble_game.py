"""GAME Short (9:16, ~25 s): WHERE IS FROGGY? Bubble game — 3 bubble mountains with RED / BLUE / YELLOW rubber ducks
on top in the bathroom of "Papa's Bubble Bath Mix-Up!" (bath.py). Round 1 fair (Papa lifts the wrong one: OOPS, only a
sponge), round 2 FASTER: Froggy sneaks onto Papa's head, Rory the Raccoon pops out of the bubbles "FOUND IT!",
"On PAPA'S head!", subscribe nudge, loops to frame 0. Related video: Papa's Bubble Bath Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import bath as L
B = K.B; OUTL = B.OUTL

def rory_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    Lr = V.layer_of("rory", 0.5, 3.0 + u, laugh=u > 0.4, arm=160, arm_l=-160)
    V.paste(img, Lr, x, base + 300 * (1 - k), 8)
    return img
def sponge(img, d, x, base, u):
    d.rounded_rectangle([x - 70, base - 80, x + 70, base], radius=18, fill=(255, 215, 80), outline=OUTL, width=6)
    for k in range(6): d.ellipse([x - 50 + 20 * k, base - 60 + 14 * (k % 2), x - 38 + 20 * k, base - 48 + 14 * (k % 2)], fill=(225, 175, 40))
def twist_sfx(mix, st): S.rory_sniff_sfx(mix, st, 0.2, 3, True)

G = V.ShellGame(V.stage_bg(L.BATH, 1100, 520, 1.0), title=("WHERE IS", "FROGGY?"), kind="foam", cols=("RED", "BLUE", "YELLOW"),
                friend=None, twist=rory_up, twist_word="RORY?!", twist_sfx=twist_sfx, oops=sponge, oops_word="OOPS! A SPONGE!",
                table_cols=((90, 175, 230), (225, 245, 255)), chords=("C", "Am", "F", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def cover_b(path): return G.cover(path, G.LIFT2 + 0.7, ("RORY", "?!"), ((255, 255, 255), (232, 52, 52)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_bubble_game", (W, H), lufs=-15)
