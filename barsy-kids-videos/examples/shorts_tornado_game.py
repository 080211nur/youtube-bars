"""GAME Short (9:16, ~29 s): HOW MANY SPINS? Papa's TORNADO spin at the bowling alley of "Papa's Bowling Mix-Up!"
(bowling.py). Guess 3/5/8, count along, SUPER FAST round, FLUMP + dizzy, Ziggy watches, loops.
Related video: Papa's Bowling Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import bowling as L

G = V.SpinCount(V.stage_bg(L.ALLEY, 960, 620, 1.0), n1=5, n2=8, friend="ziggy", friend_s=0.5, chords=("F", "C", "G", "C"),
                title=("HOW MANY", "SPINS?"), ice=False)
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.FALL + 0.9, ("TORNADO", "PAPA!"), ((255, 255, 255), (255, 140, 40)))
def cover_b(path): return G.cover(path, 1.1, ("HOW MANY", "SPINS?"), ((255, 255, 255), (150, 75, 200)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_tornado_game", (W, H), lufs=-15)
