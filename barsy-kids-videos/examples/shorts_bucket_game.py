"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the BUCKET game on the beach of "Papa's Beach Day Mix-Up!" (beach.py).
3 sand buckets RED/BLUE/YELLOW shuffle over Froggy, round 2 FASTER, twist: ZIGGY THE ZEBRA zooms up out of a bucket
("ZIGGY?!"), oops = a pink seashell, Froggy ends on Papa's head, loops. Related video: Papa's Beach Day Mix-Up! (Meet Ziggy)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import beach as L

def ziggy_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    Lz = V.layer_of("ziggy", 0.5, 3.0 + u, laugh=u > 0.4, arm=160, arm_l=-160, zoom=1.0 if u < 0.4 else 0.0)
    V.paste(img, Lz, x, base + 300 * (1 - k), 8)
    return img
def seashell(img, d, x, base, u): L.shell(d, x, base - 40, 1.6)
def twist_sfx(mix, st): S.ziggy_zoom_sfx(mix, st, 0.22, 0.7)

G = V.ShellGame(V.stage_bg(L.BEACH, 960, 540, 1.0), title=("WHERE IS", "FROGGY?"), kind="bucket", cols=("RED", "BLUE", "YELLOW"),
                friend=None, twist=ziggy_up, twist_word="ZIGGY?!", twist_sfx=twist_sfx, oops=seashell, oops_word="OOPS! A SHELL!",
                table_cols=((240, 205, 140), (255, 235, 190)), chords=("F", "C", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("ZIGGY", "?!"), ((255, 255, 255), (95, 165, 20)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_bucket_game", (W, H), lufs=-15)
