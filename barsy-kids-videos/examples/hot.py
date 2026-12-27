"""Too Hot! Papa's Splash Day (Meet Pip the Penguin) — 16:9 STORY cartoon, ~8.1 min. Debut of PIP THE PENGUIN
(new friend 2026-12-11). Backyard on a very hot summer day.
Story: SO hot (thermometer goes red, Froggy flops) -> SONG 1 "Hot, Hot, Sunny Day" (original, fan / wipe / flap) ->
PLAN: fill the kiddie pool! -> TRY 1 the hose (nothing... Papa looks in -> SPLOOSH in the face) -> TRY 2 the hose goes wild
like a snake and ties Papa up -> TRY 3 blow up the duck floaty (cheeks huge, it escapes PFFFT around the yard, BONK) ->
call & response "Can you say SPLASH?" -> sub BONK -> FROGGY'S TURN (watering can, "Where is Froggy?", bucket hat) ->
TRY 4 the sprinkler only sprays Papa -> TRY 5 count the water balloons 1-5 -> all land on Papa -> sad, the pool is still
empty -> WHO'S THAT?! (something slides across the yard on its belly; guess the shadow) -> PIP THE PENGUIN "SLIDE TIME!
WHEEE!" -> ice pops (Papa's melts onto his head) -> belly-slide lesson -> SONG 2 "Slide Time!" (original) -> build a WATER
SLIDE (Froggy holds the hose, the pool fills!) -> TWIST: Papa's belly slide is TOO fast, he bounces off the pool and slides out
of the yard -> CHASE down the street (sprinklers, puddle, mailbox, garden gnome hat) -> QUIZ "Where will Papa stop?" -> he
comes back around the block, hits the ramp and flies into the pool: SPLASH! -> dance party (reprise) -> subscribe outro.
Hook (first 5 s): close-up of Papa flying into the pool, SPLASH!! -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE

W, H = 1920, 1080
FL = 950
PX, PS = 820, 0.74
BX, KS = 440, 0.62
FX, FS = 1130, 0.5
IX, IS = 1110, 0.5            # Pip
PLX, PLY, PRX, PRY = 1560, 875, 320, 70     # kiddie pool: rim centre / radii
TAP = (232, 760)
WATER = (80, 175, 245)

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Hot, hot, sun ~ny day!", "C5 C5 A5 G5 E5", "1 1 1 .5 2.5"),
    mel("Fan your face and say PHEW!", "D5 E5 F5 E5 D5 G5", ".5 .5 1 .5 .5 3"),
    mel("Wipe your head, it's ve ~ry hot!", "E5 F5 G5 A5 G5 F5 E5", "1 .5 1.5 .5 .5 .5 3"),
    mel("Hot, hot, sun ~ny day!", "G5 G5 E5 D5 C5", "1 1 1 .5 2.5"),
    mel("Hot, hot, sun ~ny day!", "C5 C5 A5 G5 E5", "1 1 1 .5 2.5"),
    mel("Flap your arms and say WHOO!", "D5 E5 F5 E5 D5 A5", ".5 .5 1 .5 .5 3"),
    mel("We need wa ~ter, lots and lots!", "E5 F5 G5 A5 C6 A5 G5", "1 .5 1.5 .5 .5 .5 3"),
    mel("Hot, hot, sun ~ny day!", "G5 G5 E5 D5 C5", "1 1 1 .5 2.5"),
]
SONG2 = [
    mel("Slide time! Slide time!", "G5 E5 G5 C6", "1 1 1 3"),
    mel("Lie on your tum ~my, put your arms back!", "E5 E5 F5 G5 G5 A5 G5 F5 E5", ".5 .5 .5 1 .5 .5 .5 .5 2"),
    mel("Rea ~dy, stea ~dy, GO!", "D5 E5 F5 G5 C6", "1 1 1 1 3"),
    mel("Wheee! Honk, honk!", "C6 G5 G5", "3 1 2"),
    mel("Slide time! Slide time!", "G5 E5 G5 C6", "1 1 1 3"),
    mel("Flap your flip ~pers, wig ~gle your tail!", "E5 E5 F5 G5 A5 G5 F5 E5", ".5 .5 .5 1 .5 .5 .5 2.5"),
    mel("Rea ~dy, stea ~dy, GO!", "D5 E5 F5 G5 C6", "1 1 1 1 3"),
    mel("Wheee! Honk, honk!", "C6 G5 G5", "3 1 2"),
]
SONG3 = [   # reprise, same tune as song 1, party words
    mel("Cool, cool, splash ~y day!", "C5 C5 A5 G5 E5", "1 1 1 .5 2.5"),
    mel("Slide on your bel ~ly, WHEE!", "D5 E5 F5 E5 D5 G5", ".5 .5 1 .5 .5 3"),
    mel("Jump in the wa ~ter, SPLASH, SPLASH!", "E5 F5 G5 A5 G5 F5 E5", "1 .5 1.5 .5 .5 .5 3"),
    mel("Cool, cool, splash ~y day!", "G5 G5 E5 D5 C5", "1 1 1 .5 2.5"),
    mel("Cool, cool, splash ~y day!", "C5 C5 A5 G5 E5", "1 1 1 .5 2.5"),
    mel("Flap like Pip and say HONK!", "D5 E5 F5 E5 D5 A5", ".5 .5 1 .5 .5 3"),
    mel("Pa ~pa's wet from head to toe!", "E5 F5 G5 A5 C6 A5 G5", "1 .5 1.5 .5 .5 .5 3"),
    mel("Cool, cool, splash ~y day!", "G5 G5 E5 D5 C5", "1 1 1 .5 2.5"),
]
BPM1, BPM2, BPM3 = 124, 144, 132
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("song1", slen(SONG1, BPM1) + 2.0), ("plan", 12.0),
         ("try1", 22.0), ("try2", 22.0), ("try3", 22.0), ("callresp", 14.0), ("bonk", 3.4), ("froggy", 20.0),
         ("try4", 22.0), ("try5", 24.0), ("sad", 9.0), ("meet", 34.0), ("icepop", 16.0), ("lesson", 22.0),
         ("song2", slen(SONG2, BPM2) + 2.5), ("build", 18.0), ("twist", 16.0), ("chase", 44.0), ("quiz", 15.0),
         ("land", 24.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
HOOK_BEAT, HOOK_U = "land", 4.0
LAND_T = 4.45                 # u in "land" when Papa hits the water

DLG = [
    ("open", 1.6, "kid", "Phew! It's SO hot!"), ("open", 4.6, "papa", "Hot, hot, HOT!"), ("open", 7.6, "frog", "Ribbit... too hot..."),
    ("plan", 0.8, "papa", "I know! Let's fill the pool!"), ("plan", 4.4, "kid", "Yay! A pool party!"), ("plan", 7.8, "papa", "Easy! I'm a water expert!"),
    ("try1", 0.6, "papa", "Turn on the water!"), ("try1", 4.0, "papa", "Hmm... no water?"), ("try1", 11.4, "kid", "Papa, you're all wet!"),
    ("try1", 14.6, "papa", "That was... refreshing!"),
    ("try2", 0.6, "papa", "Now hold it tight!"), ("try2", 5.6, "kid", "It's a water snake!"), ("try2", 14.6, "papa", "Help! I'm a present!"),
    ("try3", 0.6, "papa", "Let's blow up the duck!"), ("try3", 9.6, "kid", "Bigger! Bigger!"), ("try3", 16.4, "papa", "Bad duck!"),
    ("callresp", 0.6, "kid", "Can you say SPLASH?"), ("callresp", 8.6, "kid", "Louder! SPLASH!"),
    ("froggy", 0.9, "frog", "Ribbit! My turn!"), ("froggy", 6.6, "star", "Where is Froggy?"), ("froggy", 15.6, "papa", "Nice hat, huh?"),
    ("try4", 0.6, "papa", "The sprinkler! Cool for everyone!"), ("try4", 8.6, "papa", "Why only ME?!"), ("try4", 16.0, "kid", "Run, Papa, run!"),
    ("try5", 0.6, "star", "Water balloons! Let's count!"), ("try5", 13.4, "papa", "Catch them? Easy!"), ("try5", 19.6, "papa", "Not so easy..."),
    ("sad", 1.4, "kid", "The pool is still empty..."), ("sad", 5.0, "papa", "And I'm still HOT!"),
    ("meet", 1.8, "papa", "What was THAT?!"), ("meet", 6.4, "kid", "Is it a bowling ball?"), ("meet", 8.6, "papa", "Is it a bird?"),
    ("meet", 10.4, "frog", "Ribbit?"), ("meet", 13.4, "pip", "Hi! I'm Pip! SLIDE TIME! WHEEE!"), ("meet", 21.0, "kid", "Wow! You slide so fast!"),
    ("meet", 24.4, "pip", "I LOVE cold things!"), ("meet", 28.0, "pip", "Who wants an ice pop?"), ("meet", 30.6, "all", "ME!"),
    ("icepop", 2.0, "kid", "Mmm! So cold!"), ("icepop", 6.6, "papa", "Uh-oh... it's melting!"), ("icepop", 11.4, "pip", "An ice pop hat!"),
    ("lesson", 0.6, "pip", "Let's belly slide!"), ("lesson", 3.4, "pip", "Lie on your tummy... arms back!"), ("lesson", 11.4, "kid", "I'm rolling, not sliding!"),
    ("lesson", 17.0, "pip", "We need a WATER slide!"),
    ("build", 0.6, "pip", "Roll out the slide!"), ("build", 5.2, "kid", "Froggy, hold the hose!"), ("build", 10.6, "kid", "The pool is full!"),
    ("twist", 0.6, "papa", "My turn! SLIDE TIME!"), ("twist", 6.2, "papa", "Too fast! TOO FAST!"), ("twist", 11.2, "kid", "Papa! Come back!"),
    ("chase", 4.4, "pip", "Flap to steer, Papa!"), ("chase", 13.6, "papa", "Excuse me, Mr. Mailbox!"), ("chase", 22.0, "kid", "A gnome hat!"),
    ("chase", 31.0, "papa", "Where am I going?!"), ("chase", 38.0, "pip", "He's going around the block!"),
    ("land", 1.0, "kid", "He's back!"), ("land", 8.6, "papa", "Ahhh... COOL!"), ("land", 12.6, "pip", "Best slide EVER!"),
    ("land", 19.0, "papa", "Pool party!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def phew(seed=4): return K.word([(0, "e"), (0.3, "u"), (1, "u")], [(0, 300), (1, 220)], 0.5, 0.45, seed)
def water_run(dur=2.0, amp=0.3, seed=5):
    rs = np.random.RandomState(seed); n = int(dur * K.SR); tt = np.arange(n) / K.SR
    nz = np.convolve(rs.randn(n), np.ones(6) / 6, mode="same")
    return amp * nz * np.clip(tt / 0.1, 0, 1) * np.clip((dur - tt) / 0.2, 0, 1) * (0.8 + 0.2 * np.sin(tt * 31))
def pffft(dur=2.0, amp=0.4, seed=6):
    rs = np.random.RandomState(seed); n = int(dur * K.SR); tt = np.arange(n) / K.SR
    f = 180 + 120 * np.sin(tt * 9) + 60 * np.sin(tt * 23)
    return amp * (0.6 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / K.SR)) * 0.3 + 0.4 * rs.randn(n) * 0.3) * np.clip((dur - tt) / 0.3, 0, 1)
def lick(amp=0.3):
    tt = np.arange(int(0.12 * K.SR)) / K.SR; return amp * np.sin(2 * np.pi * (900 - 2000 * tt) * tt) * np.sin(np.pi * tt / 0.12)
def honk2(st, mix, amp=0.4):
    mix.add(st, S.honk(420, 0.18, amp)); mix.add(st + 0.24, S.honk(420, 0.22, amp))

def build_audio(path):
    mix = B.Mixer(TOTAL); T = TL.start
    hm = B.Mixer(3.3); A[HOOK_BEAT](hm, -HOOK_U); ST.dialogue_audio(hm, TL, DLG, only=HOOK_BEAT, shift=-TL[HOOK_BEAT] - HOOK_U)
    S.hit(hm, 0.0, 0.9); hm.add(0.0, S.whoosh(0.5, 0.5)); hm.add(0.42, S.splash(1.4, 1.0)); hm.thud(0.45, 0.9); hm.add(0.7, whoa(), 1.0, mouth="papa")
    seg = hm.out[:int(3.3 * K.SR)].copy(); seg[-int(0.25 * K.SR):] *= np.linspace(1, 0, int(0.25 * K.SR)); mix.add(0.0, seg)
    for ch, e in hm.mouth.items():
        env = mix.mouth.setdefault(ch, np.zeros(int(TOTAL * 30) + 10)); env[:len(e)] = np.maximum(env[:len(e)], e[:len(env)])
    ST.hook_sfx(mix)
    for n in TL.names:
        if n != "hook" and n in A: A[n](mix, T[n])
    ST.dialogue_audio(mix, TL, DLG)
    return mix.save(path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.35, 100); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.add(T + 2.0, phew(), 0.8, mouth="kid"); mix.add(T + 9.0, S.whistle_slide(1200, 300, 0.9, 0.15)); mix.thud(T + 9.9, 0.4)
    mix.add(T + 6.0, S.whistle_slide(300, 1500, 1.6, 0.1))
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_song1(mix, T): ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"))
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.35, 126); mix.chime(T + 0.9, (783.99, 1046.5), 0.1); mix.add(T + 5.0, B.word_yay(), 1.0, mouth="kid")
    mix.boing(T + 9.0, 0.3)
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 128); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.tone(T + 1.6 + k * 0.25, 300 - k * 30, 0.15, 0.15, "pluck")
    mix.add(T + 3.0, S.squeak(0.3)); mix.tone(T + 6.0, 200, 0.4, 0.15, "bass"); mix.add(T + 7.4, S.whistle_slide(300, 900, 0.5, 0.12))
    mix.add(T + 8.0, water_run(2.2, 0.5)); mix.add(T + 8.0, S.splash(1.0, 0.8)); mix.add(T + 8.3, whoa(), 0.9, mouth="papa")
    mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(T + 17.0, S.squeak(0.2))
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 22, "chase", 0.35, 150); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + 2.0, water_run(9.0, 0.4, 7))
    for k in range(10): mix.add(T + 3.0 + k * 0.6, S.whoosh(0.3, 0.25, seed=k))
    mix.add(T + 6.4, S.splash(0.8, 0.6)); mix.add(T + 9.4, whoa(5), 0.9, mouth="papa")
    for k in range(6): mix.add(T + 11.0 + k * 0.35, S.whistle_slide(400 + 100 * k, 900 + 100 * k, 0.3, 0.1))
    mix.thud(T + 13.6, 0.6); mix.add(T + 16.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 132); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(6): mix.add(T + 2.6 + k * 1.1, S.whoosh(0.7, 0.25, up=True, seed=40 + k)); mix.tone(T + 2.8 + k * 1.1, 300 + 80 * k, 0.4, 0.07, "flute")
    mix.add(T + 10.8, pffft(3.6, 0.45)); mix.add(T + 11.0, S.whistle_slide(1500, 400, 3.0, 0.12))
    mix.thud(T + 14.6, 0.9); mix.boing(T + 14.65, 0.6); mix.add(T + 18.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.38, 128)
    for k, st in enumerate((3.4, 6.0, 11.0)): mix.add(T + st, S.splash(0.8, 0.6, seed=k)); mix.pop(T + st, 0.4); mix.add(T + st + 0.1, B.word_yay() if k == 2 else B.word_wee(), 0.7, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 20, "sneaky", 0.45, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.boing(T + 2.0 + k * 0.5, 0.3)
    mix.pop(T + 4.4, 0.4); mix.add(T + 9.6, water_run(1.4, 0.4)); mix.add(T + 10.0, whoa(6), 0.8, mouth="papa")
    mix.pop(T + 11.8, 0.5); mix.add(T + 12.0, B.word_hey(), 0.9, mouth="frog"); mix.add(T + 13.0, S.splash(0.8, 0.7)); mix.thud(T + 13.1, 0.6)
    mix.add(T + 16.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 22, "chase", 0.35, 156); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(40): mix.tone(T + 3.0 + k * 0.32, 2400, 0.03, 0.05, "pluck")
    mix.add(T + 4.0, water_run(14, 0.35, 9)); mix.add(T + 5.0, whoa(7), 0.8, mouth="papa")
    for k in range(8): mix.thud(T + 11.0 + k * 0.28, 0.15)
    mix.add(T + 18.6, S.splash(1.0, 0.7)); mix.add(T + 19.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try5(mix, T):
    ST.bed(mix, T, T + 24, "happy", 0.35, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.pop(T + 3.0 + k * 1.6, 0.4); mix.tone(T + 3.0 + k * 1.6, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.3, 0.12, "glock")
    mix.add(T + 14.4, S.whoosh(0.6, 0.4)); mix.add(T + 14.6, S.whistle_slide(500, 1500, 0.8))
    for k in range(5): mix.add(T + 16.4 + k * 0.42, S.splash(0.6, 0.6, seed=k)); mix.thud(T + 16.4 + k * 0.42, 0.25)
    mix.add(T + 18.6, whoa(8), 0.9, mouth="papa"); mix.add(T + 21.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_meet(mix, T):
    S.slide_sfx(mix, T + 0.2, 0.25); mix.add(T + 0.9, whoa(8), 0.8, mouth="papa")
    ST.bed(mix, T + 2.6, T + 11.6, "sneaky", 0.5); S.slide_sfx(mix, T + 3.4, 0.18)
    mix.scratch(T + 11.3, 0.3); mix.add(T + 11.6, S.whistle_slide(1800, 600, 0.5)); mix.thud(T + 12.1, 0.5)
    mix.chime(T + 12.4, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12); mix.add(T + 12.6, B.word_wow(), 0.8, mouth="kid")
    ST.bed(mix, T + 12.4, T + 34, "happy", 0.38, 132); S.slide_sfx(mix, T + 16.6); honk2(T + 19.8, mix, 0.35)
    mix.add(T + 31.2, B.word_yay(), 1.0, mouth="kid")
@a
def A_icepop(mix, T):
    ST.bed(mix, T, T + 16, "calm", 0.35, 104); mix.pop(T + 0.6, 0.4); mix.chime(T + 0.8, (1046.5, 1318.5), 0.08)
    for k in range(6): mix.add(T + 2.0 + k * 0.5, lick(0.2))
    for k in range(6): mix.tone(T + 7.0 + k * 0.4, 1200 - 80 * k, 0.08, 0.08, "pluck")
    mix.add(T + 9.4, S.whistle_slide(1300, 300, 0.7)); mix.add(T + 10.1, S.splat(0.6)); mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 124); S.banner_sfx(mix, T + 0.1, 0.5); S.slide_sfx(mix, T + 6.4)
    for k in range(4): mix.thud(T + 9.4 + k * 0.35, 0.2)
    mix.add(T + 13.0, B.word_wee(), 0.8, mouth="frog"); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.chime(T + 17.0, (783.99, 1046.5, 1318.5), 0.1)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["pip", "kid", "all", "all"] * 2, chords=("C", "G", "F", "C"))
    for L in L2:
        if L["li"] in (3, 7): S.slide_sfx(mix, L["t0"] - 0.05, 0.12)
@a
def A_build(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.38, 136); mix.add(T + 1.0, S.whoosh(1.4, 0.3, seed=3))
    mix.add(T + 5.6, water_run(5.5, 0.45, 11)); mix.riser(T + 6.0, 4.0, 0.1); mix.chime(T + 10.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    mix.add(T + 10.8, B.word_yay(), 1.0, mouth="kid"); S.slide_sfx(mix, T + 12.6); mix.add(T + 13.6, S.splash(1.0, 0.8)); S.slide_sfx(mix, T + 15.0, 0.15); mix.add(T + 16.0, S.splash(0.8, 0.6, seed=4))
@a
def A_twist(mix, T):
    mix.scratch(T - 0.1, 0.3); ST.bed(mix, T, T + 3.0, "sneaky", 0.4, 140)
    for k in range(6): mix.thud(T + 1.4 + k * 0.25, 0.25)
    mix.add(T + 3.0, S.whistle_slide(1500, 400, 0.6, 0.2)); mix.thud(T + 3.0, 0.6); mix.add(T + 3.1, S.splash(0.6, 0.5))
    mix.add(T + 3.3, S.whoosh(2.0, 0.5)); mix.add(T + 4.6, S.whistle_slide(400, 2200, 1.5, 0.14)); mix.boing(T + 5.4, 0.7); mix.add(T + 5.6, whoa(9), 1.0, mouth="papa")
    ST.bed(mix, T + 6.0, T + 16, "chase", 0.38)
    for k in range(10): mix.thud(T + 11.0 + k * 0.2, 0.12)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 44, "chase", 0.42)
    for st in (3.0, 9.0, 19.0, 33.0): mix.add(T + st, water_run(2.0, 0.35, int(st))); mix.add(T + st + 0.2, S.splash(0.6, 0.4, seed=int(st)))
    S.slide_sfx(mix, T + 4.0, 0.15); mix.tone(T + 13.0, 1300, 0.3, 0.15, "bell"); mix.thud(T + 13.2, 0.5); mix.boing(T + 13.25, 0.5)
    mix.add(T + 21.0, S.whistle_slide(1300, 500, 0.7)); mix.pop(T + 21.6, 0.5); mix.add(T + 22.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + 27.0, S.splash(1.2, 0.7, seed=9)); mix.add(T + 27.2, whoa(10), 0.8, mouth="papa"); mix.riser(T + 40.0, 3.5, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + 2.6, "chase", 0.4); mix.add(T + 1.6, S.whoosh(1.0, 0.4)); mix.add(T + 3.0, S.whistle_slide(400, 1600, 1.3, 0.2)); mix.boing(T + 3.3, 0.7)
    mix.add(T + LAND_T - 0.02, S.splash(1.6, 1.0, seed=7)); mix.thud(T + LAND_T, 0.9); mix.kick(T + LAND_T, 0.5)
    ST.bed(mix, T + 6.0, T + 24, "happy", 0.38, 132); mix.chime(T + 7.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(T + 7.2, B.word_yay(), 1.0, mouth="kid")
    mix.add(T + 10.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.slide_sfx(mix, T + 14.6); mix.add(T + 15.6, S.splash(0.9, 0.6, seed=2)); honk2(T + 17.0, mix, 0.35)
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.slide_sfx(mix, e + 3.0); mix.add(e + 4.0, S.splash(0.8, 0.5)); mix.add(e + 5.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.slide_sfx(mix, T + 9.0); honk2(T + 10.0, mix, 0.3)

MOUTH = {}

# ---------------- props ----------------
def sun_hot(d, x, y, t, k=1.0):
    """big hot sun with sunglasses; k scales the heat waves."""
    for j in range(16):
        a = j * math.pi / 8 + t * 0.4; r0 = 95; r1 = 135 + 18 * math.sin(t * 6 + j) * k
        d.line([(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a), y + r1 * math.sin(a))], fill=(255, 150, 40), width=12)
    d.ellipse([x - 92, y - 92, x + 92, y + 92], fill=(255, 205, 50), outline=(240, 140, 30), width=6)
    for sx in (-1, 1): d.rounded_rectangle([x + sx * 38 - 34, y - 32, x + sx * 38 + 34, y + 8], radius=14, fill=(40, 40, 60))
    d.line([(x - 6, y - 20), (x + 6, y - 20)], fill=(40, 40, 60), width=8)
    d.arc([x - 36, y + 10, x + 36, y + 52], 20, 160, fill=OUTL, width=6)

def thermometer(d, x, y, k):
    d.rounded_rectangle([x - 18, y - 160, x + 18, y + 10], radius=18, fill=(255, 255, 255), outline=OUTL, width=5)
    d.ellipse([x - 30, y - 10, x + 30, y + 50], fill=(232, 52, 52), outline=OUTL, width=5)
    top = y - 20 - 130 * clamp(k); d.rectangle([x - 8, top, x + 8, y + 10], fill=(232, 52, 52))
    for j in range(5): d.line([(x + 18, y - 30 - j * 26), (x + 30, y - 30 - j * 26)], fill=OUTL, width=3)

def hose_path(d, pts, w=22):
    d.line(pts, fill=OUTL, width=w + 10, joint="curve"); d.line(pts, fill=(70, 175, 70), width=w, joint="curve")
    for p in pts[::4]: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=(130, 215, 120))

def nozzle(d, x, y, ang, s=1.0):
    c, sn = math.cos(ang), math.sin(ang)
    P = [(x - sn * 16 * s, y + c * 16 * s), (x + sn * 16 * s, y - c * 16 * s), (x + c * 60 * s + sn * 12 * s, y + sn * 60 * s - c * 12 * s), (x + c * 60 * s - sn * 12 * s, y + sn * 60 * s + c * 12 * s)]
    d.polygon(P, fill=(255, 200, 40), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=4)
    return x + c * 60 * s, y + sn * 60 * s

def spray(d, x, y, ang, t, L=420, spread=0.25, n=22, seed=1, grav=1.0):
    """a fan of water from (x, y) in direction ang (radians)."""
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * 2.2 + i / n) % 1; a = ang + rnd.uniform(-spread, spread); r = L * ph
        px = x + math.cos(a) * r; py = y + math.sin(a) * r + 260 * grav * ph * ph
        rr = 9 + 8 * (1 - ph); d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(120, 195, 255), outline=(60, 130, 210), width=2)

def wet(d, x, y, t, n=6, r=120):
    rnd = random.Random(3)
    for i in range(n):
        px = x + rnd.uniform(-r, r); py = y + rnd.uniform(-r * 0.6, r * 0.8) + 60 * ((t * 1.3 + i * 0.37) % 1)
        d.ellipse([px - 8, py - 13, px + 8, py + 9], fill=(120, 200, 255), outline=OUTL, width=2)

def pool(d, fill=0.0, wave=0.0, t=0.0):
    x, y, rx, ry = PLX, PLY, PRX, PRY
    d.rectangle([x - rx, y, x + rx, FL + 25], fill=(60, 150, 230))
    d.ellipse([x - rx, FL + 25 - ry, x + rx, FL + 25 + ry], fill=(60, 150, 230), outline=OUTL, width=6)
    d.rectangle([x - rx + 3, y, x + rx - 3, FL + 25], fill=(60, 150, 230))
    for k in range(5):
        xx = x - rx + 60 + k * 130; d.arc([xx - 40, FL - 30, xx + 40, FL + 10], 200, 340, fill=(255, 255, 255), width=8)
    d.line([(x - rx, y), (x - rx, FL + 25)], fill=OUTL, width=6); d.line([(x + rx, y), (x + rx, FL + 25)], fill=OUTL, width=6)
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=(195, 230, 255))
    if fill > 0.02:
        fr = 0.88 * min(1, 0.4 + 0.6 * fill); d.ellipse([x - rx * fr, y - ry * fr, x + rx * fr, y + ry * fr], fill=WATER)
        for k in range(3):
            ww = rx * fr * (0.3 + 0.15 * k); yy = y - 10 + k * 18 + 4 * math.sin(t * 3 + k)
            d.arc([x - ww + 30 * math.sin(t + k), yy - 10, x + ww + 30 * math.sin(t + k), yy + 10], 200, 340, fill=(190, 230, 255), width=5)
    d.ellipse([x - rx - 14, y - ry - 14, x + rx + 14, y + ry + 14], outline=OUTL, width=34)
    d.ellipse([x - rx - 14, y - ry - 14, x + rx + 14, y + ry + 14], outline=(255, 90, 90), width=22)
    for k in range(8):
        a = k * math.pi / 4; px, py = x + (rx + 14) * math.cos(a), y + (ry + 14) * math.sin(a)
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=(255, 255, 255))

def pool_front(d):
    """front wall + front half of the rim (drawn OVER someone sitting in the pool)."""
    x, y, rx, ry = PLX, PLY, PRX, PRY
    d.rectangle([x - rx, y + 4, x + rx, FL + 25], fill=(60, 150, 230))
    d.chord([x - rx, FL + 25 - ry, x + rx, FL + 25 + ry], 0, 180, fill=(60, 150, 230), outline=OUTL, width=6)
    for k in range(5):
        xx = x - rx + 60 + k * 130; d.arc([xx - 40, FL - 30, xx + 40, FL + 10], 200, 340, fill=(255, 255, 255), width=8)
    d.line([(x - rx, y), (x - rx, FL + 25)], fill=OUTL, width=6); d.line([(x + rx, y), (x + rx, FL + 25)], fill=OUTL, width=6)
    d.arc([x - rx - 14, y - ry - 14, x + rx + 14, y + ry + 14], 0, 180, fill=OUTL, width=34)
    d.arc([x - rx - 14, y - ry - 14, x + rx + 14, y + ry + 14], 0, 180, fill=(255, 90, 90), width=22)
    for k in range(5):
        a = k * math.pi / 4; px, py = x + (rx + 14) * math.cos(a), y + (ry + 14) * math.sin(a)
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=(255, 255, 255))

def duck_floaty(d, x, y, s=1.0, rot=0.0):
    if s <= 0.05: return
    r = 120 * s
    d.ellipse([x - r, y - r * 0.55, x + r, y + r * 0.55], fill=(255, 215, 60), outline=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - r * 0.5, y - r * 0.25, x + r * 0.5, y + r * 0.25], fill=(160, 210, 255), outline=OUTL, width=max(2, int(4 * s)))
    hx, hy = x + r * 0.85 * math.cos(rot), y - r * 0.55 - 40 * s
    d.ellipse([hx - 45 * s, hy - 45 * s, hx + 45 * s, hy + 45 * s], fill=(255, 215, 60), outline=OUTL, width=max(3, int(5 * s)))
    d.polygon([(hx + 35 * s, hy), (hx + 80 * s, hy + 8 * s), (hx + 35 * s, hy + 20 * s)], fill=(250, 140, 40), outline=OUTL)
    d.ellipse([hx + 4 * s, hy - 20 * s, hx + 22 * s, hy - 2 * s], fill=OUTL)

def bucket(d, x, y, s=1.0, rot=0.0, col=(232, 52, 52)):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    P = [R(-70, -110), R(70, -110), R(50, 0), R(-50, 0)]
    d.polygon(P, fill=col, outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(3, int(6 * s)))
    d.line([R(-70, -110), R(0, -175), R(70, -110)], fill=OUTL, width=max(2, int(5 * s)))
    d.line([R(-64, -90), R(64, -90)], fill=(255, 255, 255), width=max(2, int(8 * s)))

def watering_can(d, x, y, s=1.0, tip=0.0):
    c, sn = math.cos(math.radians(tip)), math.sin(math.radians(tip))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    P = [R(-60, -120), R(60, -120), R(60, 0), R(-60, 0)]
    d.polygon(P, fill=(60, 185, 80), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=6)
    d.line([R(50, -40), R(150, -150)], fill=OUTL, width=int(26 * s)); d.line([R(50, -40), R(150, -150)], fill=(60, 185, 80), width=int(16 * s))
    q = R(160, -160); d.ellipse([q[0] - 22 * s, q[1] - 22 * s, q[0] + 22 * s, q[1] + 22 * s], fill=(60, 185, 80), outline=OUTL, width=5)
    d.arc([R(-50, -200)[0] - 0, R(-50, -200)[1], R(50, -100)[0], R(50, -100)[1] + 20], 180, 360, fill=OUTL, width=10) if tip == 0 else None
    return q

def sprinkler(d, x, y, ang, on, t):
    d.rounded_rectangle([x - 60, y - 30, x + 60, y], radius=10, fill=(255, 200, 40), outline=OUTL, width=5)
    hx, hy = x, y - 40; d.ellipse([hx - 16, hy - 16, hx + 16, hy + 16], fill=(232, 52, 52), outline=OUTL, width=4)
    for k in (0, 1):
        a = ang + k * math.pi; ex, ey = hx + 70 * math.cos(a), hy + 18 * math.sin(a)
        d.line([(hx, hy), (ex, ey)], fill=OUTL, width=14); d.line([(hx, hy), (ex, ey)], fill=(232, 52, 52), width=8)
        if on: spray(d, ex, ey, -math.pi / 2 + 0.9 * math.cos(a) * (1 if k else -1), t, 360, 0.2, 10, seed=k + 3)

def water_balloon(d, x, y, r, col):
    if r <= 2: return
    d.ellipse([x - r, y - r * 1.1, x + r, y + r * 0.9], fill=col, outline=OUTL, width=4)
    d.polygon([(x - 8, y + r * 0.9 + 10), (x + 8, y + r * 0.9 + 10), (x, y + r * 0.85)], fill=col, outline=OUTL)
    d.ellipse([x - r * 0.5, y - r * 0.8, x - r * 0.15, y - r * 0.4], fill=(255, 255, 255))

BCOLS = [(232, 52, 52), (45, 110, 230), (255, 205, 40), (60, 185, 80), (150, 75, 200)]

def ice_pop(d, x, y, s=1.0, melt=0.0, col=(232, 80, 150), rot=0.0):
    if s <= 0.05: return
    h = 120 * s * (1 - 0.6 * melt); c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + px * c - py * sn, y + px * sn + py * c)
    d.line([R(0, 0), R(0, 50 * s)], fill=(210, 170, 110), width=max(3, int(14 * s)))
    P = [R(-30 * s, 0), R(30 * s, 0), R(30 * s, -h), R(-30 * s, -h)]
    d.polygon(P, fill=col, outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(2, int(5 * s)))
    if melt > 0:
        for k in range(3): p = R(-20 * s + k * 20 * s, 0); d.ellipse([p[0] - 6, p[1], p[0] + 6, p[1] + 20 * melt + 6], fill=col)

def cooler(d, x, y, lid=0.0):
    d.rounded_rectangle([x - 110, y - 120, x + 110, y], radius=16, fill=(60, 160, 230), outline=OUTL, width=6)
    d.rectangle([x - 110, y - 50, x + 110, y - 36], fill=(255, 255, 255))
    ly = y - 120 - 70 * lid; d.rounded_rectangle([x - 118, ly - 30, x + 118, ly], radius=12, fill=(255, 255, 255), outline=OUTL, width=6)
    if lid > 0.3:
        for k in range(4): B.star(d, x - 60 + k * 40, y - 150 - 20 * math.sin(k), 14, (200, 240, 255))

def slide_mat(d, x0, x1, k=1.0, wet_=False, t=0.0):
    if k <= 0.01: return
    xe = x0 + (x1 - x0) * k; y = FL + 10
    d.polygon([(x0, y - 22), (xe, y - 22), (xe + 30, y + 22), (x0 - 30, y + 22)], fill=(80, 160, 240), outline=OUTL)
    for j in range(int((xe - x0) / 120)):
        xx = x0 + 60 + j * 120; d.line([(xx, y - 20), (xx + 20, y + 20)], fill=(255, 215, 60), width=10)
    if k < 1: d.ellipse([xe - 10, y - 40, xe + 40, y + 40], fill=(80, 160, 240), outline=OUTL, width=6)
    if wet_:
        for j in range(8): xx = x0 + ((j * 137 + t * 300) % max(10, xe - x0)); d.line([(xx, y - 6), (xx + 50, y - 6)], fill=(210, 240, 255), width=5)

def ramp(d, x, y):
    d.polygon([(x - 150, y), (x + 60, y - 110), (x + 60, y)], fill=(255, 175, 60), outline=OUTL)
    d.line([(x - 150, y), (x + 60, y - 110), (x + 60, y), (x - 150, y)], fill=OUTL, width=6)
    for k in range(3): d.line([(x - 100 + k * 50, y - 26 - k * 26), (x - 100 + k * 50, y)], fill=(220, 130, 40), width=5)

def gnome_hat(d, x, y, s=1.0, rot=0.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    P = [(x + (px * c - py * sn) * s, y + (px * sn + py * c) * s) for px, py in ((-50, 0), (50, 0), (10, -130))]
    d.polygon(P, fill=(232, 52, 52), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=5)
    tx, ty = P[2]; d.ellipse([tx - 12, ty - 12, tx + 12, ty + 12], fill=(255, 255, 255), outline=OUTL, width=3)

def mailbox(d, x, y, flag=0.0):
    d.rectangle([x - 8, y - 150, x + 8, y], fill=(150, 100, 60), outline=OUTL, width=4)
    d.rounded_rectangle([x - 60, y - 220, x + 60, y - 150], radius=30, fill=(45, 110, 230), outline=OUTL, width=5)
    fx = x + 60; d.line([(fx, y - 170), (fx + 40 * math.cos(flag), y - 170 - 40 * math.sin(flag))], fill=(232, 52, 52), width=10)

# ---------------- backgrounds ----------------
def make_yard():
    img = B.gradient(W, H, (110, 190, 255), (215, 238, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    for (cx, r, col) in [(800, 520, (150, 205, 120)), (1500, 460, (140, 200, 115))]:
        d.ellipse([cx - r * 1.6, 600 - r * 0.42, cx + r * 1.6, 600 + r * 0.42], fill=col, outline=OUTL, width=5)
    # wooden fence
    for x in range(250, W, 70):
        d.polygon([(x, 560), (x + 30, 535), (x + 60, 560), (x + 60, 690), (x, 690)], fill=(230, 190, 140), outline=OUTL)
    d.rectangle([250, 590, W, 604], fill=(205, 160, 110), outline=OUTL, width=3); d.rectangle([250, 650, W, 664], fill=(205, 160, 110), outline=OUTL, width=3)
    d.rectangle([0, 690, W, H], fill=(115, 195, 95)); d.line([(0, 690), (W, 690)], fill=OUTL, width=5)
    # house wall (left) with a back door and a window
    d.rectangle([-10, 280, 250, FL + 10], fill=(255, 236, 200), outline=OUTL, width=6)
    for y in range(300, FL, 36): d.line([(0, y), (250, y)], fill=(235, 205, 160), width=3)
    d.polygon([(-10, 280), (290, 280), (250, 230), (-10, 230)], fill=(200, 80, 70), outline=OUTL)
    d.rounded_rectangle([40, 560, 200, FL + 5], radius=10, fill=(120, 170, 220), outline=OUTL, width=6)
    d.ellipse([170, 740, 186, 756], fill=(255, 215, 60), outline=OUTL, width=3)
    d.rectangle([60, 340, 190, 470], fill=(190, 230, 255), outline=OUTL, width=6); d.line([(125, 340), (125, 470)], fill=OUTL, width=5); d.line([(60, 405), (190, 405)], fill=OUTL, width=5)
    # tap
    d.rectangle([TAP[0] - 10, TAP[1] - 20, TAP[0] + 26, TAP[1] + 10], fill=(190, 190, 200), outline=OUTL, width=4)
    d.ellipse([TAP[0] - 6, TAP[1] - 46, TAP[0] + 22, TAP[1] - 18], fill=(232, 52, 52), outline=OUTL, width=4)
    # tree (right) with a clothesline stub
    x = 1850
    d.polygon([(x - 45, FL), (x - 32, 430), (x + 32, 430), (x + 50, FL)], fill=(150, 100, 60), outline=OUTL)
    for (dx, dy, r) in [(-120, -40, 140), (90, -70, 160), (0, -170, 170), (-40, 40, 130)]:
        d.ellipse([x + dx - r - 6, 380 + dy - r - 6, x + dx + r + 6, 380 + dy + r + 6], fill=OUTL)
    for (dx, dy, r), col in zip([(-120, -40, 140), (90, -70, 160), (0, -170, 170), (-40, 40, 130)], [(80, 170, 70), (70, 160, 65), (95, 185, 80), (85, 175, 75)]):
        d.ellipse([x + dx - r, 380 + dy - r, x + dx + r, 380 + dy + r], fill=col)
    K.flowers(d, W, 720, 1060, seed=12, n=22)
    K.grass(d, W, 1060, 0.0, (95, 175, 75), n=90)
    return img
YARD = make_yard()

def yard_bg(t, heat=1.0, therm=0.9):
    img = YARD.copy(); d = ImageDraw.Draw(img)
    sun_hot(d, 1500, 150, t, heat)
    for k, (x0, y, s) in enumerate([(1100, 110, 0.7), (1500, 210, 0.55)]):
        x = (x0 + t * (8 + 5 * k)) % 2400 - 250; K.cloud(d, x, y, s)
    thermometer(d, 226, 620, therm)
    if heat > 0.3:
        for k in range(4):   # heat shimmer
            y = 560 + k * 26; ph = t * 3 + k
            d.line([(400 + 60 * math.sin(ph), y), (520 + 60 * math.sin(ph + 1), y)], fill=(255, 235, 200), width=4)
    return img

def make_street():
    """3840-px street strip for the chase (tiles horizontally)."""
    img = Image.new("RGB", (3840, H), (0, 0, 0)); d = ImageDraw.Draw(img)
    g = B.gradient(3840, H, (110, 190, 255), (215, 238, 255)).convert("RGB"); img.paste(g, (0, 0))
    d.rectangle([0, 700, 3840, H], fill=(115, 195, 95))
    cols = [(255, 230, 160), (200, 225, 255), (255, 200, 210), (220, 245, 200)]; roofs = [(232, 52, 52), (45, 110, 230), (150, 75, 200), (250, 140, 30)]
    for k, x in enumerate(range(240, 3840, 480)):
        d.rectangle([x - 170, 430, x + 170, 700], fill=cols[k % 4], outline=OUTL, width=6)
        d.polygon([(x - 205, 430), (x, 290), (x + 205, 430)], fill=roofs[k % 4], outline=OUTL)
        d.rectangle([x - 35, 580, x + 35, 700], fill=(150, 100, 60), outline=OUTL, width=5)
        for sx in (-1, 1): d.rectangle([x + sx * 110 - 35, 480, x + sx * 110 + 35, 545], fill=(190, 230, 255), outline=OUTL, width=5)
        for j in range(6): d.rectangle([x + 200 + j * 28, 640, x + 214 + j * 28, 700], fill=(255, 255, 255), outline=OUTL, width=2)
    d.line([(0, 700), (3840, 700)], fill=OUTL, width=5)
    d.rectangle([0, 890, 3840, 1000], fill=(215, 215, 220)); d.line([(0, 890), (3840, 890)], fill=OUTL, width=5); d.line([(0, 1000), (3840, 1000)], fill=OUTL, width=5)
    for x in range(0, 3840, 160): d.line([(x, 890), (x - 20, 1000)], fill=(180, 180, 190), width=4)
    K.flowers(d, 3840, 720, 870, seed=5, n=40)
    return img
STREET = make_street()

def street_bg(t, scroll):
    off = int(scroll) % 3840
    img = Image.new("RGB", (W, H)); img.paste(STREET.crop((off, 0, min(3840, off + W), H)), (0, 0))
    if off + W > 3840: img.paste(STREET.crop((0, 0, off + W - 3840, H)), (3840 - off, 0))
    d = ImageDraw.Draw(img); sun_hot(d, 1600, 140, t, 0.6)
    return img

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, pip=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(-10, 4))
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1080 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if pip:
        sc.actor("pip", "pip", IX, FL, IS, z=2, arm=30 + 10 * br, arm_l=-30, mirror=False)
        if frog: sc.A["frog"].update(x=PLX - 120, feet=PLY - 20 - abs(math.sin(t * 1.3)) ** 8 * 40)

def hot_face(sc, names=("papa", "kid")):
    """fanning + sweat drops (hot!)."""
    t = sc.t
    for nm in names:
        a = sc.A.get(nm)
        if not a: continue
        a.update(arm=150 + 20 * math.sin(t * 12), look=(0, -10))
        hx, hy = ST.head_top(a); sc.over.append(lambda img, d, hx=hx, hy=hy: ST.sweat(d, hx + 60, hy + 80, t))

def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]

V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=(255, 140, 40), ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 120), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc); sc.therm = 0.35 + 0.65 * ease(clamp((u - 5.6) / 2.4))
    hot_face(sc, ("kid",)) if u > 1.2 else None
    if u > 4.4: hot_face(sc, ("papa",))
    F = sc.A["frog"]
    if u > 8.6:
        k = clamp((u - 8.6) / 1.2); F.update(rot=80 * ease(k), feet=FL + 5)
        if u > 9.8: sc.word("FLOP!", FX, 700, 90, (60, 185, 80), u - 9.8)
    if 5.6 < u < 9.0: sc.word("HOT! HOT! HOT!", 520, 520, 90, (232, 52, 52), u - 5.8)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 95, "Too Hot! Papa's Splash Day", 112, pop(u - 0.3, 0.4) * (1 - clamp((u - 11.2) / 0.5))))

@v
def V_sub(sc):
    cast(sc); hot_face(sc, ("kid",)); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]
        if li in (1, 5): A_.update(arm=150 + 25 * math.sin(t * 14), arm_l=-40, mouth=None)       # fan / flap
        elif li in (2, 6): A_.update(arm=165, arm_l=-60, look=(0, -16))                         # wipe head
        else: A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, tilt=6 * sw * (1 if nm == "kid" else -1))
        A_.update(feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
        if A_.get("mouth", 0) is None: del A_["mouth"]
    if li in (5,): sc.A["papa"].update(arm=170 if int(ph) % 2 else 120, arm_l=-170 if int(ph) % 2 else -120)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None:
        sc.karaoke = L
        last = L["tokens"][-1]
        if ("PHEW" in last or "WHOO" in last) and t > L["starts"][-1]:
            sc.word("PHEW!" if "PHEW" in last else "WHOOO!", W / 2, 470, 140, (45, 110, 230), t - L["starts"][-1])
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, (232, 52, 52), y=200))

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    if u < 4.0: P.update(arm=150, look=(20, -10))
    if 0.8 < u < 4.0: sc.over.append(lambda img, d: (S.arrow(d, PX + 200, 640, PLX - 300, 820, (255, 200, 40), 26)))
    if 4.4 < u < 8: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40, laugh=True)
    if u > 7.8: P.update(arm=150, arm_l=-40, laugh=u > 10)
    if 1.0 < u < 4.2: sc.word("The POOL!", PLX, 640, 100, (45, 110, 230), u - 1.0)
    if u > 8.8: sc.ui.append(lambda img, d: ST.caption(d, W, "Is the pool empty or full?", u - 8.8, 95, size=58))

@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "TRY #1: THE HOSE!"); P = sc.A["papa"]
    sc.A["kid"].update(x=BX + 510 * ease(clamp((u - 0.4) / 1.4))); sc.A["frog"].update(x=FX + 60)
    # Papa walks to the tap, turns it, nothing, looks INTO the nozzle -> SPLOOSH
    k = clamp((u - 0.4) / 1.4); px = PX - (PX - 420) * ease(k); P.update(x=px, mirror=False)
    hx, hy = hand(P)
    if u < 3.0: P.update(arm=100 if u > 1.6 else 40)
    hy_head = B.head_y(PS, FL)
    if u < 6.4:
        pts = [(TAP[0] + 10, TAP[1] + 10), (300, FL - 10), (380, FL - 30), (hx, hy)]
        sc.under.append(lambda img, d: (hose_path(d, pts), nozzle(d, hx, hy, -0.4)))
        if 3.0 < u < 6.4: P.update(arm=70, look=(10, 0), brows=1)
        if 3.6 < u < 6.2: sc.word("?", px + 80, hy_head - 220, 120, (45, 110, 230), u - 3.6)
    else:
        P.update(arm=160, look=(30, 10)); hx2, hy2 = hand(P); ang = math.pi + 0.2
        nzx, nzy = px + 120, hy_head + 30
        sc.under.append(lambda img, d: hose_path(d, [(TAP[0] + 10, TAP[1] + 10), (300, FL - 10), (380, FL - 30), (hx2, hy2), (nzx + 60, nzy + 40)]))
        sc.over.append(lambda img, d: nozzle(d, nzx + 60, nzy + 40, math.pi + 0.3))
        if 8.0 < u < 11.0:
            sc.over.append(lambda img, d: spray(d, nzx, nzy + 30, math.pi + 0.15, t, 260, 0.35, 26, 2, 0.3))
            sc.shake = 16 * clamp(1 - (u - 8.0) / 0.5); sc.word("SPLOOSH!", px, 300, 140, (45, 110, 230), u - 8.0)
            P.update(brows=1, mouth=0.9, rot=-12 * math.sin(u * 20) * 0.3)
        if u > 8.0: sc.over.append(lambda img, d: wet(d, px, hy_head, t, 8, 140))
        if u > 11: P.update(arm=100, mouth=None); P.pop("mouth", None)
    if 3.5 < u < 6.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Is the water coming?", u - 3.5, 95, size=58))
    if u > 11.6: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 7)) * 60)

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 2, "TRY #2: HOLD IT TIGHT!"); P = sc.A["papa"]
    hy_head = B.head_y(PS, FL)
    if u < 2.2:
        P.update(x=640, arm=90, mirror=False); hx, hy = hand(P)
        sc.under.append(lambda img, d: (hose_path(d, [(TAP[0] + 10, TAP[1] + 10), (300, FL - 10), (hx, hy)]), nozzle(d, hx, hy, 0.0)))
        sc.A["kid"].update(x=1000)
    elif u < 13.2:
        # the hose wiggles like a snake, spraying everywhere; Papa chases the nozzle
        q = u - 2.2; nx = 900 + 520 * math.sin(q * 1.3); ny = 620 + 220 * math.sin(q * 2.3)
        ang = q * 3.1; pts = [(TAP[0] + 10, TAP[1] + 10), (300, FL - 10)]
        for j in range(1, 14):
            f = j / 13; pts.append((300 + (nx - 300) * f + 80 * math.sin(q * 5 - j * 0.9) * (1 - abs(2 * f - 1)), FL - 10 + (ny - FL + 10) * f + 60 * math.cos(q * 4 - j)))
        sc.over.append(lambda img, d: (hose_path(d, pts), spray(d, *nozzle(d, nx, ny, ang), ang, t, 320, 0.3, 14, 4)))
        P.update(x=nx - 150 * (1 if math.cos(q * 1.3) > 0 else -1), mirror=math.cos(q * 1.3) < 0, feet=FL - abs(math.sin(u * 9)) * 30, arm=150, arm_l=-150, brows=1, mouth=0.6)
        sc.A["kid"].update(x=1000 + 300 * math.sin(q * 0.7), laugh=True, arm=150, arm_l=-150)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 6)) * 120)
        if 3.4 < u < 9: sc.word("WIGGLE! WIGGLE!", W / 2, 300, 110, (60, 185, 80), u - 3.4)
        if u > 9.4:
            k = clamp((u - 9.4) / 3.8); sc.over.append(lambda img, d: wrap_hose(d, P["x"], FL - 190, 230, k))
    else:
        P.update(x=900, arm=-20, arm_l=20, brows=1, feet=FL - abs(math.sin(u * 6)) * 40 * clamp((u - 13.2) / 1.0), mouth=0.5 if u < 15.6 else None)
        if P["mouth"] is None: del P["mouth"]
        sc.over.append(lambda img, d: (wrap_hose(d, 900, FL - 190, 230, 1.0), bow(d, 900, FL - 330)))
        sc.over.append(lambda img, d: wet(d, 900, hy_head, t, 6, 140))
        sc.word("HOP! HOP!", W / 2, 300, 110, (232, 52, 52), u - 13.4) if u < 16.5 else None
        sc.A["kid"].update(x=1150, laugh=u > 16, arm=150, arm_l=-150); sc.A["frog"].update(x=650)

def wrap_hose(d, x, cy, h, k):
    for i in range(int(7 * k)):
        y = cy - h / 2 + h * (i + 0.5) / 7; w = 140 + 10 * math.sin(i)
        d.arc([x - w, y - 34, x + w, y + 34], 0, 180, fill=OUTL, width=30); d.arc([x - w, y - 34, x + w, y + 34], 0, 180, fill=(70, 175, 70), width=20)

def bow(d, x, y):
    d.polygon([(x, y), (x - 70, y - 40), (x - 70, y + 40)], fill=(232, 52, 52), outline=OUTL); d.polygon([(x, y), (x + 70, y - 40), (x + 70, y + 40)], fill=(232, 52, 52), outline=OUTL)
    d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(232, 52, 52), outline=OUTL, width=4)

@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 3, "TRY #3: THE DUCK FLOATY!"); P = sc.A["papa"]
    hy = B.head_y(PS, FL)
    if u < 10.8:
        inf = clamp((u - 2.4) / 7.6); bl = 0.5 + 0.5 * math.sin(max(0, u - 2.4) * math.pi / 1.1 * 2)
        P.update(arm=-50, arm_l=50, puff=(u > 2.4 and bl > 0.4), brows=1 if inf > 0.6 else 0)
        s = 0.35 + 1.0 * inf
        sc.over.append(lambda img, d: duck_floaty(d, PX + 40 + 120 * s, hy + 150 + 30 * s, s))
        if inf > 0.5: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 30)
        if u > 5.5: sc.word("PUFF! PUFF!", W / 2, 260, 100, (255, 140, 40), u - 5.5) if u < 9 else None
    elif u < 14.6:
        q = u - 10.8; x = PX + 300 + 700 * math.sin(q * 2.1) * (1 - q / 6); y = 400 + 220 * math.sin(q * 3.3)
        rot = q * 4
        sc.over.append(lambda img, d: (duck_floaty(d, x, y, 0.9 * (1 - q / 6), rot), ST.whoosh_lines(d, x, y, 1 if math.cos(q * 2.1) > 0 else -1, 4, 140)))
        P.update(arm=160, arm_l=-160, look=(int(20 * math.cos(q * 2.1)), -20), mouth=0.8)
        sc.word("PFFFFT!", W / 2, 230, 140, (232, 52, 52), q)
        for nm in ("kid", "frog"): sc.A[nm].update(feet=sc.A[nm]["feet"] - abs(math.sin(u * 7)) * 50)
    else:
        k = clamp((u - 14.6) / 0.3)
        P.update(rot=-80 * ease(clamp((u - 14.6) / 0.5)) * (1 - clamp((u - 18.5) / 1.0)), cy=FL - 340 + 200 * ease(clamp((u - 14.6) / 0.5)) * (1 - clamp((u - 18.5) / 1.0)), brows=1)
        if u > 19.5: P.pop("rot", None); P.pop("cy", None); P.update(arm=150, laugh=True)
        sc.over.append(lambda img, d: duck_floaty(d, PX + 60, hy - 40 + 220 * k, 0.32, 0.5))
        if u < 18: sc.shake = 22 * clamp(1 - (u - 14.6) / 0.5); sc.word("BONK!", PX, 300, 150, (232, 52, 52), u - 14.6); sc.over.append(lambda img, d: ST.dizzy(d, PX - 40, FL - 380, t))
        if u > 15.2: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["kid"].update(arm=160, arm_l=-40)
    for k, st in enumerate((3.4, 6.0, 11.0)):
        nxt = (3.4, 6.0, 11.0, 99)[k + 1]
        if st < u < nxt: sc.word("SPLASH!" if k < 2 else "SPLASH!!!", W / 2, 330, 110 + 40 * k, BCOLS[k + 1], u - st)
        if st < u < st + 1.2:
            sc.A["frog"].update(feet=FL + 5 - 220 * math.sin(math.pi * clamp((u - st) / 0.6)))
            sc.over.append(lambda img, d, st=st: S.drops(d, FX, FL - 20, u - st - 0.6, 14, seed=int(st), spread=1.3))
    sc.over.append(lambda img, d: bucket(d, FX, FL + 30, 0.9, 0, (45, 110, 230)))
    if 2.6 < u < 3.6 or 5.4 < u < 6.4 or 10.2 < u < 11.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Your turn! Say it!", 0.5, 95, size=58))

@v
def V_bonk(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, PX + 10, B.head_y(PS, FL) - 250))

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; P = sc.A["papa"]
    if u < 3.4: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.0, (60, 185, 80), y=200))
    CANX = 1250
    tip = 0.0
    if u < 4.4:
        F.update(x=FX - 100 + (CANX - FX + 100) * clamp((u - 2.0) / 2.0), feet=FL + 5 - 160 * abs(math.sin(clamp((u - 2.0) / 2.0) * math.pi * 1.5)))
    elif u < 12.0:
        F["hide"] = True
        if 6.4 < u < 9.4:
            for j, (x0, y0) in enumerate([(300, 760), (CANX, FL - 140), (1700, 600)]):
                sc.over.append(lambda img, d, x0=x0, y0=y0, j=j: B.big_text(d, (x0, y0 - 60), "?", 90, (232, 52, 52), pop(u - 6.6 - j * 0.3, 0.3)))
        if u > 9.0:   # can lifts by itself and pours on Papa
            P.update(x=CANX - 180, brows=1, look=(20, -20)); tip = 0.0
        if 9.6 < u < 11.4: sc.over.append(lambda img, d: spray(d, CANX - 120, FL - 330, math.pi * 0.6, t, 200, 0.2, 18, 6, 0.6)); P.update(mouth=0.8)
    else:
        F.pop("hide", None); F.update(x=CANX, feet=FL - 180 - 60 * math.sin(math.pi * clamp((u - 12.0) / 0.5)) if u < 12.6 else FL + 5)
        if u > 12.6: F.update(x=CANX + 140)
        sc.word("BOO!", CANX, 420, 120, (60, 185, 80), u - 11.8) if u < 14 else None
        P.update(x=CANX - 180, brows=1)
        if u > 12.9:
            hy = B.head_y(PS, FL); k = clamp((u - 12.9) / 0.4)
            sc.over.append(lambda img, d: bucket(d, CANX - 180, hy - 120 - 300 * (1 - k) + 40, 1.1, 180, (45, 110, 230)))
            sc.over.append(lambda img, d: wet(d, CANX - 180, hy + 40, t, 7, 150))
            if u < 14: sc.shake = 18 * clamp(1 - (u - 12.9) / 0.4)
        if u > 15.0: P.update(arm=150, laugh=True)
        if u > 13.4: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)
    sc.under.append(lambda img, d: watering_can(d, CANX, FL + 20 - (40 * math.sin(u * 20) if 9.0 < u < 9.6 else 0) - (180 if 9.6 < u < 11.6 else 0), 1.0, -50 if 9.6 < u < 11.4 else 0))
    if u < 12.9: sc.under.append(lambda img, d: bucket(d, 1420, FL + 30, 0.9, 0, (45, 110, 230)))
    if 6.4 < u < 9.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy? Can YOU see him?", u - 6.4, 95, size=58))

@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 4, "TRY #4: THE SPRINKLER!"); P = sc.A["papa"]
    SX = 1250; on = u > 3.0
    ang = t * 9
    hy = B.head_y(PS, FL)
    if u < 3.0: P.update(x=SX - 200, arm=40)
    elif u < 11.0:
        P.update(x=SX - 260 + 40 * math.sin(u * 3), brows=1, mouth=0.6, arm=150, arm_l=-150)
        sc.over.append(lambda img, d: spray(d, SX, FL - 60, math.pi * 1.15 + 0.1 * math.sin(u * 4), t, 330, 0.15, 18, 5, 0.6))
        sc.over.append(lambda img, d: wet(d, P["x"], hy, t, 8, 140))
        if 5.0 < u < 8.6: sc.word("Only Papa?!", W / 2, 260, 100, (45, 110, 230), u - 5.0)
        sc.A["kid"].update(x=300, laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(x=520)
    elif u < 18.6:
        q = u - 11.0; px = SX - 260 - 700 * math.sin(q * 0.8); P.update(x=px, mirror=math.cos(q * 0.8) > 0, feet=FL - abs(math.sin(u * 11)) * 35, arm=150, arm_l=-150, mouth=0.7, brows=1)
        sc.over.append(lambda img, d: spray(d, SX, FL - 60, math.atan2(hy + 60 - FL, px - SX), t, abs(px - SX) + 120, 0.1, 22, 7, 0.4))
        sc.over.append(lambda img, d: wet(d, px, hy, t, 8, 140))
        sc.word("RUN, PAPA, RUN!", W / 2, 260, 110, (232, 52, 52), u - 15.8) if u > 15.8 else None
        sc.A["kid"].update(x=300 if px > 700 else 1650, laugh=True); sc.A["frog"].update(x=520 if px > 700 else 1500)
    else:
        P.update(x=SX - 260, rot=-90 * ease(clamp((u - 18.6) / 0.4)), cy=FL - 340 + 220 * ease(clamp((u - 18.6) / 0.4)), brows=1, eyes="half")
        sc.over.append(lambda img, d: S.drops(d, SX - 260, FL - 60, u - 18.6, 16, 3, 1.4))
        sc.word("SPLAT!", SX - 260, 380, 130, (45, 110, 230), u - 18.6)
        sc.A["kid"].update(x=420, laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(x=620, feet=FL + 5 - abs(math.sin(u * 7)) * 60)
    sc.under.append(lambda img, d: sprinkler(d, SX, FL + 20, ang, False, t))

@v
def V_try5(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 5, "TRY #5: WATER BALLOONS!"); P = sc.A["papa"]
    BXB = 1150; sc.A["frog"].update(x=PLX - 60, feet=PLY - 20)
    n = sum(1 for k in range(5) if u > 3.0 + k * 1.6)
    hy = B.head_y(PS, FL)
    if u < 14.4:
        for k in range(n):
            sc.under.append(lambda img, d, k=k: water_balloon(d, BXB - 160 + k * 80, FL - 40 - (k % 2) * 30, 34 * pop(u - 3.0 - k * 1.6, 0.25), BCOLS[k]))
            if u - 3.0 - k * 1.6 < 1.4: sc.word(str(k + 1), BXB - 160 + k * 80, 520, 120, BCOLS[k], u - 3.0 - k * 1.6)
        sc.A["star"].update(x=BXB, feet=330 + 20 * math.sin(t * 3))
        if 3.0 < u < 11.5: sc.ui.append(lambda img, d: ST.caption(d, W, "Count with us! 1, 2, 3, 4, 5!", u - 3.0, 95, size=58))
        if u > 11.4: P.update(arm=150, look=(20, -10))
    else:
        P.update(arm=160, arm_l=-160, look=(0, -26), brows=1)
        for k in range(5):
            tk = u - 14.6 - k * 0.1
            if tk < 1.8:   # going up
                bx = BXB - 160 + k * 80 + (PX - (BXB - 160 + k * 80)) * clamp(tk / 1.8); by = FL - 40 - 700 * math.sin(math.pi * clamp(tk / 1.8) * 0.5) - 200 * clamp(tk / 1.8)
                if tk > 1.0: by = 160 + (hy - 160) * ease(clamp((tk - 1.0) / 0.8)) * 0 + 160
                sc.over.append(lambda img, d, bx=bx, by=by, k=k: water_balloon(d, bx, by, 34, BCOLS[k]))
            land = 16.4 + k * 0.42
            if u < land and u > 15.6 + k * 0.42:
                kk = clamp((u - (15.6 + k * 0.42)) / (land - 15.6 - k * 0.42)); bx = PX + (k - 2) * 30; by = 100 + (hy - 100) * kk
                sc.over.append(lambda img, d, bx=bx, by=by, k=k: water_balloon(d, bx, by, 34, BCOLS[k]))
            if u >= land: sc.over.append(lambda img, d, k=k: S.drops(d, PX + (k - 2) * 30, hy, u - land, 12, seed=k, spread=1.1, col=BCOLS[k]))
        if u > 16.4: sc.word("SPLASH! SPLASH! SPLASH!", W / 2, 250, 100, (45, 110, 230), u - 16.4); sc.over.append(lambda img, d: wet(d, PX, hy, t, 9, 150))
        if u > 18.2: P.update(arm=40, arm_l=-40, brows=1, look=(0, 0))
        if u > 16.8: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 7)) * 60)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["kid"].update(arm=10, arm_l=-10, look=(20, 16)); sc.A["papa"].update(arm=10, arm_l=-10, look=(20, 16))
    sc.A["frog"].update(rot=80, feet=FL + 5); sc.A["star"].update(feet=420, rot=0.3)
    hot_face(sc, ("kid", "papa")) if u > 4.8 else None
    sc.over.append(lambda img, d: B.big_text(d, (PLX, PLY - 40), "empty...", 60, (120, 140, 170), pop(u - 1.6, 0.4)))

def blur_pip(img, x, base, dirx):
    d = ImageDraw.Draw(img)
    for k in range(5):
        xx = x - dirx * k * 70; rr = 70 - k * 10; d.ellipse([xx - rr * 1.6, base - 70 - rr, xx + rr * 1.6, base - 70 + rr], fill=(44, 60, 112) if k == 0 else (150, 170, 215))
    ST.whoosh_lines(d, x, base - 70, dirx, 4, 200, (200, 235, 255))

def silhouette(img, x, base, u):
    L = S.pip_layer(IS * 1.1, u, arm=40); a = np.array(L); a[:, :, 0], a[:, :, 1], a[:, :, 2] = (40, 30, 70)
    L = Image.fromarray(a); img.paste(L, (int(x - L.width / 2), int(base - L.height)), L)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(0, -4))
    if u < 2.6:   # something slides across
        x = -200 + (W + 400) * clamp(u / 1.0) if u < 1.0 else W + 300
        sc.over.append(lambda img, d: blur_pip(img, x, FL, 1))
        sc.A["papa"].update(rot=-25 * math.sin(math.pi * clamp((u - 0.4) / 1.0)), brows=1)
        if 0.4 < u < 2.6: sc.word("WHOOSH!", W / 2, 280, 130, (45, 110, 230), u - 0.4)
    elif u < 11.4:
        q = u - 2.6
        if q < 1.0: sc.over.append(lambda img, d: blur_pip(img, W + 200 - (W + 400) * q, FL, -1))
        sx = 1700
        sc.back.append(lambda img, d: silhouette(img, sx, FL, u)) if q > 1.2 else None
        sc.ui.append(lambda img, d: ST.caption(d, W, "Who's that? Can YOU guess?", q - 1.2, 95, size=60)) if q > 1.2 else None
        for nm in ("kid", "papa"): sc.A[nm].update(look=(28, 0), brows=1)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 30)
    else:
        q = u - 11.4; sc.A["frog"].update(x=PLX - 120, feet=PLY - 20)
        sc.actor("pip", "pip", 1650 - 540 * ease(clamp(q / 1.0)), FL, IS, z=2, mirror=False, arm=40 + 120 * (q > 1.2 and q < 4), arm_l=-40 - 120 * (q > 1.2 and q < 4))
        if q < 1.0: sc.A["pip"].update(slide=1.0)
        sc.A["pip"].pop("slide", None) if q >= 1.0 else None
        if 1.0 < q < 1.6: sc.word("POP!", 1110, 500, 100, (232, 52, 52), q - 1.0)
        if 1.2 < q < 9.0:
            sc.ui.append(lambda img, d: ST.name_card(d, 960, 175, "PIP", "the sliding penguin!", q - 1.2, S.PIP_RD))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(28, 0), laugh=2 < q < 5)
        if 5.0 < q < 10.0:   # show off: slides left and back
            k = (q - 5.0) / 5.0; x = 1110 - 640 * math.sin(math.pi * k); sc.A["pip"].update(x=x, slide=1.0, mirror=k > 0.5)
            sc.word("SLIDE TIME! WHEEE!", W / 2, 330, 110, S.PIP_RD, q - 5.0)
        if q > 10.0: sc.A["pip"].update(x=1110, arm=150, arm_l=-150, laugh=q > 13)
        if q > 16.0:
            sc.under.append(lambda img, d: cooler(d, 160, FL + 30, clamp((q - 16.4) / 0.6)))
        if q > 19.2: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40); sc.A["papa"].update(arm=160, arm_l=-160)

@v
def V_icepop(sc):
    u, t = sc.u, sc.t; cast(sc, pip=True)
    sc.under.append(lambda img, d: cooler(d, 160, FL + 30, 1.0))
    for nm, col in (("kid", (232, 80, 150)), ("pip", (80, 160, 240)), ("papa", (255, 160, 40))):
        a_ = sc.A[nm]
        if nm == "papa":
            continue
        a_.update(arm=150); hx, hy = hand(a_) if nm != "pip" else (a_["x"] - 70, FL - 260)
        sc.over.append(lambda img, d, hx=hx, hy=hy, col=col: ice_pop(d, hx, hy, 0.8, 0.0, col))
    P = sc.A["papa"]; hyh = B.head_y(PS, FL)
    melt = clamp((u - 4.0) / 5.0)
    if u < 9.4:
        P.update(arm=150, look=(10, -20), brows=1 if u > 6 else 0, mouth=0.6 if u > 6.6 else None); hx, hy = hand(P)
        if P["mouth"] is None: del P["mouth"]
        sc.over.append(lambda img, d: ice_pop(d, hx, hy, 1.0, melt, (255, 160, 40)))
        if u > 6.0: sc.word("DRIP... DRIP...", PX, 300, 90, (255, 140, 40), u - 6.0)
    else:
        k = clamp((u - 9.4) / 0.7)
        sc.over.append(lambda img, d: (d.ellipse([PX - 110, hyh - 250, PX + 110, hyh - 170], fill=(255, 170, 60), outline=OUTL, width=5), ice_pop(d, PX + 30, hyh - 190 - 300 * (1 - k), 1.0, 0.8, (255, 160, 40), 160)) if k >= 1 else ice_pop(d, PX, hyh - 600 + 400 * k, 1.0, 0.8, (255, 160, 40), 180 * k))
        if u > 10.1: sc.word("SPLAT!", PX, 300, 120, (255, 140, 40), u - 10.1); P.update(brows=1, eyes="half" if u < 12 else "normal", laugh=u > 13)
        if u > 10.8: sc.A["kid"].update(laugh=True); sc.A["pip"].update(laugh=True, arm=160, arm_l=-160)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc, pip=True); Pi = sc.A["pip"]
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "BELLY SLIDE LESSON!", u + 0.2, S.PIP_RD, y=200))
    if 3.4 < u < 6.2:
        Pi.update(arm=-60, arm_l=60); sc.ui.append(lambda img, d: ST.caption(d, W, "Do it with us: tummy down, arms back!", u - 3.4, 95, size=56))
    if 6.2 < u < 8.6:
        k = (u - 6.2) / 2.4; Pi.update(x=1110 - 560 * ease(k), slide=1.0)
        sc.word("WHEEE!", W / 2, 300, 130, S.PIP_RD, u - 6.4)
    elif u >= 8.6: Pi.update(x=550, mirror=True, laugh=u > 15)
    K_ = sc.A["kid"]
    if 9.4 < u < 13.0:   # Barsy rolls instead of sliding
        k = (u - 9.4) / 3.6; K_.update(x=BX + 500 * k, rot=-360 * k * 2, cy=FL - 150)
        sc.word("ROLL! ROLL!", W / 2, 300, 110, (45, 110, 230), u - 9.6)
    if 12.8 < u < 15.4:
        F = sc.A["frog"]; k = (u - 12.8) / 2.6; F.update(x=FX - 600 * k, rot=k * 720)
        sc.word("SPIN!", FX - 300, 500, 100, (60, 185, 80), u - 12.8)
    if u > 17.0: Pi.update(arm=160, arm_l=-60); sc.over.append(lambda img, d: B.big_text(d, (W / 2, 300), "WATER SLIDE!", 120, (45, 110, 230), pop(u - 17.6, 0.3)))
    if u > 18.0: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True); sc.A["papa"].update(arm=150)

@v
def V_song2(sc):
    t = sc.t; cast(sc, pip=True); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t); li = L["li"] if L is not None else -1
    Pi = sc.A["pip"]; Pi.update(x=IX, mirror=False, arm=130 + 40 * sw, arm_l=-130 - 40 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 30)
    for nm in ("kid", "papa"):
        a_ = sc.A[nm]
        if li in (1, 5): a_.update(arm=-60, arm_l=60, tilt=10 * sw)
        else: a_.update(arm=150 + 20 * sw, arm_l=-150 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 26)
    if L is not None:
        sc.karaoke = L
        if li in (3, 7) and t > L["t0"]:
            q = t - L["t0"]; Pi.update(slide=1.0, x=IX - 220 * math.sin(math.pi * clamp(q / 2.4)))
            sc.word("WHEEE! HONK HONK!", W / 2, 330, 100, S.PIP_RD, q)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 90)
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SLIDE WITH PIP!", sc.u + 0.5, S.PIP_RD, y=200))

@v
def V_build(sc):
    u, t = sc.u, sc.t; cast(sc, pip=True); sc.fill = clamp((u - 5.6) / 5.0)
    sc.mat = clamp((u - 0.8) / 3.0); sc.matwet = u > 5.6
    Pi = sc.A["pip"]; Pi.update(x=380 + 800 * clamp((u - 0.8) / 3.0), mirror=True, run=1.0 if u < 3.8 else 0.0)
    F = sc.A["frog"]
    if u > 4.6:
        F.update(x=PLX - 300, feet=PLY - 40); hx, hy = PLX - 300, PLY - 90
        sc.under.append(lambda img, d: hose_path(d, [(TAP[0] + 10, TAP[1] + 10), (300, FL + 40), (900, FL + 50), (1150, FL + 20), (hx - 40, hy + 30)]))
        sc.over.append(lambda img, d: nozzle(d, hx - 40, hy + 30, 0.4))
        if u > 5.6 and sc.fill < 1: sc.over.append(lambda img, d: spray(d, hx + 10, hy + 50, 0.5, t, 200, 0.1, 12, 8, 0.4))
    if 10.4 < u < 12: sc.word("FULL!", PLX, 520, 140, (45, 110, 230), u - 10.4)
    K_ = sc.A["kid"]
    if 12.4 < u < 14.0:
        k = (u - 12.4) / 1.6; K_.update(x=500 + (PLX - 500) * k, rot=-80, cy=FL - 90, mirror=True)
        sc.word("WHEEE!", 900, 500, 110, (45, 110, 230), u - 12.4)
    elif u >= 14.0:
        K_.update(x=PLX - 80, feet=PLY + 120, z=0.5, laugh=True, arm=150, arm_l=-150); sc.inpool = True
        sc.over.append(lambda img, d: S.drops(d, PLX - 80, PLY, u - 14.0, 18, 4, 1.4))
    if 14.8 < u < 16.6:
        k = (u - 14.8) / 1.8; Pi.update(x=500 + (PLX + 90 - 500) * k, slide=1.0, mirror=True)
    elif u >= 16.6:
        Pi.update(x=PLX + 100, feet=PLY + 110, z=0.5, laugh=True, mirror=False)
        sc.over.append(lambda img, d: S.drops(d, PLX + 100, PLY, u - 16.6, 16, 6, 1.3))
    sc.A["papa"].update(x=880, arm=150 if u > 10.4 else 40, laugh=u > 14)

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc, pip=True); sc.fill = 1.0; sc.mat = 1.0; sc.matwet = True; sc.inpool = True
    sc.A["kid"].update(x=PLX - 90, feet=PLY + 120, z=0.5, arm=150, arm_l=-150, look=(-30, 0))
    sc.A["pip"].update(x=PLX + 100, feet=PLY + 110, z=0.5, mirror=False, look=(-30, 0))
    sc.A["frog"].update(x=PLX + 280, feet=PLY - 40)
    P = sc.A["papa"]
    if u < 3.0:
        k = clamp((u - 1.2) / 1.8); P.update(x=300 + 120 * k, mirror=True, feet=FL - abs(math.sin(u * 10)) * 30 * (u > 1.2), arm=150, arm_l=-150)
    elif u < 5.4:
        k = (u - 3.0) / 2.4; x = 420 + (PLX - 420) * k * k * 1.0
        P.update(x=x, rot=-80, cy=FL - 110, mirror=True, mouth=0.7, brows=1)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 260, FL - 110, 1, 4, 220))
        if u > 3.1: sc.word("SLIDE TIME!", W / 2, 300, 130, S.PIP_RD, u - 3.1)
    elif u < 7.6:
        q = u - 5.4; x = PLX + 600 * q; y = FL - 110 - 420 * math.sin(math.pi * clamp(q / 1.4))
        P.update(x=x, rot=-80 - 120 * q, cy=y, mirror=True, mouth=0.9, brows=1)
        if q < 0.4: sc.shake = 20; sc.word("BOING!", PLX, 420, 140, (255, 140, 40), q)
        sc.over.append(lambda img, d: S.drops(d, PLX, PLY, q, 18, 5, 1.5))
        sc.word("TOO FAST!", W / 2, 260, 120, (232, 52, 52), q - 0.6)
    else:
        P["hide"] = True
        for nm in ("kid", "pip"): sc.A[nm].update(look=(30, -10), brows=1)
        if u > 11.0:
            k2 = clamp((u - 11.0) / 3.0)
            sc.A["kid"].update(x=PLX - 90 + 700 * k2 * k2, feet=FL - abs(math.sin(u * 10)) * 30, z=2, rot=0); sc.A["kid"].pop("rot", None)
            sc.A["pip"].update(x=PLX + 100 + 600 * k2 * k2, feet=FL, slide=1.0, mirror=True, z=2); sc.A["frog"].update(x=PLX + 280 + 500 * k2, feet=FL + 5 - abs(math.sin(u * 8)) * 60)
            sc.inpool = False

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "street"; sc.scroll = u * 700
    pxx = 1250 + 60 * math.sin(u * 1.3)
    sc.actor("papa", "papa", pxx, FL, PS, z=3, rot=-80, cy=FL - 110, mirror=True, mouth=0.4, brows=1, arm=170, arm_l=-170)
    sc.actor("kid", "kid", 420 + 40 * math.sin(u * 2), FL - abs(math.sin(u * 10)) * 35, KS, z=2, mirror=True, arm=120, arm_l=-120)
    sc.actor("pip", "pip", 750 + 50 * math.sin(u * 1.7), FL, IS, z=2, slide=1.0, mirror=True, mouth=None)
    sc.A["pip"].pop("mouth", None)
    sc.actor("frog", "frog", 180, FL + 5 - abs(math.sin(u * 7)) * 120, FS, z=4)
    sc.actor("star", "star", 1000 + 200 * math.sin(u), 280, 50, z=5, rot=u)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, pxx - 280, FL - 110, 1, 4, 260))
    hy = FL - 280
    for st in (3.0, 9.0, 19.0, 33.0):   # lawn sprinklers spray him as he passes
        if st - 1.0 < u < st + 1.6:
            sx = pxx + 700 - (u - st + 1.0) * 700
            sc.over.append(lambda img, d, sx=sx: (sprinkler(d, sx, FL - 60, t * 9, False, t), spray(d, sx, FL - 100, -math.pi / 2 - 0.4, t, 320, 0.3, 14, 9, 1.0)))
            if abs(u - st) < 0.8: sc.over.append(lambda img, d: wet(d, pxx, hy, t, 6, 150))
    if 12.0 < u < 15.0:
        mx = pxx + 1100 - (u - 12.0) * 700
        sc.over.append(lambda img, d: mailbox(d, mx, FL - 40, (u - 13.0) * 3 if u > 13.0 else 0))
        if u > 13.1: sc.word("DING!", pxx, 450, 110, (45, 110, 230), u - 13.1)
    if 20.4 < u < 30:
        if u < 21.6:
            gx = pxx + 860 - (u - 20.4) * 700; sc.over.append(lambda img, d: gnome_hat(d, gx, FL - 30, 1.0))
        else:
            sc.over.append(lambda img, d: gnome_hat(d, pxx + 200, FL - 170, 0.9, 90))
            sc.word("GNOME HAT!", W / 2, 300, 110, (232, 52, 52), u - 21.6) if u < 25 else None
    if 26.6 < u < 29:
        sc.over.append(lambda img, d: S.drops(d, pxx, FL - 40, u - 27.0, 20, 9, 1.6))
        if u < 27.0: sc.over.append(lambda img, d: d.ellipse([pxx + 700 - (u - 26.6) * 1700, FL + 10, pxx + 1000 - (u - 26.6) * 1700, FL + 60], fill=(110, 180, 240), outline=OUTL, width=4))
        sc.word("PUDDLE! SPLASH!", W / 2, 300, 110, (45, 110, 230), u - 27.0)
    if u > 30: sc.over.append(lambda img, d: gnome_hat(d, pxx + 200, FL - 170, 0.9, 90))
    if u > 36.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Around the block... and back home!", u - 36.0, 95, size=58))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "street"; sc.scroll = (TL.dur["chase"] + u) * 700
    sc.actor("papa", "papa", 1250, FL, PS, z=3, rot=-80, cy=FL - 110, mirror=True, mouth=0.4, brows=1, arm=170, arm_l=-170)
    sc.over.append(lambda img, d: gnome_hat(d, 1450, FL - 170, 0.9, 90))
    sc.veil = 0.55
    def icon(d, i, cx, cy, s):
        if i == 0: K.flowers(d, 0, 0, 0, n=0) if False else [d.ellipse([cx - 60 * s + k * 40 * s - 18 * s, cy - 30 * s - 18 * s, cx - 60 * s + k * 40 * s + 18 * s, cy - 30 * s + 18 * s], fill=BCOLS[k], outline=OUTL, width=3) for k in range(4)]
        elif i == 1:
            d.ellipse([cx - 110 * s, cy - 40 * s, cx + 110 * s, cy + 30 * s], fill=(60, 150, 230), outline=OUTL, width=4); d.ellipse([cx - 90 * s, cy - 40 * s, cx + 90 * s, cy - 6 * s], fill=WATER)
        else:
            d.ellipse([cx - 100 * s, cy - 70 * s, cx + 100 * s, cy + 40 * s], fill=(70, 160, 65), outline=OUTL, width=4)
    sc.ui.append(lambda img, d: (B.big_text(d, (W / 2, 120), "Where will Papa stop?", 110, (232, 52, 52), pop(u - 0.2, 0.3)),
                                 ST.quiz_cards(img, d, W, 470, [("A", "the flowers"), ("B", "the pool"), ("C", "the bushes")], u - 1.0, None, icon)))
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, (60, 185, 80), pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; cast(sc, pip=True); sc.fill = 1.0; sc.mat = 1.0; sc.matwet = True; sc.ramp = True
    P = sc.A["papa"]
    for nm in ("kid", "pip", "frog"): sc.A[nm].update(look=(-30, 0))
    sc.A["kid"].update(x=380); sc.A["pip"].update(x=620, mirror=True); sc.A["frog"].update(x=820, feet=FL + 5)
    if u < 3.0:
        x = -300 + (1000 + 300) * (u / 3.0); P.update(x=x, rot=-80, cy=FL - 110, mirror=True, mouth=0.6, brows=1)
        sc.over.append(lambda img, d: (ST.whoosh_lines(d, x - 260, FL - 110, 1, 4, 220), gnome_hat(d, x + 200, FL - 170, 0.9, 90)))
        if u > 0.6: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 9)) * 40)
    elif u < LAND_T:
        q = (u - 3.0) / (LAND_T - 3.0); x = 1000 + (PLX - 1000) * q; y = FL - 160 - 460 * math.sin(math.pi * q) + 140 * q
        P.update(x=x, rot=-80 + 70 * q, cy=y, mirror=True, mouth=0.9, brows=1, arm=170, arm_l=-170)
        if q < 0.5: sc.word("BOING!", 1050, 560, 110, (255, 140, 40), u - 3.0)
    else:
        q = u - LAND_T; sc.inpool = True
        P.update(x=PLX, feet=PLY + 150, z=0.4, rot=0, mouth=0.9 if q < 3 else None, brows=1 if q < 2 else 0, laugh=q > 3.6, arm=150, arm_l=-150)
        P.pop("rot", None)
        if P["mouth"] is None: del P["mouth"]
        sc.over.append(lambda img, d: S.drops(d, PLX, PLY - 40, q, 30, 7, 2.2))
        sc.over.append(lambda img, d: S.drops(d, PLX - 120, PLY - 40, q - 0.15, 20, 8, 1.8))
        if q < 0.5: sc.shake = 30 * clamp(1 - q / 0.5)
        if not sc.hook and q < 3.5: sc.word("SPLASH!!", W / 2, 260, 170, (45, 110, 230), q)
        hy = B.head_y(PS, PLY + 150)
        sc.over.append(lambda img, d: gnome_hat(d, PLX + 10, hy - 140 - 500 * (1 - ease(clamp((q - 1.0) / 0.5))), 0.9) if q > 1.0 else None)
        if q > 1.6: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150, feet=FL - abs(math.sin(u * 8)) * 40); sc.A["pip"].update(laugh=True, arm=160, arm_l=-160)
        if q > 9.6:      # everyone jumps in
            k = clamp((q - 9.6) / 1.4)
            sc.A["pip"].update(x=620 + (PLX + 150 - 620) * k, slide=1.0 if k < 1 else 0.0, feet=FL if k < 1 else PLY + 110, z=0.5 if k >= 1 else 2)
            if k >= 1: sc.A["pip"].pop("slide", None)
            if q > 10.4:
                k2 = clamp((q - 10.4) / 0.9); sc.A["kid"].update(x=380 + (PLX - 170 - 380) * k2, feet=(FL - 300 * math.sin(math.pi * k2)) if k2 < 1 else PLY + 120, z=0.5 if k2 >= 1 else 2)
            if q > 11.0: sc.over.append(lambda img, d: S.drops(d, PLX - 170, PLY, q - 11.3, 16, 2, 1.3))
            if q > 12.0:
                k3 = clamp((q - 12.0) / 0.8); sc.A["frog"].update(x=820 + (PLX + 260 - 820) * k3, feet=FL + 5 - 300 * math.sin(math.pi * k3) if k3 < 1 else PLY - 30)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, pip=True); sc.fill = 1.0; sc.mat = 1.0; sc.matwet = True
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", BX), ("papa", PX), ("pip", IX)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm != "pip": a_.update(tilt=8 * sw)
    if li in (1, 5): sc.A["pip"].update(slide=1.0, x=IX - 200 * math.sin(math.pi * ((t - L["t0"]) / 3 % 1)))
    sc.A["frog"].update(x=1650, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    hy = B.head_y(PS, FL)
    sc.over.append(lambda img, d: gnome_hat(d, sc.A["papa"]["x"] + 10, hy - 140 - FL + sc.A["papa"]["feet"], 0.9))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SPLASH PARTY!", sc.u + 0.4, (45, 110, 230), y=230))
    if L is not None and li in (2, 6) and t > L["t0"]:
        sc.over.append(lambda img, d: S.drops(d, PLX, PLY, (t - L["t0"]) % 1.6, 16, li, 1.4)); sc.word("SPLASH! SPLASH!", W / 2, 470, 100, (45, 110, 230), t - L["t0"])

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, pip=True); sc.fill = 1.0; sc.mat = 1.0; sc.matwet = True
    for nm in ("papa", "kid", "pip"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 1000), "Pip will be back! SLIDE TIME!", 80, S.PIP_RD, pop(u - 9.0, 0.3)))

# ---------------- frame ----------------
GRASS_SH = (95, 170, 78)
HEAT = {"open": 1.0, "sub": 1.0, "song1": 1.0, "plan": 1.0, "sad": 1.0}
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.bg = "yard"; sc.scroll = 0.0; sc.hook = hook; sc.back = []
    sc.fill = 0.0; sc.mat = 0.0; sc.matwet = False; sc.inpool = False; sc.ramp = False; sc.therm = 0.95; sc.veil = 0.0
    V[beat](sc)
    if sc.bg == "yard": img = yard_bg(t, HEAT.get(beat, 0.5), sc.therm)
    else: img = street_bg(t, sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d)
    if sc.bg == "yard":
        slide_mat(d, 330, 1200, sc.mat, sc.matwet, t)
        if sc.ramp: ramp(d, 1100, FL + 20)
        pool(d, sc.fill, 0.0, t)
    for f in sc.under: f(img, d)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a.get("z", 0) >= 1 or sc.bg != "yard": ST.shadow(d, a, FL + 4, GRASS_SH)
    for a in acts: img = ST.draw_actor(img, a, t, MOUTH)
    d = ImageDraw.Draw(img)
    if sc.inpool:
        pool_front(d)
        for a in acts:   # bring the not-in-pool actors back on top of the pool front
            if a.get("z", 0) >= 1 and abs(a["x"] - PLX) < PRX + 200: img = ST.draw_actor(img, a, t, MOUTH)
        d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.veil > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), sc.veil); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in DLGT:
            if t0 <= t < t1 and b == beat:
                a_ = sc.A.get(who if who != "all" else "kid")
                if a_ is None or a_.get("hide"): continue
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                ST.say(d, W, H, hx, hy, txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, PLX - 60, PLY - 160, 1.7, 1.2, 0.8, (0.45,), 34)
        img = ST.hook_ui(img, t, "SPLASH!!", (45, 110, 230))
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- thumbnails ----------------
def _crown(d, cx, cy, rx, n=9, seed=3):
    """splash crown: tall water spikes around the rim + flying drops."""
    rnd = random.Random(seed)
    for i in range(n):
        f = i / (n - 1); x = cx - rx + 2 * rx * f; h = 260 + 160 * math.sin(math.pi * f) + rnd.uniform(-40, 40); w = 2 * rx / n * 0.9
        P = [(x - w * 0.7, cy + 10), (x - w * 0.25, cy - h * 0.6), (x + rnd.uniform(-30, 30), cy - h), (x + w * 0.25, cy - h * 0.6), (x + w * 0.7, cy + 10)]
        d.polygon(P, fill=(150, 210, 255), outline=OUTL); d.line(P, fill=OUTL, width=6)
        d.line([(x - w * 0.15, cy - h * 0.2), (x, cy - h * 0.75)], fill=(255, 255, 255), width=10)
        tx, ty = P[2]; rr = 26; d.ellipse([tx - rr, ty - 90 - rr, tx + rr, ty - 90 + rr], fill=(150, 210, 255), outline=OUTL, width=5)

def _big_pool(d, cx, cy, rx, ry, back=True):
    if back:
        d.ellipse([cx - rx - 20, cy - ry - 20, cx + rx + 20, cy + ry + 20], fill=OUTL)
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=WATER)
    else:
        bot = cy + 150
        d.rectangle([cx - rx - 20, cy, cx + rx + 20, bot], fill=(60, 150, 230))
        d.chord([cx - rx - 20, bot - ry, cx + rx + 20, bot + ry], 0, 180, fill=(60, 150, 230), outline=OUTL, width=8)
        d.line([(cx - rx - 20, cy), (cx - rx - 20, bot)], fill=OUTL, width=8); d.line([(cx + rx + 20, cy), (cx + rx + 20, bot)], fill=OUTL, width=8)
        d.arc([cx - rx - 20, cy - ry - 20, cx + rx + 20, cy + ry + 20], 0, 180, fill=OUTL, width=50)
        d.arc([cx - rx - 20, cy - ry - 20, cx + rx + 20, cy + ry + 20], 0, 180, fill=(255, 90, 90), width=34)
        for k in range(6): xx = cx - rx + 80 + k * (2 * rx - 160) / 5; d.arc([xx - 60, cy + ry + 20, xx + 60, cy + ry + 100], 200, 340, fill=(255, 255, 255), width=12)

def thumb_a(path):
    """Papa crashes into the pool: giant water crown, Pip belly-sliding in on the left, Barsy cheering."""
    img = S.burst(W, H, (130, 210, 255), (60, 150, 240), 1180, 560).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([-400, 820, 2400, 1500], fill=(115, 200, 95), outline=OUTL, width=8)
    cx, cy = 1200, 820
    _big_pool(d, cx, cy, 600, 130, True)
    _crown(d, cx, cy - 20, 560, 9, 4)
    S.sticker(img, "papa", 0.92, cx, 1080, 16, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, -10)); d = ImageDraw.Draw(img)
    _big_pool(d, cx, cy, 600, 130, False)
    S.pip_sticker(img, 0.6, 300, 1050, 14, tilt=80, mouth=1.0, laugh=True, arm=-60, arm_l=60); d = ImageDraw.Draw(img)
    for k in range(4): d.line([(470 + 20 * k, 880 + 40 * k), (640 + 20 * k, 880 + 40 * k)], fill=(255, 255, 255), width=12)
    S.thumb_words(d, ["PAPA'S", "BIG SPLASH!"], 470, 40, [140, 150], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1640, 130, "SPLASH!!", (45, 110, 230), 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """NEW FRIEND: Pip huge, belly-sliding toward us on blue ice; Papa tiny & soaked behind."""
    img = S.burst(W, H, (180, 235, 255), (80, 170, 245), 1300, 560).convert("RGB"); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.42, 470, 1000, 10, arm=160, arm_l=-160, mouth=1.0, brows=1, look=(20, -10)); d = ImageDraw.Draw(img)
    wet(d, 470, 650, 0.3, 8, 150)
    for k in range(5): d.line([(1500 + 30 * k, 880 + 40 * k), (1880, 880 + 40 * k)], fill=(255, 255, 255), width=14)
    S.pip_sticker(img, 1.35, 1250, 1130, 18, mouth=1.0, laugh=True, arm=150, arm_l=-150); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["NEW", "FRIEND!"], 470, 60, [150, 160], [(255, 255, 255), S.PIP_RD])
    B.bubble(d, 1620, 120, "WHEEE!", S.PIP_RD, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """TOO HOT: giant red thermometer, sun with sunglasses, Papa soaked by the wild hose, Barsy laughing."""
    img = S.burst(W, H, (255, 215, 90), (255, 130, 40), 960, 300).convert("RGB"); d = ImageDraw.Draw(img)
    sun_hot(d, 1680, 180, 0.3, 1.0)
    d.rounded_rectangle([110, 300, 190, 900], radius=40, fill=(255, 255, 255), outline=OUTL, width=8)
    d.ellipse([70, 860, 230, 1020], fill=(232, 52, 52), outline=OUTL, width=8); d.rectangle([130, 330, 170, 900], fill=(232, 52, 52))
    S.sticker(img, "papa", 0.95, 960, 1130, 16, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, -20)); d = ImageDraw.Draw(img)
    pts = [(1900, 1080), (1700, 980), (1500, 1040), (1330, 900), (1380, 760), (1250, 650)]
    hose_path(d, pts, 30); ex, ey = nozzle(d, 1250, 650, math.pi + 0.5, 1.6)
    spray(d, ex, ey, math.pi + 0.35, 0.37, 380, 0.3, 30, 5, 0.25)
    wet(d, 960, 400, 0.6, 10, 220)
    S.sticker(img, "kid", 0.6, 330, 1130, 12, mirror=True, laugh=True, arm=165, arm_l=-165)
    d = ImageDraw.Draw(img)
    S.thumb_words(d, ["TOO", "HOT!"], 560, 40, [150, 170], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1450, 430, "SPLOOSH!", (45, 110, 230), 1.1)
    return S.thumb_save(img, path)

def _rot_sticker(img, L, x, cy, rot, outline=16):
    from PIL import ImageFilter
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1)); Wt = Image.new("RGBA", L.size, (255, 255, 255, 0)); Wt.putalpha(m)
    pos = (int(x - L.width / 2), int(cy - L.height / 2)); img.paste(Wt, pos, Wt); img.paste(L, pos, L)

def _blob_splash(d, cx, cy, rx, ry, seed=5):
    """round, bubbly water explosion (reads as water, not ice)."""
    rnd = random.Random(seed)
    blobs = [(cx + rnd.uniform(-rx, rx), cy - abs(rnd.gauss(0, ry * 0.6)), rnd.uniform(50, 110)) for _ in range(26)]
    for x, y, r in blobs: d.ellipse([x - r - 7, y - r - 7, x + r + 7, y + r + 7], fill=OUTL)
    for x, y, r in blobs: d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 185, 255))
    for x, y, r in blobs[::2]: d.ellipse([x - r * 0.55, y - r * 0.6, x - r * 0.1, y - r * 0.2], fill=(225, 245, 255))
    for i in range(22):
        a = math.pi * (1.05 + 0.9 * i / 21); R = rx * rnd.uniform(1.1, 1.5); x = cx + math.cos(a) * R; y = cy + math.sin(a) * ry * rnd.uniform(1.4, 2.2)
        r = rnd.uniform(16, 32); d.ellipse([x - r, y - r * 1.3, x + r, y + r], fill=(90, 185, 255), outline=OUTL, width=5)

def thumb_d(path):
    """Papa DIVES head-first into the pool (huge splash), Pip belly-slides in with speed lines; hot orange sky."""
    img = S.burst(W, H, (255, 215, 90), (255, 135, 40), 1250, 380).convert("RGB"); d = ImageDraw.Draw(img)
    sun_hot(d, 1760, 150, 0.3, 1.0)
    d.rectangle([0, 900, W, H], fill=(115, 200, 95)); d.line([(0, 900), (W, 900)], fill=OUTL, width=8)
    cx, cy = 1230, 930
    d.ellipse([cx - 560, cy - 120, cx + 560, cy + 120], fill=OUTL); d.ellipse([cx - 540, cy - 104, cx + 540, cy + 104], fill=WATER)
    _blob_splash(d, cx, cy - 40, 420, 200, 7)
    L = B.char_layer("papa", 0.95, mirror=True, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(10, 20))
    _rot_sticker(img, L, 1150, 470, 135); d = ImageDraw.Draw(img)
    for k in range(5): d.line([(800 - 40 * k, 120 + 50 * k), (950 - 40 * k, 240 + 50 * k)], fill=(255, 255, 255), width=16)
    d.rectangle([cx - 580, cy, cx + 580, H], fill=(60, 150, 230)); d.line([(cx - 580, cy), (cx - 580, H)], fill=OUTL, width=8); d.line([(cx + 580, cy), (cx + 580, H)], fill=OUTL, width=8)
    d.arc([cx - 580, cy - 125, cx + 580, cy + 125], 0, 180, fill=OUTL, width=46); d.arc([cx - 580, cy - 125, cx + 580, cy + 125], 0, 180, fill=(255, 90, 90), width=30)
    S.pip_sticker(img, 0.72, 330, 1020, 16, tilt=80, mouth=1.0, laugh=False, arm=-60, arm_l=60); d = ImageDraw.Draw(img)
    for k in range(4): d.line([(520 + 25 * k, 860 + 45 * k), (700 + 25 * k, 860 + 45 * k)], fill=(255, 255, 255), width=14)
    S.thumb_words(d, ["TOO", "HOT!"], 330, 40, [150, 190], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1690, 560, "SPLASH!!", (45, 110, 230), 1.15)
    return S.thumb_save(img, path)

def thumb_e(path):
    """Big shocked Papa face, giant water balloons raining down, Pip laughing with an ice pop."""
    img = S.burst(W, H, (130, 215, 255), (255, 150, 60), 960, 1200).convert("RGB")
    img = S.burst(W, H, (255, 215, 90), (255, 135, 40), 900, 700).convert("RGB"); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 1.35, 860, 1700, 18, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, -30)); d = ImageDraw.Draw(img)
    for k, (bx, by, r) in enumerate([(560, 170, 95), (860, 110, 120), (1160, 200, 95), (720, 330, 70), (1010, 360, 70)]):
        water_balloon(d, bx, by, r, BCOLS[k])
        for j in range(3): d.line([(bx - 30 + 30 * j, by - r - 30), (bx - 30 + 30 * j, by - r - 90)], fill=(255, 255, 255), width=8)
    S.pip_sticker(img, 0.95, 1620, 1130, 16, laugh=True, arm=150, arm_l=-60); d = ImageDraw.Draw(img)
    ice_pop(d, 1470, 640, 1.6, 0.0, (80, 160, 240), -20)
    S.thumb_words(d, ["UH-", "OH!"], 230, 60, [150, 170], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1600, 150, "5 BALLOONS!", (45, 110, 230), 1.0)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_d(path)          # D kept (user asked for a more exciting cover): Papa diving head-first into a huge splash + Pip sliding in, orange sky


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_splash_day", (W, H))
