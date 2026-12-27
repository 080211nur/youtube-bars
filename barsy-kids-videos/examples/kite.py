"""Papa's Runaway Kite! (Meet Maple the Fox) — 16:9 STORY cartoon, ~8.3 min. Debut of MAPLE THE FOX (new friend 2026-12-10).
Story: Barsy gets a new kite -> Papa: "Easy, I'm a kite expert!" -> SONG 1 "Up, Up, Little Kite" (original) ->
TRY 1 run (trips over Froggy, BONK) -> TRY 2 throw (kite lands on his face, walks into the tree) -> TRY 3 spin (string wraps him,
DIZZY) -> sub BONK -> FROGGY'S TURN (kite lifts Froggy, drops him in the picnic basket, the basket hops) -> call & response
"Say WHOOSH!" -> TRY 4 the tree (kite stuck, Papa hangs upside down, falls into a leaf pile) -> TRY 5 Little Star's sparkle
breeze (kite dives into the pond, Papa SPLASH) -> sad -> WHO'S THAT?! (orange blur, guess the shadow, MAPLE!) -> race
Froggy vs Maple -> SONG 2 "Zoom Zoom Maple" (original, run in place / spin / jump) -> the kite flies! -> TWIST: a gust lifts
PAPA into the sky -> CHASE over the town (bird on his head, shoe drops on Froggy, cloud beard) -> QUIZ "Where will Papa land?"
-> picnic-blanket trampoline BOING BOING BOING -> DANCE PARTY (reprise) -> subscribe outro.
Hook (first 5 s): close-up of Papa lifted into the sky "PAPA CAN FLY?!" -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
FL = 940
PX, PS = 1180, 0.74
BX, KS = 760, 0.62
MX, MS = 1480, 0.53
FX, FS = 610, 0.5
TX = 1700                 # tree trunk centre
POND = (40, 690, 600, 820)
BASKX = 470

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Up, up, lit ~tle kite, dance a ~cross the sky!", "C5 E5 G5 E5 C5 D5 E5 F5 E5 D5", "1 1 .5 .5 1 .5 .5 .5 .5 2"),
    mel("Wig ~gle your tail when the wind blows by!", "E5 F5 G5 A5 G5 E5 D5 C5 D5", ".5 .5 1 1 .5 .5 1 1 2"),
    mel("Zig and zag and loop the loop,", "A5 G5 A5 G5 E5 D5 C5", "1 .5 1 .5 1 1 3"),
    mel("Up, up, lit ~tle kite, WHOOSH!", "G4 C5 E5 D5 C5 G5", "1 1 .5 .5 1 4"),
    mel("Run, run, hold the string, hold it ve ~ry tight!", "C5 E5 G5 E5 C5 D5 E5 F5 E5 D5", "1 1 .5 .5 1 .5 .5 .5 .5 2"),
    mel("Up goes the kite like a bird in flight!", "E5 F5 G5 A5 G5 E5 D5 C5 D5", ".5 .5 1 1 .5 .5 1 1 2"),
    mel("Zig and zag and loop the loop,", "A5 G5 A5 G5 E5 D5 C5", "1 .5 1 .5 1 1 3"),
    mel("Up, up, lit ~tle kite, WHOOSH!", "G4 C5 E5 D5 C5 G5", "1 1 .5 .5 1 4"),
]
SONG2 = [
    mel("Zoom, zoom! Here comes Ma ~ple!", "G5 G5 E5 E5 D5 C5", "1 1 .5 .5 1 4"),
    mel("Fast as the wind and quick as can be!", "A5 G5 E5 G5 E5 D5 C5 D5 E5", ".5 .5 .5 1.5 .5 1 .5 1 2"),
    mel("Run on the spot with me!", "C5 D5 E5 G5 A5 G5", "1 1 1 1 1 3"),
    mel("Zoom, zoom, zoom, zoom, ZOOM!", "G5 G5 A5 A5 C6", "1 1 1 1 4"),
    mel("Zoom, zoom! Spin a ~round now!", "G5 G5 E5 E5 D5 C5", "1 1 .5 .5 1 4"),
    mel("Twist to the left and then jump up high!", "A5 G5 E5 G5 E5 D5 C5 D5 E5", ".5 .5 .5 1.5 .5 1 .5 1 2"),
    mel("Run on the spot with me!", "C5 D5 E5 G5 A5 G5", "1 1 1 1 1 3"),
    mel("Zoom, zoom, zoom, zoom, ZOOM!", "G5 G5 A5 A5 C6", "1 1 1 1 4"),
]
SONG3 = [   # reprise, same tune as song 1, dance-party words
    mel("Hey, hey, me and my bud ~dies, side by side!", "C5 E5 G5 E5 C5 D5 E5 F5 E5 D5", "1 1 .5 .5 1 .5 .5 .5 .5 2"),
    mel("Fly ~ing to ~geth ~er is the best ride!", "E5 F5 G5 A5 G5 E5 D5 C5 D5", ".5 .5 1 1 .5 .5 1 1 2"),
    mel("Jump and spin and clap your hands,", "A5 G5 A5 G5 E5 D5 C5", "1 .5 1 .5 1 1 3"),
    mel("Up, up, lit ~tle kite, WHOOSH!", "G4 C5 E5 D5 C5 G5", "1 1 .5 .5 1 4"),
    mel("Hey, hey, Ma ~ple, Bar ~sy, and Frog ~gy too!", "C5 E5 G5 E5 C5 D5 E5 F5 E5 D5", "1 1 .5 .5 1 .5 .5 .5 .5 2"),
    mel("Pa ~pa and Star and the sky so blue!", "E5 F5 G5 A5 G5 E5 D5 C5 D5", ".5 .5 1 1 .5 .5 1 1 2"),
    mel("Jump and spin and clap your hands,", "A5 G5 A5 G5 E5 D5 C5", "1 .5 1 .5 1 1 3"),
    mel("Up, up, lit ~tle kite, WHOOSH!", "G4 C5 E5 D5 C5 G5", "1 1 .5 .5 1 4"),
]
BPM1, BPM2, BPM3 = 120, 150, 128
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 10.5), ("sub", S.SUB_LEN), ("song1", slen(SONG1, BPM1) + 2.0),
         ("try1", 22.0), ("try2", 22.0), ("try3", 22.0), ("bonk", 3.4), ("froggy", 20.0), ("wind", 19.0),
         ("try4", 24.0), ("try5", 22.0), ("sad", 9.0), ("meet", 34.0), ("race", 22.0),
         ("song2", slen(SONG2, BPM2) + 2.5), ("fly", 18.0), ("twist", 18.0), ("chase", 48.0), ("quiz", 15.0),
         ("land", 24.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
HOOK_BEAT, HOOK_U = "twist", 3.6

DLG = [
    ("open", 1.4, "kid", "Look, Papa! My new kite!"), ("open", 4.4, "papa", "Easy! I'm a kite expert!"), ("open", 7.6, "frog", "Ribbit!"),
    ("try1", 0.6, "papa", "Watch this! Run, run, run!"), ("try1", 3.6, "kid", "Faster, Papa!"), ("try1", 10.5, "papa", "I'm okay!"),
    ("try1", 14.0, "kid", "Oh, Papa! Try again!"),
    ("try2", 0.6, "papa", "Then I'll THROW it up!"), ("try2", 6.0, "kid", "Papa, look out!"), ("try2", 12.6, "papa", "Who turned off the lights?"),
    ("try3", 0.6, "papa", "I'll make my own wind!"), ("try3", 11.8, "papa", "The sky is spinning!"), ("try3", 15.0, "kid", "Pull, Froggy, pull!"),
    ("froggy", 0.9, "frog", "Ribbit! My turn!"), ("froggy", 4.2, "frog", "Wheee!"), ("froggy", 11.4, "kid", "A hopping basket?!"),
    ("wind", 0.6, "kid", "We need more WIND!"), ("wind", 3.4, "star", "Can you help us blow?"),
    ("try4", 5.6, "papa", "Oh no! It's stuck!"), ("try4", 8.0, "papa", "Don't worry! I can climb!"), ("try4", 14.8, "kid", "Papa, hold on!"),
    ("try4", 19.8, "papa", "I'm a leaf monster!"),
    ("try5", 0.6, "star", "Let me help! Sparkle breeze!"), ("try5", 7.6, "kid", "It's flying!"), ("try5", 10.0, "papa", "I'll catch it!"),
    ("try5", 16.6, "papa", "Brrr! Wet kite!"),
    ("sad", 1.2, "kid", "My kite will never fly..."),
    ("meet", 1.8, "papa", "What was THAT?!"), ("meet", 6.4, "kid", "Is it a bird?"), ("meet", 8.4, "papa", "Is it a rocket?"),
    ("meet", 10.2, "frog", "Ribbit?"), ("meet", 13.2, "maple", "Hi! I'm Maple! ZOOM ZOOM!"), ("meet", 20.8, "kid", "Wow! You're SO fast!"),
    ("meet", 23.8, "maple", "I can help with your kite!"), ("meet", 27.2, "kid", "Yes, please!"), ("meet", 30.4, "maple", "But first... let's race!"),
    ("race", 0.4, "frog", "Ribbit! I'm fast too!"), ("race", 12.0, "papa", "It's a TIE!"), ("race", 15.4, "maple", "You jump SO high, Froggy!"),
    ("fly", 0.5, "maple", "Hold the string! ZOOM ZOOM!"), ("fly", 8.2, "kid", "It's flying! Hooray!"), ("fly", 11.0, "maple", "Your turn, Papa!"),
    ("fly", 13.6, "papa", "Look! I'm a kite expert!"),
    ("twist", 4.4, "kid", "PAPA!"), ("twist", 6.4, "papa", "Whoa! Whoa! Whoa!"), ("twist", 12.4, "maple", "Don't worry! Let's go!"),
    ("chase", 6.6, "papa", "Shoo, little bird!"), ("chase", 19.8, "kid", "Papa has a cloud beard!"), ("chase", 27.0, "maple", "So close!"),
    ("chase", 31.4, "star", "Hold on, Papa!"), ("chase", 38.0, "papa", "Where am I going?!"),
    ("land", 2.4, "papa", "Not the pond!"), ("land", 6.2, "papa", "Not the tree!"), ("land", 19.6, "papa", "Best... flight... EVER!"),
    ("land", 22.0, "maple", "Let's dance!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def wind(dur=2.0, amp=0.35, seed=5):
    rs = np.random.RandomState(seed); n = int(dur * K.SR); tt = np.arange(n) / K.SR
    nz = np.convolve(rs.randn(n), np.ones(40) / 40, mode="same") * 6
    return amp * nz * np.sin(np.pi * tt / dur) * (0.7 + 0.3 * np.sin(tt * 7))
def tweet(amp=0.18):
    out = []
    for k in range(3):
        tt = np.arange(int(0.09 * K.SR)) / K.SR; out.append(amp * np.sin(2 * np.pi * np.cumsum(2600 + 1400 * np.sin(tt * 60)) / K.SR) * np.sin(np.pi * tt / 0.09)); out.append(np.zeros(int(0.05 * K.SR)))
    return np.concatenate(out)
def crunch(amp=0.5, seed=8):
    rs = np.random.RandomState(seed); n = int(0.5 * K.SR); tt = np.arange(n) / K.SR
    return amp * rs.randn(n) * (rs.rand(n) > 0.6) * np.exp(-tt * 6)
def zoomv(): return K.word([(0, "u"), (1, "u")], [(0, 520), (1, 820)], 0.4, 0.45, 2)

def build_audio(path):
    mix = B.Mixer(TOTAL); T = TL.start
    # ---- hook: the climax (sub-mix so nothing leaks past 3.3 s) ----
    hm = B.Mixer(3.3); A["twist"](hm, -HOOK_U); ST.dialogue_audio(hm, TL, DLG, only="twist", shift=-TL["twist"] - HOOK_U)
    S.hit(hm, 0.0, 0.9); hm.add(0.0, wind(2.5, 0.5)); hm.add(0.3, whoa(), 1.0, mouth="papa")
    seg = hm.out[:int(3.3 * K.SR)].copy(); seg[-int(0.25 * K.SR):] *= np.linspace(1, 0, int(0.25 * K.SR)); mix.add(0.0, seg)
    for ch, e in hm.mouth.items():
        env = mix.mouth.setdefault(ch, np.zeros(int(TOTAL * 30) + 10)); env[:len(e)] = np.maximum(env[:len(e)], e[:len(env)])
    ST.hook_sfx(mix)
    for n in TL.names:
        if n != "hook" and n in A: A[n](mix, T[n])
    ST.dialogue_audio(mix, TL, [x for x in DLG])
    return mix.save(path)

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 10.5, "happy"); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    for k in range(4): mix.thud(T + 0.2 + k * 0.22, 0.15)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_song1(mix, T): ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "G", "F", "C"))
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 132); S.banner_sfx(mix, T + 3.0, 0.5)
    for k in range(14): mix.thud(T + 2.0 + k * 0.25, 0.18)
    mix.boing(T + 5.5, 0.5); mix.add(T + 5.6, whoa(), 0.9, mouth="papa"); mix.add(T + 5.7, S.whistle_slide(900, 300, 0.6))
    mix.thud(T + 6.9, 0.9); mix.kick(T + 6.9, 0.5); mix.add(T + 8.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(3): mix.tone(T + 7.4 + k * 0.18, 1800 - k * 300, 0.12, 0.07, "glock")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 126)
    mix.add(T + 1.6, S.whoosh(0.6, 0.4)); mix.add(T + 2.0, S.whistle_slide(500, 1500, 0.9)); mix.add(T + 4.0, S.whistle_slide(1500, 400, 0.9))
    mix.add(T + 4.95, S.splat(0.6)); mix.add(T + 5.1, whoa(4), 0.8, mouth="papa")
    for k in range(10): mix.thud(T + 6.0 + k * 0.42, 0.12)
    mix.thud(T + 10.2, 0.9); mix.boing(T + 10.25, 0.4); mix.add(T + 10.3, crunch(0.3)); mix.tone(T + 11.0, 900, 0.1, 0.2, "toy"); mix.pop(T + 11.0, 0.4)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 140)
    for k in range(12): mix.add(T + 2.0 + k * 0.42 * (1 - k * 0.04), S.whoosh(0.3, 0.25, seed=k))
    mix.add(T + 7.2, S.whistle_slide(400, 1200, 1.8, 0.15)); mix.thud(T + 9.6, 0.8); mix.add(T + 9.7, whoa(5), 0.8, mouth="papa")
    for k in range(4): mix.tone(T + 10.0 + k * 0.2, 1600 + 200 * (k % 2), 0.15, 0.06, "glock")
    for k in range(8): mix.add(T + 15.8 + k * 0.3, S.whoosh(0.25, 0.25, seed=30 + k))
    mix.add(T + 16.0, B.word_wee(), 0.8, mouth="papa"); mix.thud(T + 18.6, 0.6); mix.add(T + 19.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.35, 132); S.banner_sfx(mix, T + 3.0, 0.5)
    mix.add(T + 3.5, wind(3.0, 0.3)); mix.add(T + 4.0, S.whistle_slide(400, 1300, 3.0, 0.12)); mix.add(T + 8.5, S.whistle_slide(1400, 300, 1.0))
    mix.thud(T + 9.6, 0.7); mix.pop(T + 9.7, 0.5)
    for k in range(8): mix.boing(T + 10.2 + k * 0.45, 0.3)
    mix.pop(T + 14.0, 0.6); mix.add(T + 14.1, B.word_hey(), 0.9, mouth="frog"); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_wind(mix, T):
    ST.bed(mix, T, T + 19, "calm", 0.35, 96); mix.chime(T + 3.2, (783.99, 1046.5), 0.09)
    for k, st in enumerate((7.2, 10.6, 14.0)):
        for j in range(3): mix.tone(T + st - 2.4 + j * 0.8, NOTE[["C5", "D5", "E5"][j]], 0.3, 0.12, "glock")
        mix.add(T + st, wind(2.2, 0.55, seed=k)); mix.add(T + st, B.word_wow() if k == 2 else S.whoosh(0.8, 0.5, seed=k), 0.8, mouth="kid")
    mix.add(T + 16.4, B.word_yay(), 1.0, mouth="kid")
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 24, "happy", 0.35, 124); mix.add(T + 1.0, wind(3, 0.35)); mix.add(T + 1.0, S.whistle_slide(500, 1300, 3.0, 0.12))
    mix.thud(T + 4.6, 0.6); mix.add(T + 4.6, crunch(0.4))
    for k in range(8): mix.tone(T + 8.6 + k * 0.4, 300 + k * 60, 0.12, 0.08, "pluck")
    mix.add(T + 11.6, S.whistle_slide(300, 200, 0.6, 0.18)); mix.boing(T + 12.0, 0.4)
    mix.boing(T + 14.2, 0.5); mix.add(T + 14.3, S.whistle_slide(400, 1400, 0.5))
    mix.add(T + 16.2, crunch(0.6, 3)); mix.add(T + 16.3, whoa(6), 0.9, mouth="papa"); mix.add(T + 17.2, S.whistle_slide(1300, 300, 0.6)); mix.add(T + 17.8, crunch(0.9, 4)); mix.thud(T + 17.8, 0.8)
    mix.pop(T + 19.4, 0.5); mix.add(T + 21.5, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try5(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.35, 100)
    for k in range(10): mix.tone(T + 2.4 + k * 0.25, NOTE[["C6", "E6", "G5", "C6", "D6"][k % 5]], 0.3, 0.07, "bell")
    mix.add(T + 3.0, wind(4, 0.25)); mix.chime(T + 7.0, (1046.5, 1318.5, 1568.0), 0.09)
    mix.add(T + 9.0, S.whistle_slide(1300, 400, 1.2)); mix.add(T + 10.6, S.whoosh(0.6, 0.5)); mix.add(T + 11.6, S.splash(1.4, 0.9)); mix.add(T + 11.8, whoa(7), 0.8, mouth="papa")
    mix.add(T + 13.5, S.squeak(0.3)); mix.add(T + 18.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_meet(mix, T):
    mix.add(T + 0.2, S.whistle_slide(500, 2000, 0.45, 0.25)); mix.add(T + 0.25, S.whoosh(0.7, 0.6, seed=12)); mix.add(T + 0.9, whoa(8), 0.8, mouth="papa")
    ST.bed(mix, T + 2.6, T + 11.5, "sneaky", 0.5); S.zoom_sfx(mix, T + 3.0)
    mix.scratch(T + 11.3, 0.3); mix.add(T + 11.5, S.whistle_slide(400, 1800, 0.3)); mix.thud(T + 12.0, 0.5)
    mix.chime(T + 12.4, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12); mix.add(T + 12.6, B.word_wow(), 0.8, mouth="kid")
    ST.bed(mix, T + 12.4, T + 34, "happy", 0.38, 132)
    S.zoom_sfx(mix, T + 17.0); S.zoom_sfx(mix, T + 17.6); mix.thud(T + 19.6, 0.4)
@a
def A_race(mix, T):
    ST.bed(mix, T + 0.5, T + 3.6, "sneaky", 0.4, 140)
    for k in range(3): mix.tone(T + 1.4 + k * 0.7, 880, 0.2, 0.15, "toy")
    mix.tone(T + 3.5, 1760, 0.5, 0.18, "toy"); ST.bed(mix, T + 3.5, T + 22, "chase", 0.38)
    S.zoom_sfx(mix, T + 3.6)
    for k in range(6): mix.boing(T + 4.0 + k * 0.6, 0.25)
    S.zoom_sfx(mix, T + 7.4); mix.boing(T + 9.0, 0.5); mix.add(T + 9.1, S.whistle_slide(400, 1500, 0.8)); mix.thud(T + 10.8, 0.4)
    mix.chime(T + 11.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(T + 11.2, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 13.5, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["kid", "kid", "all", "all"] * 2, chords=("F", "C", "G", "C"))
    for L in L2:
        if L["li"] in (0, 4): S.zoom_sfx(mix, L["t0"] - 0.05, 0.15)
@a
def A_fly(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.38, 136); S.zoom_sfx(mix, T + 1.6); S.zoom_sfx(mix, T + 3.4); S.zoom_sfx(mix, T + 5.2)
    mix.add(T + 2.0, S.whistle_slide(400, 1600, 4.0, 0.1)); mix.chime(T + 7.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.11); mix.add(T + 7.8, B.word_yay(), 1.0, mouth="kid")
@a
def A_twist(mix, T):
    mix.scratch(T - 0.1, 0.3); mix.add(T, wind(6.0, 0.6, 9)); mix.add(T + 1.0, S.whistle_slide(300, 1200, 3.5, 0.16))
    mix.riser(T + 0.5, 2.0, 0.15); mix.add(T + 2.6, whoa(9), 1.0, mouth="papa"); mix.add(T + 3.0, S.whoosh(1.0, 0.5))
    ST.bed(mix, T + 6.0, T + 18, "chase", 0.35); mix.add(T + 9.0, S.whistle_slide(1200, 1800, 1.5, 0.1))
    S.zoom_sfx(mix, T + 14.2)
    for k in range(10): mix.thud(T + 14.0 + k * 0.2, 0.12)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    mix.add(T + 5.2, tweet()); mix.add(T + 6.0, tweet(0.14)); mix.add(T + 8.4, tweet())
    mix.add(T + 12.0, S.whistle_slide(1400, 400, 1.4)); mix.thud(T + 13.5, 0.6); mix.boing(T + 13.55, 0.4); mix.add(T + 13.8, B.word_hey(), 0.8, mouth="frog")
    mix.add(T + 18.0, wind(1.2, 0.4)); mix.poof(T + 18.6, 0.5); mix.add(T + 20.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    S.zoom_sfx(mix, T + 24.0); mix.boing(T + 26.0, 0.5); mix.add(T + 26.2, S.whistle_slide(1200, 500, 0.6))
    for k in range(10): mix.tone(T + 30.0 + k * 0.22, NOTE[["C6", "E6", "G6", "E6", "C6"][k % 5]], 0.2, 0.06, "bell")
    mix.riser(T + 44.0, 3.5, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + 24, "happy", 0.35, 132)
    mix.add(T + 1.0, S.whistle_slide(1200, 600, 1.5, 0.14)); mix.add(T + 4.6, wind(1.5, 0.4)); mix.add(T + 6.8, S.whistle_slide(1300, 500, 1.4, 0.14))
    for k, st in enumerate((10.0, 11.6, 13.0)): mix.boing(T + st, 0.6 - k * 0.1); mix.add(T + st, S.whistle_slide(400, 1100 - k * 150, 0.6, 0.16))
    mix.thud(T + 14.4, 0.5); mix.add(T + 16.4, S.whistle_slide(1400, 600, 0.6)); mix.pop(T + 17.0, 0.6)
    mix.chime(T + 15.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(T + 15.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("F", "G", "Em", "Am"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.zoom_sfx(mix, e + 3.0); mix.add(e + 5.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.zoom_sfx(mix, T + 9.0)

MOUTH = {}

# ---------------- props ----------------
def kite(d, x, y, s=1.0, rot=0.0, t=0.0, wet=False, torn=False, tail=True):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    top, rt, bot, lf, mid = R(0, -130), R(95, -25), R(0, 130), R(-95, -25), R(0, -25)
    if tail:
        pts = []
        for k in range(14):
            q = k / 13; px = 15 * math.sin(t * 5 + q * 6) * (0.4 + q) - 30 * q; py = 130 + 260 * q
            pts.append(R(px, py))
        d.line(pts, fill=OUTL, width=max(2, int(5 * s)))
        for k, q in enumerate((0.25, 0.5, 0.75, 1.0)):
            p = pts[int(q * 13)]; col = [(232, 52, 52), (45, 110, 230), (255, 215, 60), (60, 185, 80)][k]; r = 22 * s
            d.polygon([(p[0], p[1]), (p[0] - r, p[1] - r * 0.7), (p[0] - r, p[1] + r * 0.7)], fill=col, outline=OUTL)
            d.polygon([(p[0], p[1]), (p[0] + r, p[1] - r * 0.7), (p[0] + r, p[1] + r * 0.7)], fill=col, outline=OUTL)
    cols = [(232, 52, 52), (255, 210, 50), (232, 52, 52), (255, 210, 50)]
    if wet: cols = [(170, 90, 100), (190, 170, 110), (170, 90, 100), (190, 170, 110)]
    for (p, q), col in zip([(top, rt), (rt, bot), (bot, lf), (lf, top)], cols): d.polygon([mid, p, q], fill=col)
    d.line([top, rt, bot, lf, top], fill=OUTL, width=max(3, int(7 * s)), joint="curve")
    d.line([top, bot], fill=(150, 100, 60), width=max(2, int(5 * s))); d.line([lf, rt], fill=(150, 100, 60), width=max(2, int(5 * s)))
    B.star(d, mid[0], mid[1], 30 * s, (255, 255, 255))
    if torn:
        h = R(35, 45); d.polygon([h, R(55, 70), R(30, 90), R(15, 60)], fill=(140, 190, 240), outline=OUTL)

def string(d, p, q, sag=60):
    pts = []
    for k in range(13):
        u = k / 12; x = p[0] + (q[0] - p[0]) * u; y = p[1] + (q[1] - p[1]) * u + sag * math.sin(math.pi * u)
        pts.append((x, y))
    d.line(pts, fill=(250, 250, 250), width=4); d.line(pts, fill=OUTL, width=2)

def hand(a, left=False):
    """screen position of a papa/kid/maple hand from an actor dict."""
    if a["kind"] == "maple":
        ang = math.radians(a.get("arm_l" if left else "arm", -35 if left else 35)); sh = (225 if left else 415, 505)
        lx, ly = sh[0] + 115 * math.sin(ang), sh[1] + 115 * math.cos(ang)
        if a.get("mirror"): lx = 640 - lx
        return a["x"] - 320 * a["s"] + lx * a["s"], a["feet"] - 760 * a["s"] + ly * a["s"]
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]

def tree(d, t, shake=0.0, bend=0.0):
    x = TX; j = 8 * math.sin(t * 40) * shake
    d.polygon([(x - 55, FL - 10), (x - 40, 420), (x + 40, 420), (x + 60, FL - 10)], fill=(150, 100, 60), outline=OUTL)
    d.line([(x - 55, FL - 10), (x - 40, 420)], fill=OUTL, width=6); d.line([(x + 60, FL - 10), (x + 40, 420)], fill=OUTL, width=6)
    d.line([(x - 20, 520), (x - 220, 470 + bend)], fill=OUTL, width=34); d.line([(x - 20, 520), (x - 220, 470 + bend)], fill=(150, 100, 60), width=22)
    for (dx, dy, r) in [(-150, -40, 150), (120, -60, 170), (0, -170, 190), (-60, 40, 140), (110, 60, 130)]:
        d.ellipse([x + dx - r - 6 + j, 360 + dy - r - 6, x + dx + r + 6 + j, 360 + dy + r + 6], fill=OUTL)
    for (dx, dy, r), col in zip([(-150, -40, 150), (120, -60, 170), (0, -170, 190), (-60, 40, 140), (110, 60, 130)], [(80, 170, 70), (70, 160, 65), (95, 185, 80), (85, 175, 75), (75, 165, 70)]):
        d.ellipse([x + dx - r + j, 360 + dy - r, x + dx + r + j, 360 + dy + r], fill=col)
    for (dx, dy) in [(-170, -60), (90, -120), (30, -230), (140, 30), (-60, 40)]:
        d.ellipse([x + dx - 16 + j, 360 + dy - 16, x + dx + 16 + j, 360 + dy + 16], fill=(232, 52, 52), outline=OUTL, width=3)

def leaf(d, x, y, r, rot, col=(240, 150, 40)):
    c, s_ = math.cos(rot), math.sin(rot)
    pts = [(x + c * r, y + s_ * r), (x - s_ * r * 0.45, y + c * r * 0.45), (x - c * r, y - s_ * r), (x + s_ * r * 0.45, y - c * r * 0.45)]
    d.polygon(pts, fill=col, outline=OUTL)

def leaves_fly(d, t, k=1.0, seed=3, n=26, y0=200, y1=900, dirx=1):
    rnd = random.Random(seed)
    for i in range(n):
        sp = rnd.uniform(600, 1100); ph = rnd.random(); y = rnd.uniform(y0, y1) + 40 * math.sin(t * 3 + i)
        x = ((t * sp / 2400 + ph) % 1) * 2400 - 240; x = x if dirx > 0 else W - x
        if rnd.random() < k: leaf(d, x, y, rnd.uniform(14, 24), t * 5 + i, [(240, 150, 40), (232, 80, 40), (250, 200, 50), (110, 180, 70)][i % 4])

def leaf_pile(d, x, y, k=1.0, burst=-1.0):
    rnd = random.Random(11)
    for i in range(60):
        px = x + rnd.uniform(-200, 200) * k; py = y - abs(rnd.gauss(0, 50)) * k - 10
        if burst >= 0:
            a = rnd.uniform(-math.pi, 0); v = rnd.uniform(300, 900); px += math.cos(a) * v * burst; py += math.sin(a) * v * burst + 900 * burst * burst
        leaf(d, px, py, rnd.uniform(16, 26), rnd.uniform(0, 6.28), [(240, 150, 40), (232, 80, 40), (250, 200, 50)][i % 3])

def basket(d, x, y, lid=0.0, s=1.0):
    d.rounded_rectangle([x - 110 * s, y - 120 * s, x + 110 * s, y], radius=int(20 * s), fill=(200, 140, 70), outline=OUTL, width=6)
    for k in range(1, 4): d.line([(x - 110 * s, y - 120 * s + k * 30 * s), (x + 110 * s, y - 120 * s + k * 30 * s)], fill=(160, 100, 50), width=4)
    d.arc([x - 80 * s, y - 230 * s, x + 80 * s, y - 70 * s], 180, 360, fill=OUTL, width=int(16 * s)); d.arc([x - 80 * s, y - 230 * s, x + 80 * s, y - 70 * s], 180, 360, fill=(170, 110, 50), width=int(9 * s))
    ly = y - 120 * s - lid * 60 * s
    d.rounded_rectangle([x - 120 * s, ly - 26 * s, x + 120 * s, ly], radius=int(12 * s), fill=(232, 52, 52), outline=OUTL, width=5)

def blanket(d, x0, x1, y, h=70, sag=0.0, held=False):
    if held:   # stretched trampoline held at the corners
        pts = [(x0, y), ((x0 + x1) / 2, y + sag * 1.2), (x1, y), (x1 + 40, y + h), ((x0 + x1) / 2, y + h + sag * 1.4), (x0 - 40, y + h)]
        d.polygon(pts, fill=(232, 52, 52)); 
        for k in range(1, 6):
            xa = x0 + (x1 - x0) * k / 6; xb = x0 - 40 + (x1 - x0 + 80) * k / 6; sg = sag * (1.2 - abs(k - 3) * 0.3)
            d.line([(xa, y + sg), (xb, y + h + sg)], fill=(255, 255, 255), width=12)
        for k in (1, 2): yy = y + h * k / 3; d.line([(x0 - 13 * k, yy + sag * 1.3), (x1 + 13 * k, yy + sag * 1.3)], fill=(255, 255, 255), width=12)
        d.line(pts + pts[:1], fill=OUTL, width=6)
        return
    d.polygon([(x0 + 40, y - h), (x1 - 40, y - h), (x1, y), (x0, y)], fill=(232, 52, 52), outline=OUTL)
    for k in range(1, 6):
        xx0 = x0 + 40 + (x1 - x0 - 80) * k / 6; xx1 = x0 + (x1 - x0) * k / 6; d.line([(xx0, y - h), (xx1, y)], fill=(255, 255, 255), width=10)
    d.line([(x0 + 20, y - h / 2), (x1 - 20, y - h / 2)], fill=(255, 255, 255), width=10)
    d.line([(x0 + 40, y - h), (x1 - 40, y - h), (x1, y), (x0, y), (x0 + 40, y - h)], fill=OUTL, width=5)

def finish_ribbon(d, x, y0, y1, broken=0.0):
    d.line([(x, y0), (x, y1)], fill=OUTL, width=14); d.line([(x, y0), (x, y1)], fill=(232, 52, 52), width=8)
    for k in range(6): d.rectangle([x - 14, y0 + k * (y1 - y0) / 6, x + 14, y0 + (k + 0.5) * (y1 - y0) / 6], fill=(255, 255, 255) if k % 2 else OUTL)

def bird(d, x, y, t, s=1.0, col=(80, 150, 230)):
    w = 30 * math.sin(t * 14) * s
    d.ellipse([x - 30 * s, y - 20 * s, x + 30 * s, y + 20 * s], fill=col, outline=OUTL, width=4)
    d.polygon([(x - 5, y), (x - 40 * s, y - 20 * s - w), (x + 10 * s, y - 10 * s)], fill=col, outline=OUTL)
    d.ellipse([x + 18 * s, y - 34 * s, x + 50 * s, y - 2 * s], fill=col, outline=OUTL, width=4)
    d.polygon([(x + 48 * s, y - 20 * s), (x + 66 * s, y - 14 * s), (x + 48 * s, y - 8 * s)], fill=(255, 180, 40), outline=OUTL)
    d.ellipse([x + 32 * s, y - 26 * s, x + 40 * s, y - 18 * s], fill=OUTL)

def shoe(d, x, y, s=1.0, rot=0.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    P = [R(-50, -40), R(-10, -40), R(10, -10), R(60, 0), R(60, 20), R(-50, 20)]
    d.polygon(P, fill=(70, 90, 160), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(3, int(5 * s)))
    d.line([R(-50, 14), R(60, 14)], fill=(255, 255, 255), width=max(3, int(8 * s)))

def house(d, x, base, col, roof, s=1.0):
    d.rectangle([x - 110 * s, base - 150 * s, x + 110 * s, base], fill=col, outline=OUTL, width=5)
    d.polygon([(x - 135 * s, base - 150 * s), (x, base - 250 * s), (x + 135 * s, base - 150 * s)], fill=roof, outline=OUTL)
    d.rectangle([x - 25 * s, base - 80 * s, x + 25 * s, base], fill=(150, 100, 60), outline=OUTL, width=4)
    for sx in (-1, 1): d.rectangle([x + sx * 70 * s - 22 * s, base - 125 * s, x + sx * 70 * s + 22 * s, base - 85 * s], fill=(180, 220, 255), outline=OUTL, width=4)

# ---------------- backgrounds ----------------
def make_park():
    img = B.gradient(W, H, (120, 195, 255), (205, 235, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    for (cx, r, col) in [(250, 420, (150, 205, 120)), (900, 520, (135, 195, 110)), (1500, 460, (150, 205, 120))]:
        d.ellipse([cx - r * 1.6, 620 - r * 0.45, cx + r * 1.6, 620 + r * 0.45], fill=col, outline=OUTL, width=5)
    d.rectangle([0, 640, W, H], fill=(110, 190, 90))
    d.line([(0, 640), (W, 640)], fill=OUTL, width=5)
    # picket fence far back
    for x in range(20, W, 46):
        d.polygon([(x, 600), (x + 14, 585), (x + 28, 600), (x + 28, 660), (x, 660)], fill=(255, 255, 255), outline=OUTL)
    d.rectangle([0, 615, W, 625], fill=(255, 255, 255), outline=OUTL, width=3); d.rectangle([0, 640, W, 650], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, 660, W, H], fill=(110, 190, 90))
    # pond
    d.ellipse([POND[0] - 8, POND[1] - 8, POND[2] + 8, POND[3] + 8], fill=OUTL); d.ellipse(POND, fill=(90, 170, 240))
    d.ellipse([POND[0] + 80, POND[1] + 25, POND[0] + 260, POND[1] + 50], fill=(170, 215, 255))
    for x in (POND[0] + 30, POND[2] - 50):
        for k in range(3): d.line([(x + k * 14, POND[1] + 40), (x + k * 14 - 6, POND[1] - 40 - k * 10)], fill=(70, 140, 60), width=8)
    K.flowers(d, W, 700, 1060, seed=9, n=26)
    K.grass(d, W, 1060, 0.0, (90, 170, 70), n=90)
    return img
PARK = make_park()

def park_bg(t, cloud_x=0.0):
    img = PARK.copy(); d = ImageDraw.Draw(img)
    K.sun(d, 200, 150, 70, t, True)
    for k, (x0, y, s) in enumerate([(500, 140, 0.8), (1100, 90, 1.0), (1500, 220, 0.6), (-200, 260, 0.7)]):
        x = (x0 + t * (12 + 6 * k) + cloud_x) % 2400 - 250; K.cloud(d, x, y, s)
    return img

def make_sky_strip():
    """long ground strip for the chase (tiles horizontally, period 3840)."""
    img = Image.new("RGBA", (3840, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rectangle([0, 120, 3840, 260], fill=(110, 190, 90)); d.line([(0, 120), (3840, 120)], fill=OUTL, width=5)
    for k, x in enumerate(range(150, 3840, 480)):
        if k % 3 == 1:
            d.ellipse([x - 90, -60, x + 90, 110], fill=(80, 170, 70), outline=OUTL, width=5); d.rectangle([x - 18, 80, x + 18, 125], fill=(150, 100, 60), outline=OUTL, width=4)
        else: house(d, x, 125, [(255, 230, 160), (200, 225, 255), (255, 200, 210), (220, 245, 200)][k % 4], [(232, 52, 52), (45, 110, 230), (150, 75, 200), (250, 140, 30)][k % 4], 0.62)
        for j in range(5): d.rectangle([x + 120 + j * 26, 95, x + 132 + j * 26, 125], fill=(255, 255, 255), outline=OUTL, width=2)
    return img
STRIP = make_sky_strip()

def sky_bg(t, scroll):
    img = B.gradient(W, H, (100, 180, 255), (200, 235, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    for k in range(7):
        x = (k * 420 - scroll * (0.35 + 0.1 * (k % 3))) % 2700 - 300; K.cloud(d, x, 120 + (k * 137) % 520, 0.6 + 0.2 * (k % 3))
    off = int(scroll) % 3840
    img.paste(STRIP, (-off, H - 260), STRIP); img.paste(STRIP, (3840 - off, H - 260), STRIP)
    return img

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, maple=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(-10, 4))
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 980 + 30 * math.sin(t * 0.9), 260 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if maple: sc.actor("maple", "maple", MX, FL, MS, z=2, arm=35 + 8 * br, t=t)

def held_kite(sc, who="kid", up=1.0, rot=None):
    a = sc.A[who]; hx, hy = hand(a)
    sc.over.append(lambda img, d: kite(d, hx, hy - 120 * up, 0.8, 0 if rot is None else rot, sc.t, tail=True))

V = {}
def v(f): V[f.__name__[2:]] = f; return f

@v
def V_open(sc):
    u = sc.u; cast(sc)
    k = clamp(u / 1.6); x = -200 + (BX + 200) * ease(k)
    sc.A["kid"].update(x=x, arm=160, feet=FL - (abs(math.sin(u * 9)) * 40 if k < 1 else 0), laugh=u > 9)
    held_kite(sc, "kid", 1.0, 10 * math.sin(u * 3))
    if u > 4.2: sc.A["papa"].update(arm=150, look=(0, -6))
    if u > 6.0: sc.A["papa"].update(arm=40)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 95, "Papa's Runaway Kite!", 118, pop(u - 0.3, 0.4) * (1 - clamp((u - 9.8) / 0.5))))

@v
def V_sub(sc):
    cast(sc); held_kite(sc, "kid", 1.0, 0)
    sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b
    sw = math.sin(ph * math.pi / 2)
    sc.A["kid"].update(arm=160, tilt=8 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 30)
    sc.A["papa"].update(arm=150 + 15 * sw, arm_l=-150 - 15 * sw, tilt=-6 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 26, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 90)
    sc.A["star"].update(rot=ph * 0.8)
    held_kite(sc, "kid", 1.0, 20 * sw)
    L = K.line_at(L1, t)
    if L is not None:
        sc.karaoke = L
        if "WHOOSH" in L["tokens"][-1] and t > L["starts"][-1]:
            tt = t - L["starts"][-1]; sc.over.append(lambda img, d: leaves_fly(d, t, 1.0, seed=L["li"]))
            sc.word("WHOOSH!", W / 2, 470, 140, (45, 110, 230), tt)
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, (232, 52, 52), y=200))

def badge_ui(sc, n, label, col=(255, 140, 40), ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 120), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "TRY #1: RUN!")
    P = sc.A["papa"]; P.update(arm=150)
    if u < 2.0: held_kite(sc, "papa", 1.0, 0); P["arm"] = 150
    elif u < 5.6:
        k = (u - 2.0) / 3.6; P.update(x=PX - (PX - 380) * k, feet=FL - abs(math.sin(u * 11)) * 35, arm=120 + 20 * math.sin(u * 22), arm_l=-120, mirror=False, mouth=0.5)
        hx, hy = hand(P); kx = hx + 260; ky = FL - 70 - abs(math.sin(u * 7)) * 60
        sc.under.append(lambda img, d: (string(d, (hx, hy), (kx, ky - 100), 30), kite(d, kx, ky - 30, 0.7, 70 + 20 * math.sin(u * 7), t)))
        if u > 3.0: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40)
    if 4.9 < u < 6.0: sc.A["frog"].update(x=330, feet=FL + 5 - 160 * math.sin(math.pi * clamp((u - 4.9) / 0.6)))
    if u >= 5.6:
        k = clamp((u - 5.6) / 1.3)
        if u < 12.5:
            P.update(x=380 - 120 * k, rot=90 * ease(k), cy=FL - 340 + (340 - 120) * ease(k) - 150 * math.sin(math.pi * k), arm=170, arm_l=-170, brows=1, mouth=0.9 if u < 9 else None)
            if P["mouth"] is None: del P["mouth"]
            sc.A["frog"].update(x=330 if u < 6.9 else 230, feet=FL + 5 if u < 6.9 else FL - 330 - abs(math.sin(u * 5)) * 30)
            sc.over.append(lambda img, d: kite(d, 330, FL - 170, 0.7, 100, t, tail=False))
            if u > 6.9:
                sc.shake = 30 * clamp(1 - (u - 6.9) / 0.4); sc.word("BONK!", 380, 520, 150, (232, 52, 52), u - 6.9)
                sc.over.append(lambda img, d: (ST.dust(d, 300, FL, u - 6.9, 7, 1.6), ST.dizzy(d, 130, FL - 300, t)))
            if u > 10.3: P.update(arm=150)
        else:
            k2 = clamp((u - 12.5) / 1.0); P.update(x=260 + (PX - 260) * ease(clamp((u - 14.5) / 3.0)), rot=90 * (1 - ease(k2)), cy=FL - 120 - 220 * ease(k2),
                                                    feet=FL, mirror=u > 14.5 and u < 17.5, laugh=u > 18)
            if k2 >= 1: P.pop("rot")
            held_kite(sc, "papa", 0.8, 20)
    if u > 7.6 and u < 12: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 2, "TRY #2: THROW IT!"); P = sc.A["papa"]
    hx, hy = hand(dict(P, arm=170)); top = 70
    if u < 1.6: P.update(arm=170); held_kite(sc, "papa", 0.6, 0)
    elif u < 5.0:
        P.update(arm=170 if u < 2.2 else 40, look=(0, -26), mouth=0.5)
        if u < 3.2: k = (u - 1.6) / 1.6; ky = hy - (hy - top) * math.sin(math.pi / 2 * k); kx = hx
        elif u < 4.0: kx, ky = hx + 30 * math.sin(u * 8), top + 10 * math.sin(u * 10)
        else: k = (u - 4.0) / 1.0; kx = hx - (hx - PX) * k; ky = top + (B.head_y(PS, FL) - top) * k * k
        sc.over.append(lambda img, d: kite(d, kx, ky, 0.85, 15 * math.sin(u * 4), t))
        if 3.2 < u < 4.0: sc.word("Up... up...", PX, 220, 70, (45, 110, 230), u - 3.2)
    else:
        if u < 10.2: walk = (u - 5.0); x = PX + 80 * math.sin(walk * 1.3) + (TX - 140 - PX) * clamp((u - 7.5) / 2.7)
        elif u < 15.5: x = TX - 140 - 30 * clamp((u - 10.2) / 0.3)
        else: x = TX - 170 - (TX - 170 - PX) * ease(clamp((u - 16.0) / 4.0))
        bob = abs(math.sin(u * 6)) * 20 if u < 10.2 or u > 16 else 0
        P.update(x=x, feet=FL - bob, arm=100, arm_l=-100, brows=1, mirror=u > 16.0)
        hy2 = B.head_y(PS, FL - bob)
        on_face = u < 12.0
        if on_face: sc.over.append(lambda img, d: kite(d, x, hy2 + 10, 1.05, 180 + 8 * math.sin(u * 5), t, tail=True))
        else:
            k = clamp((u - 12.0) / 0.6); sc.over.append(lambda img, d: kite(d, x + 80 * k, hy2 + 10 + (FL - 80 - hy2) * k, 0.85, 180 + 90 * k, t, tail=False))
        if u > 10.2:
            sc.shake = 24 * clamp(1 - (u - 10.2) / 0.4) if u < 10.8 else 0; sc.word("BONK!", TX - 200, 260, 140, (232, 52, 52), u - 10.2)
            sc.over.append(lambda img, d: leaves_fall(d, TX - 150, 200, u - 10.2))
            if 10.9 < u < 16: sc.over.append(lambda img, d: (acorn(d, x + 20, hy2 - 230 - 400 * max(0, 11.0 - u)), ST.dizzy(d, x, hy2 - 230, t, 120)))
        if 5.0 < u < 10.2: sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Papa going?", u - 5.6, 95, size=58))
    if u > 12.8 and u < 19: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)
    sc.cam = (1.0 + 0.25 * clamp((u - 9.6) / 0.4) * (1 - clamp((u - 13.5) / 0.8)), TX - 300, 520)
    sc.tree_shake = clamp(1 - (u - 10.2) / 1.0) if u > 10.2 else 0

def leaves_fall(d, x, y, tt, n=14):
    if tt < 0 or tt > 4: return
    rnd = random.Random(4)
    for i in range(n):
        px = x + rnd.uniform(-180, 180) + 40 * math.sin(tt * 3 + i); py = y + rnd.uniform(0, 120) + tt * rnd.uniform(120, 220)
        leaf(d, px, py, 20, tt * 4 + i, [(240, 150, 40), (232, 80, 40), (110, 180, 70)][i % 3])

def acorn(d, x, y):
    d.ellipse([x - 22, y - 26, x + 22, y + 26], fill=(190, 120, 60), outline=OUTL, width=4)
    d.chord([x - 26, y - 34, x + 26, y + 4], 180, 360, fill=(120, 80, 50), outline=OUTL, width=4)

def wrap_rope(d, x, cy, h, k, t):
    for i in range(int(8 * k)):
        y = cy - h / 2 + h * (i + 0.5) / 8; w = 120 + 12 * math.sin(i)
        d.arc([x - w, y - 30, x + w, y + 30], 0, 180, fill=OUTL, width=11); d.arc([x - w, y - 30, x + w, y + 30], 0, 180, fill=(255, 255, 255), width=5)

@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 3, "TRY #3: SPIN!"); P = sc.A["papa"]
    hy = B.head_y(PS, FL)
    if u < 2.0: P.update(arm=150); held_kite(sc, "papa", 0.7, 0)
    elif u < 9.6:
        sp = 2 + 10 * clamp((u - 2.0) / 5.0); ang = (u - 2.0) * sp
        P.update(mirror=math.sin(ang) > 0, arm=95, arm_l=-95, mouth=0.6, feet=FL - abs(math.sin(u * 5)) * 15)
        r = 330 * (1 - clamp((u - 5.0) / 2.6)) + 30; kx = PX + r * math.cos(ang); ky = hy + 40 + 40 * math.sin(ang * 0.5)
        k = clamp((u - 4.6) / 3.0)
        sc.over.append(lambda img, d: (kite(d, kx, ky, 0.6, ang * 57, t, tail=False), string(d, (PX + 60 * math.cos(ang), hy + 120), (kx, ky + 60), 10), wrap_rope(d, PX, FL - 185, 210, k, t)))
        for j in range(3): sc.over.append(lambda img, d, j=j: ST.whoosh_lines(d, PX + 330 * (1 if j % 2 else -1), hy + 100 * j, 1 if j % 2 else -1, 3, 120))
        if u > 7.3: sc.word("SPIN! SPIN!", W / 2, 230, 110, (150, 80, 200), u - 7.3)
    elif u < 15.6:
        k = clamp((u - 9.6) / 0.5); P.update(rot=-90 * ease(k), cy=FL - 340 + 220 * ease(k), x=PX + 60 * k, brows=1, eyes="half", mouth=0.4)
        sc.over.append(lambda img, d: (kite(d, PX - 220, FL - 120, 0.6, 30, t, tail=False), ST.dizzy(d, PX + 380, FL - 260, t)))
        if u > 9.6: sc.shake = 22 * clamp(1 - (u - 9.6) / 0.4); sc.word("DIZZY!", W / 2, 230, 130, (255, 140, 40), u - 9.8)
        if u > 14.2: sc.A["kid"].update(x=BX + 200, arm=110, arm_l=-110); sc.A["frog"].update(x=BX + 30)
    else:
        sp = 14 * clamp(1 - (u - 15.6) / 3.2); ang = (u - 15.6) * sp
        if u < 18.8: P.update(mirror=math.sin(ang * 2) > 0, arm=160, arm_l=-160, mouth=0.8, feet=FL - 40 * math.sin(math.pi * clamp((u - 15.6) / 3.2)))
        else: P.update(laugh=True, arm=150, arm_l=-150)
        sc.A["kid"].update(x=BX + 200 - 120 * clamp((u - 15.6) / 0.6), arm=110, arm_l=-110, laugh=u > 18.8)
        sc.A["frog"].update(x=BX + 30 - 100 * clamp((u - 15.6) / 0.6))
        sc.over.append(lambda img, d: wrap_rope(d, PX, FL - 185, 210, 1 - clamp((u - 15.6) / 3.0), t))
        if u < 18.8: sc.word("WHEEE!", PX, 230, 110, (45, 110, 230), u - 15.8)

@v
def V_bonk(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, PX + 10, B.head_y(PS, FL) - 250))

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.under.append(lambda img, d: basket(d, BASKX, FL + 40, lid=(0.0 if u < 9.4 else 1.0), s=1.0) if not (9.4 < u < 14.0) else None)
    F = sc.A["frog"]
    if u < 3.4:
        F.update(x=FX + 100, feet=FL + 5)
        sc.over.append(lambda img, d: kite(d, FX + 100, FL - 250 - 20 * math.sin(u * 3), 0.7, 0, t))
        sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.0, (60, 185, 80), y=200))
    elif u < 8.5:
        k = (u - 3.4) / 5.1; fx = FX + 100 - 200 * k + 80 * math.sin(u * 2); fy = FL + 5 - 560 * ease(clamp(k * 1.3))
        F.update(x=fx, feet=fy, rot=12 * math.sin(u * 4))
        sc.over.append(lambda img, d: (string(d, (fx, fy - 80), (fx + 30, fy - 300), 10), kite(d, fx + 30, fy - 400, 0.75, 10 * math.sin(u * 3), t)))
        sc.A["kid"].update(arm=160, arm_l=-160, look=(0, -26)); sc.A["papa"].update(look=(-30, -26), brows=1)
    elif u < 9.6:
        k = (u - 8.5) / 1.1; fx = FX - 100 + (BASKX - FX + 100) * k; fy = FL - 555 + (FL - 120 - FL + 555) * k * k
        F.update(x=fx, feet=fy, rot=360 * k)
        sc.over.append(lambda img, d: kite(d, FX - 60, 300 - 200 * k, 0.75, 30 * k, t))
        if u > 8.6: sc.word("OOPS!", FX - 100, 230, 110, (232, 52, 52), u - 8.6)
    elif u < 14.0:
        F["hide"] = True; ph = (u - 10.2) / 0.45; hop = abs(math.sin(math.pi * ph)) * 90 if u > 10.2 else 0
        bx = BASKX + (u - 10.2) * 90 * math.sin(u * 1.5) if u > 10.2 else BASKX
        sc.under.append(lambda img, d: basket(d, bx, FL + 40 - hop, lid=0.2 * abs(math.sin(u * 8)), s=1.0))
        sc.A["papa"].update(brows=1, mouth=0.5, look=(-30, 10)); sc.A["kid"].update(look=(-20, 10))
        if u > 10.6: sc.word("BOING! BOING!", W / 2, 230, 100, (60, 185, 80), u - 10.6)
    else:
        F.update(x=BASKX, feet=FL - 140 - 60 * math.sin(math.pi * clamp((u - 14.0) / 0.6)))
        sc.over.append(lambda img, d: sandwich(d, BASKX, FL - 270 - 60 * math.sin(math.pi * clamp((u - 14.0) / 0.6))))
        sc.word("SANDWICH HAT!", W / 2, 230, 110, (255, 140, 40), u - 14.3)
        sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); sc.A["papa"].update(laugh=True)

def sandwich(d, x, y):
    d.rounded_rectangle([x - 90, y - 20, x + 90, y + 10], radius=12, fill=(240, 200, 120), outline=OUTL, width=4)
    d.rectangle([x - 95, y + 6, x + 95, y + 18], fill=(110, 190, 90), outline=OUTL, width=3)
    d.rectangle([x - 88, y + 16, x + 88, y + 28], fill=(232, 80, 60), outline=OUTL, width=3)
    d.rounded_rectangle([x - 90, y + 26, x + 90, y + 52], radius=12, fill=(240, 200, 120), outline=OUTL, width=4)

@v
def V_wind(sc):
    u, t = sc.u, sc.t; cast(sc); held_kite(sc, "kid", 1.0, 0)
    sc.A["kid"].update(arm=160)
    for st in (7.2, 10.6, 14.0):
        if st - 2.4 < u < st:
            n = int((u - st + 2.4) / 0.8) + 1; sc.word(str(min(3, n)), W / 2, 260, 170, (232, 52, 52), (u - st + 2.4) % 0.8)
        if st <= u < st + 2.2:
            sc.over.append(lambda img, d: leaves_fly(d, t * 1.6, 1.0, seed=int(st)))
            sc.word("WHOOSH!", W / 2, 260, 150, (45, 110, 230), u - st)
            sc.A["papa"].update(tilt=8, brows=1, mouth=0.4); sc.A["kid"].update(tilt=6)
    sc.ui.append(lambda img, d: ST.caption(d, W, "Blow with us! Say: WHOOSH!", u - 3.0, 100, size=64))
    if u > 16.2: sc.A["kid"].update(laugh=True, feet=FL - abs(math.sin(u * 7)) * 40)

@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 4, "TRY #4: THE WIND!"); P = sc.A["papa"]
    hy = B.head_y(PS, FL); branch_tip = (TX - 220, 470)
    bend = 0.0
    if u < 4.6:
        P.update(arm=150, look=(10, -26)); hx, hy2 = hand(P); k = clamp((u - 1.0) / 3.6)
        kx = hx + (TX - 150 - hx) * ease(k); ky = hy2 - 100 - (hy2 - 330) * math.sin(math.pi / 2 * k)
        sc.over.append(lambda img, d: (string(d, (hx, hy2), (kx, ky + 100), 40), kite(d, kx, ky, 0.75, 15 * math.sin(u * 4), t)))
    else:
        kpos = (TX - 150, 330) if u < 14.3 else None
        if kpos: sc.over.append(lambda img, d: kite(d, kpos[0], kpos[1], 0.75, 30 + 5 * math.sin(u * 6), t, tail=True))
        if u < 4.9: sc.word("CRUNCH!", TX - 150, 180, 100, (60, 150, 60), u - 4.6)
        if u < 8.6: P.update(brows=1, look=(20, -26))
        elif u < 11.6:
            k = (u - 8.6) / 3.0; P.update(x=PX + (TX - 120 - PX) * min(1, k * 2), feet=FL - 380 * clamp(k * 2 - 1), arm=165, arm_l=-165 + 30 * math.sin(u * 8), mirror=True, mouth=0.4)
        elif u < 16.2:
            bend = 40 + 10 * math.sin(u * 9); P.update(x=TX - 200, rot=180, cy=470 + bend + 300, arm=10, arm_l=-10, mouth=0.6, brows=1)
            if u > 14.0:
                k = clamp((u - 14.0) / 0.6); fx = BX + 150 + (TX - 170 - BX - 150) * k; fy = FL - 640 * math.sin(math.pi / 2 * k)
                sc.A["frog"].update(x=fx, feet=fy if u < 14.6 else 360, rot=20 * math.sin(u * 8))
                if u > 14.3: sc.over.append(lambda img, d: kite(d, sc.A["frog"]["x"], sc.A["frog"]["feet"] - 130, 0.6, 0, t, tail=False))
                sc.word("SUPER JUMP!", W / 2, 160, 110, (60, 185, 80), u - 14.1)
            if 15.6 < u: sc.word("CREAK...", TX - 350, 300, 80, (150, 100, 60), u - 15.6)
        else:
            k = clamp((u - 16.2) / 1.6)
            if u < 17.8: P.update(x=TX - 200, rot=180 + 180 * k, cy=770 + 100 * k * k * 2, brows=1, mouth=0.9)
            else: P["hide"] = True
            sc.A["frog"].update(x=TX - 330, feet=FL + 5 if u > 17.4 else 360 + (FL - 360) * clamp((u - 16.2) / 1.2) ** 2)
            pile_k = 1.0; burst = (u - 17.8) if u > 17.8 else -1
            sc.under.append(lambda img, d: leaf_pile(d, TX - 200, FL + 10, 1.4, burst if 0 <= burst < 1.2 else -1))
            if u > 17.8:
                sc.shake = 26 * clamp(1 - (u - 17.8) / 0.4); sc.word("CRUNCH!", TX - 200, 330, 140, (240, 150, 40), u - 17.8)
                if u > 19.2:
                    pe = clamp((u - 19.2) / 0.5); hx = TX - 200
                    sc.over.append(lambda img, d: (head_peek(img, hx, FL - 60 - 180 * pe), leaf_pile(d, hx, FL + 10, 1.0, -1)))
            if u > 20.4: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)
        if u > 4.6: sc.under.append(lambda img, d: leaf_pile(d, TX - 200, FL + 10, 1.4, -1)) if u < 16.2 else None
    sc.bend = bend

def head_peek(img, x, y):
    """Papa's head popping up out of the leaf pile (paste the top of his layer)."""
    L = B.char_layer("papa", PS, brows=1, mouth=0.4, look=(0, -10)); crop = L.crop((0, 0, L.width, int(L.height * 0.58)))
    img.paste(crop, (int(x - L.width / 2), int(y - crop.height * 0.62)), crop)
    d = ImageDraw.Draw(img)
    for i in range(5): leaf(d, x - 90 + i * 45, y - crop.height * 0.62 + 40 + 10 * (i % 2), 22, i, [(240, 150, 40), (232, 80, 40), (250, 200, 50)][i % 3])

