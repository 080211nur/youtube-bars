"""GAME Short (9:16, ~29 s): HOW MANY SPINS? Papa spins in the night living room of "Papa's Pajama Party Mix-Up!" (pajama.py).
Guess 3/5/8, count along, SUPER FAST round, FLUMP + dizzy, Oscar the Otter watches, loops.
Related video: Papa's Pajama Party Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import pajama as L

G = V.SpinCount(V.stage_bg(L.NIGHT, 960, 560, 1.0), n1=5, n2=8, friend="oscar", friend_s=0.36, chords=("C", "Dm", "G", "C"),
                title=("HOW MANY", "SPINS?"), ice=False)
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.FALL + 0.9, ("DIZZY", "PAPA!"), ((255, 255, 255), (150, 75, 200)))
def cover_b(path): return G.cover(path, 3.5, ("HOW MANY", "SPINS?"), ((255, 255, 255), (255, 200, 60)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_pillow_spin_game", (W, H), lufs=-15)
