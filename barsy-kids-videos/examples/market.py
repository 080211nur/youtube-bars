"""Supermarket Shopping Race! — 16:9 STORY cartoon, ~8.2 min (batch 2026-12-12; Lulu the Flamingo's 2nd video, with
Maple the Fox and a Pip the Penguin cameo). A bright American-style grocery store (no real brands: generic boxes, cans,
cartons) laid out as one long strip of sections: FRUIT, BREAD, CEREAL & CANS, MILK & CHEESE, FROZEN, CHECKOUT.
Story: Papa's picnic shopping list (5 apples, bananas, bread, cereal, milk, cheese) -> SONG 1 "Push the Cart" (original)
-> FRUIT: count 5 apples, Papa builds an apple tower... BONK -> BREAD: banana peel slide, loaves rain, bread hat ->
call & response "Can you say BEEP BEEP?" -> sub BONK -> FROGGY'S TURN: hide-and-seek in the cereal boxes ("Where is
Froggy?") -> CANS: Papa takes the bottom can, the tower falls, he log-rolls on cans -> LULU & MAPLE arrive ("Who's
that?!" a pink leg + a ZOOM blur) -> CHEESE: Lulu stands on one leg to reach the top shelf -> SONG 2 "Shopping Race"
(original) -> RACE through the store (Maple zooms) -> FROZEN: Papa's mustache freezes, PIP pops out of the freezer ->
QUIZ "Which one is NOT on our list?" -> TWIST: Papa lets go to wave, the cart runs away with Froggy in it -> CHASE
down the aisles (Papa jumps in the cart, flour cloud, balloons, mop) -> CRASH into the orange pyramid at the checkout,
oranges everywhere -> checkout BEEP x6 -> PICNIC in the park (reprise) -> subscribe outro.
Hook (first 5 s): the cart crashes into the orange pyramid, ORANGES EVERYWHERE -> "How did THIS happen?!"."""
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
PX, PS = 880, 0.74
BX, KS = 420, 0.62
FX, FS = 1250, 0.5
LX, LS = 1450, 0.6            # Lulu
MPX, MS = 1700, 0.5           # Maple
IPX, IS = 1620, 0.5           # Pip (cameo)
RED, BLUE, YEL, GRN, PUR, ORA = (232, 52, 52), (45, 110, 230), (255, 205, 40), (60, 185, 80), (150, 75, 200), (255, 140, 40)
BCOLS = [RED, BLUE, YEL, GRN, PUR, ORA]
SECT = {"fruit": 0, "bread": 1, "cereal": 2, "milk": 3, "frozen": 4, "checkout": 5}

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Push the cart, push the cart,", "C5 D5 E5 C5 D5 E5", ".5 .5 1 .5 .5 1"),
    mel("Roll it down the aisle!", "G5 G5 A5 G5 E5", "1 .5 .5 1 3"),
    mel("Ap ~ples, bread and ba ~na ~nas,", "E5 E5 F5 G5 A5 G5 F5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Shop ~ping with a smile!", "D5 E5 F5 D5 C5", "1 .5 .5 1 3"),
    mel("Push the cart, push the cart,", "C5 D5 E5 C5 D5 E5", ".5 .5 1 .5 .5 1"),
    mel("Beep, beep, out of the way!", "G5 G5 A5 G5 F5 E5", "1 1 .5 .5 .5 2.5"),
    mel("Milk and cheese and some ~thing sweet,", "E5 E5 F5 G5 A5 G5 F5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Shop ~ping with a smile!", "D5 E5 F5 D5 C5", "1 .5 .5 1 3"),
]
SONG2 = [
    mel("Rea ~dy, set, GO!", "C5 E5 G5 C6", "1 1 1 3"),
    mel("Zoom, zoom, find the cheese!", "E5 E5 G5 A5 G5", "1 1 .5 .5 3"),
    mel("Stretch up high, on one leg,", "A5 G5 A5 G5 E5 D5", ".5 .5 1 .5 .5 2"),
    mel("Got it! Got it! Yes, please!", "C5 D5 E5 F5 G5 C6", ".5 .5 .5 .5 1 3"),
    mel("Rea ~dy, set, GO!", "C5 E5 G5 C6", "1 1 1 3"),
    mel("Zoom, zoom, grab the bread!", "E5 E5 G5 A5 G5", "1 1 .5 .5 3"),
    mel("Count the ap ~ples, one, two, three,", "A5 G5 A5 G5 E5 F5 G5", ".5 .5 .5 .5 1 1 2"),
    mel("Got it! Got it! Yes, please!", "C5 D5 E5 F5 G5 C6", ".5 .5 .5 .5 1 3"),
]
SONG3 = [   # reprise, tune of song 1
    mel("Pic ~nic time, pic ~nic time,", "C5 D5 E5 C5 D5 E5", ".5 .5 1 .5 .5 1"),
    mel("Sit down on the grass!", "G5 G5 A5 G5 E5", "1 .5 .5 1 3"),
    mel("Ap ~ples, bread and ba ~na ~nas,", "E5 E5 F5 G5 A5 G5 F5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("What a yum ~my lunch!", "D5 E5 F5 D5 C5", "1 .5 .5 1 3"),
    mel("Thank you, friends, thank you, friends,", "C5 D5 E5 C5 D5 E5", ".5 .5 1 .5 .5 1"),
    mel("Beep, beep, what a fun day!", "G5 G5 A5 G5 F5 E5", "1 1 .5 .5 .5 2.5"),
    mel("Lu ~lu, Ma ~ple, Pip and me,", "E5 E5 F5 G5 A5 G5 F5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Shop ~ping is such fun!", "D5 E5 F5 D5 C5", "1 .5 .5 1 3"),
]
BPM1, BPM2, BPM3 = 124, 140, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 15.0), ("sub", S.SUB_LEN), ("song1", slen(SONG1, BPM1) + 2.0), ("list", 16.0),
         ("fruit", 22.0), ("scale", 16.0), ("banana", 22.0), ("callresp", 14.0), ("bonk", 3.4), ("froggy", 21.0), ("cans", 22.0),
         ("meet", 28.0), ("cheese", 18.0), ("milk", 20.0), ("song2", slen(SONG2, BPM2) + 2.5), ("race", 22.0), ("frozen", 24.0),
         ("quiz", 15.0), ("twist", 14.0), ("chase", 50.0), ("crash", 20.0), ("checkout", 16.0),
         ("party", slen(SONG3, BPM3) + 12.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
HOOK_BEAT, HOOK_U = "crash", 1.2
CRASH_T = 2.0                 # u in "crash" when the cart hits the oranges

DLG = [
    ("open", 1.6, "papa", "Picnic day! Let's go shopping!"), ("open", 5.6, "kid", "I'll push the cart!"), ("open", 9.4, "frog", "Ribbit! Me too!"),
    ("list", 0.6, "papa", "Here's our shopping list!"), ("list", 10.4, "kid", "Let's find them all!"),
    ("fruit", 0.6, "papa", "Five apples, please!"), ("fruit", 11.0, "papa", "Look! An apple tower!"), ("fruit", 17.6, "kid", "Papa, are you okay?"),
    ("scale", 0.6, "papa", "Let's weigh the bananas!"), ("scale", 4.6, "frog", "Ribbit! Weigh ME!"), ("scale", 11.6, "kid", "Bananas in the cart!"),
    ("banana", 0.6, "kid", "Bananas! Got them!"), ("banana", 4.6, "papa", "Whoa! A banana peel!"), ("banana", 14.6, "papa", "I'm a sandwich!"),
    ("banana", 18.4, "kid", "Bread? Check!"),
    ("callresp", 0.6, "kid", "Can you say BEEP BEEP?"), ("callresp", 8.6, "kid", "Louder! BEEP BEEP!"),
    ("froggy", 0.9, "frog", "Ribbit! Hide and seek!"), ("froggy", 7.0, "star", "Where is Froggy?"), ("froggy", 15.4, "papa", "Cereal with a FROG?!"),
    ("cans", 0.6, "papa", "I need just ONE can..."), ("cans", 8.4, "kid", "Uh-oh! Look out!"), ("cans", 15.6, "papa", "I'm rolling!"),
    ("meet", 1.6, "kid", "What was that?!"), ("meet", 8.0, "maple", "ZOOM ZOOM! Hi, friends!"), ("meet", 10.8, "lulu", "TA-DAA! We're shopping too!"),
    ("meet", 17.0, "maple", "Let's have a shopping RACE!"), ("meet", 21.4, "all", "YES!"),
    ("cheese", 0.6, "kid", "The cheese is SO high!"), ("cheese", 4.0, "lulu", "Stand on one leg... and stretch!"), ("cheese", 12.6, "lulu", "TA-DAA! Cheese!"),
    ("milk", 0.6, "papa", "Shake the milk... shake, shake!"), ("milk", 9.6, "kid", "Papa has a milk beard!"), ("milk", 13.6, "papa", "Ho, ho, ho!"),
    ("race", 0.6, "maple", "Ready, set... ZOOM!"), ("race", 9.0, "papa", "Wait for me!"), ("race", 14.0, "kid", "Milk? Check!"),
    ("frozen", 0.6, "papa", "Brrr! The frozen aisle!"), ("frozen", 7.4, "kid", "Papa! Your mustache!"), ("frozen", 12.2, "pip", "Honk honk! Hi! I LOVE it here!"),
    ("frozen", 17.4, "pip", "Ice pops for the picnic!"),
    ("twist", 0.6, "papa", "Bye, Pip! Bye-bye!"), ("twist", 5.4, "kid", "Papa! The CART!"), ("twist", 9.6, "frog", "Ribbit! Wheee!"),
    ("chase", 4.0, "papa", "Stop that cart!"), ("chase", 14.6, "papa", "Got it! Uh-oh..."), ("chase", 25.0, "maple", "ZOOM! I'll catch you!"),
    ("chase", 35.0, "papa", "Sorry! Excuse me!"),
    ("crash", 6.0, "papa", "Oranges, anyone?"), ("crash", 10.0, "kid", "We made it to the checkout!"), ("crash", 14.6, "lulu", "TA-DAA!"),
    ("checkout", 0.6, "papa", "Beep them all!"), ("checkout", 11.4, "papa", "Now... PICNIC!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def beep(mix, st, amp=0.16): mix.tone(st, 1880, 0.12, amp, "toy")
def cart_rattle(mix, st, dur, rate=8.0, amp=0.05):
    rs = random.Random(int(st * 10)); k = 0
    while k / rate < dur: mix.tone(st + k / rate, 900 + rs.uniform(-200, 200), 0.03, amp, "pluck"); k += 1
def roll_cans(mix, st, n=10):
    for k in range(n): mix.tone(st + k * 0.13, 1300 + 120 * (k % 3), 0.08, 0.1, "bell")
def brrr(seed=7): return K.word([(0, "u"), (1, "u")], [(0, 260), (1, 250)], 0.9, 0.5, seed) * (0.6 + 0.4 * np.sign(np.sin(np.arange(int(0.9 * K.SR)) / K.SR * 2 * np.pi * 28)))
def honk2(mix, st, amp=0.35): mix.add(st, S.honk(420, 0.18, amp)); mix.add(st + 0.24, S.honk(420, 0.22, amp))

def build_audio(path):
    mix = B.Mixer(TOTAL); T = TL.start
    hm = B.Mixer(3.3); A[HOOK_BEAT](hm, -HOOK_U); ST.dialogue_audio(hm, TL, DLG, only=HOOK_BEAT, shift=-TL[HOOK_BEAT] - HOOK_U)
    S.hit(hm, 0.0, 0.9); hm.add(0.0, S.whoosh(0.5, 0.5))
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
    ST.bed(mix, T, T + 14, "happy", 0.35, 120); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.add(T + 2.0, S.whoosh(1.0, 0.25)); mix.chime(T + 4.0, (783.99, 1046.5), 0.08); cart_rattle(mix, T + 6.6, 2.4)
    mix.boing(T + 10.0, 0.3); mix.boing(T + 10.5, 0.3)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 5: beep(mix, L["t0"], 0.14); beep(mix, L["t0"] + 60 / BPM1, 0.14)
@a
def A_list(mix, T):
    ST.bed(mix, T, T + 14, "calm", 0.35, 108); mix.add(T + 0.8, S.whoosh(0.6, 0.3))
    for k in range(6): mix.pop(T + 2.4 + k * 1.2, 0.35); mix.tone(T + 2.4 + k * 1.2, NOTE[["C5", "D5", "E5", "F5", "G5", "A5"][k]], 0.25, 0.1, "glock")
    mix.add(T + 10.9, B.word_yay(), 1.0, mouth="kid")
@a
def A_fruit(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.pop(T + 3.0 + k * 1.3, 0.4); mix.tone(T + 3.0 + k * 1.3, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.3, 0.12, "glock")
    for k in range(4): mix.tone(T + 11.6 + k * 0.5, 600 + 120 * k, 0.1, 0.1, "pluck")
    mix.add(T + 13.6, S.whistle_slide(1200, 400, 0.6, 0.12))
    for k in range(5): mix.thud(T + 14.2 + k * 0.18, 0.4); mix.boing(T + 14.25 + k * 0.18, 0.25)
    mix.add(T + 15.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_scale(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.35, 120)
    for k in range(3): mix.boing(T + 4.0 + k * 0.5, 0.3)
    mix.tone(T + 6.2, 1500, 0.2, 0.1, "bell"); mix.add(T + 8.0, S.whistle_slide(400, 1800, 1.2, 0.14))
    for k in range(8): mix.tone(T + 8.0 + k * 0.15, 2000, 0.03, 0.06, "pluck")
    mix.boing(T + 9.2, 0.7); mix.add(T + 9.4, S.whoosh(0.8, 0.3)); mix.pop(T + 10.6, 0.4); mix.pop(T + 10.9, 0.4)
    mix.add(T + 12.6, B.word_yay(), 1.0, mouth="kid")
@a
def A_milk(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.35, 122)
    for k in range(6): mix.add(T + 2.6 + k * 0.4, S.whoosh(0.3, 0.2, seed=k)); mix.tone(T + 2.6 + k * 0.4, 300, 0.1, 0.1, "bass")
    mix.pop(T + 5.4, 0.7); mix.add(T + 5.5, S.splash(1.0, 0.7)); mix.add(T + 6.0, whoa(9), 0.8, mouth="papa")
    mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 14.6 + k * 0.25, 1568 if k % 2 else 1318.5, 0.2, 0.06, "bell")
@a
def A_banana(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 128); S.banner_sfx(mix, T + 0.2, 0.5); mix.pop(T + 2.0, 0.4)
    mix.add(T + 5.0, S.squeak(0.4)); mix.add(T + 5.4, S.whistle_slide(400, 1600, 1.6, 0.14)); mix.add(T + 5.6, whoa(4), 0.9, mouth="papa")
    mix.thud(T + 8.0, 0.8)
    for k in range(6): mix.thud(T + 8.6 + k * 0.3, 0.3); mix.boing(T + 8.65 + k * 0.3, 0.15)
    mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.chime(T + 18.8, (783.99, 1046.5), 0.08)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.38, 124)
    for k, st in enumerate((3.4, 6.0, 11.0)): beep(mix, T + st); beep(mix, T + st + 0.3); mix.add(T + st + 0.2, B.word_yay() if k == 2 else B.word_wee(), 0.7, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 21, "sneaky", 0.45, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.boing(T + 2.0 + k * 0.5, 0.3)
    mix.pop(T + 4.4, 0.4); mix.add(T + 11.0, S.whoosh(0.4, 0.2))
    for k in range(10): mix.tone(T + 12.6 + k * 0.05, 3000 - 100 * k, 0.04, 0.05, "pluck")
    mix.pop(T + 13.4, 0.6); mix.add(T + 13.5, B.word_hey(), 0.9, mouth="frog"); mix.add(T + 13.9, whoa(5), 0.8, mouth="papa")
    mix.add(T + 17.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_cans(mix, T):
    ST.bed(mix, T, T + 22, "sneaky", 0.4, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.tone(T + 3.0 + k * 0.6, 500 + 60 * k, 0.15, 0.1, "pluck")
    mix.add(T + 5.4, S.squeak(0.3)); mix.tone(T + 6.4, 1500, 0.3, 0.1, "bell")
    roll_cans(mix, T + 9.4, 18); mix.thud(T + 9.6, 0.6); mix.add(T + 10.0, whoa(6), 0.9, mouth="papa")
    cart_rattle(mix, T + 11.0, 5.0, 14, 0.06); mix.thud(T + 17.0, 0.7); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_meet(mix, T):
    S.zoom_sfx(mix, T + 0.3, 0.25); mix.add(T + 1.0, whoa(8), 0.6, mouth="papa")
    ST.bed(mix, T + 2.0, T + 7.0, "sneaky", 0.45); S.zoom_sfx(mix, T + 3.4, 0.18)
    mix.scratch(T + 6.8, 0.3); mix.chime(T + 7.2, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12); S.zoom_sfx(mix, T + 7.0, 0.22)
    ST.bed(mix, T + 7.4, T + 26, "happy", 0.38, 128); S.tada_sfx(mix, T + 11.8, 0.2); mix.add(T + 21.6, B.word_yay(), 1.0, mouth="kid")
@a
def A_cheese(mix, T):
    ST.bed(mix, T, T + 18, "calm", 0.35, 104)
    for k in range(6): mix.add(T + 5.0 + k * 0.6, S.whistle_slide(400 + 100 * k, 520 + 100 * k, 0.3, 0.08))
    S.tada_sfx(mix, T + 12.0, 0.22); mix.pop(T + 12.2, 0.4); mix.add(T + 13.8, B.word_yay(), 1.0, mouth="kid")
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["maple", "maple", "lulu", "all"] * 2, chords=("C", "G", "Am", "F"))
    for L in L2:
        if L["li"] in (1, 5): S.zoom_sfx(mix, L["t0"], 0.12)
        if L["li"] == 2: S.tada_sfx(mix, L["t1"] - 0.6, 0.1)
@a
def A_race(mix, T):
    mix.gong(T, 0.15); ST.bed(mix, T + 0.4, T + 18, "chase", 0.4); S.zoom_sfx(mix, T + 2.0, 0.25); cart_rattle(mix, T + 2.0, 14, 9, 0.05)
    beep(mix, T + 6.0); mix.pop(T + 6.2, 0.4); beep(mix, T + 12.0); mix.pop(T + 12.2, 0.4); mix.add(T + 14.4, B.word_yay(), 0.9, mouth="kid")
@a
def A_frozen(mix, T):
    ST.bed(mix, T, T + 24, "calm", 0.35, 100); mix.add(T + 1.2, S.whoosh(1.2, 0.3)); mix.add(T + 2.6, brrr(), 0.9, mouth="papa")
    for k in range(8): mix.tone(T + 5.0 + k * 0.12, 2400 + 200 * (k % 3), 0.06, 0.05, "glock")
    mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(T + 10.8, S.whoosh(0.6, 0.3))
    S.slide_sfx(mix, T + 10.9, 0.22); honk2(mix, T + 11.6); mix.add(T + 14.0, B.word_wow(), 0.8, mouth="kid")
    mix.pop(T + 17.8, 0.4); mix.chime(T + 18.0, (1046.5, 1318.5, 1568.0), 0.08); mix.add(T + 19.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.chime(T + 12.0, (1046.5, 1318.5, 1568.0), 0.1); mix.add(T + 12.4, B.word_yay(), 0.9, mouth="kid")
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 4.0, "happy", 0.32); honk2(mix, T + 1.4, 0.3)
    mix.scratch(T + 4.2, 0.3); cart_rattle(mix, T + 4.4, 9.6, 12, 0.07); mix.add(T + 4.6, S.whistle_slide(400, 1300, 1.2, 0.12))
    ST.bed(mix, T + 5.0, T + 14, "chase", 0.38); mix.add(T + 9.8, B.word_wee(), 0.8, mouth="frog")
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 46, "chase", 0.42); cart_rattle(mix, T, 46, 12, 0.05)
    mix.add(T + 12.0, S.whoosh(0.8, 0.4)); mix.thud(T + 12.8, 0.5); mix.boing(T + 12.85, 0.4)
    mix.add(T + 18.0, S.whoosh(1.4, 0.3, seed=8)); mix.add(T + 18.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    S.zoom_sfx(mix, T + 24.0, 0.22)
    for k in range(6): mix.pop(T + 29.0 + k * 0.2, 0.3)
    mix.add(T + 33.0, S.squeak(0.3)); mix.add(T + 33.2, S.whistle_slide(1200, 500, 0.8)); mix.riser(T + 42.0, 3.5, 0.14)
@a
def A_crash(mix, T):
    cart_rattle(mix, T, CRASH_T, 16, 0.07); mix.add(T + 0.6, S.whistle_slide(500, 1600, 1.3, 0.18)); mix.add(T + 1.2, whoa(10), 1.0, mouth="papa")
    mix.thud(T + CRASH_T, 1.0); mix.kick(T + CRASH_T, 0.6); mix.tone(T + CRASH_T, 1300, 0.4, 0.15, "bell")
    for k in range(26): mix.thud(T + CRASH_T + 0.2 + k * 0.09, 0.18); mix.boing(T + CRASH_T + 0.25 + k * 0.17, 0.08) if k % 3 == 0 else None
    ST.bed(mix, T + 5.0, T + 20, "happy", 0.38, 126); mix.add(T + 7.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    S.tada_sfx(mix, T + 14.2, 0.2); mix.add(T + 16.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_checkout(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.35, 120)
    for k in range(6): beep(mix, T + 2.4 + k * 1.2); mix.tone(T + 2.5 + k * 1.2, NOTE[["C5", "D5", "E5", "F5", "G5", "A5"][k]], 0.2, 0.08, "glock")
    mix.chime(T + 9.8, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(T + 12.4, B.word_yay(), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.zoom_sfx(mix, e + 2.6, 0.15); S.tada_sfx(mix, e + 4.0, 0.15); honk2(mix, e + 5.4, 0.3)
    mix.add(e + 6.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.tada_sfx(mix, T + 9.0, 0.15)

MOUTH = {}

# ---------------- items & props ----------------
def apple(d, x, y, r=26, col=RED):
    if r < 3: return
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=max(2, int(r / 7)))
    d.line([(x, y - r), (x + 4, y - r - r * 0.5)], fill=(120, 80, 40), width=max(2, int(r / 6)))
    d.ellipse([x + 4, y - r - r * 0.5, x + r * 0.7, y - r - r * 0.15], fill=GRN, outline=OUTL, width=2)
    d.ellipse([x - r * 0.55, y - r * 0.55, x - r * 0.2, y - r * 0.2], fill=(255, 255, 255))

def orange(d, x, y, r=28): apple(d, x, y, r, ORA)

def banana(d, x, y, s=1.0, rot=0.0):
    d.arc([x - 60 * s, y - 50 * s, x + 60 * s, y + 30 * s], 20 + rot, 160 + rot, fill=OUTL, width=int(30 * s)); d.arc([x - 60 * s, y - 50 * s, x + 60 * s, y + 30 * s], 22 + rot, 158 + rot, fill=YEL, width=int(20 * s))

def peel(d, x, y, s=1.0):
    d.ellipse([x - 20 * s, y - 16 * s, x + 20 * s, y + 6 * s], fill=YEL, outline=OUTL, width=3)
    for k in (-1, 0, 1): d.polygon([(x - 8 * s + k * 14 * s, y), (x + 8 * s + k * 14 * s, y), (x + k * 40 * s, y + 14 * s)], fill=YEL, outline=OUTL)

def loaf(d, x, y, s=1.0, rot=0.0):
    if s <= 0.05: return
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    P = [(x + (px * c - py * sn) * s, y + (px * sn + py * c) * s) for px, py in [(-70, 10), (-74, -20), (-50, -44), (0, -52), (50, -44), (74, -20), (70, 10)]]
    d.polygon(P, fill=(215, 150, 80), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(2, int(5 * s)))
    for k in (-1, 0, 1): q = (x + (k * 30 * c + 30 * sn) * s, y + (k * 30 * sn - 30 * c) * s); d.line([(q[0] - 8 * s, q[1] - 10 * s), (q[0] + 8 * s, q[1] + 10 * s)], fill=(170, 100, 50), width=max(2, int(5 * s)))

def can(d, x, y, s=1.0, col=RED, rot=0.0):
    if s <= 0.05: return
    if abs(rot) > 5:      # lying / rolling can: a rounded rectangle on its side
        d.rounded_rectangle([x - 50 * s, y - 34 * s, x + 50 * s, y + 34 * s], radius=int(14 * s), fill=col, outline=OUTL, width=max(2, int(5 * s)))
        ex = x + 46 * s; d.ellipse([ex - 14 * s, y - 34 * s, ex + 14 * s, y + 34 * s], fill=(210, 210, 220), outline=OUTL, width=3)
        a_ = math.radians(rot * 3); d.line([(ex, y), (ex + 10 * s * math.cos(a_), y + 26 * s * math.sin(a_))], fill=(150, 150, 160), width=3)
        return
    d.rectangle([x - 34 * s, y - 92 * s, x + 34 * s, y], fill=col, outline=OUTL, width=max(2, int(5 * s)))
    d.rectangle([x - 34 * s, y - 64 * s, x + 34 * s, y - 30 * s], fill=(255, 255, 255))
    d.ellipse([x - 14 * s, y - 58 * s, x + 14 * s, y - 36 * s], fill=col)
    d.ellipse([x - 34 * s, y - 102 * s, x + 34 * s, y - 82 * s], fill=(210, 210, 220), outline=OUTL, width=3)

def cereal(d, x, y, s=1.0, col=YEL, rot=0.0):
    if s <= 0.05: return
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    P = [R(-60, 0), R(60, 0), R(60, -170), R(-60, -170)]
    d.polygon(P, fill=col, outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(2, int(5 * s)))
    q = R(0, -100); r = 34 * s; d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=(255, 245, 200), outline=OUTL, width=3)
    for k in range(5): p = R(-30 + k * 15, -100 + 10 * math.sin(k * 2)); d.ellipse([p[0] - 6 * s, p[1] - 6 * s, p[0] + 6 * s, p[1] + 6 * s], fill=ORA)
    q = R(0, -150); d.rectangle([q[0] - 44 * s, q[1] - 10 * s, q[0] + 44 * s, q[1] + 10 * s], fill=(255, 255, 255))

def carton(d, x, y, s=1.0):
    d.rectangle([x - 36 * s, y - 110 * s, x + 36 * s, y], fill=(255, 255, 255), outline=OUTL, width=max(2, int(5 * s)))
    d.polygon([(x - 36 * s, y - 110 * s), (x, y - 145 * s), (x + 36 * s, y - 110 * s)], fill=(200, 225, 255), outline=OUTL)
    d.rectangle([x - 36 * s, y - 70 * s, x + 36 * s, y - 40 * s], fill=BLUE)
    for k in range(3): d.ellipse([x - 26 * s + k * 18 * s, y - 100 * s, x - 14 * s + k * 18 * s, y - 88 * s], fill=OUTL)

def cheese(d, x, y, s=1.0):
    d.polygon([(x - 60 * s, y), (x + 60 * s, y), (x + 60 * s, y - 50 * s), (x - 60 * s, y - 20 * s)], fill=(255, 215, 60), outline=OUTL)
    d.polygon([(x - 60 * s, y - 20 * s), (x + 60 * s, y - 50 * s), (x + 30 * s, y - 62 * s)], fill=(255, 235, 120), outline=OUTL)
    for (dx, dy, r) in [(-30, -10, 8), (10, -18, 10), (40, -12, 6)]: d.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=(230, 180, 40))

def ice_pop_box(d, x, y, s=1.0):
    d.rectangle([x - 60 * s, y - 70 * s, x + 60 * s, y], fill=(120, 200, 255), outline=OUTL, width=4)
    for k in range(3): d.rounded_rectangle([x - 44 * s + k * 32 * s, y - 60 * s, x - 22 * s + k * 32 * s, y - 20 * s], radius=6, fill=BCOLS[k], outline=OUTL, width=2)

ITEM_DRAW = {
    "apples": lambda d, x, y: [apple(d, x - 40 + k * 22, y - 18 - (k % 2) * 16, 20) for k in range(5)],
    "bananas": lambda d, x, y: banana(d, x, y, 0.8),
    "bread": lambda d, x, y: loaf(d, x, y + 4, 0.8),
    "cereal": lambda d, x, y: cereal(d, x, y + 20, 0.55, YEL),
    "milk": lambda d, x, y: carton(d, x, y + 10, 0.6),
    "cheese": lambda d, x, y: cheese(d, x, y, 0.7),
    "icepops": lambda d, x, y: ice_pop_box(d, x, y + 6, 0.7),
}
ITEM_ORDER = ["apples", "bananas", "bread", "cereal", "milk", "cheese", "icepops"]
SLOTS = [(-95, 0), (-15, 0), (70, 0), (-60, -46), (30, -50), (100, -40), (-10, -86)]

def cart(d, x, ground, items=(), s=1.0, tilt=0.0, frog=None, img=None, handle_left=True):
    """shopping cart (handle on the LEFT by default). items = names from ITEM_ORDER; frog = sit Froggy in the basket."""
    hs = -1 if handle_left else 1
    rimy = ground - 300 * s; boty = ground - 120 * s
    if img is not None and frog is not None: K.frog(img, x + 10 * s, rimy + 50 * s, 0.4 * s, frog)
    d = ImageDraw.Draw(img) if img is not None else d
    for i, it in enumerate(items):
        dx, dy = SLOTS[i % len(SLOTS)]; ITEM_DRAW[it](d, x + dx * s, rimy + dy * s)
    P = [(x - 170 * s, rimy), (x + 170 * s, rimy), (x + 140 * s, boty), (x - 130 * s, boty)]
    d.line(P + P[:1], fill=OUTL, width=int(12 * s))
    for k in range(1, 8): xx = x - 170 * s + k * 340 * s / 8; d.line([(xx, rimy), (xx - 10 * s + (k / 8) * 0, boty)], fill=(150, 160, 180), width=max(2, int(5 * s)))
    for k in range(1, 4): yy = rimy + k * (boty - rimy) / 4; d.line([(x - 170 * s + 10 * k * s, yy), (x + 170 * s - 8 * k * s, yy)], fill=(150, 160, 180), width=max(2, int(5 * s)))
    d.line(P + P[:1], fill=(190, 200, 215), width=max(2, int(6 * s)))
    d.rectangle([x - 170 * s, rimy - 6 * s, x + 170 * s, rimy + 8 * s], fill=RED, outline=OUTL, width=3)
    hx = x + hs * 170 * s; d.line([(hx, rimy), (hx + hs * 50 * s, rimy - 60 * s)], fill=OUTL, width=int(12 * s))
    d.rounded_rectangle([hx + hs * 50 * s - 14 * s, rimy - 90 * s, hx + hs * 50 * s + 14 * s, rimy - 30 * s], radius=int(8 * s), fill=RED, outline=OUTL, width=3)
    d.line([(x - 120 * s, boty), (x - 110 * s, ground - 40 * s)], fill=OUTL, width=int(10 * s)); d.line([(x + 130 * s, boty), (x + 120 * s, ground - 40 * s)], fill=OUTL, width=int(10 * s))
    d.line([(x - 110 * s, ground - 40 * s), (x + 120 * s, ground - 40 * s)], fill=OUTL, width=int(10 * s))
    for wx in (x - 110 * s, x + 120 * s): d.ellipse([wx - 22 * s, ground - 44 * s, wx + 22 * s, ground], fill=(60, 60, 80), outline=OUTL, width=3)
    return (hx + hs * 50 * s, rimy - 60 * s)

def apple_tower(d, x, base, n, wob=0.0, t=0.0):
    k = 0
    for row in range(5):
        cnt = 5 - row
        for j in range(cnt):
            if k >= n: return
            xx = x - (cnt - 1) * 27 + j * 54 + wob * row * 14 * math.sin(t * 8); yy = base - 26 - row * 46
            apple(d, xx, yy, 26, RED if (row + j) % 2 else (200, 40, 40)); k += 1

def can_tower(d, x, base, gone=0, cols=None):
    rows = [4, 3, 2, 1]; k = 0
    for r, cnt in enumerate(rows):
        for j in range(cnt):
            if k >= gone: can(d, x - (cnt - 1) * 38 + j * 76, base - r * 102, 1.0, BCOLS[(r + j) % 6])
            k += 1

def orange_pyramid(d, x, base, missing=0.0):
    k = 0
    for row in range(7):
        cnt = 7 - row
        for j in range(cnt):
            orange(d, x - (cnt - 1) * 29 + j * 58, base - 28 - row * 50, 28)
    d.rectangle([x - 230, base - 4, x + 230, base + 20], fill=(150, 100, 60), outline=OUTL, width=4)

def flour_cloud(d, x, y, tt, n=14, seed=4):
    rnd = random.Random(seed)
    for i in range(n):
        a_ = rnd.uniform(0, 2 * math.pi); r = 40 + 260 * clamp(tt / 1.0) * rnd.uniform(0.5, 1); rr = 50 + 40 * rnd.random()
        px, py = x + r * math.cos(a_), y + r * math.sin(a_) * 0.6
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(250, 250, 245), outline=(225, 225, 215), width=3)

def mop(d, x, y, rot=-20):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    top = (x + 200 * sn, y - 200 * c); d.line([top, (x, y)], fill=OUTL, width=16); d.line([top, (x, y)], fill=(210, 170, 110), width=8)
    for k in range(7): d.line([(x - 30 + k * 10, y), (x - 40 + k * 14, y + 50)], fill=OUTL, width=12); d.line([(x - 30 + k * 10, y), (x - 40 + k * 14, y + 50)], fill=(150, 200, 255), width=7)

def frost_mustache(d, x, y):
    for k in range(6):
        sx = -1 if k < 3 else 1; j = k % 3; xx = x + sx * (20 + j * 22)
        d.polygon([(xx - 9, y), (xx + 9, y), (xx, y + 30 + 8 * j)], fill=(210, 240, 255), outline=(120, 180, 230))

def list_card(d, x, y, u, checked=()):
    """picture shopping list (pops in item by item)."""
    s = pop(u, 0.4)
    if s <= 0.05: return
    w, h = 520 * s, 660 * s
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=int(24 * s), fill=(255, 252, 235), outline=OUTL, width=6)
    B.big_text(d, (x, y - h / 2 + 50 * s), "SHOPPING LIST", int(46 * s), RED)
    rows = [("apples x5", "apples"), ("bananas", "bananas"), ("bread", "bread"), ("cereal", "cereal"), ("milk", "milk"), ("cheese", "cheese")]
    for i, (lab, it) in enumerate(rows):
        if u < 1.6 + i * 1.2: continue
        yy = y - h / 2 + 130 * s + i * 88 * s; sk = pop(u - 1.6 - i * 1.2, 0.3)
        ITEM_DRAW[it](d, x - w / 2 + 90 * s, yy + 30 * s)
        B.big_text(d, (x + 30 * s, yy), lab, int(44 * s * sk + 1), OUTL)
        if it in checked: d.line([(x + w / 2 - 80 * s, yy), (x + w / 2 - 60 * s, yy + 24 * s), (x + w / 2 - 20 * s, yy - 24 * s)], fill=GRN, width=int(12 * s))

# ---------------- backgrounds ----------------
SW = 1920
def shelves(d, x0, x1, kind, seed=1):
    rnd = random.Random(seed)
    d.rectangle([x0, 260, x1, 900], fill=(235, 238, 245), outline=OUTL, width=5)
    for y in (450, 640, 830): d.rectangle([x0, y, x1, y + 22], fill=(200, 205, 220), outline=OUTL, width=4)
    for y0 in (450, 640, 830):
        x = x0 + 20
        while x < x1 - 70:
            col = BCOLS[rnd.randrange(6)]
            if kind == "cereal": cereal(d, x + 40, y0, 0.62, col); x += 90
            elif kind == "cans": can(d, x + 36, y0, 0.85, col); x += 70
            elif kind == "bread": loaf(d, x + 50, y0 - 6, 0.7); x += 115
            elif kind == "milk": carton(d, x + 34, y0, 0.85); x += 80
            elif kind == "cheese": cheese(d, x + 50, y0 - 4, 0.75); x += 112
            elif kind == "boxes":
                hh = rnd.randint(90, 150); d.rectangle([x, y0 - hh, x + 80, y0], fill=col, outline=OUTL, width=4); d.ellipse([x + 20, y0 - hh + 20, x + 60, y0 - hh + 60], fill=(255, 255, 255)); x += 92

def crates(d, x0, x1, seed=2):
    rnd = random.Random(seed); fruit = [("apple", RED), ("orange", ORA), ("pear", GRN), ("lemon", YEL), ("plum", PUR)]
    for k, x in enumerate(range(x0, x1 - 200, 260)):
        nm, col = fruit[k % 5]
        d.polygon([(x, 640), (x + 240, 640), (x + 220, 900), (x + 20, 900)], fill=(205, 150, 95), outline=OUTL)
        for j in range(3): d.line([(x + 10, 700 + j * 70), (x + 230, 700 + j * 70)], fill=(170, 115, 70), width=5)
        for j in range(9): apple(d, x + 40 + (j % 5) * 40, 630 - (j // 5) * 34, 24, col)
        d.rounded_rectangle([x + 60, 770, x + 180, 820], radius=10, fill=(255, 255, 255), outline=OUTL, width=3)
        B.big_text(d, (x + 120, 795), nm, 30, col)

def aisle_sign(d, cx, txt, col):
    d.line([(cx - 120, 0), (cx - 120, 120)], fill=OUTL, width=5); d.line([(cx + 120, 0), (cx + 120, 120)], fill=OUTL, width=5)
    d.rounded_rectangle([cx - 200, 110, cx + 200, 200], radius=20, fill=col, outline=OUTL, width=6)
    B.big_text(d, (cx, 155), txt, 58, (255, 255, 255))

def freezer(d, x0, x1, seed=3):
    rnd = random.Random(seed)
    for x in range(x0, x1 - 300, 320):
        d.rectangle([x, 260, x + 300, 900], fill=(170, 220, 250), outline=OUTL, width=6)
        d.rectangle([x + 20, 280, x + 280, 880], fill=(205, 238, 255), outline=(120, 180, 230), width=4)
        for y0 in (470, 670, 860):
            d.line([(x + 20, y0), (x + 280, y0)], fill=(140, 190, 230), width=6)
            for j in range(3): ice_pop_box(d, x + 70 + j * 80, y0 - 4, 0.6)
        for j in range(4): d.line([(x + 40 + j * 60, 300 + rnd.randint(0, 40)), (x + 70 + j * 60, 340 + rnd.randint(0, 40))], fill=(255, 255, 255), width=6)
        d.rectangle([x + 270, 520, x + 285, 640], fill=(200, 200, 215), outline=OUTL, width=3)

def make_store():
    n = len(SECT); img = Image.new("RGB", (SW * n, H)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, SW * n, 260], fill=(255, 246, 225)); d.rectangle([0, 260, SW * n, 900], fill=(250, 240, 215))
    for x in range(0, SW * n, 300):   # ceiling lights
        d.rounded_rectangle([x + 60, 30, x + 240, 52], radius=10, fill=(255, 255, 235), outline=(210, 200, 170), width=3)
    d.rectangle([0, 220, SW * n, 250], fill=RED)
    for x in range(0, SW * n, 80): d.rectangle([x, 220, x + 40, 250], fill=(255, 255, 255))
    # floor tiles
    d.rectangle([0, 900, SW * n, H], fill=(235, 235, 240)); d.line([(0, 900), (SW * n, 900)], fill=OUTL, width=5)
    for x in range(0, SW * n, 120):
        for row, y in enumerate((900, 960, 1020)):
            if ((x // 120) + row) % 2 == 0: d.rectangle([x, y, x + 120, y + 60], fill=(205, 225, 245))
    # sections
    o = SECT["fruit"] * SW; crates(d, o + 60, o + SW - 40); aisle_sign(d, o + 960, "FRUIT", GRN)
    d.rounded_rectangle([o + 640, 270, o + 1280, 380], radius=24, fill=YEL, outline=OUTL, width=6); B.big_text(d, (o + 960, 325), "SUPER MARKET", 66, RED)
    o = SECT["bread"] * SW; shelves(d, o + 40, o + 940, "bread", 4); shelves(d, o + 980, o + 1880, "boxes", 5); aisle_sign(d, o + 960, "BREAD", ORA)
    o = SECT["cereal"] * SW; shelves(d, o + 40, o + 940, "cereal", 6); shelves(d, o + 980, o + 1880, "cans", 7); aisle_sign(d, o + 960, "CEREAL", PUR)
    o = SECT["milk"] * SW; shelves(d, o + 40, o + 940, "milk", 8); shelves(d, o + 980, o + 1880, "cheese", 9); aisle_sign(d, o + 960, "MILK & CHEESE", BLUE)
    o = SECT["frozen"] * SW; freezer(d, o + 40, o + 1900); aisle_sign(d, o + 960, "FROZEN", (60, 160, 220))
    o = SECT["checkout"] * SW
    for cx in (o + 500, o + 1500):
        d.rectangle([cx - 260, 640, cx + 260, 900], fill=(80, 90, 110), outline=OUTL, width=6); d.rectangle([cx - 260, 620, cx + 260, 650], fill=(40, 45, 60), outline=OUTL, width=4)
        d.rectangle([cx + 150, 520, cx + 230, 620], fill=(60, 60, 80), outline=OUTL, width=4); d.rectangle([cx + 162, 534, cx + 218, 574], fill=(120, 255, 160))
        d.line([(cx - 120, 560), (cx - 120, 620)], fill=OUTL, width=6); d.ellipse([cx - 150, 500, cx - 90, 560], fill=YEL, outline=OUTL, width=5)
    aisle_sign(d, o + 960, "CHECKOUT", RED)
    return img
STORE = make_store()

def store_bg(t, pos):
    """pos = x offset (px) into the store strip."""
    pos = int(pos) % STORE.width; img = Image.new("RGB", (W, H)); img.paste(STORE.crop((pos, 0, min(STORE.width, pos + W), H)), (0, 0))
    if pos + W > STORE.width: img.paste(STORE.crop((0, 0, pos + W - STORE.width, H)), (STORE.width - pos, 0))
    return img

def make_park():
    img = B.gradient(W, H, (110, 190, 255), (215, 238, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    for (cx, r, col) in [(500, 520, (150, 205, 120)), (1500, 460, (140, 200, 115))]:
        d.ellipse([cx - r * 1.6, 640 - r * 0.42, cx + r * 1.6, 640 + r * 0.42], fill=col, outline=OUTL, width=5)
    d.rectangle([0, 700, W, H], fill=(115, 195, 95)); d.line([(0, 700), (W, 700)], fill=OUTL, width=5)
    for x in (180, 1750):
        d.polygon([(x - 40, 760), (x - 28, 420), (x + 28, 420), (x + 40, 760)], fill=(150, 100, 60), outline=OUTL)
        for (dx, dy, r), col in zip([(-100, -30, 120), (90, -60, 130), (0, -160, 140)], [(80, 170, 70), (70, 160, 65), (95, 185, 80)]):
            d.ellipse([x + dx - r, 380 + dy - r, x + dx + r, 380 + dy + r], fill=col, outline=OUTL, width=5)
    # checkered picnic blanket
    P = [(330, 880), (1590, 880), (1700, 1060), (220, 1060)]
    d.polygon(P, fill=(255, 255, 255), outline=OUTL)
    for i in range(10):
        for j in range(3):
            if (i + j) % 2 == 0:
                y0, y1 = 880 + j * 60, 880 + (j + 1) * 60; f0, f1 = j / 3, (j + 1) / 3
                xa0 = 330 - 110 * f0 + i * (1260 + 220 * f0) / 10; xa1 = 330 - 110 * f0 + (i + 1) * (1260 + 220 * f0) / 10
                xb0 = 330 - 110 * f1 + i * (1260 + 220 * f1) / 10; xb1 = 330 - 110 * f1 + (i + 1) * (1260 + 220 * f1) / 10
                d.polygon([(xa0, y0), (xa1, y0), (xb1, y1), (xb0, y1)], fill=RED)
    d.line(P + P[:1], fill=OUTL, width=6)
    K.flowers(d, W, 720, 860, seed=12, n=22)
    return img
PARK = make_park()

def park_bg(t):
    img = PARK.copy(); d = ImageDraw.Draw(img)
    for k, (x0, y, s) in enumerate([(300, 110, 0.7), (1300, 170, 0.55)]): K.cloud(d, (x0 + t * (8 + 5 * k)) % 2300 - 200, y, s)
    B.star(d, 1700, 130, 70, (255, 215, 60))
    return img

def picnic_food(d, t):
    loaf(d, 700, 1000, 1.0); cheese(d, 900, 1010, 1.0); carton(d, 1080, 1010, 0.9)
    for k in range(5): apple(d, 1220 + k * 44, 1000 - (k % 2) * 30, 24)
    banana(d, 560, 1010, 1.0); ice_pop_box(d, 1480, 1010, 1.0)

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, lulu=False, maple=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(-10, 4))
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1080 + 30 * math.sin(t * 0.9), 330 + 20 * math.sin(t * 1.7), 50, z=4, rot=0.2 * math.sin(t * 2))
    if lulu: sc.actor("lulu", "lulu", LX, FL, LS, z=2, arm=30 + 10 * br, arm_l=-30, mirror=True, look=(-10, 4))
    if maple: sc.actor("maple", "maple", MPX, FL, MS, z=2, arm=30 + 10 * br, arm_l=-30, look=(-10, 4))

def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]

def items_upto(n): return ITEM_ORDER[:n]

V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=ORA):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 300, None)
        if u < 3.2: B.big_text(d, (W / 2, 330), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

def add_cart(sc, x, n, frog=None, tilt=0.0):
    its = items_upto(n)
    sc.under.append(lambda img, d: cart(d, x, FL, its, 1.0, tilt, frog, img))

@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pos = SECT["fruit"] * SW + 0
    P = sc.A["papa"]; P.update(x=330, mirror=True, arm=150 if u < 4 else 40, look=(20, -10))
    K_ = sc.A["kid"]
    cx = -300 + (1220 + 300) * ease(clamp((u - 5.4) / 2.0))
    if u > 5.4:
        K_.update(x=cx - 270, mirror=True, arm=95, arm_l=-95, feet=FL - abs(math.sin(u * 9)) * 14 * (u < 7.4))
        sc.under.append(lambda img, d: cart(d, cx, FL, (), 1.0, 0, None, img))
        sc.A["frog"].update(x=1560)
        if u > 9.6: sc.A["frog"].update(x=cx + 10 + 330 * (1 - ease(clamp((u - 9.6) / 0.6))), feet=FL - 300 * math.sin(math.pi * clamp((u - 9.6) / 0.6)) if u < 10.2 else FL - 230, z=0)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 470, "Supermarket Shopping Race!", 100, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.0) / 0.4))) if u < 2.4 else None)

@v
def V_sub(sc):
    cast(sc); sc.pos = SECT["fruit"] * SW; sc.A["kid"].update(x=950, arm=95, arm_l=-95); sc.A["papa"].update(x=500, mirror=True)
    sc.A["frog"].update(x=1230, feet=FL - 230, z=0); add_cart(sc, 1220, 0)
    sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    sc.pos = SECT["fruit"] * SW + 320 + 300 * math.sin(ph * math.pi / 8)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]
        if li in (0, 4): A_.update(arm=95, arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + base)) * 20)       # push the cart
        elif li == 5: A_.update(arm=170 if int(ph) % 2 else 140, arm_l=-60, laugh=True)                       # beep beep
        else: A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, tilt=6 * sw * (1 if nm == "kid" else -1), feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
    sc.A["kid"].update(x=420); sc.A["papa"].update(x=1500, mirror=True)
    sc.A["frog"].update(x=900, feet=FL - 230 - abs(math.sin(ph * math.pi)) * 60, z=0); add_cart(sc, 900, 0)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None:
        sc.karaoke = L
        if li == 5 and t > L["t0"]: sc.word("BEEP! BEEP!", W / 2, 330, 120, RED, t - L["t0"])
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=330))