@v
def V_try5(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 5, "TRY #5: SPARKLE BREEZE!"); P = sc.A["papa"]
    st = sc.A["star"]
    if u < 9.0:
        st.update(x=BX + 260 + 60 * math.sin(u * 2), feet=480 + 30 * math.sin(u * 3), rot=u * 3 if u > 2 else 0)
        sc.A["kid"].update(arm=160); hx, hy = hand(sc.A["kid"]); k = clamp((u - 2.6) / 4.5)
        kx = hx + (BX - 200 - hx) * ease(k) + 60 * math.sin(u * 1.5) * k; ky = hy - 120 - (hy - 280) * ease(k)
        sc.over.append(lambda img, d: (string(d, (hx, hy), (kx, ky + 100), 30), kite(d, kx, ky, 0.8, 15 * math.sin(u * 3), t)))
        if u > 2.4:
            rnd = random.Random(int(u * 6))
            sc.over.append(lambda img, d: [B.star(d, BX + rnd.uniform(-500, 600), rnd.uniform(150, 700), rnd.uniform(8, 18), (255, 230, 90)) for _ in range(14)])
        if u > 7.0: sc.A["kid"].update(laugh=True); P.update(arm=150, arm_l=-150, laugh=True)
    elif u < 11.6:
        k = (u - 9.0) / 2.6; kx = BX - 200 - (BX - 200 - 250) * k; ky = 280 + (730 - 280) * k * k
        sc.over.append(lambda img, d: kite(d, kx, ky, 0.8, 60 * k, t))
        if u > 9.6:
            k2 = clamp((u - 10.4) / 1.2); P.update(x=PX - (PX - 250) * ease(k2), feet=FL - 120 * math.sin(math.pi * clamp((u - 10.9) / 0.7)), arm=170, arm_l=-170, brows=1, mouth=0.7, mirror=False)
        sc.A["kid"].update(brows=1, mouth=0.6, look=(-30, 0))
        if u > 9.2: sc.word("OH NO!", W / 2, 230, 120, (232, 52, 52), u - 9.2)
    else:
        P["hide"] = True
        sc.over.append(lambda img, d: pond_papa(img, d, u - 11.6, t))
        if u < 13.5: sc.over.append(lambda img, d: S.drops(d, 250, 750, u - 11.6, 20, seed=3, spread=1.2))
        sc.word("SPLASH!", 560, 300, 150, (45, 110, 230), u - 11.6)
        if u < 12.2: sc.shake = 20 * clamp(1 - (u - 11.6) / 0.5)
        if u > 17.6: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

