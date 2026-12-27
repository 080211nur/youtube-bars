"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game in the balloon field of "Papa's Hot Air Balloon Mix-Up!" (balloon.py).
Round 1 POPPY THE LLAMA (clues LONG NECK! / FLUFFY WOOL! / HUM-HUM!) -> "Hum-hum... FLUFF POWER!",
round 2 GUS THE GIRAFFE, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops.
Related video: Papa's Hot Air Balloon Mix-Up! (Meet Poppy the Llama)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import balloon as L

def poppy_sfx(mix, st): S.poppy_hum_sfx(mix, st, 0.08); S.poppy_fluff_sfx(mix, st + 0.9, 0.22)
def gus_sfx(mix, st): mix.boing(st, 0.4); mix.add(st + 0.2, S.whistle_slide(300, 900, 0.5, 0.08))

ROUNDS = [
    dict(kind="poppy", s=0.5, kw=dict(arm=150, arm_l=-150, fluff=1.0), name="POPPY", sub="the Llama!", col=(200, 30, 120),
         clues=["LONG NECK!", "FLUFFY WOOL!", "HUM-HUM!"], catch="Hum-hum... FLUFF POWER!", sfx=poppy_sfx),
    dict(kind="gus", s=0.5, kw=dict(arm=150, arm_l=-150), name="GUS", sub="the Giraffe!", col=(230, 140, 30),
         clues=["SUPER TALL!", "SPOTS!", "BIG SMILE!"], catch="Hello, friends!", sfx=gus_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(45, 110, 230),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.FIELD, 960, 520, 1.0), ROUNDS, chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (200, 30, 120)))
def cover_b(path): return G.cover(path, 0, ("MEET", "POPPY!"), ((255, 255, 255), (200, 30, 120)), colored=True)
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_poppy_game", (W, H), lufs=-15)