@v
def V_list(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pos = SECT["fruit"] * SW
    sc.A["papa"].update(x=300, mirror=True, arm=120, look=(30, -6)); sc.A["kid"].update(x=1580, mirror=False, look=(-30, 0))
    sc.A["frog"].update(x=1580 + 220, feet=FL + 5); sc.A["star"].update(x=1580, feet=330)
    sc.ui.append(lambda img, d: list_card(d, 950, 560, u - 0.6))
    if u > 10.4: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40, laugh=True)

@v
def V_fruit(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "FRUIT: 5 APPLES!", GRN); sc.pos = SECT["fruit"] * SW + 260
    P = sc.A["papa"]; P.update(x=780); sc.A["kid"].update(x=260)
    CX = 1500; n = sum(1 for k in range(5) if u > 3.0 + k * 1.3)
    sc.A["frog"].update(x=CX + 10, feet=FL - 230, z=0)
    sc.under.append(lambda img, d: cart(d, CX, FL, [], 1.0, 0, None, None))
    for k in range(min(n, 5)):
        if u < 9.6:
            q = u - 3.0 - k * 1.3; kk = clamp(q / 0.6); sx, sy = 780 + 80, 560; ex, ey = CX - 60 + k * 30, FL - 320
            sc.over.append(lambda img, d, kk=kk, sx=sx, sy=sy, ex=ex, ey=ey: apple(d, sx + (ex - sx) * kk, sy + (ey - sy) * kk - 160 * math.sin(math.pi * kk), 24))
            if q < 1.2: sc.word(str(k + 1), CX - 120 + k * 60, 470, 110, BCOLS[k], q)
    if 3.0 < u < 9.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Count the apples with us! 1, 2, 3, 4, 5!", u - 3.0, 95, size=56)); P.update(arm=110 + 40 * math.sin(u * 5))
    if 9.6 < u < 14.2:      # Papa builds an apple tower on the floor
        q = u - 9.6; m = min(15, int(q * 5)); wob = clamp((q - 3.2) / 1.0)
        sc.under.append(lambda img, d: apple_tower(d, 1080, FL, m, wob, t)); P.update(arm=150, look=(20, -10), laugh=q < 3)
    elif u >= 14.2:
        q = u - 14.2
        for k in range(10):
            ax = 1080 + (k - 5) * 60 + 30 * q * (k - 5); ay = min(FL - 20, 500 + 900 * q * q - 200 * q + (k % 3) * 40)
            if k < 5 and q < 0.6: ax, ay = P["x"] + (k - 2) * 40, B.head_y(PS, FL) - 190 + 240 * (q / 0.6) - 200 * (1 - q / 0.6)
            sc.over.append(lambda img, d, ax=ax, ay=ay, k=k: apple(d, ax, ay, 26, RED))
        P.update(brows=1, look=(0, -20), mouth=0.7 if q < 2 else None); P.pop("mouth", None) if P.get("mouth") is None else None
        if q < 3.0: sc.word("BONK! BONK! BONK!", W / 2, 330, 110, RED, q); sc.over.append(lambda img, d: ST.dizzy(d, PX - 100, FL - 640, t))
        if q < 0.6: sc.shake = 16
        if q > 1.0: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_banana(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 2, "BANANAS & BREAD!", YEL); sc.pos = SECT["bread"] * SW - 900 * clamp((u - 5.0) / 3.0) * 0 + 0
    P = sc.A["papa"]; CX = 1560; sc.A["frog"].update(x=CX + 10, feet=FL - 230, z=0)
    n = 1 if u < 2.0 else 2 if u < 18.6 else 3
    sc.under.append(lambda img, d: cart(d, CX, FL, items_upto(n), 1.0, 0, None, None))
    sc.A["kid"].update(x=1240, mirror=False, arm=150 if u < 3 else 40)
    if u < 2.0: sc.over.append(lambda img, d: banana(d, 1240 - 60, 600, 1.0))
    if u < 5.0:
        P.update(x=600, arm=30)
        sc.under.append(lambda img, d: peel(d, 760, FL + 10, 1.4))
    elif u < 8.0:
        q = u - 5.0; x = 600 + 380 * q / 3.0 * 1.6 if q < 1.9 else 600 + 380 * 1.9 / 3.0 * 1.6 - 900 * 0
        x = 600 - 270 * clamp(q / 2.6) ** 0.6
        P.update(x=x, rot=-35 * math.sin(math.pi * clamp(q / 2.6)), cy=FL - 360, arm=170, arm_l=-170, mouth=0.9, brows=1, mirror=True)
        sc.over.append(lambda img, d: (peel(d, x, FL + 10, 1.4), ST.whoosh_lines(d, x + 260, FL - 300, -1, 4, 180)))
        sc.word("WHEEE!", W / 2, 330, 120, YEL, q)
    else:
        q = u - 8.0; P.update(x=330, rot=0, brows=1, look=(0, -20), laugh=q > 6); P.pop("rot", None)
        hy = B.head_y(PS, FL)
        for k in range(6):
            tk = q - 0.6 - k * 0.3
            if tk < 0: continue
            ly = min(hy - 160 - k * 34, 300 + 1500 * tk * tk) if k < 4 else min(FL - 20, 300 + 1500 * tk * tk)
            lx = 330 + (k - 2) * 20 if k < 4 else 330 + (k - 3.5) * 220
            sc.over.append(lambda img, d, lx=lx, ly=ly, k=k: loaf(d, lx, ly, 1.0, 8 * (k % 2) - 4))
        if 0.6 < q < 3.6: sc.word("BREAD RAIN!", W / 2, 330, 120, ORA, q - 0.6)
        if q > 3.0: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)
        if 0.6 < q < 1.2: sc.shake = 10
    if u > 18.6: sc.word("CHECK!", CX, 470, 110, GRN, u - 18.6)