def pond_papa(img, d, tt, t):
    L = B.char_layer("papa", PS, brows=1 if tt < 4 else 0, mouth=0.5 if tt < 3 else B.mouth_at(MOUTH.get("papa"), t), look=(0, -10))
    crop = L.crop((0, 0, L.width, int(L.height * 0.66))); x = 250; y = 760 - crop.height + 20 + 30 * math.sin(tt * 2)
    img.paste(crop, (int(x - L.width / 2), int(y)), crop); d2 = ImageDraw.Draw(img)
    d2.ellipse([x - 230, 740, x + 230, 800], fill=(90, 170, 240), outline=OUTL, width=4)
    for k in range(3): d2.arc([x - 200 - k * 40, 745 - k * 8, x + 200 + k * 40, 790 + k * 8], 200, 340, fill=(170, 215, 255), width=4)
    kite(d2, x, y - 40, 0.8, 0, t, wet=True, tail=False); S.wet(d2, x, y + 60, t)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(eyes="half", arm=10, arm_l=-10, look=(-20, 20))
    sc.A["kid"].update(eyes="half", arm=10, arm_l=-10, look=(10, 20), tilt=-4)
    sc.A["star"].update(feet=420, x=BX + 120)
    sc.over.append(lambda img, d: (kite(d, BX + 160, FL - 40, 0.8, 80, t, wet=True, torn=True, tail=False), S.wet(d, PX, B.head_y(PS, FL) - 150, t)))
    sc.word("Oh no...", W / 2, 200, 100, (110, 110, 150), u - 3.0)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    if u < 4.5:
        for st, dirx in ((0.25, 1), (3.0, -1)):
            if st <= u < st + 0.5:
                k = (u - st) / 0.5; x = -300 + (W + 600) * k if dirx > 0 else W + 300 - (W + 600) * k
                sc.over.append(lambda img, d, x=x, dirx=dirx: (blur_fox(img, x, FL - 20, dirx), leaves_fly(d, t * 2, 1.0, seed=5, n=14, y0=500, y1=950, dirx=dirx)))
        if 0.7 < u < 2.0: P.update(mirror=math.sin((u - 0.7) * 25) > 0, arm=160, arm_l=-160, mouth=0.7)
        if 3.4 < u < 4.4: sc.A["frog"].update(rot=(u - 3.4) * 720, feet=FL - 60)
        if u > 1.4: sc.word("WHAT WAS THAT?!", W / 2, 200, 110, (232, 52, 52), u - 1.4) if u < 3.0 else None
        sc.A["kid"].update(brows=1, look=(-20, 0))
    elif u < 11.5:
        pk = clamp((u - 4.8) / 0.6)
        sc.back.append(lambda img, d: silhouette(img, TX + 60 - 120 * pk, FL - 330, u))
        sc.ui.append(lambda img, d: ST.caption(d, W, "Who's that? Can YOU guess?", u - 4.6, 100, size=62))
        sc.A["kid"].update(look=(30, -10)); P.update(look=(30, -10), brows=1)
    else:
        k = clamp((u - 11.5) / 0.5); mx = TX - 100 - (TX - 100 - MX) * ease(k)
        cast(sc, papa=False, kid=False, frog=False, star=False, maple=True)
        M = sc.A["maple"]; M.update(x=mx, feet=FL - 200 * math.sin(math.pi * k), arm=160 if u > 12.4 else 40, laugh=u > 15.5 and u < 17)
        if u < 12.2: sc.over.append(lambda img, d: ST.dust(d, mx, FL, u - 11.9, 7, 1.2))
        if 12.4 < u < 17.5: sc.ui.append(lambda img, d: ST.name_card(d, W / 2, 160, "MAPLE", "the super-fast fox!", u - 12.5))
        if 17.0 < u < 19.6:
            ang = (u - 17.0) / 2.6 * 4 * math.pi; M.update(x=(PX + BX) / 2 + 520 * math.cos(ang), feet=FL - 10 + 40 * math.sin(ang), speed=1.2, mirror=math.sin(ang) < 0)
            sc.over.append(lambda img, d: ring_trail(d, (PX + BX) / 2, FL - 200, 520, ang))
            P.update(mirror=math.sin(u * 8) > 0, brows=1); sc.A["kid"].update(look=(int(30 * math.cos(ang)), 0))
        if u > 19.6: M.update(x=MX, feet=FL)
        if u > 12.6: sc.A["kid"].update(laugh=u < 14.0, arm=150, arm_l=-150 if u < 14.0 else -30)
        if u > 26.8 and u < 28.5: sc.A["kid"].update(feet=FL - abs(math.sin(u * 8)) * 50, laugh=True, arm=160, arm_l=-160)

