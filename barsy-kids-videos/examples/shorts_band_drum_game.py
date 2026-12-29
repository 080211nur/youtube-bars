"""GAME Short (9:16, ~29 s): WHERE IS FROGGY? the DRUM game in the music living room of "Papa's Music Band Mix-Up!" (band.py).
3 drums (RED/BLUE/YELLOW) shuffle over Froggy, round 2 FASTER, twist: a tuba pops out ("TOOT?!"),
oops = a fountain of music notes, Pom the Panda watches, loops.
Related video: Papa's Music Band Mix-Up!"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import vgame_kit as V
import band as L

def tuba_up(img, d, x, base, u):
    k = K.ease(min(1, max(0, u / 0.35)))
    L.tuba(d, x, base - 60 - 200 * k, 0.55, -20 + 20 * k)
    return img
def notes_oops(img, d, x, base, u):
    q = min(1.0, u / 0.8)
    for j in range(12):
        a = math.pi * (0.1 + 0.8 * j / 11); r = 60 + 320 * q * (0.6 + 0.4 * (j % 3) / 2)
        L.music_note(d, x + r * math.cos(a), base - 140 - r * math.sin(a) + 300 * q * q, 0.9, L.RC[j % 6], j % 2 == 0, 15 * math.sin(j))
def twist_sfx(mix, st):
    for k in range(3): mix.tone(st + 0.12 * k, [98.0, 130.8, 98.0][k], 0.25, 0.25, "bass")
    mix.chime(st + 0.1, (1568.0, 2093.0, 2637.0), 0.1)

G = V.ShellGame(V.stage_bg(L.ROOM, 1000, 560, 1.0), title=("WHERE IS", "FROGGY?"), kind="bucket", cols=("RED", "BLUE", "YELLOW"),
                friend="pom", friend_s=0.36, twist=tuba_up, twist_word="TOOT?!", twist_sfx=twist_sfx, oops=notes_oops,
                oops_word="MUSIC NOTES!", table_cols=((200, 150, 240), (255, 255, 255)), chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, G.LIFT2 + 0.7, ("TOOT", "?!"), ((255, 255, 255), (150, 75, 200)))
def cover_b(path): return G.cover(path, G.PAPA2 + 0.8, ("WHERE IS", "FROGGY?"), ((255, 255, 255), (60, 185, 80)))
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_band_drum_game", (W, H), lufs=-15)
