"""GAME Short (9:16, ~29 s): HOW MANY SPINS? Papa spins in the movie theater lobby of "Papa's Movie Theater Mix-Up!"
(movie.py). Guess 3/5/8, count along, SUPER FAST round, FLUMP + dizzy, Cammy the Chameleon watches, loops.
Related video: Papa's Movie Theater Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import movie as L

G = V.SpinCount(V.stage_bg(L.LOBBY, 900, 560, 1.0), n1=5, n2=8, friend="cammy", friend_s=0.44, chords=("C", "F", "G", "C"),
                title=("HOW MANY", "SPINS?"), ice=False)
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.FALL + 0.9, ("DIZZY", "PAPA!"), ((255, 255, 255), (240, 100, 160)))
def cover_b(path): return G.cover(path, 1.1, ("HOW MANY", "SPINS?"), ((255, 255, 255), (255, 200, 60)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_movie_spin_game", (W, H), lufs=-15)
