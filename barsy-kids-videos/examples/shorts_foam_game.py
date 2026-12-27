"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the FOAM game on the driveway of "Papa's Car Wash Mix-Up!" (carwash.py).
3 foam mountains with RED/BLUE/YELLOW rubber ducks shuffle over Froggy, round 2 FASTER, twist: TULA THE OCTOPUS pops out
of the foam ("TULA?!", bloop-bloop), oops = a yellow sponge, Froggy ends on Papa's head, loops.
Related video: Papa's Car Wash Mix-Up! (Meet Tula the Octopus)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import carwash as L

def tula_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    Lt = V.layer_of("tula", 0.5, 3.0 + u, laugh=u > 0.4, arm=160, arm_l=-160, hug=1.0 if u > 0.6 else 0.0, wiggle=1.0)
    V.paste(img, Lt, x, base + 300 * (1 - k), 8)
    return img
def sponge_oops(img, d, x, base, u): L.sponge(d, x, base - 50, 1.4, (255, 205, 60), 0.2)
def twist_sfx(mix, st): S.tula_bloop_sfx(mix, st, 0.24, 3)

G = V.ShellGame(V.stage_bg(L.DRIVE, 900, 600, 1.0), title=("WHERE IS", "FROGGY?"), kind="foam", cols=("RED", "BLUE", "YELLOW"),
                friend=None, twist=tula_up, twist_word="TULA?!", twist_sfx=twist_sfx, oops=sponge_oops, oops_word="OOPS! A SPONGE!",
                table_cols=((110, 195, 85), (140, 215, 105)), chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("TULA", "?!"), ((255, 255, 255), (20, 140, 155)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_foam_game", (W, H), lufs=-15)