def scale_draw(d, x, needle, pan_y, load=None):
    d.line([(x, 250), (x, 400)], fill=(150, 150, 160), width=8)
    d.ellipse([x - 80, 400, x + 80, 560], fill=(255, 255, 255), outline=OUTL, width=7)
    for k in range(9): a_ = math.radians(-210 + k * 30); d.line([(x + 62 * math.cos(a_), 480 + 62 * math.sin(a_)), (x + 72 * math.cos(a_), 480 + 72 * math.sin(a_))], fill=OUTL, width=4)
    a_ = math.radians(-90 + needle); d.line([(x, 480), (x + 60 * math.cos(a_), 480 + 60 * math.sin(a_))], fill=RED, width=7); d.ellipse([x - 9, 471, x + 9, 489], fill=OUTL)
    for sx in (-1, 1): d.line([(x, 560), (x + sx * 110, pan_y)], fill=(150, 150, 160), width=5)
    d.chord([x - 130, pan_y - 50, x + 130, pan_y + 50], 0, 180, fill=(200, 205, 215), outline=OUTL, width=6)

@v
def V_scale(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pos = SECT["fruit"] * SW + 700; P = sc.A["papa"]; F = sc.A["frog"]
    SX = 1060; CX = 1600; P.update(x=640); sc.A["kid"].update(x=250)
    needle, pan = 0.0, 660
    bunch = None
    if u < 4.4:
        F.update(x=CX + 10, feet=FL - 230, z=0); P.update(arm=120, look=(20, -10)); bunch = (P["x"] + 120, 520)
    elif u < 7.8:
        q = u - 4.4; F.update(x=CX + 10 + (SX - CX - 10) * ease(clamp(q / 0.7)), feet=(FL - 230 - 300 * math.sin(math.pi * clamp(q / 0.7))) * (q < 0.7) + (pan - 30) * (q >= 0.7), z=4)
        if q > 0.7: needle = 60 + 15 * math.sin(q * 9); pan = 680; sc.word("FROGGY: TOO HEAVY!", W / 2, 330, 90, GRN, q - 0.7) if q > 1.4 else None
        bunch = (P["x"] + 120, 520)
    else:
        q = u - 7.8; F.update(x=SX + 140, feet=FL + 5, z=3)
        P.update(x=SX - 230, arm=100, look=(20, 0), brows=1 if q > 0.2 else 0)
        if q < 1.4: needle = q * 900; pan = 660 + 60 * clamp(q / 0.3); bunch = (SX, pan - 40); sc.word("SPIN! SPIN!", W / 2, 330, 110, RED, q)
        else:
            needle = 1260 + 20 * math.sin(q * 20) * clamp(1 - (q - 1.4)); pan = 660 - 60 * math.sin(math.pi * clamp((q - 1.4) / 0.4))
            kk = clamp((q - 1.4) / 1.6); bx = SX + (CX - SX) * kk; by = pan - 40 - 600 * math.sin(math.pi * kk) + (FL - 330 - pan + 40) * kk
            if q < 3.0: bunch = (bx, by); sc.word("BOING!", SX, 330, 130, ORA, q - 1.4)
        P.update(mouth=0.8 if 1.4 < q < 2.8 else None); P.pop("mouth", None) if P.get("mouth") is None else None
        if q > 3.6: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)
    nb = 2 if u > 10.8 else 1
    sc.under.append(lambda img, d: cart(d, CX, FL, items_upto(nb), 1.0, 0, None, None))
    sc.under.append(lambda img, d: scale_draw(d, SX, needle, pan))
    if bunch is not None: sc.over.append(lambda img, d: banana(d, bunch[0], bunch[1], 1.2))

