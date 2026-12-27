"""Shh! Papa's Surprise Birthday Cake — 16:9 STORY cartoon, ~8.2 min. MAPLE THE FOX (new friend 2026-12-10) is back.
Story: Papa naps on the couch -> it's Papa's birthday! -> "Let's bake a SURPRISE cake... shh!" -> DING DONG: Maple zooms in with eggs
-> recipe quiz (odd one out: a SOCK?) -> SONG 1 "Mix It Up!" (original, with "shh, shh, shh") -> the FREEZE GAME (when Papa peeks,
everybody freezes - kids freeze too) -> TRY 1 flour POOF (flour ghosts, ACHOO, FREEZE) -> TRY 2 Maple juggles eggs (an egg lands on
sleeping Papa's nose: "mmm... pancakes") -> TRY 3 the mixer goes wild (Froggy spins on the beaters, FREEZE) -> sub BONK -> TRY 4 the oven
(the cake grows GIANT, Maple zooms it into shape) -> count the candles 1-5 -> TRY 5 frosting (PINK FROGGY, Barsy eats the sprinkles)
-> spell P-A-P-A -> TRY 6 balloons (POP! FREEZE) -> Papa SLEEPWALKS into the kitchen (everybody hides - where is Froggy? in the teapot)
-> SONG 2 "Papa's Special Day" (original) -> CHASE: the cake cart runs away -> TWIST: Papa catches the cake... he knew all along and has
a surprise for them too (party hats) -> DANCE PARTY (reprise, blow the candles) -> subscribe outro.
Hook (first 5 s): close-up of the egg landing on sleeping Papa's nose "SPLAT!" -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
FL = 965
CTOP = 700                     # kitchen counter top
BX, KS = 1000, 0.58
MX, MS = 1520, 0.5
FX, FS = 1270, 0.42            # Froggy sits on the counter
PHX, PHY, PS = 250, 655, 0.6   # sleeping Papa's head on the couch
CAKEX = 1270
DOORX = 1850
OVX = 1700

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Stir it, stir it, round and round!", "E5 E5 G5 G5 A5 G5 E5", "1 1 1 1 1 1 2"),
    mel("Shake the sprin ~kles up and down!", "F5 F5 A5 G5 F5 E5 D5", "1 1 1 1 1 1 2"),
    mel("Pour the flour, crack an egg,", "C5 D5 E5 G5 F5 E5", "1 1 2 1 1 2"),
    mel("Mix it, mix it, shh, shh, shh!", "D5 E5 D5 C5 G4 G4 G4", "1 1 1 1 1 1 2"),
    mel("Whisk it, whisk it, round and round!", "E5 E5 G5 G5 A5 G5 E5", "1 1 1 1 1 1 2"),
    mel("Sprin ~kle sug ~ar all a ~round!", "F5 F5 A5 G5 F5 E5 D5", "1 1 1 1 1 1 2"),
    mel("But ~ter, sug ~ar, one, two, three,", "C5 C5 D5 D5 E5 F5 G5", "1 1 1 1 1 1 2"),
    mel("Mix it, mix it, shh, shh, shh!", "D5 E5 D5 C5 G4 G4 G4", "1 1 1 1 1 1 2"),
]
SONG2 = [
    mel("Hip hip hoo ~ray, it's Pa ~pa's day!", "G4 G4 C5 E5 D5 C5 A4 C5", ".5 .5 1 1 1 1 1 2"),
    mel("Bal ~loons and can ~dles, hip hoo ~ray!", "E5 F5 G5 A5 G5 E5 D5 C5", ".5 .5 1 1 1 1 1 2"),
    mel("We love you, Pa ~pa, ev ~ery way!", "A5 A5 G5 E5 C5 D5 E5 D5", "1 .5 .5 1 1 1 1 2"),
    mel("Hip hip hoo ~ray, it's Pa ~pa's day!", "G4 G4 C5 E5 G5 E5 D5 C5", ".5 .5 1 1 1 1 1 2"),
    mel("Hugs and a cake with a can ~dle glow,", "G4 G4 C5 E5 D5 C5 A4 C5 D5", ".5 .5 1 1 1 1 .5 .5 2"),
    mel("You are the best Pa ~pa we know!", "E5 F5 G5 A5 G5 E5 D5 C5", ".5 .5 1 1 1 1 1 2"),
    mel("We love you, Pa ~pa, ev ~ery way!", "A5 A5 G5 E5 C5 D5 E5 D5", "1 .5 .5 1 1 1 1 2"),
    mel("Hip hip hoo ~ray, it's Pa ~pa's day!", "G4 G4 C5 E5 G5 E5 D5 C5", ".5 .5 1 1 1 1 1 2"),
]
BPM1, BPM2, BPM3 = 132, 116, 128
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 13.0), ("sub", S.SUB_LEN), ("door", 17.0), ("plan", 18.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("rules", 13.0), ("try1", 26.0), ("try2", 24.0), ("try3", 24.0), ("bonk", 3.4), ("try4", 24.0), ("count", 20.0),
         ("try5", 22.0), ("spell", 18.0), ("try6", 20.0), ("sleepwalk", 34.0), ("song2", slen(SONG2, BPM2) + 2.0),
         ("chase", 40.0), ("twist", 24.0), ("party", slen(SONG2, BPM3) + 18.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG2, TL["party"] + 2.0, BPM3)
HOOK_BEAT, HOOK_U = "try2", 7.4

DLG = [
    ("open", 1.6, "kid", "Look! It's Papa's BIRTHDAY!"), ("open", 4.8, "kid", "Let's bake a SURPRISE cake!"), ("open", 7.8, "frog", "Ribbit!"),
    ("open", 9.8, "star", "Shh! Papa is sleeping!"),
    ("door", 4.8, "maple", "Hi! I brought eggs! ZOOM ZOOM!"), ("door", 8.6, "kid", "Shh! Papa is sleeping!"), ("door", 11.6, "maple", "Oops! zoom... zoom..."),
    ("plan", 0.8, "star", "Here's the recipe!"), ("plan", 13.8, "kid", "A SOCK?! No way!"),
    ("rules", 0.6, "kid", "Let's play the FREEZE game!"),
    ("try1", 0.6, "kid", "First, the flour!"), ("try1", 6.6, "maple", "ACHOO!"), ("try1", 15.0, "kid", "Phew!"), ("try1", 17.4, "maple", "We're flour ghosts!"),
    ("try2", 0.6, "maple", "Eggs! I can juggle!"), ("try2", 9.6, "papa", "Mmm... pancakes..."), ("try2", 12.6, "kid", "He's still sleeping!"),
    ("try3", 0.6, "frog", "Ribbit! I'll mix!"), ("try3", 15.6, "kid", "Phew! He didn't see!"),
    ("try4", 0.6, "kid", "Into the oven!"), ("try4", 9.4, "maple", "It's TOO BIG!"), ("try4", 11.4, "maple", "Leave it to me! ZOOM ZOOM!"), ("try4", 19.0, "kid", "Perfect!"),
    ("count", 0.6, "star", "Candles! Count with me!"), ("count", 15.4, "kid", "Five candles!"),
    ("try5", 0.6, "frog", "Pink frosting! Ribbit!"), ("try5", 7.4, "kid", "Pink Froggy!"), ("try5", 11.4, "kid", "Yummy sprinkles!"), ("try5", 18.4, "star", "Ta-da!"),
    ("spell", 0.6, "kid", "Let's write PAPA!"),
    ("try6", 0.6, "maple", "Balloons! Big, bigger..."), ("try6", 15.4, "maple", "Phew!"),
    ("sleepwalk", 3.4, "kid", "Uh-oh! HIDE!"), ("sleepwalk", 15.0, "papa", "Mmm... cookie..."), ("sleepwalk", 29.0, "maple", "Phew!"),
    ("chase", 1.0, "kid", "Let's take it to Papa!"), ("chase", 5.4, "kid", "Oh no! Stop the cake!"), ("chase", 15.4, "maple", "I'll catch it!"),
    ("chase", 27.0, "kid", "It's going to PAPA!"),
    ("twist", 6.0, "all", "SURPRISE! Happy birthday!"), ("twist", 9.6, "papa", "I KNEW it! I heard you!"), ("twist", 13.0, "papa", "Surprise for YOU too!"),
    ("twist", 19.4, "maple", "Party hats! ZOOM ZOOM!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def gasp(seed=2): return K.word([(0, "a"), (1, "a")], [(0, 520), (1, 700)], 0.35, 0.45, seed)
def achoo(): return np.concatenate([K.word([(0, "a"), (1, "a")], [(0, 600), (1, 720)], 0.35, 0.4, 3), S.splat(0.5, 4)])
def ding(mix, st): mix.tone(st, 1318.5, 1.2, 0.18, "bell"); mix.tone(st + 0.35, 1046.5, 1.4, 0.16, "bell")
def snore_bed(mix, a, b, amp=0.28):
    st = a
    while st < b - 1.5: mix.add(st, S.snore(1.8, 80, amp, int(abs(st)))); st += 3.0
def freeze_sfx(mix, st, dur=3.0):
    mix.scratch(st, 0.3); mix.tone(st + 0.05, 1568.0, 0.25, 0.12, "glock"); mix.add(st + 0.1, gasp(), 0.8, mouth="kid")
    for k in range(int(dur / 0.5)): mix.tone(st + 0.4 + k * 0.5, 2600, 0.03, 0.05, "glock")
    mix.add(st + dur, S.whistle_slide(900, 500, 0.4, 0.12))
def tick(mix, a, b):
    st = a
    while st < b: mix.tone(st, 2600, 0.03, 0.05, "glock"); st += 0.5
def nom(): return np.concatenate([K.word([(0, "u"), (1, "o")], [(0, 220), (1, 200)], 0.18, 0.5, 9 + k) for k in range(4)])

A = {}
def a(f): A[f.__name__[2:]] = f; return f

def build_audio(path):
    mix = B.Mixer(TOTAL); T = TL.start
    hm = B.Mixer(3.3); A[HOOK_BEAT](hm, -HOOK_U); ST.dialogue_audio(hm, TL, DLG, only=HOOK_BEAT, shift=-TL[HOOK_BEAT] - HOOK_U)
    S.hit(hm, 0.0, 0.9)
    seg = hm.out[:int(3.3 * K.SR)].copy(); seg[-int(0.25 * K.SR):] *= np.linspace(1, 0, int(0.25 * K.SR)); mix.add(0.0, seg)
    for ch, e in hm.mouth.items():
        env = mix.mouth.setdefault(ch, np.zeros(int(TOTAL * 30) + 10)); env[:len(e)] = np.maximum(env[:len(e)], e[:len(env)])
    ST.hook_sfx(mix)
    for n in TL.names:
        if n != "hook" and n in A: A[n](mix, T[n])
    ST.dialogue_audio(mix, TL, DLG)
    return mix.save(path)

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 13, "sneaky", 0.45); snore_bed(mix, T + 0.5, T + 13); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.08)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.28); S.sub_sfx(mix, T)
@a
def A_door(mix, T):
    ding(mix, T + 0.4); freeze_sfx(mix, T + 1.0, 2.2); snore_bed(mix, T + 3.6, T + 17)
    S.zoom_sfx(mix, T + 4.2); mix.thud(T + 4.7, 0.4); ST.bed(mix, T + 4.4, T + 17, "sneaky", 0.4)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.4, 104); mix.chime(T + 1.0, (783.99, 1046.5, 1318.5), 0.08)
    for k in range(5): mix.pop(T + 3.4 + k * 1.3, 0.35)
    mix.boing(T + 10.2, 0.4); mix.add(T + 12.4, S.whistle_slide(400, 1300, 0.4)); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); snore_bed(mix, T, T + 18)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"), gain=0.7)
    for L in L1:
        if L["li"] in (3, 7):
            for k in range(3): mix.add(L["starts"][4 + k], S.whoosh(0.25, 0.18, seed=k), 1.0)
@a
def A_rules(mix, T):
    ST.bed(mix, T, T + 13, "sneaky", 0.4); S.banner_sfx(mix, T + 3.0, 0.5); snore_bed(mix, T, T + 5)
    freeze_sfx(mix, T + 5.6, 3.6); snore_bed(mix, T + 9.6, T + 13)
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 24, "sneaky", 0.4); snore_bed(mix, T, T + 7)
    mix.add(T + 2.2, S.squeak(0.3)); mix.poof(T + 3.0, 0.9); mix.add(T + 3.0, S.whoosh(0.8, 0.5, seed=3)); mix.add(T + 3.4, gasp(), 0.8, mouth="kid")
    mix.add(T + 6.6, achoo(), 1.0, mouth="maple"); freeze_sfx(mix, T + 8.4, 3.8); snore_bed(mix, T + 12.6, T + 24); mix.add(T + 19.0, B.load_clip("ha_ha_ha"), 0.7, mouth="kid")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 24, "sneaky", 0.4); snore_bed(mix, T, T + 7.5); S.zoom_sfx(mix, T + 1.0)
    for k in range(8): mix.tone(T + 2.4 + k * 0.5, NOTE[["C5", "E5", "G5"][k % 3]] * 2, 0.12, 0.06, "glock")
    mix.add(T + 6.4, S.whistle_slide(600, 1500, 0.6)); mix.add(T + 7.0, S.whistle_slide(1500, 500, 0.9)); mix.add(T + 7.95, S.splat(0.8, 5)); mix.add(T + 8.1, gasp(5), 0.9, mouth="kid")
    snore_bed(mix, T + 11.0, T + 24); mix.add(T + 14.0, B.load_clip("ha_ha_ha"), 0.7, mouth="kid")
    for k in range(5): mix.boing(T + 16.0 + k * 0.4, 0.2)
    mix.add(T + 18.4, S.squeak(0.3)); mix.add(T + 18.8, S.squeak(0.3))
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 22, "sneaky", 0.4); snore_bed(mix, T, T + 2.5)
    mix.tone(T + 2.0, 1500, 0.05, 0.12, "pluck")
    n = int(4.8 * K.SR); tt = np.arange(n) / K.SR; whirr = 0.18 * np.sign(np.sin(2 * np.pi * np.cumsum(90 + 140 * np.minimum(1, tt)) / K.SR)) * np.minimum(1, tt / 0.3)
    mix.add(T + 2.2, whirr)
    for k in range(9): mix.add(T + 3.0 + k * 0.45, S.splat(0.35, 10 + k))
    mix.add(T + 3.6, B.word_wee(), 0.8, mouth="frog"); freeze_sfx(mix, T + 7.4, 4.2); snore_bed(mix, T + 11.8, T + 22)
@a
def A_bonk(mix, T): S.sub_bonk_sfx(mix, T + 0.1); snore_bed(mix, T + 1.2, T + 3.4)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 24, "sneaky", 0.38); snore_bed(mix, T, T + 24); mix.thud(T + 1.6, 0.4); tick(mix, T + 2.0, T + 6.0); ding(mix, T + 6.0)
    mix.add(T + 6.5, S.whistle_slide(300, 900, 2.2, 0.18)); mix.boing(T + 7.6, 0.6); mix.thud(T + 8.6, 0.6); mix.add(T + 8.8, gasp(6), 0.9, mouth="kid")
    for k in range(6): S.zoom_sfx(mix, T + 12.8 + k * 0.5, 0.15)
    mix.chime(T + 16.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 20, "calm", 0.35); snore_bed(mix, T, T + 20, 0.2)
    for k in range(5): mix.pop(T + 4.0 + k * 1.8, 0.4); mix.tone(T + 4.0 + k * 1.8, NOTE[["C5", "D5", "E5", "F5", "G5"][k]] * 2, 0.4, 0.12, "glock"); mix.add(T + 4.15 + k * 1.8, K.word([(0, "a"), (1, "i")], [(0, 520 + 30 * k), (1, 560 + 30 * k)], 0.35, 0.4, k), 0.7, mouth="kid")
    mix.chime(T + 13.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
@a
def A_try5(mix, T):
    ST.bed(mix, T, T + 22, "sneaky", 0.38); snore_bed(mix, T, T + 22, 0.22)
    mix.add(T + 3.2, S.whistle_slide(900, 300, 0.6)); mix.add(T + 3.9, S.splash(0.8, 0.6)); mix.pop(T + 6.0, 0.5); mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 0.7, mouth="kid")
    for k in range(10): mix.add(T + 10.0 + k * 0.25, S.whoosh(0.15, 0.12, seed=k)); mix.tone(T + 10.0 + k * 0.25, 2400 + 300 * (k % 3), 0.05, 0.04, "glock")
    mix.add(T + 13.0, nom(), 0.8, mouth="kid"); mix.chime(T + 17.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
@a
def A_spell(mix, T):
    ST.bed(mix, T, T + 18, "calm", 0.35); snore_bed(mix, T, T + 18, 0.2)
    for k in range(4): mix.pop(T + 3.6 + k * 2.2, 0.4); mix.tone(T + 3.6 + k * 2.2, NOTE[["C5", "E5", "G5", "C6"][k]] * 2, 0.4, 0.12, "glock")
    mix.chime(T + 12.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
@a
def A_try6(mix, T):
    ST.bed(mix, T, T + 20, "sneaky", 0.38); snore_bed(mix, T, T + 6)
    for k in range(6): mix.add(T + 1.6 + k * 0.6, S.whistle_slide(300 + k * 60, 500 + k * 80, 0.5, 0.1))
    mix.add(T + 5.4, S.splat(0.3)); mix.kick(T + 6.0, 0.9); mix.pop(T + 6.0, 0.9); mix.clap(T + 6.0, 0.8)
    freeze_sfx(mix, T + 6.6, 4.4); snore_bed(mix, T + 11.4, T + 20)
@a
def A_sleepwalk(mix, T):
    mix.scratch(T + 0.4, 0.3); ST.bed(mix, T + 1.0, T + 32, "sneaky", 0.5, 92); mix.add(T + 3.6, gasp(8), 0.8, mouth="kid")
    for k in range(5): mix.add(T + 4.2 + k * 0.4, S.whoosh(0.3, 0.3, seed=k))
    for k in range(int(24 / 0.9)): mix.thud(T + 5.0 + k * 0.9, 0.12)
    snore_bed(mix, T + 5.0, T + 13.0, 0.2); mix.add(T + 9.6, S.squeak(0.25)); mix.add(T + 13.0, S.squeak(0.2))
    mix.add(T + 16.6, nom(), 0.9, mouth="papa"); snore_bed(mix, T + 19.0, T + 32, 0.25); mix.thud(T + 27.0, 0.3)
@a
def A_song2(mix, T): ST.song_audio(mix, L2, BPM2, voice=["kid", "kid", "kid", "all"] * 2, chords=("C", "F", "G", "C"), style="bouncy", gain=0.6)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 36, "chase", 0.42, 172)
    n = int(30 * K.SR); tt = np.arange(n) / K.SR; rattle = 0.05 * np.sign(np.sin(2 * np.pi * 26 * tt)) * np.random.RandomState(3).rand(n)
    mix.add(T + 3.0, rattle); mix.add(T + 3.0, S.whistle_slide(400, 900, 0.6))
    S.zoom_sfx(mix, T + 14.6); mix.add(T + 16.6, S.whistle_slide(1300, 300, 0.6)); mix.thud(T + 17.2, 0.6); mix.add(T + 17.4, whoa(), 0.6, mouth="maple")
    mix.thud(T + 22.0, 0.5); mix.boing(T + 22.1, 0.4); mix.riser(T + 30.0, 5.0, 0.16)
@a
def A_twist(mix, T):
    mix.thud(T + 0.3, 0.8); mix.add(T + 0.4, S.whistle_slide(400, 1400, 0.8)); mix.add(T + 1.2, gasp(9), 1.0, mouth="kid"); mix.add(T + 1.6, S.whistle_slide(1400, 600, 0.8))
    mix.thud(T + 2.5, 0.5); mix.chime(T + 2.6, (783.99, 1046.5), 0.1); mix.gong(T + 4.2, 0.2)
    ST.bed(mix, T + 5.5, T + 24, "party", 0.42); mix.add(T + 8.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(T + 14.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12)
    for k in range(4): mix.pop(T + 19.8 + k * 0.4, 0.5)
@a
def A_party(mix, T):
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("F", "G", "Em", "Am"), gain=0.8)
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    mix.add(e + 0.6, S.whoosh(1.2, 0.6, seed=4)); mix.chime(e + 1.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(e + 1.8, B.word_yay(), 1.0, mouth="kid")
    for k in range(10): mix.clap(e + 2.5 + k * 0.94, 0.3)
    mix.add(e + 6.0, S.splat(0.6)); mix.add(e + 6.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)

MOUTH = {}

# ---------------- props ----------------
def egg(d, x, y, r=26, rot=0.0):
    d.ellipse([x - r * 0.8, y - r, x + r * 0.8, y + r], fill=(255, 250, 240), outline=OUTL, width=4)
def yolk(d, x, y, s=1.0):
    pts = [(x + 70 * s * math.cos(a) * (1 + 0.25 * math.sin(a * 5)), y + 45 * s * math.sin(a) * (1 + 0.25 * math.sin(a * 5))) for a in np.linspace(0, 2 * math.pi, 24)]
    d.polygon(pts, fill=(255, 255, 245), outline=OUTL); d.ellipse([x - 26 * s, y - 22 * s, x + 26 * s, y + 22 * s], fill=(255, 200, 40), outline=OUTL, width=3)

def cake(d, x, base, s=1.0, layers=3, frost=(255, 170, 200), candles=0, lit=True, t=0.0, star_top=False, sprinkles=True, giant=0.0):
    if giant > 0:
        r = 260 * s * (0.6 + giant)
        for (dx, dy, rr) in [(-0.6, -0.4, 0.6), (0.6, -0.4, 0.6), (0, -0.8, 0.7), (-0.3, -1.3, 0.55), (0.35, -1.25, 0.55), (0, 0, 0.8)]:
            d.ellipse([x + dx * r - rr * r - 6, base + dy * r - rr * r - 6, x + dx * r + rr * r + 6, base + dy * r + rr * r + 6], fill=OUTL)
        for (dx, dy, rr) in [(-0.6, -0.4, 0.6), (0.6, -0.4, 0.6), (0, -0.8, 0.7), (-0.3, -1.3, 0.55), (0.35, -1.25, 0.55), (0, 0, 0.8)]:
            d.ellipse([x + dx * r - rr * r, base + dy * r - rr * r, x + dx * r + rr * r, base + dy * r + rr * r], fill=(245, 205, 130))
        # pink frosting on the top bumps + drips + sprinkles
        for (dx, dy, rr) in [(-0.3, -1.3, 0.55), (0.35, -1.25, 0.55), (0, -0.8, 0.7)]:
            cx, cy, R = x + dx * r, base + dy * r, rr * r
            d.pieslice([cx - R, cy - R, cx + R, cy + R], 180, 360, fill=(255, 150, 195))
            for k in range(4):
                ddx = cx - R * 0.8 + k * R * 0.53
                d.rounded_rectangle([ddx - R * 0.1, cy - 4, ddx + R * 0.1, cy + R * (0.25 + 0.15 * (k % 2))], radius=int(R * 0.1), fill=(255, 150, 195))
        rnd = random.Random(7)
        for j in range(40):
            a = rnd.uniform(0, 6.28); rr = rnd.uniform(0.1, 0.9) * r
            px, py = x + math.cos(a) * rr, base - 0.8 * r + math.sin(a) * rr * 0.9
            d.line([(px, py), (px + 0.05 * r, py + 0.02 * r)], fill=B.RAINBOW[j % 6], width=max(3, int(0.03 * r)))
        return
    cols = [(245, 205, 130), (250, 220, 150), (245, 205, 130)]
    y = base; top = base
    for k in range(layers):
        w = (170 - 30 * k) * s; h = 80 * s
        d.rounded_rectangle([x - w, y - h, x + w, y], radius=int(14 * s), fill=cols[k % 3], outline=OUTL, width=max(3, int(6 * s)))
        d.rounded_rectangle([x - w - 4 * s, y - h - 8 * s, x + w + 4 * s, y - h + 22 * s], radius=int(14 * s), fill=frost, outline=OUTL, width=max(3, int(5 * s)))
        for j in range(5):
            dx = x - w + (j + 0.5) * 2 * w / 5; d.ellipse([dx - 14 * s, y - h + 10 * s, dx + 14 * s, y - h + 40 * s], fill=frost)
        if sprinkles:
            rnd = random.Random(k)
            for j in range(9):
                px, py = x + rnd.uniform(-w + 15 * s, w - 15 * s), y - rnd.uniform(10, h - 40) * s
                d.line([(px, py), (px + 10 * s, py + 4 * s)], fill=B.RAINBOW[j % 6], width=max(2, int(6 * s)))
        top = y - h - 8 * s; y = y - h
    for c in range(candles):
        cx = x + (c - (candles - 1) / 2) * 34 * s; d.rectangle([cx - 8 * s, top - 70 * s, cx + 8 * s, top], fill=B.RAINBOW[c % 6], outline=OUTL, width=3)
        for j in range(3): d.line([(cx - 8 * s, top - 56 * s + j * 20 * s), (cx + 8 * s, top - 62 * s + j * 20 * s)], fill=(255, 255, 255), width=3)
        if lit:
            fl = 1 + 0.15 * math.sin(t * 17 + c); d.ellipse([cx - 10 * s, top - 110 * s * fl, cx + 10 * s, top - 72 * s], fill=(255, 200, 40), outline=(240, 120, 30), width=3)
    if star_top: B.star_char(d, x, top - 70 * s, 55 * s, 0.1 * math.sin(t * 3))
    return top

def cart(d, x, base, rot=0.0, t=0.0, spin=0.0):
    d.rectangle([x - 150, base - 70, x + 150, base - 50], fill=(200, 200, 215), outline=OUTL, width=5)
    d.rectangle([x - 140, base - 160, x + 140, base - 140], fill=(200, 200, 215), outline=OUTL, width=4)
    for sx in (-1, 1): d.line([(x + sx * 135, base - 160), (x + sx * 135, base - 50)], fill=OUTL, width=8)
    d.line([(x + 140, base - 160), (x + 200, base - 230)], fill=OUTL, width=8)
    for sx in (-1, 1):
        wx = x + sx * 110; d.ellipse([wx - 28, base - 56, wx + 28, base], fill=(70, 70, 80), outline=OUTL, width=4)
        a = spin * 6; d.line([(wx, base - 28), (wx + 18 * math.cos(a), base - 28 + 18 * math.sin(a))], fill=(200, 200, 215), width=5)
    return base - 160

def bowl(d, x, y, s=1.0, col=(120, 190, 240), fill=None):
    if fill: d.ellipse([x - 120 * s, y - 30 * s, x + 120 * s, y + 20 * s], fill=fill, outline=OUTL, width=4)
    d.chord([x - 130 * s, y - 120 * s, x + 130 * s, y + 90 * s], 0, 180, fill=col, outline=OUTL, width=max(3, int(6 * s)))
    d.line([(x - 130 * s, y - 15 * s), (x + 130 * s, y - 15 * s)], fill=OUTL, width=max(3, int(6 * s)))

def mixer(d, x, base, on=0.0, t=0.0):
    d.rounded_rectangle([x + 40, base - 30, x + 170, base], radius=12, fill=(232, 52, 52), outline=OUTL, width=5)
    d.rounded_rectangle([x + 110, base - 250, x + 170, base - 20], radius=20, fill=(232, 52, 52), outline=OUTL, width=5)
    jig = 6 * math.sin(t * 60) * on
    d.rounded_rectangle([x - 60 + jig, base - 290, x + 175 + jig, base - 210], radius=36, fill=(232, 52, 52), outline=OUTL, width=5)
    d.ellipse([x + 120 + jig, base - 270, x + 150 + jig, base - 240], fill=(255, 215, 60), outline=OUTL, width=3)
    for k in range(3):
        a = t * 40 * on + k * 2.1; bx = x - 10 + 26 * math.cos(a) * (on > 0) + jig
        d.line([(x + 20 + jig, base - 210), (bx, base - 130)], fill=(180, 180, 195), width=6)
    bowl(d, x, base - 70, 0.6, (200, 200, 215), (250, 230, 190))

def flour_bag(d, x, base, open_=False):
    d.polygon([(x - 80, base), (x + 80, base), (x + 70, base - 190), (x - 70, base - 190)], fill=(245, 240, 225), outline=OUTL)
    d.line([(x - 80, base), (x + 80, base), (x + 70, base - 190), (x - 70, base - 190), (x - 80, base)], fill=OUTL, width=5)
    d.text((x, base - 95), "FLOUR", font=B.font(40), fill=(45, 110, 230), anchor="mm")
    if not open_:
        for k in range(5): d.line([(x - 70 + k * 35, base - 190), (x - 60 + k * 35, base - 215)], fill=OUTL, width=4)

def balloon(d, x, y, r, col, t=0.0):
    d.line([(x, y + r * 1.1), (x + 10 * math.sin(t * 2), y + r * 1.1 + 160)], fill=OUTL, width=3)
    d.ellipse([x - r, y - r * 1.15, x + r, y + r], fill=col, outline=OUTL, width=5)
    d.polygon([(x - 10, y + r + 12), (x + 10, y + r + 12), (x, y + r - 2)], fill=col, outline=OUTL)
    d.ellipse([x - r * 0.5, y - r * 0.8, x - r * 0.2, y - r * 0.4], fill=(255, 255, 255))

def party_hat(d, x, y, s=1.0, col=(232, 52, 52)):
    pts = [(x - 60 * s, y), (x + 60 * s, y), (x, y - 150 * s)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(6 * s)))
    for k in range(1, 3): d.line([(x - 60 * s * (1 - k / 3), y - 150 * s * k / 3), (x + 60 * s * (1 - k / 3), y - 150 * s * k / 3 + 10 * s)], fill=(255, 255, 255), width=max(3, int(9 * s)))
    d.ellipse([x - 18 * s, y - 168 * s, x + 18 * s, y - 132 * s], fill=(255, 215, 60), outline=OUTL, width=3)

def teapot(d, x, base, lid=0.0):
    d.ellipse([x - 100, base - 150, x + 100, base], fill=(120, 190, 240), outline=OUTL, width=6)
    d.line([(x + 90, base - 80), (x + 160, base - 140)], fill=OUTL, width=22); d.line([(x + 90, base - 80), (x + 160, base - 140)], fill=(120, 190, 240), width=12)
    d.arc([x - 170, base - 130, x - 60, base - 30], 90, 270, fill=OUTL, width=16); d.arc([x - 170, base - 130, x - 60, base - 30], 90, 270, fill=(120, 190, 240), width=8)
    ly = base - 150 - lid * 70
    d.chord([x - 60, ly - 40, x + 60, ly + 20], 180, 360, fill=(120, 190, 240), outline=OUTL, width=5); d.ellipse([x - 14, ly - 56, x + 14, ly - 30], fill=(255, 215, 60), outline=OUTL, width=3)

def splats(d, seed, n, k, area=(760, 120, 1900, 900), col=(250, 225, 170)):
    rnd = random.Random(seed)
    for i in range(int(n * k)):
        x, y = rnd.uniform(area[0], area[2]), rnd.uniform(area[1], area[3]); r = rnd.uniform(14, 34)
        d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=col, outline=OUTL, width=3)
        d.ellipse([x + r * 0.6, y + r * 0.5, x + r * 0.9, y + r * 0.9], fill=col)

def flour_on(img, a, k=1.0, seed=1):
    """white flour dusting over an actor (semi-transparent puffs)."""
    if k <= 0 or a.get("hide"): return
    hx, hy = ST.head_top(a); s = a["s"]; L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); rnd = random.Random(seed)
    w = 260 * s / 0.6; h = (a["feet"] - hy)
    for i in range(22):
        x = hx + rnd.uniform(-w / 2, w / 2); y = hy + 30 + rnd.uniform(0, h - 40); r = rnd.uniform(30, 60) * s / 0.6
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(150 * k)))
    img.alpha_composite(L) if img.mode == "RGBA" else img.paste(Image.alpha_composite(img.convert("RGBA"), L).convert("RGB"))

# ---------------- background ----------------
def make_room():
    img = Image.new("RGB", (W, H), (255, 236, 205)); d = ImageDraw.Draw(img)
    for x in range(0, 700, 80): d.rectangle([x, 0, x + 40, FL - 120], fill=(255, 226, 190))        # living-room wallpaper
    d.rectangle([700, 0, W, FL - 120], fill=(205, 235, 225))                                          # kitchen wall
    for y in range(120, FL - 300, 60):
        for x in range(740 + (30 if (y // 60) % 2 else 0), W, 60): d.rectangle([x, y, x + 56, y + 56], outline=(185, 220, 210), width=3)
    d.rectangle([640, 0, 740, FL - 120], fill=(200, 140, 90), outline=OUTL, width=6)                 # door frame / wall edge
    d.rectangle([0, FL - 140, W, FL - 120], fill=(200, 140, 90), outline=OUTL, width=4)
    d.rectangle([0, FL - 120, W, H], fill=(220, 165, 110))
    for y in range(FL - 120, H, 46): d.line([(0, y), (W, y)], fill=(195, 140, 90), width=4)
    d.ellipse([20, FL - 10, 620, FL + 90], fill=(150, 120, 220), outline=OUTL, width=5)              # rug
    # window in the living room
    d.rectangle([90, 110, 430, 400], fill=(150, 205, 255), outline=OUTL, width=10); d.line([(260, 110), (260, 400)], fill=OUTL, width=8); d.line([(90, 255), (430, 255)], fill=OUTL, width=8)
    K.cloud(d, 200, 180, 0.35); d.rectangle([90, 350, 430, 400], fill=(110, 190, 100)); d.rectangle([90, 110, 430, 400], outline=OUTL, width=10)
    # couch
    d.rounded_rectangle([20, 560, 640, 700], radius=40, fill=(232, 90, 110), outline=OUTL, width=7)
    d.rounded_rectangle([0, 640, 90, 880], radius=30, fill=(220, 75, 95), outline=OUTL, width=7)
    d.rounded_rectangle([570, 640, 660, 880], radius=30, fill=(220, 75, 95), outline=OUTL, width=7)
    d.rounded_rectangle([60, 720, 600, 880], radius=30, fill=(240, 110, 130), outline=OUTL, width=7)
    for x in (80, 600): d.rectangle([x - 12, 880, x + 12, 930], fill=(150, 100, 60), outline=OUTL, width=4)
    # kitchen: cupboards, counter, oven, fridge-ish cupboard, calendar
    d.rectangle([780, 150, 1180, 380], fill=(255, 255, 255), outline=OUTL, width=6)
    for k in range(2): d.rectangle([790 + k * 195, 160, 975 + k * 195, 370], fill=(240, 200, 150), outline=OUTL, width=5); d.ellipse([960 + k * 25 - 8, 255, 960 + k * 25 + 8, 271], fill=OUTL)
    d.rectangle([780, CTOP, W, FL - 120], fill=(240, 200, 150), outline=OUTL, width=6)
    for x in range(780, 1600, 205): d.rectangle([x + 12, CTOP + 40, x + 193, FL - 140], outline=OUTL, width=4); d.ellipse([x + 95, CTOP + 70, x + 111, CTOP + 86], fill=OUTL)
    d.rectangle([770, CTOP - 26, W, CTOP + 4], fill=(250, 250, 252), outline=OUTL, width=6)
    # oven
    d.rectangle([OVX - 120, CTOP + 10, OVX + 120, FL - 125], fill=(70, 70, 85), outline=OUTL, width=6)
    d.rectangle([OVX - 90, CTOP + 60, OVX + 90, FL - 160], fill=(255, 190, 90), outline=OUTL, width=5)
    for k in range(3): d.ellipse([OVX - 80 + k * 70, CTOP + 18, OVX - 60 + k * 70, CTOP + 38], fill=(232, 52, 52), outline=OUTL, width=2)
    # door on the far right
    d.rectangle([DOORX - 70, 170, W, CTOP - 30], fill=(170, 110, 70), outline=OUTL, width=6); d.ellipse([DOORX - 50, 420, DOORX - 26, 444], fill=(255, 215, 60), outline=OUTL, width=3)
    # calendar
    d.rectangle([1300, 150, 1560, 400], fill=(255, 255, 255), outline=OUTL, width=6); d.rectangle([1300, 150, 1560, 220], fill=(232, 52, 52), outline=OUTL, width=6)
    d.text((1430, 185), "TODAY", font=B.font(46), fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=OUTL)
    B.heart(d, 1430, 285, 46, (232, 52, 52)); d.text((1430, 365), "PAPA'S B-DAY!", font=B.font(34), fill=OUTL, anchor="mm")
    return img
ROOM = make_room()

def room_bg(t):
    img = ROOM.copy(); return img

# ---------------- characters ----------------
def sleeping_papa(sc, peek=0.0, mouth=None, egg_face=False, show=True):
    """Papa lying on the couch (custom actor). peek>0: eyes open (FREEZE moments)."""
    t = sc.t
    def draw(img, d):
        kw = dict(blink=peek <= 0.0, look=(24, 0), brows=1 if peek > 0.6 else 0)
        if peek > 0: kw["eyes"] = "half" if peek < 0.7 else "normal"
        kw["mouth"] = mouth if mouth is not None else (B.mouth_at(MOUTH.get("papa"), t) if peek > 0 or egg_face else 0.0)
        S.lie(img, "papa", PS, PHX, PHY, **kw); d2 = ImageDraw.Draw(img)
        d2.rounded_rectangle([230, 690, 620, 790], radius=30, fill=(120, 170, 240), outline=OUTL, width=6)       # blanket
        for k in range(4): x = 280 + k * 85; d2.ellipse([x - 14, 720, x + 14, 748], fill=(255, 215, 60))
        if egg_face: yolk(d2, PHX - 40, PHY + 30, 0.9)
        if peek <= 0 and sc.beat not in ("twist", "party", "outro"): S.zzz(d2, PHX + 30, PHY - 170, t)
    if show: sc.actor("papa", "custom", PHX, PHY + 40, PS, z=0, draw=draw)
    sc.A.setdefault("papa_head", None); sc.A.pop("papa_head")

def cast(sc, kid=True, maple=True, frog=True, star=True, papa=True, peek=0.0):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sleeping_papa(sc, peek)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=False, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if maple: sc.actor("maple", "maple", MX, FL, MS, z=2, arm=35 + 8 * br, t=t)
    if frog: sc.actor("frog", "frog", FX, CTOP - 10 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1150 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 50, z=4, rot=0.2 * math.sin(t * 2))

def shh(a):
    """finger to lips pose."""
    if a["kind"] in ("kid",): a.update(arm=-20 if not a.get("mirror") else -20, arm_l=40, mouth=0.0)
    if a["kind"] == "maple": a.update(arm=-30, mouth=0.0)

def freeze(sc, u0, u1, cap=True):
    """FREEZE window: Papa peeks, everybody stops (no idle motion) + 'FREEZE!' text + ice tint on the kitchen."""
    u = sc.u
    if not (u0 <= u < u1): return False
    k = min(clamp((u - u0) / 0.3), clamp((u1 - u) / 0.4))
    sleeping_papa(sc, peek=0.5 + 0.5 * k)
    for nm in ("kid", "maple"):
        a = sc.A.get(nm)
        if a: a.update(brows=1, shock=True) if nm == "maple" else a.update(brows=1, mouth=0.15)
    sc.word("FREEZE!", 1340, 470, 160, (60, 160, 230), u - u0)
    def f(img, d):
        if cap and u - u0 > 0.8: ST.caption(d, W, "Can YOU freeze too?", u - u0 - 0.8, 95, (200, 235, 255), OUTL, 60, u1 - u)
        for j in range(6): rr = 22; x = 830 + j * 190; y = 160 + 30 * (j % 2); d.polygon([(x, y - rr), (x + rr * 0.9, y), (x, y + rr), (x - rr * 0.9, y)], fill=(200, 235, 255), outline=OUTL)
    sc.ui.append(f)
    return True

V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=(255, 140, 40)):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150)
        if u < 3.2: B.big_text(d, (1300, 120), label, 92, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

@v
def V_open(sc):
    u = sc.u; cast(sc, maple=False)
    k = clamp(u / 2.4); sc.A["kid"].update(x=640 + (BX - 640) * ease(k), feet=FL - abs(math.sin(u * 5)) * 18 * (k < 1), arm=60, arm_l=-60, look=(-20, 0))
    if 1.4 < u < 4.6: sc.A["kid"].update(arm=150, look=(20, -10))
    if 9.4 < u: shh(sc.A["kid"])
    sc.A["star"].update(x=CAKEX - 260 + 20 * math.sin(u), feet=330)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 80, "Shh! Papa's Surprise Cake!", 104, pop(u - 0.3, 0.4) * (1 - clamp((u - 12.4) / 0.5))))
    if 1.6 < u < 5: sc.ui.append(lambda img, d: ST.ring(d, 1430, 275, 170, (232, 52, 52), 12) if hasattr(ST, "ring") else S.ring(d, 1430, 275, 170, (232, 52, 52), 12))

@v
def V_sub(sc):
    cast(sc, maple=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u, x=1300))

@v
def V_door(sc):
    u = sc.u; cast(sc)
    M = sc.A["maple"]
    if u < 4.2: M["hide"] = True
    if 0.4 < u < 1.0: sc.word("DING DONG!", DOORX - 260, 300, 100, (255, 140, 40), u - 0.4)
    if freeze(sc, 1.0, 3.4, cap=False): pass
    if 3.4 < u < 4.2: sc.word("Phew...", 1300, 470, 100, (60, 185, 80), u - 3.4)
    if 4.2 <= u < 4.8:
        k = (u - 4.2) / 0.6; M.update(x=DOORX - (DOORX - MX) * ease(k), speed=1.3, mirror=False, hide=False)
    if u >= 4.8:
        M.update(arm=150 if u < 8.4 else 40, laugh=u < 6)
        sc.over.append(lambda img, d: grocery(d, MX - 120, FL - 180))
    if u > 8.6: shh(sc.A["kid"])
    if u > 11.6: M.update(arm=-30, eyes=None) if False else shh(M)

def grocery(d, x, y):
    d.polygon([(x - 60, y), (x + 60, y), (x + 50, y + 130), (x - 50, y + 130)], fill=(205, 160, 110), outline=OUTL)
    d.line([(x - 60, y), (x + 60, y), (x + 50, y + 130), (x - 50, y + 130), (x - 60, y)], fill=OUTL, width=5)
    for k in range(3): egg(d, x - 30 + k * 30, y - 12 - 10 * (k % 2), 20)

@v
def V_plan(sc):
    u = sc.u; cast(sc)
    sc.A["star"].update(x=1150, feet=300)
    items = [("EGGS", "egg"), ("FLOUR", "flour"), ("SUGAR", "sugar"), ("MILK", "milk"), ("A SOCK", "sock")]
    def f(img, d):
        k = pop(u - 0.4, 0.4)
        if k < 0.05: return
        x0, y0, x1, y1 = 760, 120, 1880, 470
        d.rounded_rectangle([x0, y0, x1, y1], radius=36, fill=(255, 252, 235), outline=OUTL, width=7)
        d.text(((x0 + x1) / 2, y0 + 55), "RECIPE: Papa's Cake", font=B.font(60), fill=(232, 52, 52), anchor="mm")
        for i, (lab, ic) in enumerate(items):
            if u < 3.4 + i * 1.3: continue
            cx = x0 + 120 + i * 215; cy = 310; s = pop(u - 3.4 - i * 1.3, 0.3)
            odd = ic == "sock" and u > 10.2
            if odd: d.ellipse([cx - 95, cy - 115, cx + 95, cy + 110], outline=(232, 52, 52), width=10)
            icon(d, ic, cx, cy - 20, s)
            d.text((cx, cy + 75), lab, font=B.font(40), fill=OUTL, anchor="mm")
        if 5.0 < u < 12.6: B.big_text(d, (W / 2 + 360, 535), "Which one is SILLY?", 66, (232, 52, 52), pop(u - 5.0, 0.3))
        if u > 12.4: B.big_text(d, (W / 2 + 360, 535), "NO SOCKS IN CAKE!", 70, (232, 52, 52), pop(u - 12.4, 0.3))
    sc.ui.append(f)
    if u > 10.2: sc.A["frog"].update(feet=CTOP - 10 - abs(math.sin(u * 6)) * 60)
    if u > 13.6: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); sc.A["maple"].update(laugh=True)

def icon(d, ic, x, y, s):
    if s < 0.05: return
    if ic == "egg": egg(d, x, y, 50 * s)
    elif ic == "flour": d.polygon([(x - 50 * s, y + 60 * s), (x + 50 * s, y + 60 * s), (x + 44 * s, y - 60 * s), (x - 44 * s, y - 60 * s)], fill=(245, 240, 225), outline=OUTL); d.text((x, y), "F", font=B.font(50 * s), fill=(45, 110, 230), anchor="mm")
    elif ic == "sugar":
        B.sugar_cube(d, x - 25 * s, y + 20 * s, 50 * s, 0.2); B.sugar_cube(d, x + 25 * s, y - 10 * s, 50 * s, 0.5)
    elif ic == "milk":
        d.polygon([(x - 40 * s, y + 60 * s), (x + 40 * s, y + 60 * s), (x + 40 * s, y - 30 * s), (x, y - 70 * s), (x - 40 * s, y - 30 * s)], fill=(255, 255, 255), outline=OUTL)
        d.rectangle([x - 40 * s, y - 10 * s, x + 40 * s, y + 25 * s], fill=(45, 110, 230))
    elif ic == "sock":
        d.rectangle([x - 22 * s, y - 70 * s, x + 22 * s, y + 20 * s], fill=(60, 185, 80), outline=OUTL, width=4)
        d.ellipse([x - 22 * s, y, x + 60 * s, y + 50 * s], fill=(60, 185, 80), outline=OUTL, width=4)
        for k in range(2): d.line([(x - 22 * s, y - 55 * s + k * 25 * s), (x + 22 * s, y - 55 * s + k * 25 * s)], fill=(255, 255, 255), width=6)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b
    L = K.line_at(L1, t)
    sc.under.append(lambda img, d: bowl(d, CAKEX - 40, CTOP - 20, 0.9, (120, 190, 240), (250, 230, 190)))
    sw = math.sin(ph * math.pi / 2)
    sc.A["kid"].update(arm=120 + 30 * math.sin(ph * math.pi), tilt=5 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20)
    sc.A["maple"].update(arm=150 + 15 * sw, arm_l=-150 - 15 * sw, laugh=True, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=CAKEX + 170, feet=CTOP - 10 - abs(math.sin(ph * math.pi)) * 70)
    if L is not None:
        sc.karaoke = L
        if L["li"] in (3, 7) and t > L["starts"][4]:
            shh(sc.A["kid"]); shh(sc.A["maple"]); sc.A["kid"]["tilt"] = 0
            sc.word("SHH!", 1300, 470, 140, (150, 72, 205), t - L["starts"][4])
        if L["li"] in (0, 4): sc.over.append(lambda img, d: spoon(d, CAKEX - 40, CTOP - 60, t))
        if L["li"] in (1, 5):
            rnd = random.Random(int(t * 8)); sc.over.append(lambda img, d: [d.line([(x, y), (x + 8, y + 5)], fill=B.RAINBOW[i % 6], width=6) for i, (x, y) in enumerate([(CAKEX - 40 + rnd.uniform(-120, 120), CTOP - 200 + rnd.uniform(0, 160)) for _ in range(14)])])
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG... QUIETLY!", sc.u + 0.5, (232, 52, 52), y=200))

def spoon(d, x, y, t):
    a = t * 6; ex = x + 60 * math.cos(a); ey = y + 15 * math.sin(a)
    d.line([(ex, ey), (ex + 40, ey - 160)], fill=OUTL, width=16); d.line([(ex, ey), (ex + 40, ey - 160)], fill=(200, 140, 90), width=8)

@v
def V_rules(sc):
    u = sc.u; cast(sc)
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "THE FREEZE GAME!", u + 0.3, (60, 160, 230), y=200))
    if 2.6 < u < 5.6: sc.ui.append(lambda img, d: ST.caption(d, W, "When Papa opens his eyes...", u - 2.6, 95, size=60))
    if u < 5.6:
        w = math.sin(u * 7); sc.A["kid"].update(arm=150 + 20 * w, arm_l=-150, feet=FL - abs(w) * 30); sc.A["maple"].update(arm=150, run=1.0, feet=FL - abs(w) * 20)
    freeze(sc, 5.6, 9.2)
    if u > 9.6: sc.word("Phew!", 1300, 470, 120, (60, 185, 80), u - 9.6)

@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "TRY #1: FLOUR!")
    fl = clamp((u - 3.0) / 0.4) if u > 3.0 else 0.0
    sc.under.append(lambda img, d: flour_bag(d, CAKEX - 30, CTOP - 20, open_=u > 2.4))
    if u < 3.0: sc.A["kid"].update(x=CAKEX - 210, arm=120 + 20 * math.sin(u * 10) * (u > 1.8), arm_l=-110)
    else: sc.A["kid"].update(x=CAKEX - 210, brows=1 if u < 6 else 0)
    if 3.0 <= u < 4.6:
        k = (u - 3.0) / 1.6
        sc.over.append(lambda img, d: [d.ellipse([CAKEX - 30 + dx * 360 * k - r, CTOP - 120 + dy * 260 * k - r, CAKEX - 30 + dx * 360 * k + r, CTOP - 120 + dy * 260 * k + r], fill=(255, 255, 255), outline=(220, 220, 230), width=4)
                                       for dx, dy, r in [(-1, -0.5, 140), (1, -0.4, 150), (0, -1, 170), (-0.6, 0.4, 130), (0.7, 0.5, 140), (0, 0, 190)]])
        sc.word("POOF!", 1300, 380, 160, (150, 150, 170), u - 3.0); sc.shake = 18 * (1 - k)
    if u > 3.6:
        for nm in ("kid", "maple", "frog"):
            sc.over.append(lambda img, d, nm=nm: flour_on(img, sc.A[nm], fl, hash(nm) % 7))
    if 6.2 < u < 7.4: sc.A["maple"].update(tilt=-12 if u < 6.6 else 10, mouth=0.9)
    if 6.6 < u < 7.4: sc.word("ACHOO!", MX, 300, 110, (255, 140, 40), u - 6.6)
    freeze(sc, 8.4, 12.2)
    if 15.4 < u < 21: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); sc.A["maple"].update(laugh=True, arm=150)
    if u > 17.2: sc.word("FLOUR GHOSTS!", 1300, 470, 110, (150, 150, 170), u - 17.2) if u < 21 else None

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 2, "TRY #2: EGGS!"); M = sc.A["maple"]
    if u < 1.6: k = clamp((u - 1.0) / 0.6); M.update(x=MX + (CAKEX + 160 - MX) * ease(k), speed=1.0 if 1.0 < u < 1.6 else 0)
    else: M.update(x=CAKEX + 160)
    mx = M["x"]; hy = S.maple_head_y(MS, FL)
    if 1.6 <= u < 6.4:
        M.update(arm=150 + 20 * math.sin(u * 8), arm_l=-150 - 20 * math.sin(u * 8 + 1), look=(0, -26), laugh=u > 4)
        def jug(img, d):
            for k in range(3):
                a = u * 5 + k * 2.09; egg(d, mx + 120 * math.cos(a), hy - 220 + 90 * math.sin(a) - 60, 28)
        sc.over.append(jug)
        if u > 2.4: sc.word("JUGGLE!", 1300, 470, 110, (255, 140, 40), u - 2.4)
    if 6.4 <= u < 8.0:
        k = (u - 6.4) / 1.6; ex = mx + (PHX - 40 - mx) * k; ey = hy - 280 - 520 * math.sin(math.pi * k) + (PHY + 30 - hy + 280) * k
        sc.over.append(lambda img, d: egg(d, ex, ey, 30))
        for nm in ("kid", "maple"): sc.A[nm].update(look=(-30, -20), brows=1, mouth=0.5)
        sc.A["frog"].update(look=(-1, 0))
        if u > 6.6: sc.word("UH-OH!", 1300, 470, 130, (232, 52, 52), u - 6.6)
    if u >= 8.0:
        sleeping_papa(sc, 0.0, egg_face=True)
        if u < 8.4: sc.over.append(lambda img, d: S.drops(d, PHX - 40, PHY, u - 8.0, 10, seed=4, col=(255, 210, 60)))
        if not sc.hook: sc.word("SPLAT!", 420, 380, 140, (255, 180, 30), u - 8.0)
        if u < 8.5: sc.shake = 16
        if u > 12.6: sc.A["kid"].update(laugh=True, arm=-20, arm_l=40)
        if 15.4 < u < 20.0:
            k = clamp((u - 15.4) / 1.0); fx = FX + (PHX + 40 - FX) * ease(k); fy = CTOP - 10 + (PHY + 60 - CTOP + 10) * k - 300 * math.sin(math.pi * k)
            if u > 16.4: fx = PHX + 40 + 30 * math.sin(u * 8); fy = PHY + 40
            if u > 19.0: k2 = (u - 19.0); fx = PHX + 40 + (FX - PHX - 40) * k2; fy = PHY + 40 + (CTOP - 10 - PHY - 40) * k2 - 300 * math.sin(math.pi * k2)
            sc.A["frog"].update(x=fx, feet=fy, z=5)
            if 16.4 < u < 19.0: sc.over.append(lambda img, d: napkin(d, PHX - 40 + 40 * math.sin(u * 10), PHY + 30)); sc.word("WIPE! WIPE!", 420, 380, 100, (60, 185, 80), u - 16.4)
        if u > 19.0: sleeping_papa(sc, 0.0, egg_face=False)

def napkin(d, x, y):
    d.polygon([(x - 50, y - 40), (x + 50, y - 30), (x + 40, y + 40), (x - 45, y + 35)], fill=(255, 255, 255), outline=OUTL)

@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 3, "TRY #3: THE MIXER!"); F = sc.A["frog"]
    on = clamp((u - 2.0) / 0.5) if 2.0 < u < 7.4 else 0.0
    froze = 7.4 <= u < 11.6
    sc.under.append(lambda img, d: mixer(d, CAKEX + 20, CTOP - 10, on if not froze else 0.0, t))
    if u < 2.0: F.update(x=CAKEX + 200, feet=CTOP - 10)
    elif u < 11.6:
        a = (u - 2.0) * 9 if not froze else 7.4 * 9 - 18
        F.update(x=CAKEX + 10 + 60 * math.cos(a), feet=CTOP - 240 + 15 * math.sin(a), rot=(a * 57) % 360, z=5)
        if u < 7.4: sc.word("WHEEE!", 1300, 470, 110, (60, 185, 80), u - 3.4)
    else:
        k = clamp((u - 11.6) / 0.8); F.update(x=CAKEX + 10 + 200 * k, feet=CTOP - 240 + 230 * k - 120 * math.sin(math.pi * k), rot=0)
    if u > 3.0:
        sk = clamp((u - 3.0) / 4.0); sc.over.append(lambda img, d: splats(d, 5, 40, sk))
        for nm in ("kid", "maple"): sc.A[nm].update(brows=1, mouth=0.4) if u < 7.4 else None
    freeze(sc, 7.4, 11.6)
    if 7.4 <= u < 11.6: sc.word("(Froggy, too!)", 1300, 600, 70, (60, 185, 80), u - 8.4)
    if u > 15.6: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_bonk(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, PHX, PHY - 160, 0.8))

@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 4, "TRY #4: THE OVEN!")
    if u < 1.6:
        sc.A["kid"].update(x=OVX - 260, arm=100, arm_l=-100)
        sc.over.append(lambda img, d: cake(d, OVX - 120, B.head_y(KS, FL) + 120, 0.5, 1, sprinkles=False, frost=(250, 220, 150)))
    elif u < 6.0:
        sc.A["kid"].update(x=OVX - 260, look=(20, 10))
        sc.ui.append(lambda img, d: ST.caption(d, W, "Tick... tock... tick...", u - 2.0, 95, size=60))
    elif u < 12.0:
        g = clamp((u - 6.4) / 2.2); sc.under.append(lambda img, d: (oven_open(d, g), cake(d, OVX - 60, FL - 120, 1.0, giant=g * 1.2)))
        if u > 7.4: sc.word("BOING!", 1100, 300, 140, (255, 140, 40), u - 7.4)
        sc.A["kid"].update(x=OVX - 260 - 400 * ease(clamp((u - 7.6) / 0.8)), brows=1, mouth=0.7, arm=150, arm_l=-150)
        sc.A["maple"].update(x=MX - 300 * ease(clamp((u - 7.6) / 0.8)), shock=True)
        if u > 8.6: sc.word("TOO BIG!", 1300, 470, 120, (232, 52, 52), u - 8.6) if u < 11.0 else None
        if u > 7.6 and u < 8.4: sc.shake = 18
    elif u < 16.2:
        sc.A["kid"].update(x=OVX - 660, look=(30, 0))
        ang = (u - 12.0) * 9; g = 1.2 * (1 - clamp((u - 12.4) / 3.6))
        sc.A["maple"].update(x=OVX - 60 + 380 * math.cos(ang), feet=FL - 20 + 40 * math.sin(ang), speed=1.2, mirror=math.sin(ang) < 0)
        sc.under.append(lambda img, d: (cake(d, OVX - 60, FL - 120, 1.0, giant=g) if g > 0.05 else None))
        sc.over.append(lambda img, d: [d.arc([OVX - 60 - 380, FL - 460 + k * 60, OVX - 60 + 380, FL - 160 + k * 60], (ang * 57 + k * 70) % 360, (ang * 57 + k * 70 + 120) % 360, fill=(255, 190, 110), width=14) for k in range(3)])
        sc.word("ZOOM ZOOM!", 1300, 300, 120, (150, 72, 205), u - 12.2)
    else:
        sc.A["kid"].update(x=BX, laugh=u > 17, arm=150, arm_l=-150 if u > 19 else -30); sc.A["maple"].update(x=MX, laugh=True, arm=150)
        sc.under.append(lambda img, d: cake(d, CAKEX - 20, CTOP - 20, 0.85, 3, candles=0))
        sc.word("PERFECT!", 1300, 300, 130, (60, 185, 80), u - 16.2)
        sc.over.append(lambda img, d: K.confetti(d, CAKEX, 300, u - 16.2, 40))
        sc.A["frog"].update(x=CAKEX + 230)

def oven_open(d, g):
    d.rectangle([OVX - 120, FL - 125, OVX + 120, FL - 105 + 30 * g], fill=(70, 70, 85), outline=OUTL, width=5)

def cake_on_counter(sc, candles=0, lit=False, star_top=False, frost=(255, 170, 200), writing=None):
    t = sc.t
    def f(img, d):
        top = cake(d, CAKEX - 20, CTOP - 20, 0.85, 3, frost=frost, candles=candles, lit=lit, t=t, star_top=star_top)
        if writing: d.text((CAKEX - 20, CTOP - 70), writing, font=B.font(38), fill=(232, 52, 52), anchor="mm", stroke_width=3, stroke_fill=(255, 255, 255))
    sc.under.append(f)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); sc.A["frog"].update(x=CAKEX + 230)
    n = 0 if u < 4.0 else min(5, int((u - 4.0) / 1.8) + 1)
    cake_on_counter(sc, n, lit=u > 13.6)
    sc.A["star"].update(x=CAKEX - 20 + 200 * math.sin(u * 1.2), feet=330)
    if u < 4.0: sc.ui.append(lambda img, d: ST.caption(d, W, "How many candles? Count with me!", u - 0.6, 95, size=58))
    if 4.0 <= u < 13.6: sc.word(str(n), 1300, 300, 200, B.RAINBOW[(n - 1) % 6], (u - 4.0) % 1.8)
    if u >= 13.6: sc.word("FIVE CANDLES!", 1300, 300, 120, (255, 140, 40), u - 13.6); sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)
    if n: sc.A["kid"].update(arm=110 + 20 * (n % 2))

@v
def V_try5(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 5, "TRY #5: FROSTING!"); F = sc.A["frog"]
    cake_on_counter(sc, 5, lit=False, star_top=u > 17.0, frost=(250, 235, 210) if u < 8.0 else (255, 170, 200))
    bx = CAKEX + 230
    sc.under.append(lambda img, d: bowl(d, bx, CTOP - 20, 0.6, (120, 190, 240), (255, 170, 200)))
    if u < 3.2: F.update(x=bx - 10, feet=CTOP - 70, rot=10 * math.sin(u * 3))
    elif u < 3.9: k = (u - 3.2) / 0.7; F.update(x=bx, feet=CTOP - 70 - 120 * math.sin(math.pi * k) + 60 * k, rot=200 * k)
    elif u < 6.0: F["hide"] = True; sc.word("SPLOOSH!", 1300, 470, 130, (255, 100, 160), u - 3.9) if u < 5.6 else None
    else:
        F.update(x=bx, feet=CTOP - 20 - 140 * math.sin(math.pi * clamp((u - 6.0) / 0.6)), z=5)
        sc.over.append(lambda img, d: pink(img, F))
        if u < 9: sc.word("PINK FROGGY!", 1300, 470, 120, (255, 100, 160), u - 6.2)
    if 10.0 < u < 13.0:
        sc.A["kid"].update(x=CAKEX - 230, arm=150 + 25 * math.sin(u * 14))
        hx, hy = hand(sc.A["kid"]); rnd = random.Random(int(u * 10))
        sc.over.append(lambda img, d: [d.line([(x, y), (x + 9, y + 5)], fill=B.RAINBOW[i % 6], width=7) for i, (x, y) in enumerate([(hx + rnd.uniform(-200, 200), hy + rnd.uniform(-100, 300)) for _ in range(26)])])
        sc.word("SPRINKLES!", 1300, 470, 110, (150, 72, 205), u - 10.2)
    if 13.0 <= u < 16.0: sc.A["kid"].update(x=CAKEX - 230, puff=True, arm=-40, arm_l=40); sc.word("NOM NOM!", 1300, 470, 110, (255, 140, 40), u - 13.0)
    if u > 16.0: sc.A["kid"].update(x=BX)
    if u > 16.0:
        k = clamp((u - 16.0) / 1.0); sc.A["star"].update(x=sc.A["star"]["x"] + (CAKEX - 20 - sc.A["star"]["x"]) * k, feet=300 + (CTOP - 330 - 300) * k)
        if u > 17.0: sc.A["star"]["hide"] = True
    if u > 18.0: sc.A["maple"].update(laugh=True, arm=150); sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

def pink(img, a):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); x, f = a["x"], a["feet"]; s = a["s"]
    for (dx, dy, r) in [(-60, -60, 60), (60, -60, 60), (0, -90, 70), (-80, -140, 40), (80, -140, 40)]:
        d.ellipse([x + dx * s / 0.42 - r, f + dy * s / 0.42 - r, x + dx * s / 0.42 + r, f + dy * s / 0.42 + r], fill=(255, 150, 200, 170))
    img.paste(Image.alpha_composite(img.convert("RGBA"), L).convert("RGB"))

def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140; lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]

@v
def V_spell(sc):
    u, t = sc.u, sc.t; cast(sc); sc.A["frog"].update(x=CAKEX + 230)
    n = 0 if u < 3.6 else min(4, int((u - 3.6) / 2.2) + 1)
    cake_on_counter(sc, 5, star_top=True, writing="PAPA"[:n] if n else None)
    sc.A["star"]["hide"] = True
    if u < 3.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Let's spell PAPA! P - A - P - A", u - 0.6, 95, size=60))
    if 3.6 <= u < 12.4:
        letter = "PAPA"[n - 1]; sc.word(letter, 1300, 300, 220, B.RAINBOW[(n * 2) % 6], (u - 3.6) % 2.2)
        sc.A["kid"].update(arm=130 + 20 * math.sin(u * 6))
    if u >= 12.4: sc.word("P-A-P-A! PAPA!", 1300, 300, 120, (232, 52, 52), u - 12.4); sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_try6(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 6, "TRY #6: BALLOONS!"); M = sc.A["maple"]
    cake_on_counter(sc, 5, star_top=True, writing="PAPA"); sc.A["star"]["hide"] = True; sc.A["frog"].update(x=CAKEX + 230)
    hy = S.maple_head_y(MS, FL)
    if u < 6.0:
        r = 40 + 26 * (u - 1.4) if u > 1.4 else 40
        M.update(arm=-30, arm_l=30, puff=None) ; M.pop("puff")
        sc.over.append(lambda img, d: balloon(d, MX - 30, hy - 60 - r, r, (232, 52, 52), t))
        if u > 3.0: sc.word("BIGGER...", 1250, 300, 100, (232, 52, 52), u - 3.0)
        if u > 4.6: sc.A["kid"].update(arm=-10, arm_l=10, brows=1)
    if 6.0 <= u < 6.6:
        sc.word("POP!", MX - 30, hy - 260, 200, (232, 52, 52), u - 6.0); sc.shake = 24
        sc.over.append(lambda img, d: K.confetti(d, MX - 30, hy - 200, u - 6.0, 30, seed=3, spread=0.8))
    freeze(sc, 6.6, 11.0)
    if u > 11.4:
        sc.word("Phew!", 1300, 470, 120, (60, 185, 80), u - 11.4) if u < 14 else None
        def bal(img, d):
            for k, col in enumerate([(232, 52, 52), (45, 110, 230), (255, 215, 60), (60, 185, 80), (150, 72, 205)]):
                balloon(d, 820 + k * 210, 220 + 30 * math.sin(t * 1.5 + k), 60, col, t)
        sc.under.append(bal)
        M.update(laugh=u > 15, arm=150)

@v
def V_sleepwalk(sc):
    u, t = sc.u, sc.t; cast(sc, papa=False)
    cake_on_counter(sc, 5, star_top=u < 4.0 or u > 27, writing="PAPA"); sc.A["star"]["hide"] = True
    sc.under.append(lambda img, d: [balloon(d, 820 + k * 210, 220 + 30 * math.sin(t * 1.5 + k), 60, col, t) for k, col in enumerate([(232, 52, 52), (45, 110, 230), (255, 215, 60), (60, 185, 80), (150, 72, 205)])])
    tp = (1880 - 230, CTOP - 10)
    lid = 0.0
    # Papa: gets up at 1, walks to the kitchen 5-12, cookie 13-18, back 18-26, lies down 26.5
    if u < 1.0 or u >= 26.5:
        sleeping_papa(sc, 0.0)
    else:
        if u < 2.0: x = 340; feet = FL
        elif u < 12.0: x = 340 + (1480 - 340) * clamp((u - 5.0) / 7.0)
        elif u < 18.5: x = 1480
        else: x = 1480 - (1480 - 340) * clamp((u - 18.5) / 7.5)
        bob = abs(math.sin(u * 3.5)) * 14 if (5 < u < 12 or 18.5 < u < 26) else 0
        sc.actor("papa", "papa", x, FL - bob, 0.74, z=1, blink=True, arm=95 if not (13 < u < 18.5) else 150, arm_l=-95, mirror=u > 18.5)
        if 13 < u < 18.5:
            hx, hy = hand(sc.A["papa"]); sc.over.append(lambda img, d: cookie(d, hx, hy - 30, (u - 15.5) if u > 15.5 else 0))
        sc.over.append(lambda img, d: S.zzz(d, x + 80, B.head_y(0.74, FL) - 220, t))
    # hiding
    hide = 3.6 < u < 28.0
    if hide:
        k = clamp((u - 3.6) / 0.8)
        sc.A["kid"].update(x=BX + (CAKEX - 200 - BX) * ease(k), feet=FL, arm=-20, arm_l=40, z=0)
        sc.A["kid"]["hide"] = k >= 1 and not (10 < u < 11.5)
        if k >= 1: sc.under.append(lambda img, d: kid_peek(img, CAKEX - 200, u))
        sc.A["maple"].update(x=MX + (900 - MX) * ease(k), speed=1.0 if k < 1 else 0, mirror=False)
        if k >= 1:
            sc.A["maple"]["hide"] = True
            cup = (u > 21 and u < 22.5); sc.over.append(lambda img, d: cupboard(d, cup))
        sc.A["frog"].update(x=FX + (tp[0] - FX) * k, feet=CTOP - 10 - 200 * math.sin(math.pi * k))
        if k >= 1:
            sc.A["frog"]["hide"] = not (8.6 < u < 11.0)
            if 8.6 < u < 11.0: sc.A["frog"].update(x=tp[0], feet=CTOP - 150 - 40 * clamp((u - 8.6) / 0.3))
            lid = 0.8 if 8.6 < u < 11.0 else 0.0
        sc.under.append(lambda img, d: teapot(d, tp[0], tp[1] + 20, lid))
        if 7.6 < u < 12.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy hiding?", u - 7.6, 95, size=60))
        if 9.0 < u < 11.0: sc.ui.append(lambda img, d: S.arrow(d, tp[0] - 330, tp[1] - 330, tp[0] - 90, tp[1] - 140))
    else:
        sc.under.append(lambda img, d: teapot(d, tp[0], tp[1] + 20, 0.0))
    if u < 3.6 and u > 1.0:
        for nm in ("kid", "maple"): sc.A[nm].update(brows=1, mouth=0.6) if nm == "kid" else sc.A[nm].update(shock=True)
        sc.word("SLEEPWALKING?!", 1300, 470, 110, (150, 72, 205), u - 1.2)
    if u >= 28.0:
        for nm in ("kid", "maple", "frog"): sc.A[nm]["hide"] = False
        sc.A["kid"].update(x=BX); sc.A["maple"].update(x=MX, laugh=True); sc.A["frog"].update(x=FX)
        sc.word("PHEW!", 1300, 470, 130, (60, 185, 80), u - 28.0)

def cookie(d, x, y, bite):
    d.ellipse([x - 40, y - 40, x + 40, y + 40], fill=(215, 160, 90), outline=OUTL, width=4)
    for (dx, dy) in [(-15, -10), (12, 8), (-5, 18), (18, -16)]: d.ellipse([x + dx - 6, y + dy - 6, x + dx + 6, y + dy + 6], fill=(110, 70, 40))
    for k in range(min(3, int(bite / 0.8))): d.ellipse([x + 20 + k * 8 - 22, y - 40 + k * 20 - 22, x + 20 + k * 8 + 22, y - 40 + k * 20 + 22], fill=(205, 235, 225))

def kid_peek(img, x, u):
    L = B.char_layer("kid", KS, look=(30, 0), brows=1, eyes="normal"); crop = L.crop((0, 0, L.width, int(L.height * 0.5)))
    y = CTOP - 220 - crop.height * 0.55 + 20 * math.sin(u * 2)
    img.paste(crop, (int(x - L.width / 2), int(y)), crop)

def cupboard(d, peek):
    d.rectangle([790, 160, 975, 370], fill=(240, 200, 150), outline=OUTL, width=5)
    if peek:
        d.rectangle([975 - 40, 160, 975, 370], fill=(40, 30, 50)); d.ellipse([940, 240, 962, 262], fill=(255, 255, 255)); d.ellipse([948, 246, 958, 256], fill=OUTL)

@v
def V_song2(sc):
    t = sc.t; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    cake_on_counter(sc, 5, star_top=True, writing="PAPA"); sc.A["star"]["hide"] = True
    L = K.line_at(L2, t)
    sc.under.append(lambda img, d: [balloon(d, 820 + k * 210, 220 + 30 * math.sin(t * 1.5 + k), 60, col, t) for k, col in enumerate([(232, 52, 52), (45, 110, 230), (255, 215, 60), (60, 185, 80), (150, 72, 205)])])
    n = clamp((t - L2[0]["t0"]) / (L2[-1]["t1"] - L2[0]["t0"]))
    word = "HAPPY BIRTHDAY PAPA!"; m = int(len(word) * min(1, n * 2.2))
    sc.under.append(lambda img, d: banner_letters(d, word[:m], t))
    for nm, off in (("kid", 0), ("maple", 1.5)):
        sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi / 2 + off)) * 20, arm=140 + 20 * math.sin(ph * math.pi / 2), tilt=5 * math.sin(ph * math.pi / 2 + off))
    sc.A["frog"].update(x=CAKEX + 230, feet=CTOP - 10 - abs(math.sin(ph * math.pi / 2)) * 50)
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SING SOFTLY...", sc.u + 0.5, (150, 72, 205), y=420))

def banner_letters(d, txt, t):
    x0 = 790
    for i, ch in enumerate(txt):
        x = x0 + i * 56; y = 90 + 14 * math.sin(i * 0.5)
        if ch == " ": continue
        d.polygon([(x - 26, y - 34), (x + 26, y - 34), (x, y + 40)], fill=B.RAINBOW[i % 6], outline=OUTL)
        d.text((x, y - 10), ch, font=B.font(34), fill=(255, 255, 255), anchor="mm", stroke_width=2, stroke_fill=OUTL)
    if txt: d.line([(x0 - 30, 56), (x0 + len(txt) * 56, 56)], fill=OUTL, width=4)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; cast(sc); sc.A["star"]["hide"] = True
    sc.under.append(lambda img, d: banner_letters(d, "HAPPY BIRTHDAY PAPA!", t))
    # cart path: 0-3 Barsy pushes; 3-27 runs around the kitchen; 27-36 rolls toward the couch
    if u < 3.0: cx = CAKEX - 20 + 60 * u; wob = 0
    elif u < 27.0:
        q = (u - 3.0); cx = 1250 + 450 * math.sin(q * 0.55) * (1 if q < 12 else 1.1); wob = 10 * math.sin(u * 9)
    else: cx = 1250 + 450 * math.sin(24 * 0.55) * 1.1 - (1250 + 450 * math.sin(24 * 0.55) * 1.1 - 820) * clamp((u - 27.0) / 7.0); wob = 12 * math.sin(u * 11)
    vx = math.cos((u - 3.0) * 0.55) if 3 < u < 27 else -1
    def cartf(img, d):
        top = cart(d, cx, FL, 0, t, u * (2 if u > 3 else 0.4))
        c = Image.new("RGBA", (420, 400), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
        cake(cd, 210, 380, 0.65, 3, candles=5, lit=False, t=t, star_top=True); cd.text((210, 340), "PAPA", font=B.font(30), fill=(232, 52, 52), anchor="mm")
        c = c.rotate(wob, resample=Image.BICUBIC, center=(210, 380)); img.paste(c, (int(cx - 210), int(top - 380)), c)
    sc.over.append(cartf)
    if u < 3.0: sc.A["kid"].update(x=cx - 230, arm=100, arm_l=-90)
    else:
        sc.A["kid"].update(x=cx - 330 * (1 if vx > 0 else -1), mirror=vx < 0, feet=FL - abs(math.sin(u * 10)) * 30, arm=120, arm_l=-120, mouth=0.6)
        if u < 5.0: sc.word("OH NO!", 1300, 300, 130, (232, 52, 52), u - 3.2)
    mxx = cx - 520 * (1 if vx > 0 else -1)
    if 14.6 < u < 17.2: sc.A["maple"].update(x=cx + 600 - 600 * (u - 14.6) / 2.6, speed=1.2, mirror=False)
    elif 17.2 <= u < 19.5:
        sc.A["maple"].update(x=cx + 60, rot=-90 if u < 18.6 else -90 + 90 * (u - 18.6) / 0.9, cy=FL - 100, shock=True); sc.word("SLIP!", 1300, 300, 140, (255, 140, 40), u - 17.2)
        sc.over.append(lambda img, d: splats(d, 9, 6, 1.0, (cx - 100, FL - 30, cx + 200, FL)))
    else: sc.A["maple"].update(x=mxx if u > 3 else MX, mirror=vx > 0, speed=0.9 if u > 3 else 0)
    if u > 3.0: sc.A["frog"].update(x=cx + 60 * math.sin(u * 3), feet=FL - 160 - 30 - abs(math.sin(u * 7)) * 90 if u < 22 else FL - 160 - 260, z=5)
    if 21.6 < u < 23.0: sc.word("HOP ON, FROGGY!", 1300, 300, 110, (60, 185, 80), u - 21.6)
    if 27 < u: sc.word("STOP THAT CAKE!", W / 2 + 200, 300, 120, (232, 52, 52), u - 27.4); sleeping_papa(sc, 0.0)
    sc.chase_cx = cx

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); sc.A["star"]["hide"] = True
    sc.under.append(lambda img, d: banner_letters(d, "HAPPY BIRTHDAY PAPA!", t))
    sc.under.append(lambda img, d: cart(d, 820, FL, 0, t, 0))
    # cake flies from the cart (820) up and down onto Papa's hand
    if u < 2.6:
        k = clamp((u - 0.3) / 2.2); kx = 820 + (PHX + 120 - 820) * k; ky = FL - 160 - 520 * math.sin(math.pi * k) + (PHY - 160 - FL + 160) * k
        sleeping_papa(sc, 0.0)
        sc.over.append(lambda img, d: flying_cake(img, kx, ky, k * 360 * 0.4))
        for nm in ("kid", "maple"): sc.A[nm].update(brows=1, mouth=0.8, arm=160, arm_l=-160) if nm == "kid" else sc.A[nm].update(shock=True, arm=160)
        if u > 0.6: sc.word("NOOO!", 1300, 300, 140, (232, 52, 52), u - 0.6)
        sc.A["kid"].update(x=1000); sc.A["maple"].update(x=1300)
    else:
        sit = clamp((u - 2.6) / 0.6)
        sc.actor("papa", "papa", PHX + 140, FL - 30, 0.74, z=1, arm=165, arm_l=-30 if u < 12.6 else 165, laugh=u > 8.0 and u < 9.4, eyes="normal", brows=1 if u < 6 else 0, mouth=0.8 if 4.0 < u < 5.6 else None)
        if sc.A["papa"]["mouth"] is None: del sc.A["papa"]["mouth"]
        hx, hy = hand(sc.A["papa"])
        sc.over.append(lambda img, d: flying_cake(img, hx, hy - 10, 0))
        if u > 2.6 and u < 4.2: sc.word("CATCH!", 700, 300, 140, (60, 185, 80), u - 2.6)
        if 4.0 < u < 6.0: sc.word("SURPRISE?!", 700, 300, 130, (255, 140, 40), u - 4.0)
        sc.A["kid"].update(x=1000, laugh=u > 6.0, arm=160, arm_l=-160); sc.A["maple"].update(x=1300, laugh=u > 6.0, arm=160)
        if u > 6.0 and u < 9: sc.over.append(lambda img, d: K.confetti(d, 1100, 300, u - 6.0, 60, spread=1.6))
        if u > 13.0:
            sc.word("DOUBLE SURPRISE!", 1150, 300, 120, (150, 72, 205), u - 13.6)
            hk = clamp((u - 19.8) / 1.2)
            if u > 13.0: sc.over.append(lambda img, d: gift(d, 560, FL - 60, pop(u - 13.0, 0.3)))
        if u > 19.6: sc.A["maple"].update(speed=1.0 if u < 20.8 else 0, x=1300 if u > 20.8 else 1300 - 200 * math.sin((u - 19.6) * 9))

def flying_cake(img, x, y, rot):
    c = Image.new("RGBA", (420, 400), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cake(cd, 210, 380, 0.55, 3, candles=5, lit=False, star_top=True); c = c.rotate(rot, resample=Image.BICUBIC, center=(210, 380))
    img.paste(c, (int(x - 210), int(y - 380)), c)

def gift(d, x, y, s):
    if s <= 0.05: return
    d.rectangle([x - 90 * s, y - 150 * s, x + 90 * s, y], fill=(45, 110, 230), outline=OUTL, width=6)
    d.rectangle([x - 18 * s, y - 150 * s, x + 18 * s, y], fill=(255, 215, 60))
    for sx in (-1, 1): d.ellipse([x + sx * 45 * s - 40 * s, y - 200 * s, x + sx * 45 * s + 40 * s, y - 145 * s], fill=(255, 215, 60), outline=OUTL, width=5)

def hats(sc, k):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    return None

@v
def V_party(sc):
    u, t = sc.u, sc.t; cast(sc, papa=False); sc.A["star"]["hide"] = False
    b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; L = K.line_at(L3, t)
    sc.under.append(lambda img, d: banner_letters(d, "HAPPY BIRTHDAY PAPA!", t))
    sc.under.append(lambda img, d: [balloon(d, 820 + k * 210, 220 + 30 * math.sin(t * 1.5 + k), 60, col, t) for k, col in enumerate([(232, 52, 52), (45, 110, 230), (255, 215, 60), (60, 185, 80), (150, 72, 205)])])
    e = L3[-1]["t1"] - TL["party"]
    lit = u < e + 0.6
    cake_on_counter(sc, 5, lit=lit, star_top=False, writing="PAPA")
    sc.actor("papa", "papa", 560, FL, 0.74, z=1)
    for nm, off in (("papa", 0.0), ("kid", 1.0), ("maple", 2.0)):
        a = sc.A[nm]; a.update(feet=FL - abs(math.sin(ph * math.pi + off)) * 50, arm=150 + 20 * math.sin(ph * math.pi), arm_l=-150 - 20 * math.sin(ph * math.pi), laugh=True)
    sc.A["frog"].update(x=CAKEX + 230, feet=CTOP - 10 - abs(math.sin(ph * math.pi)) * 110, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(x=1150 + 300 * math.sin(t * 0.8), feet=300, rot=ph)
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PARTY TIME!", u + 0.4, (232, 52, 52), y=230))
    if e - 0.2 < u < e + 1.6:
        sc.A["papa"].update(x=CAKEX - 280, puff=True, feet=FL, arm=40, arm_l=-40, laugh=False); sc.word("Make a wish!", 1300, 470, 100, (150, 72, 205), u - e + 0.2)
        sc.over.append(lambda img, d: [d.line([(CAKEX - 180, B.head_y(0.74, FL) + 40 + k * 20), (CAKEX - 60, CTOP - 300 + k * 20)], fill=(200, 230, 255), width=8) for k in range(3)])
    if u > e + 1.6: sc.word("HOORAY!", 1300, 470, 140, (255, 140, 40), u - e - 1.6) if u < e + 5 else None
    if u > e + 1.6: sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (u - e - 1.6) % 2.5, 60, seed=int((u - e) / 2.5)))
    def ph_(img, d): party_hats(sc)
    sc.over.append(ph_)

def party_hats(sc):
    def f(img, d):
        for nm, col in (("papa", (232, 52, 52)), ("kid", (45, 110, 230)), ("maple", (60, 185, 80)), ("frog", (255, 140, 40))):
            a = sc.A.get(nm)
            if not a or a.get("hide") or a["kind"] == "custom": continue
            hx, hy = ST.head_top(a); s = a["s"] / 0.6 if a["kind"] != "frog" else 0.6
            party_hat(d, hx, hy + (60 if a["kind"] in ("papa", "kid") else 40) * a["s"] / 0.6, 0.7 * s, col)
    sc.late.append(f)

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, papa=False)
    sc.actor("papa", "papa", 560, FL, 0.74, z=1)
    cake_on_counter(sc, 5, lit=False, writing="PAPA")
    sc.under.append(lambda img, d: banner_letters(d, "HAPPY BIRTHDAY PAPA!", t))
    for nm in ("papa", "kid", "maple"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(x=CAKEX + 230, feet=CTOP - 10 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False; party_hats(sc)
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u, "Happy birthday, Papa!"))

# ---------------- frame ----------------
FLOOR_SH = (200, 145, 95)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.late = []
    V[beat](sc)
    if beat == "twist" and u > 19.8: party_hats(sc)
    img = room_bg(t); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted([a for a in sc.A.values() if a], key=lambda a: a.get("z", 0))
    for a in acts:
        if a["kind"] in ("kid", "maple") or (a["kind"] == "papa"): ST.shadow(d, a, FL + 4, FLOOR_SH)
    for a in acts: img = ST.draw_actor(img, a, t, MOUTH)
    d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.late: f(img, d); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in DLGT:
            if t0 <= t < t1 and b == beat:
                a = sc.A.get(who if who != "all" else "kid")
                if a is None or a.get("hide"): continue
                if a["kind"] == "custom": hx, hy = PHX, PHY - 170
                else: hx, hy = ST.head_top(a)
                hx, hy = cmap(hx, hy); ST.say(d, W, H, hx, hy, txt, t - t0, who, t1 - t)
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
        img = S.hook_cam(img, t, PHX + 120, PHY - 40, 1.9, 1.3, 0.8, (0.6,), 30)
        img = ST.hook_ui(img, t, "SPLAT!", (255, 180, 30))
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)


# ---------------- thumbnails: 3 ideas, keep the strongest ----------------
def _sticker_layer(img, L, x, feet, outline=14):
    from PIL import ImageFilter
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1)); Wt = Image.new("RGBA", L.size, (255, 255, 255, 0)); Wt.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(Wt, pos, Wt); img.paste(L, pos, L)

def thumb_a(path):
    """SPLAT! an egg lands on sleeping Papa's nose; Barsy (SHH!) and Maple freeze in panic; pink burst."""
    img = S.burst(W, H, (255, 170, 210), (240, 100, 170), 800, 520).convert("RGB"); d = ImageDraw.Draw(img)
    d.rounded_rectangle([60, 620, 1180, 1000], radius=60, fill=(232, 90, 110), outline=OUTL, width=10)
    d.rounded_rectangle([20, 480, 200, 1000], radius=50, fill=(232, 90, 110), outline=OUTL, width=10)
    L = B.char_layer("papa", 1.15, mirror=True, blink=True, mouth=0.35).rotate(90, expand=True)
    hx, hy = 560, 560; img.paste(L, (int(hx - 390 * 1.15), int(hy - L.height / 2)), L); d = ImageDraw.Draw(img)
    d.rounded_rectangle([420, 760, 1200, 900], radius=40, fill=(120, 170, 230), outline=OUTL, width=8)
    yolk(d, hx + 10, hy - 10, 1.6)
    for k in range(6):
        a = k * 1.05; d.ellipse([hx + 170 * math.cos(a) - 14, hy - 10 + 120 * math.sin(a) - 14, hx + 170 * math.cos(a) + 14, hy - 10 + 120 * math.sin(a) + 14], fill=(255, 210, 60), outline=OUTL, width=3)
    for k, z in enumerate("Zzz"): B.big_text(d, (330 - k * 50, 300 - k * 70), z, 70 - k * 12, (80, 110, 230))
    S.sticker(img, "kid", 0.95, 1420, 1220, 14, arm=-62, arm_l=62, left_front=True, brows=1, look=(-26, 0), mouth=0.2)
    S.maple_sticker(img, 0.9, 1760, 1240, 14, mouth=1.0, shock=True, arm=160, arm_l=-160, look=(-24, 0)); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SHH!", "DON'T WAKE PAPA!"], 1290, 40, [170, 92], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 560, 230, "SPLAT!", (255, 160, 30), 1.35)
    return S.thumb_save(img, path)