def blur_fox(img, x, base, dirx):
    L = S.maple_layer(0.53, 0.0, run=1.0); L = L.transpose(Image.FLIP_LEFT_RIGHT) if dirx > 0 else L
    from PIL import ImageFilter
    L = L.resize((int(L.width * 1.8), L.height)).filter(ImageFilter.BoxBlur(10))
    img.paste(L, (int(x - L.width / 2), int(base - L.height)), L)
    d = ImageDraw.Draw(img); ST.whoosh_lines(d, x - dirx * L.width * 0.4, base - 200, dirx, 4, 260, (255, 200, 120))

def silhouette(img, x, base, u):
    L = S.maple_layer(0.53, u, arm=150 if int(u * 2) % 2 else 40)
    a = L.split()[3]; dark = Image.new("RGBA", L.size, (50, 40, 70, 255)); dark.putalpha(a)
    img.paste(dark, (int(x - L.width / 2), int(base + 330 - L.height)), dark)
    d = ImageDraw.Draw(img); f = B.font(130)
    d.text((x - 10, base - 260 + 10 * math.sin(u * 6)), "?", font=f, fill=(255, 215, 60), stroke_width=8, stroke_fill=OUTL, anchor="mm")

def ring_trail(d, cx, cy, r, ang):
    for k in range(18):
        a = ang - k * 0.12; x = cx + r * math.cos(a); y = cy + 190 + 40 * math.sin(a)
        rr = 26 - k; d.ellipse([x - rr, y - rr * 0.6, x + rr, y + rr * 0.6], fill=(255, 190 - k * 4, 110))