def milk_beard(d, x, y, k=1.0):
    if k <= 0.02: return
    for j in range(9):
        a_ = math.pi * (0.1 + 0.8 * j / 8); r = 36 * k
        d.ellipse([x - 120 * math.cos(a_) - r, y + 70 * math.sin(a_) - r, x - 120 * math.cos(a_) + r, y + 70 * math.sin(a_) + r], fill=(255, 255, 255), outline=(210, 215, 225), width=3)

@v
def V_milk(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True, maple=True); sc.pos = SECT["milk"] * SW + 60; P = sc.A["papa"]
    sc.A["kid"].update(x=300); sc.A["lulu"].update(x=1280); sc.A["maple"].update(x=1560); sc.A["frog"].update(x=1790, feet=FL + 5)
    hy = B.head_y(PS, FL); P.update(x=820)
    if u < 5.4:
        P.update(arm=150, look=(10, -10)); hx, hy_ = hand(P); sh = 40 * math.sin(u * 18) if u > 2.6 else 0
        sc.over.append(lambda img, d: carton(d, hx + sh, hy_ + 40, 1.0))
        if u > 2.6: sc.word("SHAKE! SHAKE!", W / 2, 330, 110, BLUE, u - 2.6)
    else:
        q = u - 5.4; hx, hy_ = hand(P)
        sc.over.append(lambda img, d: carton(d, hx, hy_ + 40, 1.0))
        if q < 1.2: sc.over.append(lambda img, d: S.drops(d, 820, hy + 60, q, 30, 3, 1.6, (250, 250, 255))); sc.word("SPLOSH!", W / 2, 330, 140, BLUE, q)
        if q < 0.4: sc.shake = 14
        sc.over.append(lambda img, d: milk_beard(d, 820, hy + 70, ease(clamp((q - 0.4) / 0.5))))
        P.update(brows=1 if q < 3 else 0, eyes="half" if 1 < q < 3 else "normal", laugh=q > 8.2, arm=150 if q > 8 else 40)
        if q > 4.2: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); sc.A["lulu"].update(laugh=True); sc.A["maple"].update(laugh=True)
    sc.under.append(lambda img, d: cart(d, 560, FL, items_upto(6), 1.0, 0, None, None))

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pos = SECT["bread"] * SW
    sc.A["papa"].update(x=330, mirror=True); sc.A["kid"].update(x=1200, mirror=False, arm=160, arm_l=-40)
    hy = B.head_y(PS, FL); sc.over.append(lambda img, d: loaf(d, 330, hy - 170, 1.0))
    sc.A["frog"].update(x=1570, feet=FL - 230, z=0); add_cart(sc, 1560, 3)
    for k, st in enumerate((3.4, 6.0, 11.0)):
        nxt = (3.4, 6.0, 11.0, 99)[k + 1]
        if st < u < nxt: sc.word("BEEP BEEP!" if k < 2 else "BEEP BEEP!!!", W / 2, 330, 110 + 40 * k, BCOLS[k], u - st)
        if st < u < st + 1.0: sc.A["frog"].update(feet=FL - 230 - 200 * math.sin(math.pi * clamp((u - st) / 0.6)))
    if 2.6 < u < 3.6 or 5.4 < u < 6.4 or 10.2 < u < 11.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Your turn! Say it!", 0.5, 95, size=58))

