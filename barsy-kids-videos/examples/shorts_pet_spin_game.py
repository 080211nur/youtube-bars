"""GAME Short (9:16, ~29 s): HOW MANY SPINS? Papa spins in the pet shop of "Papa's Pet Shop Mix-Up!" (petshop.py).
Guess 3/5/8, count along, SUPER FAST round, FLUMP + dizzy, Pom the Panda watches, loops.
Related video: Papa's Pet Shop Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import petshop as L

def _bg():
    img = L.SHOP.copy(); d = L.ImageDraw.Draw(img)
    d.rectangle([680, 20, 1240, 160], fill=(205, 240, 238))
    for xx in range(700, 1240, 120): L.paw(d, xx, 120, 0.8)
    return img
G = V.SpinCount(V.stage_bg(_bg(), 960, 560, 1.0), n1=5, n2=8, friend="pom", friend_s=0.36, chords=("D", "G", "A", "D"),
                title=("HOW MANY", "SPINS?"), ice=False)
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.FALL + 0.9, ("DIZZY", "PAPA!"), ((255, 255, 255), (45, 110, 230)))
def cover_b(path): return G.cover(path, 3.5, ("HOW MANY", "SPINS?"), ((255, 255, 255), (0, 170, 160)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_pet_spin_game", (W, H), lufs=-15)