def thumb_b(path):
    """the cake POOFS out of the oven, GIANT, pink frosting; Barsy + Maple blown back; yellow burst."""
    img = S.burst(W, H, (255, 225, 90), (255, 170, 40), 1250, 560).convert("RGB"); d = ImageDraw.Draw(img)
    d.rounded_rectangle([1060, 900, 1500, 1120], radius=20, fill=(90, 90, 105), outline=OUTL, width=10)
    cake(d, 1280, 1000, 1.0, giant=1.0)
    for c in range(5):
        cx = 1130 + c * 75; top = 265 + abs(c - 2) * 22
        d.rectangle([cx - 14, top - 110, cx + 14, top], fill=B.RAINBOW[c % 6], outline=OUTL, width=5)
        d.ellipse([cx - 18, top - 175, cx + 18, top - 115], fill=(255, 200, 40), outline=(240, 120, 30), width=5)
    S.sticker(img, "kid", 1.1, 340, 1300, 14, arm=165, arm_l=-165, mouth=1.0, brows=1, mirror=True, look=(24, -10), tilt=10)
    S.maple_sticker(img, 0.85, 720, 1250, 14, mirror=True, mouth=1.0, shock=True, arm=160, arm_l=-160); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["CAKE", "TOO BIG!"], 430, 40, [150, 150], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1700, 120, "BOING!", (255, 140, 40), 1.3)
    return S.thumb_save(img, path)