@v
def V_bonk(sc):
    cast(sc); sc.pos = SECT["bread"] * SW; sc.A["papa"].update(x=330, mirror=True); sc.A["kid"].update(x=1200, mirror=False)
    sc.A["frog"].update(x=1570, feet=FL - 230, z=0); add_cart(sc, 1560, 3)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, 340, B.head_y(PS, FL) - 250))

BOXES = [(620, RED), (960, YEL), (1300, BLUE)]
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pos = SECT["cereal"] * SW - 300; F = sc.A["frog"]; P = sc.A["papa"]
    sc.A["kid"].update(x=260); P.update(x=1640, mirror=True, look=(-20, 0)); sc.A["star"].update(x=1550, feet=330)
    if u < 3.4: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.0, GRN, y=330))
    lift = [0, 0, 0]
    if u < 4.4: F.update(x=700 + 260 * clamp((u - 2.0) / 2.0), feet=FL + 5 - 160 * abs(math.sin(clamp((u - 2.0) / 2.0) * math.pi * 1.5)))
    elif u < 13.4:
        F["hide"] = True
        if 6.4 < u < 11.0:
            for j, (bx, col) in enumerate(BOXES): sc.over.append(lambda img, d, bx=bx, j=j: B.big_text(d, (bx, 560), "?", 90, RED, pop(u - 6.6 - j * 0.3, 0.3)))
            sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy? Which box? 1, 2 or 3?", u - 6.4, 95, size=58))
            if int(u * 3) % 5 == 0: lift[1] = 8          # the middle box wiggles (clue!)
        if 11.0 < u < 13.4:
            P.update(x=1300 - 0, arm=150, look=(-20, 10)); lift[2] = 60 * ease(clamp((u - 11.0) / 0.6))
            sc.word("Empty?", 1300, 560, 90, BLUE, u - 11.4) if u > 11.4 else None
            lift[1] = 120 * ease(clamp((u - 12.8) / 0.5)) if u > 12.8 else 0
    else:
        q = u - 13.4; F.pop("hide", None); lift[1] = 140
        F.update(x=960, feet=FL - 170 - 260 * math.sin(math.pi * clamp(q / 0.7)) if q < 0.7 else FL - 170, z=5)
        if q < 1.6: sc.word("BOO!", 960, 330, 140, GRN, q)
        P.update(x=1300, brows=1, mouth=0.8 if q < 1.4 else None, laugh=q > 2.6); P.pop("mouth", None) if P.get("mouth") is None else None
        if q < 0.5: sc.shake = 14
        if q > 1.0: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)
    for j, (bx, col) in enumerate(BOXES):
        sc.under.append(lambda img, d, bx=bx, col=col, j=j: cereal(d, bx, FL + 10 - lift[j], 1.3, col))
    for j, (bx, col) in enumerate(BOXES): sc.under.append(lambda img, d, bx=bx, j=j: B.big_text(d, (bx, FL - 300 - lift[j]), str(j + 1), 70, (255, 255, 255)))

