"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the PRESENT game in the holiday living room of "Papa's Present Wrapping
Mix-Up!" (presents.py). 3 gift boxes (RED/BLUE/YELLOW) shuffle over Froggy, round 2 FASTER, twist: DEX THE DINO pops out
of a present ("DEX?!", tiny roar), oops = a big bow, Froggy ends on Papa's head, loops.
Related video: Papa's Present Wrapping Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import presents as L

def dex_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    Ld = V.layer_of("dex", 0.62, 3.0 + u, laugh=u > 0.6, arm=160, arm_l=-160, roar=1.0 if u < 0.6 else 0.0)
    V.paste(img, Ld, x, base + 300 * (1 - k), 8)
    return img
def bow_oops(img, d, x, base, u): L.bow(d, x, base - 70, 2.4, (240, 100, 160))
def twist_sfx(mix, st): S.dex_rawr_sfx(mix, st, 0.26, 1)

G = V.ShellGame(V.stage_bg(L.ROOM, 1130, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="box", cols=("RED", "BLUE", "YELLOW"),
                friend=None, twist=dex_up, twist_word="DEX?!", twist_sfx=twist_sfx, oops=bow_oops, oops_word="OOPS! A BOW!",
                table_cols=((200, 140, 95), (220, 160, 110)), chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("DEX", "?!"), ((255, 255, 255), (25, 160, 110)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_present_game", (W, H), lufs=-15)
