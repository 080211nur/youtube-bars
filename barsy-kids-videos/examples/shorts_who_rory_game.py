"""GAME Short (9:16, ~32 s): WHO'S THAT? shadow game in the park of "Papa's Bike Ride Mix-Up!" (bike.py).
Round 1 RORY THE RACCOON (clues: stripy tail / sniff sniff / a mask) -> "Sniff, sniff... FOUND IT!", round 2 OLLIE THE
OWL (big eyes / hoo hoo / feathers), round 3 a giant silly shadow = PAPA ("Ha ha ha!"), subscribe nudge, loops back to
round 1's shadow. Related video: Papa's Bike Ride Mix-Up! (Meet Rory the Raccoon)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import vgame_kit as V
import bike as L

def rory_sfx(mix, st): S.rory_sniff_sfx(mix, st, 0.22, 3, True)
def ollie_sfx(mix, st): S.ollie_hoot_sfx(mix, st, 0.3, 2)

ROUNDS = [
    dict(kind="rory", s=0.95, kw=dict(arm=60, arm_l=-60), name="RORY", sub="the Raccoon!", col=(230, 110, 20),
         clues=["STRIPY TAIL", "SNIFF, SNIFF!", "A MASK!"], catch="Sniff, sniff... FOUND IT!", voice="rory",
         sfx=rory_sfx),
    dict(kind="ollie", s=0.95, kw=dict(arm=120, arm_l=-120), name="OLLIE", sub="the Owl!", col=(150, 95, 55),
         clues=["BIG EYES", "HOO! HOO!", "FEATHERS"], catch="Hoo-hoo-HOORAY!", voice="ollie",
         sfx=ollie_sfx),
    dict(kind="papa", s=1.05, kw=dict(arm=170, arm_l=-170), name="PAPA!", sub="Silly Papa!", col=(40, 140, 80),
         clues=["SO BIG!", "A BOW TIE", "SO SILLY!"], catch="Ha ha ha!", laugh=True),
]
G = V.ShadowGame(V.stage_bg(L.PARK, 900, 540, 1.0), ROUNDS, chords=("C", "F", "G", "C"))
frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
W, H = V.W, V.H

def cover_a(path): return G.cover(path, 0, ("WHO'S", "THAT?!"), ((255, 255, 255), (230, 110, 20)))
def cover_b(path): return G.cover(path, 0, ("MEET", "RORY!"), ((255, 255, 255), (230, 110, 20)), colored=True)
def thumbnail(path): return cover_a(path.replace("thumbnail_", "cover_"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_who_rory_game", (W, H), lufs=-15)