@v
def V_cans(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 3, "ONE CAN, PLEASE!", RED); sc.pos = SECT["cereal"] * SW + 700
    P = sc.A["papa"]; TX = 1300; sc.A["kid"].update(x=280); sc.A["frog"].update(x=1720)
    add_cart(sc, 600, 4)
    if u < 9.4:
        P.update(x=TX - 330, arm=90 if u > 3 else 40, look=(20, 10), brows=1 if u > 5 else 0)
        sc.under.append(lambda img, d: can_tower(d, TX, FL, 0))
        if 3.0 < u < 9.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Which can should Papa take? The bottom one?!", u - 3.0, 95, size=54))
        if u > 6.4: sc.over.append(lambda img, d: B.big_text(d, (TX - 114, FL - 140), "!", 90, RED, pop(u - 6.4, 0.3)))
    else:
        q = u - 9.4
        for k in range(10):
            sx0, sy0 = TX - 114 + (k % 4) * 76, FL - 50 - (k // 4) * 102
            vx = (k - 4.5) * 160; x = sx0 + vx * q; y = min(FL - 34, sy0 - 300 * q + 900 * q * q)
            sc.under.append(lambda img, d, x=x, y=y, k=k: can(d, x, y if y >= FL - 34 else y, 1.0, BCOLS[k % 6], 30 + q * 300))
        if q < 1.6: sc.word("CLANG! CLANG!", W / 2, 330, 120, RED, q); sc.shake = 12 * clamp(1 - q / 0.6)
        if q < 7.6:
            x = TX - 330 - 220 * math.sin(q * 1.3); P.update(x=x, feet=FL - 40 - abs(math.sin(q * 9)) * 30, arm=150, arm_l=-150, mouth=0.7, brows=1, tilt=10 * math.sin(q * 9))
            sc.under.append(lambda img, d: [can(d, x - 120 + j * 120, FL - 6, 1.0, BCOLS[j], 30 + q * 500) for j in range(3)])
            if q > 2.0: sc.word("LOG ROLL!", W / 2, 330, 110, BLUE, q - 2.0)
        else:
            P.update(x=TX - 330 - 220 * math.sin(7.6 * 1.3), rot=80 * ease(clamp((q - 7.6) / 0.4)), cy=FL - 330 + 220 * ease(clamp((q - 7.6) / 0.4)), brows=1)
            if q < 8.6: sc.word("BUMP!", W / 2, 330, 120, ORA, q - 7.6)
        if q > 7.8: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

def blur(img, x, base, dirx, col=(246, 132, 38)):
    d = ImageDraw.Draw(img)
    for k in range(5):
        xx = x - dirx * k * 70; rr = 80 - k * 10; d.ellipse([xx - rr * 1.4, base - 160 - rr, xx + rr * 1.4, base - 160 + rr], fill=col if k == 0 else (255, 200, 150))
    ST.whoosh_lines(d, x, base - 160, dirx, 4, 220)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pos = SECT["milk"] * SW
    sc.A["kid"].update(x=300); sc.A["papa"].update(x=700, mirror=True, look=(10, 0)); sc.A["frog"].update(x=1010, feet=FL - 230, z=0); add_cart(sc, 1000, 4)
    if u < 7.0:
        if u < 1.4: sc.over.append(lambda img, d: blur(img, -200 + (W + 400) * u / 1.0, FL, 1))
        if 3.0 < u < 4.4: sc.over.append(lambda img, d: blur(img, W + 200 - (W + 400) * (u - 3.0), FL, -1))
        if 1.4 < u < 7.0:
            sc.actor("lulu", "lulu", W + 150 - 40 * math.sin(u * 1.5), FL, LS, z=2, mirror=True, oneleg=True, arm=110, arm_l=-110, look=(-20, 0))   # a pink flamingo peeks in
            sc.ui.append(lambda img, d: ST.caption(d, W, "Who's that? A pink leg and an orange ZOOM!", u - 1.4, 95, size=56))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(28, -6), brows=1)
        if u < 1.6: sc.word("ZOOM!", W / 2, 330, 130, (246, 132, 38), u)
    else:
        q = u - 7.0
        mx = W + 200 - (W + 200 - MPX) * ease(clamp(q / 0.6))
        sc.actor("maple", "maple", mx, FL, MS, z=2, arm=150 if 1 < q < 4 else 40, arm_l=-40, speed=1.0 if q < 0.6 else 0.0, look=(-14, 0), laugh=13 < q < 16)
        lx = W + 150 - (W + 150 - 1400) * ease(clamp((q - 2.6) / 1.0))
        sc.actor("lulu", "lulu", lx, FL, LS, z=2, mirror=True, arm=160 if 3.0 < q < 7 else 40, arm_l=-160 if 3.0 < q < 7 else -30, oneleg=q < 2.6 or 4.2 < q < 7, spin=1.0 if 3.4 < q < 4.2 else 0.0, look=(-12, 0))
        if 1.0 < q < 2.6: sc.ui.append(lambda img, d: ST.name_card(d, 960, 330, "MAPLE", "the speedy fox!", q - 1.0, S.MAPLE_OR))
        if 5.6 < q < 8.2 and False: sc.ui.append(lambda img, d: ST.name_card(d, 960, 330, "LULU", "the dancing flamingo!", q - 5.6, S.LULU_DK))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(28, 0), laugh=0.8 < q < 3)
        if q > 14.0: sc.word("SHOPPING RACE!", W / 2, 470, 110, RED, q - 14.0) if q < 18 else None
        if q > 14.4: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40); sc.A["papa"].update(arm=160, arm_l=-160)

@v
def V_cheese(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True, maple=True); sc.pos = SECT["milk"] * SW + 400
    Lu = sc.A["lulu"]; Lu.update(x=1300, mirror=False)
    sc.A["papa"].update(x=300, mirror=True); sc.A["kid"].update(x=760, look=(20, -24), arm=160, arm_l=-40); sc.A["maple"].update(x=1750)
    sc.A["frog"].update(x=560, feet=FL - 230, z=0); add_cart(sc, 560, 5)
    CY = 300
    if u < 12.2:
        sc.over.append(lambda img, d: (cheese(d, 1400, CY + 10, 1.2), B.big_text(d, (1400, CY - 90), "!", 80, RED, pop(u - 0.6, 0.3))))
        if u > 4.0:
            k = ease(clamp((u - 4.6) / 2.0)); Lu.update(oneleg=True, arm=170, arm_l=-60, tilt=-8 * k)
            sc.ui.append(lambda img, d: ST.caption(d, W, "Stretch up high with Lulu! On one leg!", u - 4.6, 95, size=56)) if u > 4.6 else None
            if u > 6.6: sc.word("S-T-R-E-T-C-H!", W / 2, 470, 100, S.LULU_PK, u - 6.6)
            if u > 7.0: Lu.update(feet=FL - 50 * math.sin(math.pi * clamp((u - 7.0) / 5.0)) * 0)
            for nm in ("kid", "papa", "maple"): sc.A[nm].update(arm=170, arm_l=-60, tilt=-6 * k)
    else:
        q = u - 12.2; hx, hy = 1300 + 120, FL - 640
        cy = CY + 10 + (hy + 40 - CY - 10) * ease(clamp(q / 0.5))
        sc.over.append(lambda img, d: cheese(d, 1400 - 20 * ease(clamp(q / 0.5)), cy, 1.2))
        Lu.update(arm=160, arm_l=-160, spin=1.0 if q < 1.6 else 0.0, laugh=q > 1.6)
        if q < 2.4: sc.word("TA-DAA!", W / 2, 330, 140, S.LULU_PK, q)
        sc.A["kid"].update(laugh=True, arm=150, arm_l=-150, feet=FL - abs(math.sin(u * 8)) * 40)