def thumb_c(path):
    """Papa wide awake holding the surprise cake: SURPRISE?! Barsy + Maple caught; party burst."""
    img = S.burst(W, H, (190, 140, 255), (130, 80, 220), 1000, 500).convert("RGB"); d = ImageDraw.Draw(img)
    for k, col in enumerate([(232, 52, 52), (45, 110, 230), (255, 215, 60), (60, 185, 80), (255, 140, 40)]): balloon(d, 120 + k * 420 if k < 2 else 1240 + (k - 2) * 230, 170 + 40 * (k % 2), 70, col)
    S.sticker(img, "papa", 1.25, 1000, 1400, 16, arm=150, arm_l=-150, mouth=1.0, brows=1, look=(0, 10)); d = ImageDraw.Draw(img)
    cake(d, 1000, 1080, 1.1, 3, candles=5, t=0.3)
    S.sticker(img, "kid", 0.8, 280, 1230, 14, arm=165, arm_l=-165, mouth=1.0, brows=1, mirror=True)
    S.maple_sticker(img, 0.8, 1680, 1240, 14, mouth=1.0, shock=True, arm=160, arm_l=-160); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SURPRISE?!"], 960, 30, [170], [(255, 255, 255)])
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_b(path)          # B kept: the GIANT cake bursting out of the oven reads best at 320x180

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1)); print(TL.table())
    K.main(sys.modules[__name__], "papas_surprise_cake", (W, H))