@v
def V_race(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True); M, F = sc.A["maple"], sc.A["frog"]
    sx = 260; fin = 1560
    sc.under.append(lambda img, d: finish_ribbon(d, fin, FL - 330, FL))
    sc.A["papa"].update(x=fin + 150, arm=150 if u < 3.6 else 40, mirror=False)
    sc.A["kid"].update(x=BX - 40, arm=160 if u > 3.4 else 40, arm_l=-160 if u > 3.4 else -30)
    sc.A["star"].update(x=fin, feet=330)
    if u < 3.6:
        M.update(x=sx, mirror=True, arm=60); F.update(x=sx + 340)
        if u > 1.4: sc.word(["3", "2", "1"][min(2, int((u - 1.4) / 0.7))], W / 2, 260, 200, (232, 52, 52), (u - 1.4) % 0.7)
        sc.ui.append(lambda img, d: ST.caption(d, W, "Who will win? Froggy or Maple?", u - 0.2, 100, size=60))
    else:
        if u < 4.0: sc.word("GO!", W / 2, 260, 220, (60, 185, 80), u - 3.6)
        if u < 4.3: M.update(x=sx + (W + 400 - sx) * (u - 3.6) / 0.7, speed=1.4, mirror=True)
        elif u < 7.3: M["hide"] = True
        elif u < 7.9: M.update(x=-300 + (fin - 120 + 300) * (u - 7.3) / 0.6, speed=1.4, mirror=True)
        else: M.update(x=fin - 120, laugh=u > 11, arm=160 if u > 11 else 60, mirror=True)
        if u < 9.0:
            ph = (u - 3.6) / 0.6; F.update(x=sx + 340 + (u - 3.6) * 90, feet=FL + 5 - abs(math.sin(math.pi * ph)) * 80)
        elif u < 10.8:
            k = (u - 9.0) / 1.8; x0 = sx + 340 + 5.4 * 90; F.update(x=x0 + (fin - 120 - x0) * k, feet=FL + 5 - 385 * k - 520 * math.sin(math.pi * k), rot=360 * k)
            if u > 9.1: sc.word("SUPER JUMP!", W / 2, 200, 120, (60, 185, 80), u - 9.1)
        else:
            F.update(x=fin - 120, feet=FL - 380, rot=0, z=5)
            sc.word("IT'S A TIE!", W / 2, 230, 140, (255, 140, 40), u - 11.0)
            sc.over.append(lambda img, d: K.confetti(d, W / 2, 300, u - 11.0, 50))
        if u > 12: sc.A["kid"].update(laugh=True, feet=FL - abs(math.sin(u * 7)) * 30)
        if u > 7.3 and u < 7.9: sc.A["papa"].update(mirror=math.sin(u * 20) > 0, brows=1)