@v
def V_song2(sc):
    t = sc.t; cast(sc, lulu=True, maple=True); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t); li = L["li"] if L is not None else -1; sc.pos = SECT["milk"] * SW + 450 + 300 * math.sin(ph * math.pi / 16)
    sc.A["kid"].update(x=380); sc.A["papa"].update(x=760); sc.A["lulu"].update(x=1170); sc.A["maple"].update(x=1520)
    sc.A["frog"].update(x=1780, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 90)
    for nm in ("kid", "papa", "lulu", "maple"):
        a_ = sc.A[nm]
        a_.update(arm=130 + 30 * sw, arm_l=-130 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 26)
        if nm in ("kid", "papa"): a_.update(tilt=6 * sw)
    if li in (1, 5):
        m = sc.A["maple"]; m.update(x=1520 - 400 * math.sin(math.pi * ((t - L["t0"]) / 2.4 % 1)), speed=1.0, feet=FL)
    if li == 2: sc.A["lulu"].update(oneleg=True, arm=170, arm_l=-60, feet=FL)
    if li in (3, 7): sc.A["lulu"].update(spin=1.0)
    if L is not None:
        sc.karaoke = L
        if li == 6 and t > L["starts"][4]:
            c = min(3, int((t - L["starts"][4]) / b) + 1); sc.word(str(c), W / 2, 330, 140, BCOLS[c], (t - L["starts"][4]) % b)
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SHOPPING RACE!", sc.u + 0.5, RED, y=330))

@v
def V_race(sc):
    u, t = sc.u, sc.t; sc.pos = SECT["cereal"] * SW + u * (2 * SW + 100) / TL.dur["race"]
    n = 6 if u < 6.2 else 7 if u < 12.2 else 7
    n = 5 if u < 6.2 else 5
    sc.actor("maple", "maple", 1500 + 60 * math.sin(u * 2), FL, MS, z=3, speed=1.0, arm=120, arm_l=-120, mirror=True)
    sc.actor("kid", "kid", 380, FL - abs(math.sin(u * 10)) * 30, KS, z=2, mirror=True, arm=95, arm_l=-95)
    cx = 380 + 290
    sc.under.append(lambda img, d: cart(d, cx, FL, items_upto(6), 1.0, 0, 0.0, img))
    px = 240 + 30 * math.sin(u * 3) if u < 9 else 240 + 320 * clamp((u - 9.0) / 3.0)
    sc.actor("papa", "papa", px, FL - abs(math.sin(u * 9)) * 30, PS, z=1, mirror=True, arm=150, arm_l=-150, mouth=0.4 if 9 < u < 11 else 0.0, brows=1)
    sc.actor("lulu", "lulu", 1150 + 40 * math.sin(u * 1.6), FL, LS, z=2, run=1.0, mirror=True, arm=120, arm_l=-120)
    sc.actor("star", "star", 1000 + 200 * math.sin(u), 300, 50, z=5, rot=u)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 1300, FL - 160, 1, 4, 200))
    if u < 2.4: sc.word("GO!", W / 2, 330, 160, GRN, u - 0.8) if u > 0.8 else None
    if 5.4 < u < 8.0: sc.word("MILK! BEEP!", W / 2, 330, 110, BLUE, u - 5.4)
    if 11.6 < u < 14.0: sc.word("ICE POPS!", W / 2, 330, 110, (60, 160, 220), u - 11.6)

@v
def V_frozen(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True, maple=True); sc.pos = SECT["frozen"] * SW + 100
    P = sc.A["papa"]; P.update(x=880, arm=-20 if u > 1.6 else 40, arm_l=20 if u > 1.6 else -30, tilt=3 * math.sin(t * 30) if 1.6 < u < 7 else 0)
    sc.A["kid"].update(x=420); sc.A["lulu"].update(x=1240); sc.A["maple"].update(x=1760)
    sc.A["frog"].update(x=640, feet=FL - 230, z=0); add_cart(sc, 640, 6)
    hy = B.head_y(PS, FL)
    for k in range(5): sc.over.append(lambda img, d, k=k: d.ellipse([200 + k * 380 + 30 * math.sin(t + k), 300 + 40 * math.sin(t * 0.7 + k), 300 + k * 380 + 30 * math.sin(t + k), 340 + 40 * math.sin(t * 0.7 + k)], fill=(235, 248, 255)))
    if u > 4.0: sc.over.append(lambda img, d: frost_mustache(d, 880, hy + 40))
    if 2.4 < u < 5.0: sc.word("BRRRR!", W / 2, 330, 130, (60, 160, 220), u - 2.4)
    if 7.4 < u < 10.4: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); sc.word("ICICLE MUSTACHE!", W / 2, 470, 100, (60, 160, 220), u - 7.8)
    if u > 10.6:      # Pip slides out of the freezer
        q = u - 10.6; x = 1500 - 0 * q if q > 1.2 else 1900 - 340 * ease(clamp(q / 1.2))
        sc.actor("pip", "pip", x, FL, IS, z=3, slide=1.0 if q < 1.2 else 0.0, arm=150 if 1.4 < q < 4 else 40, arm_l=-150 if 1.4 < q < 4 else -30, mirror=False)
        if q < 1.2: sc.A["pip"].update(slide=1.0)
        else: sc.A["pip"].pop("slide", None)
        sc.A["maple"].update(x=1820)
        if 1.2 < q < 5.4: sc.ui.append(lambda img, d: ST.name_card(d, 960, 330, "PIP", "is back! Slide time!", q - 1.2, S.PIP_RD))
        if q > 7.0:
            sc.over.append(lambda img, d: ice_pop_box(d, 1480, FL - 280 + 240 * ease(clamp((q - 7.0) / 0.6)) * 0, 1.2))
        if q > 8.0: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40, laugh=True)

def quiz_icon(d, i, cx, cy, s):
    if i == 0: apple(d, cx, cy, 60 * s)
    elif i == 1:
        d.ellipse([cx - 60 * s, cy - 60 * s, cx + 60 * s, cy + 60 * s], fill=RED, outline=OUTL, width=5)
        d.arc([cx - 60 * s, cy - 30 * s, cx + 60 * s, cy + 30 * s], 0, 360, fill=(255, 255, 255), width=int(8 * s)); d.line([(cx, cy - 60 * s), (cx, cy + 60 * s)], fill=(255, 255, 255), width=int(8 * s))
    else: loaf(d, cx, cy + 20 * s, 1.1 * s)

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True, maple=True); sc.pos = SECT["frozen"] * SW + 100; sc.veil = 0.55
    sc.A["kid"].update(x=420); sc.A["lulu"].update(x=1240); sc.A["maple"].update(x=1760)
    pick = 1 if u > 11.6 else None
    sc.ui.append(lambda img, d: (B.big_text(d, (W / 2, 120), "Which one is NOT on our list?", 96, RED, pop(u - 0.2, 0.3)),
                                 ST.quiz_cards(img, d, W, 470, [("A", "apple"), ("B", "ball"), ("C", "bread")], u - 1.0, pick, quiz_icon)))
    if 8.0 < u < 11.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))), 120, GRN, pop((u - 8.0) % 1, 0.25)))
    if u > 11.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), "The BALL! Good job!", 100, GRN, pop(u - 11.6, 0.3)))

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True, maple=True); sc.pos = SECT["frozen"] * SW + 100 + 0
    P = sc.A["papa"]; sc.A["kid"].update(x=420); sc.A["lulu"].update(x=1310); sc.A["maple"].update(x=1790)
    sc.actor("pip", "pip", 1560, FL, IS, z=3, arm=150 if u < 4 else 40, arm_l=-30)
    if u < 4.2:
        P.update(x=700, arm=170, arm_l=-60, look=(30, -6), laugh=True); cx = 700 + 340
        sc.under.append(lambda img, d: cart(d, cx, FL, items_upto(7), 1.0, 0, 0.0, img))
        sc.A["frog"].update(x=cx + 10, feet=FL - 250, s=0.4, z=0.4)
        if u > 1.4: sc.word("BYE, PIP!", 1560, 470, 90, S.PIP_RD, u - 1.4)
    else:
        q = u - 4.2; cx = 1040 + 260 * q * q
        sc.under.append(lambda img, d: cart(d, cx, FL, items_upto(7), 1.0, 0, 20 * math.sin(q * 8), img))
        sc.A["frog"].update(x=cx + 10, feet=FL - 250 - abs(math.sin(q * 9)) * 30, s=0.4, z=0.4, rot=20 * math.sin(q * 8), hide=cx > W + 200)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, cx - 220, FL - 200, 1, 4, 200))
        P.update(x=700, arm=170, arm_l=-170, mouth=0.9, brows=1, look=(30, 0))
        for nm in ("kid", "lulu", "maple", "pip"): sc.A[nm].update(look=(30, -6), brows=1)
        if q < 2.4: sc.word("THE CART!", W / 2, 330, 140, RED, q)
        if q > 5.4:
            k2 = clamp((q - 5.4) / 3.0)
            P.update(x=700 + 1500 * k2 * k2, feet=FL - abs(math.sin(u * 10)) * 30)
            sc.A["kid"].update(x=420 + 1500 * k2 * k2, feet=FL - abs(math.sin(u * 10)) * 30)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.pos = SECT["fruit"] * SW + u * 205
    cx = 1350 + 60 * math.sin(u * 1.3)
    papa_in = u > 12.8
    sc.under.append(lambda img, d: cart(d, cx, FL, items_upto(7), 1.0, 0, 10 * math.sin(u * 6), img, handle_left=True))
    if papa_in:
        sc.actor("papa", "papa", cx - 20, FL - 300 - abs(math.sin(u * 7)) * 10, PS * 0.9, z=0.5, arm=170, arm_l=-170, mouth=0.5, brows=1, mirror=True)
    else:
        q = u; px = 500 + 700 * clamp((u - 10.0) / 2.8) if u > 10.0 else 500 + 40 * math.sin(u * 2)
        y = FL - (300 * math.sin(math.pi * clamp((u - 12.0) / 0.8)) if u > 12.0 else abs(math.sin(u * 10)) * 30)
        sc.actor("papa", "papa", px, y, PS, z=3, mirror=True, arm=150, arm_l=-150, mouth=0.6, brows=1)
        if 11.8 < u < 13.0: sc.word("JUMP!", W / 2, 330, 140, ORA, u - 11.8)
    sc.actor("kid", "kid", 380 + 40 * math.sin(u * 2), FL - abs(math.sin(u * 10)) * 35, KS, z=2, mirror=True, arm=120, arm_l=-120)
    sc.actor("lulu", "lulu", 160 + 40 * math.sin(u * 1.7), FL, LS, z=2, run=1.0, mirror=True, arm=120, arm_l=-120)
    mx = 700 + 60 * math.sin(u * 1.5) if not (22 < u < 30) else 700 + 500 * math.sin(math.pi * (u - 22) / 8)
    sc.actor("maple", "maple", mx, FL, MS, z=3, speed=1.0, arm=120, arm_l=-120, mirror=True)
    sc.actor("star", "star", 1000 + 200 * math.sin(u), 300, 50, z=5, rot=u)
    if 17.0 < u < 22.0:
        q = u - 17.0; fx_ = cx + 700 - q * 700
        if q < 1.2: sc.under.append(lambda img, d: (d.rectangle([fx_ - 60, FL - 120, fx_ + 60, FL], fill=(255, 255, 255), outline=OUTL, width=5), B.big_text(d, (fx_, FL - 60), "FLOUR", 26, BLUE)))
        else: sc.over.append(lambda img, d: flour_cloud(d, cx - 40, FL - 420, q - 1.2))
        if q > 1.2: sc.word("POOF! A FLOUR CLOUD!", W / 2, 330, 100, BLUE, q - 1.2)
    if 27.0 < u < 33.0:
        q = u - 27.0
        for k in range(6): sc.over.append(lambda img, d, k=k: S.drops(d, cx - 100 + k * 40, 300, 0, 0, 0) if False else None)
        for k in range(6):
            bx = cx + 900 - q * 370 + k * 50 if q < 1.8 else cx + 230 + k * 50
            by = 420 + (k % 2) * 40 if q < 1.8 else 380 - (q - 1.8) * 40 - (k % 2) * 50
            sc.over.append(lambda img, d, bx=bx, by=by, k=k: (d.line([(bx, by + 40), (cx + 170, FL - 300)], fill=OUTL, width=3) if q >= 1.8 else None,
                                                             d.ellipse([bx - 40, by - 46, bx + 40, by + 40], fill=BCOLS[k], outline=OUTL, width=4)))
        if q > 1.8: sc.word("PARTY BALLOONS!", W / 2, 330, 100, PUR, q - 1.8)
    if 32.0 < u < 38.0:
        q = u - 32.0; mxp = cx + 800 - q * 700
        if q < 1.4: sc.under.append(lambda img, d: mop(d, mxp, FL - 30, -10))
        else: sc.over.append(lambda img, d: mop(d, cx + 60, B.head_y(PS * 0.9, FL - 300) - 110, 70))
        if q > 1.4: sc.word("A MOP WIG!", W / 2, 330, 110, ORA, q - 1.4) if q < 5 else None
    if u > 41.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Look out! The CHECKOUT!", u - 41.0, 95, size=60))

