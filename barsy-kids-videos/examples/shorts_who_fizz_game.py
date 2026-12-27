"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game on the starry hill of "Papa's Stargazing Mix-Up!" (stars.py).
Round 1 FIZZ THE FIREFLY (clues GLOWING TAIL! / CURLY ANTENNAS! / ZIP-ZAP!) -> "Zip, zap... GLOW TIME!",
round 2 OLLIE THE OWL, round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops.
Related video: Papa's Stargazing Mix-Up! (Meet Fizz the Firefly)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import stars as L

def fizz_sfx(mix, st): S.fizz_glow_sfx(mix, st, 0.26)
def ollie_sfx(mix, st): S.ollie_hoot_sfx(mix, st, 0.24, 2)

ROUNDS = [
    dict(kind="fizz", s=0.62, kw=dict(arm=150, arm_l=-150, glow=0.0), name="FIZZ", sub="the Firefly!", col=(75, 150, 20),
         clues=["GLOWING TAIL!", "CURLY ANTENNAS!", "ZIP-ZAP!"], catch="Zip, zap... GLOW TIME!", voice="fizz", sfx=fizz_sfx),
    dict(kind="ollie", s=0.66, kw=dict(arm=150, arm_l=-150), name="OLLIE", sub="the Owl!", col=(150, 95, 55),
         clues=["BIG EYES!", "FLUFFY WINGS!", "HOO-HOO!"], catch="Hoo-hoo! Hello!", voice="ollie", sfx=ollie_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(45, 110, 230),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.HILL, 1000, 520, 1.0), ROUNDS, chords=("G", "C", "D", "G"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (75, 150, 20)))
def cover_b(path): return G.cover(path, 0, ("MEET", "FIZZ!"), ((255, 255, 255), (75, 150, 20)), colored=True)
def thumbnail(path): return cover_b(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_fizz_game", (W, H), lufs=-15)