@v
def V_song2(sc):
    t = sc.t; cast(sc, maple=True); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); li = L["li"] if L else -1
    run = abs(math.sin(ph * math.pi)) * 30
    for nm in ("papa", "kid", "maple"):
        a = sc.A[nm]
        if li in (2, 6): a.update(feet=FL - run, arm=100 + 40 * math.sin(ph * math.pi), arm_l=-100 - 40 * math.sin(ph * math.pi))
        elif li in (4,): a.update(mirror=(int(ph) % 2 == 0) != (nm == "kid"), arm=160, arm_l=-160)
        elif li == 5: a.update(feet=FL - abs(math.sin(ph * math.pi / 2)) * 90, arm=165, arm_l=-165, tilt=10 * math.sin(ph * math.pi / 2))
        else: a.update(arm=150 + 15 * math.sin(ph * math.pi), feet=FL - abs(math.sin(ph * math.pi)) * 20)
    sc.A["maple"].update(run=1.0 if li in (2, 6) else 0.0, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 100)
    if L is not None:
        sc.karaoke = L
        if li in (2, 6): sc.word("RUN! RUN!", W / 2, 470, 110, (150, 72, 205), t - L["t0"])
        if li == 4: sc.word("SPIN!", W / 2, 470, 120, (255, 140, 40), t - L["t0"])
        if li == 5: sc.word("JUMP!", W / 2, 470, 120, (60, 185, 80), t - L["starts"][6])
    if sc.u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "RUN WITH MAPLE!", sc.u + 0.5, (150, 72, 205), y=200))