@v
def V_crash(sc):
    u, t = sc.u, sc.t; sc.pos = SECT["checkout"] * SW
    OX = 1350
    sc.actor("kid", "kid", 260, FL, KS, z=2, mirror=True, arm=120, arm_l=-120, look=(30, 0))
    sc.actor("lulu", "lulu", 560, FL, LS, z=2, mirror=True, arm=40, arm_l=-30, look=(30, 0))
    sc.actor("maple", "maple", 1820, FL, MS, z=2, arm=40, arm_l=-30, look=(-30, 0))
    sc.actor("star", "star", 1100, 260, 50, z=5, rot=t)
    if u < CRASH_T:
        cx = -300 + (OX - 240 + 300) * (u / CRASH_T)
        sc.under.append(lambda img, d: (orange_pyramid(d, OX, FL), cart(d, cx, FL, items_upto(7), 1.0, 0, 0.0, img)))
        sc.actor("papa", "papa", cx - 20, FL - 300, PS * 0.9, z=0.5, arm=170, arm_l=-170, mouth=0.9, brows=1, mirror=True)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, cx - 260, FL - 200, 1, 4, 220))
        if not sc.hook and u > 0.4: sc.word("LOOK OUT!", W / 2, 330, 120, RED, u - 0.4)
    else:
        q = u - CRASH_T; cx = OX - 240
        sc.under.append(lambda img, d: cart(d, cx, FL, items_upto(7), 1.0, 0, None, img))
        rnd = random.Random(5)
        for k in range(28):
            vx = rnd.uniform(-900, 900); vy = rnd.uniform(-1300, -500); x0 = OX + rnd.uniform(-180, 180); y0 = FL - rnd.uniform(40, 330)
            qq = min(q, 3.0); x = x0 + vx * qq * (0.9 if qq < 1.4 else 1.0); y = y0 + vy * qq + 1400 * qq * qq
            if y > FL - 28:
                y = FL - 28; x = x0 + vx * (-vy / 1400 + 0.3) + vx * 0.2 * max(0, q - 1.0)
            x = clamp(x, 40, W - 40)
            sc.over.append(lambda img, d, x=x, y=y: orange(d, x, y, 28))
        sc.actor("papa", "papa", cx - 20, FL - 300 - (80 * math.sin(math.pi * clamp(q / 0.6)) if q < 0.6 else 0), PS * 0.9, z=0.5,
                 arm=170 if q < 4 else 150, arm_l=-170 if q < 4 else -40, mouth=0.9 if q < 2 else None, brows=1 if q < 3 else 0, laugh=q > 3.6, mirror=True)
        if sc.A["papa"]["mouth"] is None: del sc.A["papa"]["mouth"]
        hy = B.head_y(PS * 0.9, FL - 300)
        if q > 0.8: sc.over.append(lambda img, d: orange(d, cx - 20, hy - 150 - 400 * (1 - ease(clamp((q - 0.8) / 0.5))), 34))
        if q < 0.5: sc.shake = 30 * clamp(1 - q / 0.5)
        if not sc.hook and q < 3.0: sc.word("CRASH!", W / 2, 330, 170, ORA, q)
        if q > 1.2:
            sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); sc.A["lulu"].update(laugh=True, arm=160, arm_l=-160, oneleg=q > 12, spin=1.0 if 12.4 < q < 14 else 0.0)
            sc.A["maple"].update(laugh=True, arm=150)

def exit_wall(d, x0):
    d.rectangle([x0, 250, W, 900], fill=(250, 240, 215)); d.line([(x0, 250), (x0, 900)], fill=OUTL, width=5)
    d.rectangle([x0 + 90, 380, x0 + 430, 900], fill=(190, 230, 255), outline=OUTL, width=7); d.line([(x0 + 260, 380), (x0 + 260, 900)], fill=OUTL, width=6)
    d.rounded_rectangle([x0 + 150, 290, x0 + 370, 360], radius=14, fill=GRN, outline=OUTL, width=5); B.big_text(d, (x0 + 260, 325), "EXIT", 50, (255, 255, 255))

@v
def V_checkout(sc):
    u, t = sc.u, sc.t; sc.pos = SECT["checkout"] * SW + 500
    cast(sc, lulu=True, maple=True); P = sc.A["papa"]
    P.update(x=400, mirror=True, arm=110, look=(30, 0)); sc.A["kid"].update(x=1450, mirror=False, look=(-20, 0))
    sc.A["lulu"].update(x=1680); sc.A["maple"].update(x=1860); sc.A["frog"].update(x=760, feet=FL - 330, z=3)
    sc.under.append(lambda img, d: exit_wall(d, 1420))
    belt = ITEM_ORDER[:6]; n = sum(1 for k in range(6) if u > 2.4 + k * 1.2)
    for k, it in enumerate(belt):
        if k < n: sc.over.append(lambda img, d, it=it, k=k: ITEM_DRAW[it](d, 1250 - k * 40, 620 - (k % 2) * 30))
        else: sc.over.append(lambda img, d, it=it, k=k: ITEM_DRAW[it](d, 1000 - (k - n) * 65, 620))
    if 2.4 < u < 9.8:
        k = int((u - 2.4) / 1.2); sc.word("BEEP!", 1190, 440, 100, GRN, (u - 2.4) % 1.2)
        sc.ui.append(lambda img, d: ST.caption(d, W, "Count the beeps! 1, 2, 3, 4, 5, 6!", u - 2.4, 95, size=58))
        sc.word(str(k + 1), 960, 330, 120, BCOLS[k % 6], (u - 2.4) % 1.2)
    if u > 9.8: sc.word("ALL DONE!", W / 2, 330, 130, GRN, u - 9.8); sc.A["lulu"].update(arm=160, arm_l=-160, laugh=True); P.update(arm=150, laugh=u > 12)

@v
def V_party(sc):
    t, u = sc.t, sc.u; sc.bg = "park"
    cast(sc, lulu=True, maple=True)
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 620), ("lulu", 1300), ("maple", 1560)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - 120 - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True)
        if nm in ("kid", "papa"): a_.update(tilt=8 * sw)
    sc.actor("pip", "pip", 1800, FL - 100 - abs(math.sin(ph * math.pi + 2)) * 30, IS, z=2, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True)
    if li in (1, 5): sc.A["maple"].update(speed=1.0)
    if li == 6: sc.A["lulu"].update(spin=1.0)
    sc.A["frog"].update(x=960, feet=FL - 120 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.under.append(lambda img, d: picnic_food(d, t))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PICNIC PARTY!", sc.u + 0.4, RED, y=330))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; sc.bg = "park"; cast(sc, lulu=True, maple=True)
    for nm, x in (("kid", 300), ("papa", 620), ("lulu", 1300), ("maple", 1560)): sc.A[nm].update(x=x, feet=FL - 120, arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.actor("pip", "pip", 1800, FL - 100, IS, z=2, arm=150, laugh=True)
    sc.A["frog"].update(x=960, feet=FL - 120 - abs(math.sin(t * 5)) * 80)
    sc.under.append(lambda img, d: picnic_food(d, t))
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))

# ---------------- frame ----------------
FLOOR_SH = (200, 205, 215)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.bg = "store"; sc.pos = 0; sc.hook = hook; sc.veil = 0.0
    V[beat](sc)
    img = store_bg(t, sc.pos) if sc.bg == "store" else park_bg(t)
    d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    gy = FL + 4 if sc.bg == "store" else FL - 116
    for a in acts:
        if a.get("z", 0) >= 1: ST.shadow(d, a, gy, FLOOR_SH if sc.bg == "store" else (95, 170, 78))
    for a in acts: img = ST.draw_actor(img, a, t, MOUTH)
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
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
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
        img = S.hook_cam(img, t, 1100, 520, 1.35, 1.4, 0.8, (CRASH_T - HOOK_U,), 36)
        img = ST.hook_ui(img, t, "CRASH!", ORA)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- thumbnails ----------------
def _rot_sticker(img, L, x, cy, rot, outline=16):
    from PIL import ImageFilter
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1)); Wt = Image.new("RGBA", L.size, (255, 255, 255, 0)); Wt.putalpha(m)
    pos = (int(x - L.width / 2), int(cy - L.height / 2)); img.paste(Wt, pos, Wt); img.paste(L, pos, L)

def thumb_a(path):
    """Papa riding the RUNAWAY CART at us (huge shocked face), oranges flying, Maple zooming behind, Lulu waving."""
    img = S.burst(W, H, (255, 220, 70), (232, 52, 52), 1000, 520).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 960, W, H], fill=(235, 235, 240)); d.line([(0, 960), (W, 960)], fill=OUTL, width=8)
    S.sticker(img, "papa", 1.05, 1000, 900, 16, arm=178, arm_l=-178, mouth=1.0, brows=1, look=(0, -12)); d = ImageDraw.Draw(img)
    cart(d, 1000, 1180, items_upto(7), 1.7)
    rnd = random.Random(3)
    for k in range(10): orange(d, rnd.choice([rnd.uniform(120, 560), rnd.uniform(1450, 1820)]), rnd.uniform(380, 900), 40)
    for k in range(5): d.line([(1420 + 30 * k, 980 - 20 * k), (1700 + 30 * k, 980 - 20 * k)], fill=(255, 255, 255), width=14)
    S.thumb_words(d, ["RUNAWAY", "CART!"], 330, 40, [130, 170], [(255, 255, 255), YEL])
    B.bubble(d, 1640, 130, "WHEEE!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """CRASH: a giant orange pyramid exploding, Papa popping out of the oranges with one on his head; Lulu + Maple."""
    img = S.burst(W, H, (255, 200, 80), (60, 160, 220), 960, 600).convert("RGB"); d = ImageDraw.Draw(img)
    rnd = random.Random(8)
    for k in range(40): orange(d, rnd.uniform(80, 1840), rnd.uniform(160, 1060), rnd.uniform(36, 60))
    S.sticker(img, "papa", 1.1, 960, 1250, 16, arm=178, arm_l=-178, mouth=1.0, brows=1, look=(0, -6)); d = ImageDraw.Draw(img)
    orange(d, 960, 110, 70)
    S.lulu_sticker(img, 0.62, 1650, 1080, 12, mirror=True, arm=160, arm_l=-160, mouth=1.0); S.maple_sticker(img, 0.55, 260, 1080, 12, arm=160, arm_l=-160, mouth=1.0) if hasattr(S, "maple_sticker") else None
    d = ImageDraw.Draw(img)
    S.thumb_words(d, ["ORANGE", "CRASH!"], 330, 40, [120, 160], [(255, 255, 255), ORA])
    B.bubble(d, 1600, 120, "OOPS!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """Icicle mustache: big frozen Papa face, Pip popping out of the freezer, frosty blue burst."""
    img = S.burst(W, H, (210, 240, 255), (60, 160, 220), 960, 500).convert("RGB"); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 1.3, 900, 1500, 18, arm=-20, arm_l=20, mouth=1.0, brows=1, look=(0, -6)); d = ImageDraw.Draw(img)
    hy = B.head_y(1.3, 1500); frost_mustache(d, 900, hy + 80)
    for k in range(8): B.star(d, 400 + k * 160, 120 + (k % 2) * 60, 26, (255, 255, 255))
    S.pip_sticker(img, 0.85, 1620, 1080, 14, arm=150, arm_l=-150, mouth=1.0, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BRRR!", "FROZEN!"], 330, 60, [150, 140], [(255, 255, 255), (60, 160, 220)])
    B.bubble(d, 1620, 130, "ICICLES!", BLUE, 1.0)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_b(path)          # B kept (3 ideas compared full + 320x180): Papa bursting out of an orange explosion + Maple & Lulu


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "supermarket_shopping_race", (W, H))
