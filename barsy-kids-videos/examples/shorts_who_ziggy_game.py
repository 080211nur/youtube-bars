"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game in the playroom of "Papa's Toy Clean-Up Mix-Up!" (toys.py).
Round 1 ZIGGY THE ZEBRA (clues STRIPES! / ZIG-ZAG! / SO FAST!) -> "Zig-zag... ZOOM!", round 2 RORY THE RACCOON,
round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops. Related video: Papa's Toy Clean-Up Mix-Up!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import toys as L

def ziggy_sfx(mix, st): S.ziggy_zoom_sfx(mix, st, 0.22, 0.7)
def rory_sfx(mix, st): S.rory_sniff_sfx(mix, st, 0.22, 3, True)

ROUNDS = [
    dict(kind="ziggy", s=0.95, kw=dict(arm=60, arm_l=-60), name="ZIGGY", sub="the Zebra!", col=(95, 165, 20),
         clues=["STRIPES!", "ZIG-ZAG!", "SO FAST!"], catch="Zig-zag... ZOOM!", voice="ziggy", sfx=ziggy_sfx),
    dict(kind="rory", s=0.95, kw=dict(arm=120, arm_l=-120), name="RORY", sub="the Raccoon!", col=(230, 110, 20),
         clues=["STRIPY TAIL", "SNIFF, SNIFF!", "A MASK!"], catch="Sniff, sniff... FOUND IT!", voice="rory", sfx=rory_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(40, 140, 80),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.ROOM, 1000, 540, 1.0), ROUNDS, chords=("F", "C", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (95, 165, 20)))
def cover_b(path): return G.cover(path, 0, ("MEET", "ZIGGY!"), ((255, 255, 255), (95, 165, 20)), colored=True)
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_ziggy_game", (W, H), lufs=-15)