@v
def V_fly(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True); M = sc.A["maple"]
    if u < 7.0:
        if u < 1.5: M.update(arm=150); hx, hy = hand(M); kx, ky = hx, hy - 120
        else:
            k = (u - 1.5) / 5.5; seg = (u - 1.5) / 1.8; dirr = 1 if int(seg) % 2 == 0 else -1; fr = seg % 1
            x = (300 + (W - 600) * fr) if dirr > 0 else (W - 300 - (W - 600) * fr)
            M.update(x=x, speed=1.2, mirror=dirr > 0, arm=150); hx, hy = hand(M)
            kx = W / 2 + 300 * math.sin(u * 0.8); ky = hy - 120 - (hy - 200) * ease(clamp(k * 1.5))
        sc.over.append(lambda img, d: (string(d, (hx, hy), (kx, ky + 100), 40), kite(d, kx, ky, 0.8, 15 * math.sin(u * 3), t)))
        sc.A["kid"].update(look=(0, -26), arm=160, arm_l=-160 if u > 6 else -30)
    else:
        M.update(x=PX - 260 if u < 11.2 else MX, mirror=u < 11.2, arm=150 if u < 11.2 else 40, laugh=u > 11.5)
        holder = "maple" if u < 11.2 else "papa"; a = sc.A[holder]; a["arm"] = 150; hx, hy = hand(a)
        kx, ky = PX + 150 + 120 * math.sin(u * 0.9), 170 + 30 * math.sin(u * 1.3)
        sc.over.append(lambda img, d: (string(d, (hx, hy), (kx, ky + 100), 60), kite(d, kx, ky, 0.8, 15 * math.sin(u * 3), t)))
        sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 7)) * 40)
        if u < 10: sc.word("IT'S FLYING!", W / 2, 470, 130, (60, 185, 80), u - 7.6)
        if u > 11.2: sc.A["papa"].update(laugh=u > 15.5, look=(10, -26))
        rnd = random.Random(int(u * 5)); sc.over.append(lambda img, d: [B.star(d, kx + rnd.uniform(-200, 200), ky + rnd.uniform(-150, 150), 12, (255, 230, 90)) for _ in range(6)])

def papa_flying(sc, x, feet, kx, ky, kick=True):
    P = sc.A["papa"]; P.update(x=x, feet=feet, arm=175, arm_l=-175 + 10 * math.sin(sc.t * 9), brows=1, mouth=0.8 if kick else None, look=(0, -26), tilt=6 * math.sin(sc.t * 5))
    if P["mouth"] is None: del P["mouth"]
    hx, hy = hand(P)
    sc.over.append(lambda img, d: (string(d, (hx, hy), (kx, ky + 100), 10), kite(d, kx, ky, 0.8, 10 * math.sin(sc.t * 3), sc.t)))

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True); P = sc.A["papa"]
    sc.over.append(lambda img, d: leaves_fly(d, t * 1.8, 1.0, seed=8, n=30))
    gust = clamp(u / 1.0)
    if u < 1.5:
        P.update(arm=150, look=(10, -26), tilt=-8 * gust); hx, hy = hand(P)
        kx, ky = PX + 150 + 250 * gust, 170 - 40 * gust
        sc.over.append(lambda img, d: (string(d, (hx, hy), (kx, ky + 100), 20), kite(d, kx, ky, 0.8, 25, t)))
        if not sc.hook: sc.word("WHOOOSH!", W / 2, 470, 150, (45, 110, 230), u - 0.1)
    elif u < 8.0:
        k = clamp((u - 1.5) / 4.5); x = PX + 60 * k + 30 * math.sin(u * 3); feet = FL - 520 * ease(k) - (20 * abs(math.sin(u * 9)) if u < 2.5 else 0)
        papa_flying(sc, x, feet, x + 230, feet - 540 + 30 * math.sin(u * 2))
        if u > 2.4 and u < 7.5 and not sc.hook: sc.word("PAPA CAN FLY?!", W / 2, 1010, 120, (232, 52, 52), u - 2.4)
        for nm in ("kid", "maple"): sc.A[nm].update(look=(20, -30), brows=1, arm=160, arm_l=-160, mouth=0.6)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 6)) * 60)
    else:
        k = clamp((u - 8.0) / 4.0); x = PX + 60 + (W + 500 - PX) * ease(k); feet = FL - 520 - 200 * k
        papa_flying(sc, x, feet, x + 230, feet - 540)
        if u > 13.6:
            k2 = clamp((u - 13.6) / 3.0)
            for nm, x0 in (("kid", BX), ("maple", MX), ("frog", FX)):
                a = sc.A[nm]; a.update(x=x0 + (W + 600 - x0) * k2 * k2, mirror=nm != "maple" if nm != "frog" else False)
                if nm == "maple": a.update(speed=1.0, mirror=True)
                if nm == "kid": a.update(feet=FL - abs(math.sin(u * 10)) * 30, arm=120, arm_l=-120)
                if nm == "frog": a.update(feet=FL + 5 - abs(math.sin(u * 8)) * 60)
            sc.A["star"].update(x=980 + (W + 400 - 980) * k2)

@v
def V_chase(sc):
    u, t = sc.u, sc.t
    sc.bg = "sky"; sc.scroll = u * 520
    px = 1050 + 120 * math.sin(u * 0.7); pf = 760 + 50 * math.sin(u * 1.3)
    if u > 38: pf += (u - 38) * 18
    sc.actor("papa", "papa", px, pf, 0.6, z=2)
    papa_flying(sc, px, pf, px + 190, pf - 580 + 20 * math.sin(u * 2), kick=u < 2 or 36 < u < 40)
    gy = H - 140
    sc.actor("kid", "kid", 520 + 40 * math.sin(u * 1.1), gy, 0.42, z=3, mirror=True, arm=120 + 30 * math.sin(u * 16), arm_l=-120, look=(20, -30))
    sc.A["kid"]["feet"] = gy - abs(math.sin(u * 10)) * 25
    mx = 760 + 100 * math.sin(u * 0.5); sc.actor("maple", "maple", mx, gy, 0.36, z=4, mirror=True, run=1.0, speed=0.8, look=(10, -20))
    sc.actor("frog", "frog", 320, gy + 4 - abs(math.sin(u * 7)) * 70, 0.34, z=5)
    sc.actor("star", "star", px - 260 + 40 * math.sin(u * 2), pf - 260, 40, z=6, rot=u * 2)
    if u < 4: sc.ui.append(lambda img, d: ST.caption(d, W, "Follow that kite!", u - 0.3, 90, size=66))
    if 4.6 < u < 10.5:   # bird lands on Papa's head
        k = clamp((u - 4.6) / 1.4); hx, hy = px, B.head_y(0.6, pf) - 150
        bx = W + 100 - (W + 100 - hx) * ease(k); by = 150 + (hy - 150) * ease(k)
        if u > 9.0: bx = hx - (u - 9.0) * 900; by = hy - (u - 9.0) * 300
        sc.over.append(lambda img, d: bird(d, bx, by, t, 1.2))
        if 5.8 < u < 9: sc.word("TWEET!", hx - 330, hy + 40, 80, (80, 150, 230), u - 5.8)
    if 11.0 < u < 16.5:  # shoe falls on Froggy
        k = clamp((u - 11.2) / 2.3); sx = px - 40 - 700 * k * 0.3; sy = pf + (gy - 120 - pf) * k * k
        sx = px - 40 + (320 - px + 40) * k
        if u < 13.5: sc.over.append(lambda img, d: shoe(d, sx, sy, 1.2, u * 400))
        else: sc.over.append(lambda img, d: shoe(d, 320, gy - 90 - 20 * abs(math.sin(u * 6)), 1.2, 180)); sc.A["frog"].update(feet=gy + 4)
        if u > 13.5: sc.word("BONK!", 320, gy - 260, 100, (232, 52, 52), u - 13.5)
    if 17.0 < u < 24.0:  # cloud beard
        k = clamp((u - 17.0) / 1.6); cx = W + 300 - (W + 300 - px) * k
        if u < 18.6: sc.under.append(lambda img, d: K.cloud(d, cx, B.head_y(0.6, pf) + 40, 0.8))
        else: sc.over.append(lambda img, d: beard(d, px, B.head_y(0.6, pf) + 70))
        if u > 18.6: sc.word("CLOUD BEARD!", W / 2, 140, 110, (45, 110, 230), u - 18.6)
    if 24.0 < u < 29.0:  # Maple jumps for the string
        k = clamp((u - 25.4) / 1.4); sc.A["maple"].update(x=px - 160, feet=gy - 430 * math.sin(math.pi * k), arm=170, run=0.0 if 0 < k < 1 else 1.0, speed=0 if 0 < k < 1 else 0.8)
        if 26.0 < u: sc.word("SO CLOSE!", W / 2, 140, 110, (232, 52, 52), u - 26.6)
    if 30.0 < u < 36.0:
        sc.A["star"].update(x=px + 120 + 40 * math.sin(u * 3), feet=pf - 640, rot=u * 4)
        rnd = random.Random(int(u * 6)); sc.over.append(lambda img, d: [B.star(d, px + 190 + rnd.uniform(-160, 160), pf - 580 + rnd.uniform(-120, 120), 12, (255, 230, 90)) for _ in range(8)])
    if u > 40: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where will Papa land?", 100, (232, 52, 52), pop(u - 40.3, 0.3)))

def beard(d, x, y):
    for (dx, dy, r) in [(-60, 0, 50), (0, 20, 60), (60, 0, 50), (-30, 60, 45), (30, 60, 45), (0, 100, 40)]:
        d.ellipse([x + dx - r - 4, y + dy - r - 4, x + dx + r + 4, y + dy + r + 4], fill=OUTL)
    for (dx, dy, r) in [(-60, 0, 50), (0, 20, 60), (60, 0, 50), (-30, 60, 45), (30, 60, 45), (0, 100, 40)]:
        d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=(255, 255, 255))

QUIZ = [("A", "the pond"), ("B", "the tree"), ("C", "the blanket")]
def quiz_icon(d, i, cx, cy, s):
    if i == 0:
        d.ellipse([cx - 120 * s, cy - 40 * s, cx + 120 * s, cy + 50 * s], fill=(90, 170, 240), outline=OUTL, width=5)
        for k in range(2): d.arc([cx - 80 * s + k * 50 * s, cy - 10 * s, cx - 20 * s + k * 50 * s, cy + 20 * s], 200, 340, fill=(255, 255, 255), width=5)
    elif i == 1:
        d.rectangle([cx - 18 * s, cy - 10 * s, cx + 18 * s, cy + 70 * s], fill=(150, 100, 60), outline=OUTL, width=4)
        d.ellipse([cx - 100 * s, cy - 130 * s, cx + 100 * s, cy + 30 * s], fill=(85, 175, 75), outline=OUTL, width=5)
    else:
        d.polygon([(cx - 90 * s, cy - 40 * s), (cx + 90 * s, cy - 40 * s), (cx + 130 * s, cy + 40 * s), (cx - 130 * s, cy + 40 * s)], fill=(232, 52, 52), outline=OUTL)
        for k in range(1, 4): d.line([(cx - 90 * s + 45 * k * s, cy - 40 * s), (cx - 130 * s + 65 * k * s, cy + 40 * s)], fill=(255, 255, 255), width=8)

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "sky"; sc.scroll = 48 * 520 + u * 60
    pf = 760 + 50 * math.sin(48 * 1.3) + 10 * 18 + 20 * math.sin(u * 2); px = 1050 + 120 * math.sin(48 * 0.7)
    sc.actor("papa", "papa", px, pf, 0.6, z=2); papa_flying(sc, px, pf, px + 190, pf - 580, kick=False)
    sc.bubbles = False
    def f(img, d):
        veil = Image.new("RGBA", img.size, (255, 255, 255, 140)); im2 = img.convert("RGBA"); im2.alpha_composite(veil); img.paste(im2.convert("RGB"))
        d = ImageDraw.Draw(img)
        B.big_text(d, (W / 2, 120), "Where will Papa land?", 110, (232, 52, 52), pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 560, QUIZ, u - 0.9, None, quiz_icon)
        if 8.0 <= u < 11.0: B.big_text(d, (W / 2, 900), str(3 - int(u - 8.0)), 200, (255, 140, 40), pop((u - 8.0) % 1, 0.25))
        if u >= 11.0: B.big_text(d, (W / 2, 920), "Let's see!", 130, (60, 185, 80), pop(u - 11.0, 0.3))
    sc.ui.append(f)

