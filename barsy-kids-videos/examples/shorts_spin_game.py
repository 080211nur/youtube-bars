"""GAME Short (9:16, ~30 s): HOW MANY SPINS? on the ice rink of "Papa's Ice Skating Mix-Up!" (skating.py). Papa spins 5
times -> guess 3 / 5 / 8 -> count along slowly (big numbers, rising notes) -> FIVE! Then SUPER FAST: 8 spins -> FLUMP,
dizzy stars -> guess 6 / 8 / 10 -> count fast -> EIGHT! Ollie the Owl watches. Subscribe nudge, loops.
Related video: Papa's Ice Skating Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import skating as L

G = V.SpinCount(V.stage_bg(L.RINK, 960, 600, 1.0), n1=5, n2=8, friend="ollie", friend_s=0.5, chords=("C", "G", "F", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 1.1, ("HOW MANY", "SPINS?"), ((255, 255, 255), (150, 75, 200)))
def cover_b(path): return G.cover(path, G.FALL + 0.9, ("DIZZY", "PAPA!"), ((255, 255, 255), (255, 140, 40)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_spin_game", (W, H), lufs=-15)