@v
def V_land(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True); P = sc.A["papa"]
    bx0, bx1 = 760, 1260; by = FL - 330
    sc.A["kid"].update(x=bx0 - 60, arm=160, arm_l=-150, mirror=True)
    sc.A["maple"].update(x=bx1 + 70, arm=160, arm_l=-160, mirror=False)
    sc.A["frog"].update(x=bx0 + 250, feet=FL + 5)
    sag = 0.0
    if u < 10.0:
        if u < 3.4: k = u / 3.4; x = 380 + 40 * math.sin(u * 2); feet = 40 + 400 * k
        elif u < 7.0: k = (u - 3.4) / 3.6; x = 380 + (TX - 200 - 380) * ease(k); feet = 440 - 60 * math.sin(math.pi * k)
        else: k = (u - 7.0) / 3.0; x = TX - 200 - (TX - 200 - (bx0 + bx1) / 2) * ease(k); feet = 440 + (by + 40 - 440) * k * k
        papa_flying(sc, x, feet, x + 220, feet - 680, kick=True)
        if u < 3.4: sc.over.append(lambda img, d: ST.caption(d, W, "A: the pond?", u - 0.2, 80, (90, 170, 240), (255, 255, 255), 60))
        elif u < 7.0: sc.over.append(lambda img, d: ST.caption(d, W, "B: the tree?", u - 3.6, 80, (85, 175, 75), (255, 255, 255), 60))
        else: sc.over.append(lambda img, d: ST.caption(d, W, "C: the blanket?", u - 7.2, 80, (232, 52, 52), (255, 255, 255), 60))
        sc.A["kid"].update(look=(20, -30)); sc.A["maple"].update(look=(-20, -30))
    elif u < 16.4:
        bounces = [(10.0, 11.6, 380), (11.6, 13.0, 260), (13.0, 14.4, 140)]
        y = by + 40
        for b0, b1, hgt in bounces:
            if b0 <= u < b1: q = (u - b0) / (b1 - b0); y = by + 40 - hgt * math.sin(math.pi * q); sag = 60 * max(0, 1 - q * 5)
        if u >= 14.4: y = by + 40 + (FL - by - 40) * clamp((u - 14.4) / 1.4) ** 2 - 260 * math.sin(math.pi * clamp((u - 14.4) / 1.4))
        x2 = (bx0 + bx1) / 2
        if u >= 15.8: y = FL
        P.update(x=x2, feet=y, arm=170, arm_l=-170, laugh=u > 12, look=(0, -10))
        sc.word("BOING!", W / 2, 180, 150, (60, 185, 80), (u - 10.0) % 1.5 if u < 14.4 else -1)
        if u < 10.3: sc.shake = 14
    else:
        P.update(x=(bx0 + bx1) / 2, feet=FL, laugh=u < 19.5, arm=150, arm_l=-150 if u < 19 else -30)
        k = clamp((u - 16.4) / 0.6); kx = P["x"]; ky = 120 + (B.head_y(PS, FL) - 190 - 120) * k * k
        sc.over.append(lambda img, d: kite(d, kx, ky, 0.9, 90 * (1 - k), t, tail=False))
        if u > 19.0: sc.word("KITE HAT!", W / 2, 180, 130, (255, 140, 40), u - 19.0)
        def qa(img, d):
            if 15.2 < u < 19.0: ST.quiz_cards(img, d, W, 285, QUIZ, 9.0, 2, quiz_icon, 300, 230); B.big_text(d, (W / 2, 90), "It's C! The blanket!", 100, (60, 185, 80), pop(u - 15.3, 0.3))
        sc.ui.append(qa)
    if u < 15.0: sc.under.append(lambda img, d: blanket(d, bx0 + 40, bx1 - 40, by + 20, 170, sag, held=True))
    else: sc.under.append(lambda img, d: blanket(d, bx0 - 60, bx1 + 60, FL + 70, 70))
    if u >= 15.0: sc.A["kid"].update(arm=150, arm_l=-150); sc.A["maple"].update(arm=150, arm_l=-150)
    if u > 16: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 7)) * 30)

@v
def V_party(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b
    L = K.line_at(L3, t); li = L["li"] if L else -1
    for nm, off in (("papa", 0.0), ("kid", 1.0), ("maple", 2.0)):
        a = sc.A[nm]; a.update(feet=FL - abs(math.sin(ph * math.pi + off)) * 60, arm=150 + 20 * math.sin(ph * math.pi), arm_l=-150 - 20 * math.sin(ph * math.pi), laugh=True)
        if li in (2, 6) and L and t > L["starts"][2]: a.update(mirror=(int(ph * 2) % 2 == 0), left_front=nm != "maple" and int(ph * 2) % 2 == 1)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=230)
    kx, ky = W / 2 + 400 * math.sin(t * 0.4), 140 + 30 * math.sin(t * 1.1)
    sc.under.append(lambda img, d: kite(d, kx, ky, 0.8, 15 * math.sin(t * 2), t))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "DANCE PARTY!", sc.u + 0.4, (232, 52, 52), y=230))
    if L is not None and li in (2, 6) and t > L["t0"]: sc.word("JUMP! SPIN! CLAP!", W / 2, 470, 100, (150, 72, 205), t - L["t0"])

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True)
    for nm in ("papa", "kid", "maple"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    kx, ky = W / 2 + 400 * math.sin(t * 0.4), 140
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 1000), "Maple will be back! ZOOM ZOOM!", 80, (150, 72, 205), pop(u - 9.0, 0.3)))

# ---------------- frame ----------------
GRASS_SH = (92, 168, 74)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.bg = "park"; sc.scroll = 0.0; sc.hook = hook; sc.back = []
    V[beat](sc)
    img = park_bg(t) if sc.bg == "park" else sky_bg(t, sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d)
    if sc.bg == "park": tree(d, t, getattr(sc, "tree_shake", 0.0), getattr(sc, "bend", 0.0))
    for f in sc.under: f(img, d)
    if sc.bg == "park":
        if beat not in ("land",): blanket(d, 60, 560, FL + 75, 70)
        if beat not in ("froggy",): basket(d, BASKX, FL + 40)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    if sc.bg == "park":
        for a in acts: ST.shadow(d, a, FL + 4, GRASS_SH)
    for a in acts: img = ST.draw_actor(img, a, t, MOUTH)
    d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in DLGT:
            if t0 <= t < t1 and b == beat:
                a = sc.A.get(who if who != "all" else "kid")
                if a is None or a.get("hide"): continue
                hx, hy = ST.head_top(a); hx, hy = cmap(hx, hy)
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
        hx = PX + 60 * clamp((u - 1.5) / 4.5); hf = FL - 520 * ease(clamp((u - 1.5) / 4.5))
        img = S.hook_cam(img, t, hx + 100, 560, 1.5, 1.2, 0.8, (0.0, 0.5), 30)
        img = ST.hook_ui(img, t, "PAPA CAN FLY?!", (232, 52, 52))
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)


# ---------------- thumbnails: 3 ideas, keep the strongest ----------------
def _papa_hand(s, x, feet, arm=175):
    ang = math.radians(arm); return x - 350 * s + (455 + 140 * math.sin(ang)) * s, feet - 900 * s + (625 + 140 * math.cos(ang)) * s

def thumb_a(path):
    """Papa flying high under a giant kite (legs dangling), tiny park far below, Maple close in the corner; sky burst."""
    img = S.burst(W, H, (120, 200, 255), (60, 140, 235), 1100, 380).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([-300, 960, 1300, 1500], fill=(110, 200, 90), outline=OUTL, width=8)
    for k, hx0 in enumerate([150, 330, 820]): house(d, hx0, 1010 + 10 * k, [(255, 150, 150), (255, 215, 90), (150, 200, 255)][k], (200, 80, 80), 0.35)
    S.sticker(img, "kid", 0.24, 560, 1050, 8, arm=165, arm_l=-165, mouth=1.0, brows=1, look=(10, -20)); d = ImageDraw.Draw(img)
    for (cx, cy) in [(260, 560), (1500, 900)]: d.ellipse([cx - 170, cy - 55, cx + 170, cy + 55], fill=(255, 255, 255))
    s, x, feet = 0.95, 1080, 900
    hx, hy = _papa_hand(s, x, feet); kx, ky = hx + 230, 140
    string(d, (hx, hy), (kx, ky + 110), 10); kite(d, kx, ky, 1.45, 18, 0.3)
    for k in range(5): d.line([(x - 150 + k * 75, feet + 20), (x - 150 + k * 75, feet + 120 + 40 * (k % 2))], fill=(255, 255, 255), width=12)
    S.sticker(img, "papa", s, x, feet, 16, tilt=-6, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, 26)); d = ImageDraw.Draw(img)
    d.line([(1232, 500), (kx - 10, ky + 230)], fill=OUTL, width=9); d.line([(1232, 500), (kx - 10, ky + 230)], fill=(255, 255, 255), width=4)
    d.ellipse([1200, 470, 1262, 532], fill=(120, 170, 230), outline=OUTL, width=6)
    S.maple_sticker(img, 1.0, 1700, 1230, 14, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(-14, -24)); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PAPA", "CAN FLY?!"], 420, 40, [150, 150], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 420, 520, "WHOOOSH!", (45, 110, 230), 1.15)
    return S.thumb_save(img, path)

def thumb_b(path):
    """Maple ZOOMs in huge (new friend), Papa tiny on the kite in the sky behind; orange/yellow burst."""
    img = S.burst(W, H, (255, 200, 70), (255, 130, 40), 1300, 520).convert("RGB"); d = ImageDraw.Draw(img)
    s, x, feet = 0.45, 480, 640
    hx, hy = _papa_hand(s, x, feet); string(d, (hx, hy), (hx + 120, 150), 6); kite(d, hx + 120, 100, 0.8, 18, 0.3)
    S.sticker(img, "papa", s, x, feet, 10, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, -24)); d = ImageDraw.Draw(img)
    for k in range(5):
        yy = 420 + k * 120; d.line([(320, yy), (760 - 40 * (k % 2), yy)], fill=(255, 255, 255), width=18)
    S.maple_sticker(img, 1.45, 1300, 1260, 16, mouth=1.0, laugh=True, arm=165, arm_l=-120); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["NEW", "FRIEND!"], 430, 640, [150, 150], [(255, 255, 255), (150, 72, 205)])
    B.bubble(d, 1500, 120, "ZOOM ZOOM!", (150, 72, 205), 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """Papa hanging upside-down from the tree, kite stuck on his face; Barsy + Maple shocked below."""
    img = S.burst(W, H, (150, 230, 120), (70, 175, 80), 960, 500).convert("RGB")
    P = B.char_layer("papa", 0.95, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, -20)).transpose(Image.FLIP_TOP_BOTTOM)
    from PIL import ImageFilter
    m = Image.fromarray(np.array(P)[:, :, 3]).filter(ImageFilter.MaxFilter(33)); Wt = Image.new("RGBA", P.size, (255, 255, 255, 0)); Wt.putalpha(m)
    pos = (int(980 - P.width / 2), 40); img.paste(Wt, pos, Wt); img.paste(P, pos, P); d = ImageDraw.Draw(img)
    d.rectangle([380, -20, 1600, 60], fill=(140, 90, 50), outline=OUTL, width=8)
    for k in range(12):
        cx = 300 + k * 120; d.ellipse([cx - 120, -120, cx + 120, 150 + 30 * (k % 2)], fill=(60, 160, 70), outline=OUTL, width=7)
    for k in range(10): leaf(d, 330 + k * 140, 140 + 30 * (k % 3), 40, k * 0.9)
    kite(d, 1180, 800, 0.9, 160, 0.2)
    S.sticker(img, "kid", 0.85, 330, 1230, 14, arm=165, arm_l=-165, mouth=1.0, brows=1, mirror=True, look=(10, -20))
    S.maple_sticker(img, 0.9, 1640, 1230, 14, mouth=1.0, shock=True, arm=160, arm_l=-160, look=(-10, -20)); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["OOPS,", "PAPA!"], 300, 230, [140, 160], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1600, 330, "HELP!", (232, 52, 52), 1.2)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)          # A kept: Papa flying under the giant kite = the story's big problem, clearest at 320x180

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1)); print(TL.table())
    K.main(sys.modules[__name__], "papas_runaway_kite", (W, H))
