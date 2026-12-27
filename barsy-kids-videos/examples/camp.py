"""Camping Night Mystery! Who Took the Marshmallows? — 16:9 STORY cartoon, ~8.2 min (2026-12-11, long #2).
Night campsite in the woods: tent, campfire, lake, pine trees, an owl, lots of stars. Maple the Fox and Pip the Penguin return.
Story: camping time! -> SONG 1 "Camping Under the Stars" (original) -> Papa builds the tent (it falls on him: TENT GHOST)
-> stuck in the sleeping bag, HOP HOP -> lantern shadow puppets "What is it?" (bunny / bird / duck) -> sub BONK ->
the marshmallows are GONE! -> FROGGY'S TURN finds clues (tiny paw prints + flipper prints) -> TRAP 1 box trap (catches Papa)
-> TRAP 2 Papa keeps watch, falls asleep, count the marshmallows 5..1 as they vanish -> TRAP 3 the owl says HOO, Papa jumps
into the lake SPLASH -> sad -> TWIST: a two-headed MONSTER shadow on the tent! -> it's Maple carrying Pip: "SURPRISE! We came
camping too!" They made a GIANT marshmallow -> roasting, Papa's marshmallow puffs up onto his face -> SONG 2 "Look Up, Look Up"
(calm, original) -> star quiz (stars make... Papa's MUSTACHE!) -> shooting-star wish -> rain! race to the tent -> glow-stick
party (reprise) -> subscribe outro.
Hook (first 5 s): the monster shadow on the glowing tent, Papa screams, marshmallows fly -> "How did THIS happen?!"."""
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
TX, TY = 330, FL          # tent centre-bottom
FIREX = 930               # campfire
BX, KS = 690, 0.62
PX, PS = 1170, 0.74
FX, FS = 1450, 0.5
MX, MS = 1480, 0.53
IX, IS = 1700, 0.5
OWL = (1790, 395)
MCOL = (255, 250, 245)

# ---------------- songs (original) ----------------
mel = S.mel
SONG1 = [
    mel("Camp ~ing, camp ~ing, un ~der the stars!", "C5 E5 G5 E5 F5 A5 G5 C5", "1 .5 1 .5 1 .5 .5 3"),
    mel("Pitch the tent and light the lan ~tern!", "D5 D5 E5 F5 E5 D5 E5 C5", ".5 .5 1 .5 .5 .5 .5 3"),
    mel("Toast a marsh ~mal ~low, yum, yum, yum!", "E5 F5 G5 A5 G5 E5 G5 C6", ".5 .5 .5 .5 1 .5 .5 3"),
    mel("Camp ~ing, camp ~ing, fun for ev ~'ry ~one!", "C6 A5 G5 E5 F5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 .5 .5 2.5"),
    mel("Camp ~ing, camp ~ing, un ~der the stars!", "C5 E5 G5 E5 F5 A5 G5 C5", "1 .5 1 .5 1 .5 .5 3"),
    mel("Hear the owl say hoo, hoo, hoo!", "D5 D5 E5 F5 A5 A5 A5", ".5 .5 1 .5 1 1 2.5"),
    mel("Hear the frog ~gy say rib ~bit!", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 .5 3"),
    mel("Camp ~ing, camp ~ing, fun for ev ~'ry ~one!", "C6 A5 G5 E5 F5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 .5 .5 2.5"),
]
SONG2 = [   # calm star song
    mel("Look up, look up, the stars are bright,", "E5 D5 E5 D5 C5 D5 E5 G5", "1 1 1 1 .5 .5 1 2"),
    mel("Twink ~le, twink ~le, through the night.", "G5 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 1 1 3"),
    mel("The moon says hel ~lo, the owl says hoo,", "C5 D5 E5 G5 E5 C5 D5 E5 D5", ".5 .5 1 .5 .5 .5 .5 .5 2"),
    mel("Good ~night, good ~night, I love you!", "E5 G5 E5 G5 A5 G5 C6", "1 1 1 1 .5 .5 3"),
    mel("Look up, look up, the stars are bright,", "E5 D5 E5 D5 C5 D5 E5 G5", "1 1 1 1 .5 .5 1 2"),
    mel("Make a wish and hold it tight.", "G5 A5 G5 E5 D5 E5 C5", ".5 .5 1 .5 .5 1 3"),
]
SONG3 = [   # party reprise, same tune as song 1
    mel("Camp ~ing, camp ~ing, dance un ~der the stars!", "C5 E5 G5 E5 G5 F5 A5 G5 C5", "1 .5 1 .5 .5 .5 .5 .5 2.5"),
    mel("Wave your glow ~stick, round and round!", "D5 D5 E5 F5 E5 D5 C5", ".5 .5 1 .5 1 .5 3"),
    mel("Jump up high and touch the moon!", "E5 E5 F5 G5 A5 G5 C6", ".5 .5 .5 .5 1 1 3"),
    mel("Camp ~ing, camp ~ing, fun for ev ~'ry ~one!", "C6 A5 G5 E5 F5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 .5 .5 2.5"),
    mel("Camp ~ing, camp ~ing, dance un ~der the stars!", "C5 E5 G5 E5 G5 F5 A5 G5 C5", "1 .5 1 .5 .5 .5 .5 .5 2.5"),
    mel("Hop like Frog ~gy, slide like Pip!", "D5 D5 E5 F5 E5 D5 C5", ".5 .5 1 .5 .5 .5 3"),
    mel("Zoom like Ma ~ple, ZOOM, ZOOM, ZOOM!", "E5 E5 F5 G5 A5 G5 C6", ".5 .5 .5 .5 1 1 3"),
    mel("Camp ~ing, camp ~ing, fun for ev ~'ry ~one!", "C6 A5 G5 E5 F5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 .5 .5 2.5"),
]
BPM1, BPM2, BPM3 = 120, 92, 128
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("song1", slen(SONG1, BPM1) + 2.0), ("tent", 24.0),
         ("bag", 18.0), ("shadow", 26.0), ("bonk", 3.4), ("snack", 12.0), ("gone", 14.0), ("froggy", 22.0), ("search", 22.0),
         ("trap1", 20.0), ("trap2", 24.0), ("trap3", 20.0), ("sad", 9.0), ("twist", 26.0), ("meet", 24.0),
         ("roast", 20.0), ("song2", slen(SONG2, BPM2) + 2.5), ("quiz", 15.0), ("wish", 12.0), ("rain", 30.0),
         ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
HOOK_BEAT, HOOK_U = "twist", 3.6
MON_T = 4.0                   # u in "twist" when the monster shadow appears

DLG = [
    ("open", 1.6, "kid", "Yay! Camping time!"), ("open", 4.6, "papa", "I'm the camping KING!"), ("open", 8.0, "frog", "Ribbit! Look at the stars!"),
    ("tent", 0.6, "papa", "First, the tent! Easy!"), ("tent", 9.4, "kid", "Papa? Where are you?"), ("tent", 14.4, "kid", "A tent ghost!"),
    ("tent", 19.0, "papa", "It's just me!"),
    ("bag", 0.6, "papa", "Now my sleeping bag..."), ("bag", 5.4, "papa", "I'm stuck!"), ("bag", 12.4, "kid", "Hop, Papa, hop!"),
    ("shadow", 0.6, "papa", "Shadow puppets! What is it?"), ("shadow", 6.4, "kid", "A bunny!"), ("shadow", 13.0, "kid", "A bird!"),
    ("shadow", 19.6, "kid", "A cat with a mustache?"), ("shadow", 22.4, "papa", "No! It's ME!"),
    ("snack", 0.6, "kid", "Can we have marshmallows?"), ("snack", 4.0, "papa", "Yes! I'll get sticks!"),
    ("gone", 1.4, "papa", "Here are the sticks!"), ("gone", 5.0, "kid", "The marshmallows are GONE!"), ("gone", 9.4, "papa", "Who took them?!"),
    ("froggy", 0.9, "frog", "Ribbit! I'll find a clue!"), ("froggy", 6.4, "star", "Where is Froggy?"), ("froggy", 13.4, "frog", "Footprints! Ribbit!"),
    ("froggy", 17.0, "kid", "Little paws... and little flippers?"),
    ("search", 0.6, "papa", "Let's search with my flashlight!"), ("search", 10.8, "kid", "Eyes! In the bush!"), ("search", 16.4, "kid", "Fireflies! So pretty!"),
    ("trap1", 0.6, "papa", "I'll make a trap!"), ("trap1", 7.4, "papa", "Let me check it..."), ("trap1", 14.6, "kid", "Papa, you caught YOU!"),
    ("trap2", 0.6, "papa", "I'll keep watch all night!"), ("trap2", 5.4, "star", "Let's count the marshmallows!"), ("trap2", 19.4, "kid", "Papa! Wake up!"),
    ("trap2", 21.6, "papa", "Huh? I'm awake!"),
    ("trap3", 0.6, "papa", "Shh... I'll look by the lake."), ("trap3", 12.8, "kid", "It's just an owl, Papa!"), ("trap3", 15.6, "papa", "Brrr! Wet AND cold!"),
    ("sad", 1.4, "kid", "No marshmallows..."), ("sad", 5.0, "papa", "Not even one..."),
    ("twist", 1.0, "kid", "What's that noise?"), ("twist", 8.4, "papa", "A MONSTER!"),
    ("twist", 15.6, "maple", "SURPRISE! It's us!"), ("twist", 19.0, "pip", "We came camping too!"),
    ("meet", 0.8, "kid", "Maple! Pip!"), ("meet", 5.6, "maple", "We made something for you!"), ("meet", 12.6, "pip", "A GIANT marshmallow!"),
    ("meet", 16.4, "papa", "So YOU took them!"),
    ("roast", 0.6, "maple", "Not too close to the fire!"), ("roast", 6.4, "kid", "Mmm! Yummy!"), ("roast", 9.8, "papa", "Mine is getting BIG..."),
    ("roast", 15.0, "pip", "A marshmallow mask!"),
    ("quiz", 0.6, "kid", "Look! The stars make a shape!"),
    ("wish", 0.8, "pip", "A shooting star! Make a wish!"), ("wish", 6.6, "papa", "I wish... for more marshmallows!"),
    ("rain", 0.6, "kid", "Uh-oh! Rain!"), ("rain", 3.0, "maple", "Into the tent! ZOOM!"), ("rain", 18.6, "papa", "Wait for me!"),
    ("rain", 25.0, "kid", "The rain stopped!"),
    ("outro", 0.6, "maple", "Best camping night ever!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def scream(seed=5): return K.word([(0, "a"), (0.6, "a"), (1, "i")], [(0, 300), (0.3, 620), (1, 520)], 1.1, 0.7, seed)
def hoo(mix, st, amp=0.22):
    for k in range(2): mix.tone(st + k * 0.5, 392 if k == 0 else 330, 0.4, amp, "flute")
def snore(dur=1.6, amp=0.3, seed=2):
    rs = np.random.RandomState(seed); n = int(dur * K.SR); tt = np.arange(n) / K.SR
    env = np.sin(np.pi * tt / dur) ** 2; f = 90 + 30 * np.sin(2 * np.pi * 0.5 * tt)
    return amp * env * (0.6 * np.sin(2 * np.pi * np.cumsum(f) / K.SR) + 0.4 * np.convolve(rs.randn(n), np.ones(30) / 30, mode="same") * 3)
def crickets(mix, a, b, amp=0.035):
    st = a
    while st < b - 0.3:
        for j in range(3): mix.tone(st + j * 0.06, 4200, 0.04, amp, "pluck")
        st += 0.9
def rain_snd(dur, amp=0.18, seed=7):
    rs = np.random.RandomState(seed); n = int(dur * K.SR); tt = np.arange(n) / K.SR
    nz = rs.randn(n); hi = nz - np.convolve(nz, np.ones(4) / 4, mode="same")
    return amp * hi * np.clip(tt / 0.8, 0, 1) * np.clip((dur - tt) / 0.8, 0, 1)
def zip_snd(amp=0.25):
    tt = np.arange(int(0.5 * K.SR)) / K.SR; rs = np.random.RandomState(1)
    return amp * rs.randn(len(tt)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 60 * tt))) * np.sin(np.pi * tt / 0.5)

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

A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.35, 100); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1); crickets(mix, T, T + 12)
    mix.add(T + 2.0, B.word_yay(), 1.0, mouth="kid"); hoo(mix, T + 10.0)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 5: hoo(mix, L["starts"][4], 0.12)
@a
def A_tent(mix, T):
    ST.bed(mix, T, T + 24, "happy", 0.35, 126); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.tone(T + 2.0 + k * 0.6, 200 + 40 * k, 0.15, 0.12, "pluck"); mix.thud(T + 2.05 + k * 0.6, 0.15)
    mix.add(T + 6.0, S.whistle_slide(1200, 200, 1.0, 0.15)); mix.add(T + 7.0, S.whoosh(0.6, 0.4)); mix.thud(T + 7.2, 0.7)
    mix.add(T + 7.5, whoa(), 0.9, mouth="papa")
    for k in range(8): mix.tone(T + 11.0 + k * 0.5, 300 if k % 2 else 360, 0.2, 0.1, "toy")
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.pop(T + 18.6, 0.5)
@a
def A_bag(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.35, 132); mix.add(T + 2.0, zip_snd()); mix.add(T + 4.0, zip_snd(0.2))
    for k in range(14): mix.boing(T + 7.0 + k * 0.5, 0.18)
    mix.thud(T + 14.4, 0.6); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_shadow(mix, T):
    ST.bed(mix, T, T + 26, "calm", 0.35, 100); mix.chime(T + 0.4, (783.99, 1046.5), 0.08)
    for st in (3.0, 9.6, 16.2): mix.pop(T + st, 0.4); mix.riser(T + st + 0.4, 2.0, 0.06)
    for st in (6.4, 13.0, 19.6): mix.chime(T + st, (1046.5, 1318.5), 0.08); mix.add(T + st + 0.2, B.word_yay(), 0.6, mouth="kid")
    for k in range(2): mix.tone(T + 10.6 + k * 0.4, 1500 - 300 * k, 0.15, 0.1, "flute")
    mix.tone(T + 17.2, 330, 0.15, 0.1, "toy"); mix.tone(T + 17.5, 330, 0.15, 0.1, "toy")
    mix.add(T + 23.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_snack(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.35, 124); mix.chime(T + 1.0, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(5): mix.pop(T + 1.4 + k * 0.2, 0.25)
    for k in range(6): mix.thud(T + 6.0 + k * 0.3, 0.1)
@a
def A_gone(mix, T):
    ST.bed(mix, T, T + 4.0, "happy", 0.3, 124); mix.scratch(T + 4.2, 0.3); mix.gong(T + 4.6, 0.3)
    mix.tone(T + 5.0, 220, 1.0, 0.15, "bass"); ST.bed(mix, T + 5.0, T + 14, "sneaky", 0.45, 104)
    mix.add(T + 10.0, S.whistle_slide(900, 300, 0.8, 0.1))
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 22, "sneaky", 0.45, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.boing(T + 2.0 + k * 0.5, 0.3)
    mix.pop(T + 4.4, 0.4); mix.pop(T + 11.0, 0.5); mix.add(T + 11.2, B.word_hey(), 0.9, mouth="frog")
    for k in range(6): mix.tone(T + 13.4 + k * 0.4, 600 + 60 * k, 0.1, 0.08, "glock")
@a
def A_search(mix, T):
    ST.bed(mix, T, T + 14, "sneaky", 0.45, 104); crickets(mix, T, T + 22)
    for k in range(2): mix.add(T + 2.0 + k * 4.0, S.whoosh(0.8, 0.2, seed=k))
    mix.gong(T + 10.0, 0.25); mix.tone(T + 10.0, 110, 1.0, 0.2, "bass"); mix.add(T + 11.6, whoa(12), 0.8, mouth="papa")
    for k in range(8): mix.tone(T + 14.0 + k * 0.25, NOTE[["C6", "E6", "G6", "E6", "D6", "F6", "A6", "C7"][k]] if "C7" in NOTE else 1046.5 + 100 * k, 0.2, 0.06, "glock")
    ST.bed(mix, T + 14.0, T + 22, "calm", 0.35, 96); mix.add(T + 17.0, B.word_wow(), 0.8, mouth="kid")

@a
def A_trap1(mix, T):
    ST.bed(mix, T, T + 20, "sneaky", 0.45, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.thud(T + 2.0 + k * 0.4, 0.15)
    mix.chime(T + 5.0, (1046.5, 1318.5), 0.07); mix.tone(T + 9.0, 300, 0.2, 0.1, "toy")
    mix.add(T + 10.6, S.whoosh(0.3, 0.4)); mix.thud(T + 10.9, 0.8); mix.add(T + 11.2, whoa(4), 0.8, mouth="papa")
    for k in range(6): mix.thud(T + 12.4 + k * 0.4, 0.15)
    mix.add(T + 15.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_trap2(mix, T):
    ST.bed(mix, T, T + 24, "calm", 0.3, 80); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.tone(T + 6.6 + k * 1.2, NOTE[["G5", "F5", "E5", "D5", "C5"][k]], 0.3, 0.12, "glock")
    for k in range(3): mix.add(T + 12.0 + k * 2.2, snore(1.8, 0.3, k), 1.0)
    for k in range(4): mix.add(T + 13.0 + k * 1.2, S.whoosh(0.25, 0.3, seed=k))
    mix.add(T + 19.4, S.whistle_slide(500, 1500, 0.4)); mix.boing(T + 20.6, 0.5); mix.add(T + 22.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_trap3(mix, T):
    ST.bed(mix, T, T + 8, "sneaky", 0.45, 100); S.banner_sfx(mix, T + 0.2, 0.5)
    hoo(mix, T + 8.0, 0.35); mix.add(T + 8.6, scream(6), 1.0, mouth="papa"); mix.add(T + 9.0, S.whistle_slide(500, 1600, 0.6))
    mix.add(T + 10.2, S.splash(1.4, 1.0)); mix.thud(T + 10.2, 0.6)
    ST.bed(mix, T + 11.0, T + 20, "happy", 0.35, 120); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 16.0 + k * 0.12, 1200, 0.06, 0.06, "pluck")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4); crickets(mix, T, T + 9)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + MON_T, "sneaky", 0.5, 96)
    for k in range(4): mix.thud(T + 1.0 + k * 0.6, 0.2)
    mix.gong(T + MON_T, 0.5); mix.tone(T + MON_T, 110, 1.5, 0.25, "bass"); mix.riser(T + MON_T + 0.4, 2.5, 0.12)
    mix.add(T + MON_T + 0.5, scream(8), 1.2, mouth="papa"); mix.add(T + MON_T + 0.8, S.whoosh(0.6, 0.5, up=True))
    for k in range(5): mix.pop(T + MON_T + 1.0 + k * 0.15, 0.3)
    mix.add(T + 9.0, whoa(9), 0.9, mouth="papa")
    for k in range(6): mix.tone(T + 10.0 + k * 0.5, 200 + 10 * k, 0.2, 0.12, "toy")
    mix.add(T + 13.6, zip_snd(0.3)); mix.chime(T + 14.8, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12)
    ST.bed(mix, T + 14.8, T + 26, "happy", 0.38, 132); mix.add(T + 15.0, B.word_yay(), 1.0, mouth="kid"); S.slide_sfx(mix, T + 21.0, 0.2)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.38, 128); mix.add(T + 1.0, B.word_yay(), 1.0, mouth="kid")
    for k in range(4): mix.thud(T + 7.0 + k * 0.5, 0.25)
    mix.chime(T + 11.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(T + 11.4, B.word_wow(), 0.9, mouth="kid")
    mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_roast(mix, T):
    ST.bed(mix, T, T + 20, "calm", 0.35, 104); crickets(mix, T, T + 20)
    for k in range(6): mix.riser(T + 10.0 + k * 0.5, 0.4, 0.05)
    mix.add(T + 13.0, S.whoosh(0.4, 0.4, up=True)); mix.add(T + 13.4, S.splat(0.6)); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["kid", "kid", "all", "all", "kid", "all"], chords=("C", "Am", "F", "G"), style="soft", gain=0.75)
    crickets(mix, T, T + TL.dur["song2"], 0.025)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 2.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.chime(T + 11.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 11.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_wish(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.35, 92); mix.add(T + 0.4, S.whistle_slide(2400, 1200, 1.2, 0.12)); mix.chime(T + 1.2, (1568.0, 2093.0, 2637.0), 0.1)
    mix.add(T + 9.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_rain(mix, T):
    mix.add(T + 0.2, rain_snd(24.0, 0.16)); mix.thud(T + 0.4, 0.3); ST.bed(mix, T + 1.0, T + 24, "chase", 0.38)
    mix.add(T + 3.4, S.whoosh(0.6, 0.4)); S.slide_sfx(mix, T + 5.0, 0.2)
    for k in range(10): mix.boing(T + 9.0 + k * 0.45, 0.15)
    mix.add(T + 19.8, S.splat(0.7)); mix.add(T + 20.0, whoa(11), 0.9, mouth="papa"); mix.thud(T + 21.4, 0.5)
    mix.chime(T + 25.0, (1046.5, 1318.5, 1568.0), 0.1); mix.add(T + 25.6, B.word_yay(), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); mix.add(e + 5.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    hoo(mix, T + 12.0)

MOUTH = {}

# ---------------- props ----------------
def marsh(d, x, y, s=1.0, toast=0.0, rot=0.0):
    if s <= 0.05: return
    w, h = 34 * s, 40 * s
    col = tuple(int(c * (1 - toast) + tc * toast) for c, tc in zip(MCOL, (215, 150, 80)))
    d.rounded_rectangle([x - w, y - h, x + w, y + h], radius=int(16 * s), fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.ellipse([x - w * 0.6, y - h * 0.7, x - w * 0.1, y - h * 0.35], fill=(255, 255, 255))

def marsh_bag(d, x, y, n):
    for k in range(n):
        marsh(d, x - 50 + (k % 3) * 50 + (25 if k >= 3 else 0), y - 110 - (k // 3) * 55, 0.85)
    d.polygon([(x - 95, y), (x + 95, y), (x + 80, y - 110), (x - 80, y - 110)], fill=(232, 80, 150), outline=OUTL); d.line([(x - 95, y), (x + 95, y), (x + 80, y - 110), (x - 80, y - 110), (x - 95, y)], fill=OUTL, width=5)
    marsh(d, x, y - 55, 0.7)

def stick(d, x0, y0, x1, y1): d.line([(x0, y0), (x1, y1)], fill=OUTL, width=14); d.line([(x0, y0), (x1, y1)], fill=(160, 110, 60), width=8)

def campfire(d, x, y, t, k=1.0):
    for (dx, ang) in ((-70, -0.25), (70, 0.25)):
        d.line([(x + dx, y + 10), (x - dx * 0.6, y - 30)], fill=OUTL, width=40); d.line([(x + dx, y + 10), (x - dx * 0.6, y - 30)], fill=(140, 90, 50), width=30)
    for j in range(7):
        a = j * math.pi / 3.5; d.ellipse([x + 120 * math.cos(a) - 26, y + 10 + 26 * math.sin(a) - 20, x + 120 * math.cos(a) + 26, y + 10 + 26 * math.sin(a) + 20], fill=(150, 150, 160), outline=OUTL, width=4)
    if k <= 0.02: return
    for (sc_, col) in ((1.0, (255, 120, 40)), (0.7, (255, 190, 50)), (0.4, (255, 240, 160))):
        hgt = (150 + 25 * math.sin(t * 9) + 15 * math.sin(t * 23)) * sc_ * k; wd = 85 * sc_ * (0.6 + 0.4 * k)
        P = [(x - wd, y - 10)]
        for i in range(5):
            f = (i + 0.5) / 5; P.append((x - wd + 2 * wd * f, y - 10 - hgt * (0.55 + 0.45 * math.sin(math.pi * f)) - 18 * math.sin(t * 11 + i * 2)))
        P.append((x + wd, y - 10)); d.polygon(P, fill=col)
    for i in range(5):
        ph = (t * 0.8 + i * 0.21) % 1; sx = x + 50 * math.sin(i * 2.1 + t * 2) * ph; sy = y - 120 - 260 * ph
        d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(255, 220, 120))

def lantern(d, x, y, on=True):
    d.arc([x - 30, y - 110, x + 30, y - 50], 180, 360, fill=OUTL, width=6)
    d.rounded_rectangle([x - 40, y - 85, x + 40, y], radius=12, fill=(255, 230, 140) if on else (180, 170, 140), outline=OUTL, width=5)
    d.rectangle([x - 46, y - 92, x + 46, y - 78], fill=(60, 140, 80), outline=OUTL, width=4); d.rectangle([x - 46, y - 8, x + 46, y + 6], fill=(60, 140, 80), outline=OUTL, width=4)
    if on: d.ellipse([x - 14, y - 58, x + 14, y - 22], fill=(255, 250, 210))

def tent_poly(flat=0.0, wob=0.0):
    h = 430 * (1 - flat) + 70 * flat; w = 260 + 40 * flat
    return [(TX - w, TY), (TX + wob * 30, TY - h), (TX + w, TY)]

def tent(d, img, flat=0.0, wob=0.0, glow=0.0, flap=0.0):
    P = tent_poly(flat, wob)
    col = (232, 120, 60) if glow < 0.05 else tuple(int(c * (1 - glow) + g * glow) for c, g in zip((232, 120, 60), (255, 200, 110)))
    d.polygon(P, fill=col, outline=OUTL); d.line(P + P[:1], fill=OUTL, width=8)
    if flat < 0.5:
        top = P[1]
        dk = (150, 70, 40) if glow < 0.05 else (230, 150, 80)
        op = 90 + 150 * flap
        d.polygon([(TX - op * (1 - flat), TY), (top[0], top[1] + 80), (TX + op * (1 - flat), TY)], fill=dk if flap < 0.1 else (40, 30, 50), outline=OUTL)
        d.line([top, (TX, TY)], fill=OUTL, width=5)
        d.line([(top[0], top[1]), (top[0], top[1] - 40)], fill=OUTL, width=10)
        d.polygon([(top[0], top[1] - 40), (top[0] + 50, top[1] - 28), (top[0], top[1] - 16)], fill=(255, 215, 60), outline=OUTL)
    for px in (TX - 300, TX + 300): d.line([(px, TY + 10), (P[1][0], P[1][1] + 6)], fill=(230, 230, 240), width=3)

def owl(d, x, y, t, awake=1.0, hoo_=False):
    d.ellipse([x - 70, y - 90, x + 70, y + 80], fill=(150, 105, 70), outline=OUTL, width=6)
    d.ellipse([x - 48, y - 20, x + 48, y + 72], fill=(225, 200, 160))
    for sx in (-1, 1):
        d.polygon([(x + sx * 40, y - 80), (x + sx * 64, y - 130), (x + sx * 70, y - 70)], fill=(150, 105, 70), outline=OUTL)
        ex = x + sx * 32; d.ellipse([ex - 30, y - 70, ex + 30, y - 10], fill=(255, 255, 255), outline=OUTL, width=4)
        if awake > 0.5: d.ellipse([ex - 12, y - 52, ex + 12, y - 28], fill=OUTL)
        else: d.line([(ex - 20, y - 40), (ex + 20, y - 40)], fill=OUTL, width=5)
    d.polygon([(x - 12, y - 18), (x + 12, y - 18), (x, y + 6 + (10 if hoo_ else 0))], fill=(255, 180, 40), outline=OUTL)

def box_trap(d, x, y, prop=1.0, s=1.0):
    """cardboard box propped up by a stick (prop 1) or down (prop 0)."""
    lift = 140 * prop
    d.polygon([(x - 130, y - lift * 0.0), (x + 130, y - lift), (x + 130, y - lift - 200), (x - 130, y - 200 - lift * 0.0)], fill=(205, 160, 105), outline=OUTL)
    d.line([(x - 130, y), (x + 130, y - lift), (x + 130, y - lift - 200), (x - 130, y - 200), (x - 130, y)], fill=OUTL, width=6)
    d.line([(x - 30, y - 100 - lift * 0.5), (x + 30, y - 100 - lift * 0.5)], fill=(160, 110, 60), width=8)
    if prop > 0.5: stick(d, x + 110, y, x + 115, y - lift + 5)

def flashlight(d, x, y, ang, on=True, L=520):
    c, sn = math.cos(ang), math.sin(ang)
    if on:
        tip = (x + c * 60, y + sn * 60)
        P = [tip, (tip[0] + c * L - sn * 150, tip[1] + sn * L + c * 150), (tip[0] + c * L + sn * 150, tip[1] + sn * L - c * 150)]
        d.polygon(P, fill=(255, 245, 190))
    d.line([(x - c * 20, y - sn * 20), (x + c * 60, y + sn * 60)], fill=OUTL, width=34); d.line([(x - c * 20, y - sn * 20), (x + c * 60, y + sn * 60)], fill=(232, 52, 52), width=24)

def prints(d, x0, x1, y, k, kind="paw"):
    n = 7
    for i in range(int(n * k)):
        x = x0 + (x1 - x0) * i / (n - 1); yy = y + (14 if i % 2 else -14)
        if kind == "paw":
            d.ellipse([x - 16, yy - 12, x + 16, yy + 14], fill=(90, 70, 60))
            for j in range(3): d.ellipse([x - 20 + j * 14, yy - 30, x - 10 + j * 14, yy - 18], fill=(90, 70, 60))
        else:
            d.polygon([(x - 6, yy + 12), (x - 26, yy - 20), (x, yy - 8), (x + 26, yy - 20), (x + 6, yy + 12)], fill=(240, 140, 40), outline=OUTL)

def bag_over(d, a, col=(60, 140, 230)):
    """sleeping bag drawn over Papa/kid up to the neck."""
    s = a["s"]; x = a["x"]; neck = B.head_y(s, a["feet"]) + 170 * s; feet = a["feet"] + 10
    w = 230 * s
    d.rounded_rectangle([x - w, neck, x + w, feet], radius=int(90 * s), fill=col, outline=OUTL, width=7)
    d.line([(x + w * 0.45, neck + 30), (x + w * 0.45, feet - 40)], fill=(255, 215, 60), width=6)
    d.rounded_rectangle([x - w - 10, neck - 10, x + w + 10, neck + 50], radius=24, fill=(255, 215, 60), outline=OUTL, width=6)

def giant_marsh(d, x, y, s, t=0.0):
    """a GIANT marshmallow: puffy cylinder with a toasty top and sparkles. (x, y) = centre."""
    w, h = 130 * s, 120 * s
    d.rounded_rectangle([x - w, y - h, x + w, y + h], radius=int(60 * s), fill=(255, 245, 240), outline=OUTL, width=8)
    d.ellipse([x - w + 6, y - h - 40 * s, x + w - 6, y - h + 50 * s], fill=(255, 225, 200), outline=OUTL, width=7)
    d.ellipse([x - w * 0.5, y - h - 15 * s, x + w * 0.3, y - h + 20 * s], fill=(235, 180, 120))
    d.ellipse([x - w * 0.75, y - h * 0.5, x - w * 0.45, y + h * 0.4], fill=(255, 255, 255))
    for k in range(4):
        a = t * 2 + k * 1.6; B.star(d, x + (w + 40) * math.cos(a), y - 40 + (h + 30) * math.sin(a) * 0.6, 18, (255, 235, 120))

def glowstick(d, x, y, ang, col):
    c, sn = math.cos(ang), math.sin(ang)
    d.line([(x - c * 60, y - sn * 60), (x + c * 60, y + sn * 60)], fill=tuple(min(255, v + 80) for v in col), width=30)
    d.line([(x - c * 60, y - sn * 60), (x + c * 60, y + sn * 60)], fill=col, width=18)

GLOW = [(80, 255, 120), (255, 80, 200), (80, 200, 255), (255, 230, 60)]

def mustache_stars(d, k, t):
    pts = [(560, 250), (650, 200), (760, 190), (860, 240), (960, 290), (1060, 240), (1160, 190), (1270, 200), (1360, 250)]
    for i, (x, y) in enumerate(pts):
        r = 16 + 3 * math.sin(t * 4 + i); B.star(d, x, y, r, (255, 240, 150))
    if k > 0:
        n = int((len(pts) - 1) * k)
        for i in range(n): d.line([pts[i], pts[i + 1]], fill=(255, 255, 255), width=6)

# ---------------- background (night) ----------------
def make_night():
    img = B.gradient(W, H, (20, 30, 85), (70, 90, 170)).convert("RGB"); d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for i in range(140):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 560); r = rnd.choice([2, 2, 3, 4]); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 230))
    d.ellipse([1440, 70, 1600, 230], fill=(255, 245, 200)); d.ellipse([1490, 60, 1640, 210], fill=(25, 35, 90))   # crescent moon
    # far hills + pines
    d.ellipse([-300, 560, 1100, 900], fill=(35, 70, 80), outline=OUTL, width=4); d.ellipse([800, 560, 2300, 900], fill=(40, 80, 90), outline=OUTL, width=4)
    for (x, h) in [(80, 300), (230, 360), (1620, 380), (1900, 330), (520, 260), (1300, 250)]:
        for j in range(3):
            w = 120 - j * 30; y0 = 700 - j * h / 3
            d.polygon([(x - w, y0), (x, y0 - h / 2), (x + w, y0)], fill=(30, 100, 70), outline=OUTL)
        d.rectangle([x - 14, 700, x + 14, 730], fill=(110, 70, 40), outline=OUTL, width=3)
    # lake (right)
    d.ellipse([1380, 690, 2300, 850], fill=(45, 80, 160), outline=OUTL, width=5)
    for k in range(4): d.line([(1520 + k * 90, 740 + k * 22), (1620 + k * 90, 740 + k * 22)], fill=(150, 180, 240), width=4)
    d.rectangle([0, 760, W, H], fill=(60, 120, 70)); d.line([(0, 760), (1430, 760)], fill=OUTL, width=4)
    d.ellipse([1380, 690, 2300, 850], fill=(45, 80, 160), outline=OUTL, width=5)
    d.rectangle([1370, 770, W, 800], fill=(60, 120, 70))
    for k in range(4): d.line([(1500 + k * 90, 730 + k * 10), (1600 + k * 90, 730 + k * 10)], fill=(150, 180, 240), width=4)
    # owl tree
    x, y = OWL
    d.polygon([(x + 30, 780), (x + 50, 300), (x + 90, 300), (x + 110, 780)], fill=(110, 70, 40), outline=OUTL)
    d.line([(x - 120, y + 80), (x + 70, y + 80)], fill=OUTL, width=26); d.line([(x - 120, y + 80), (x + 70, y + 80)], fill=(110, 70, 40), width=16)
    for j in range(3):
        w = 240 - j * 50; y0 = 330 - j * 90
        d.polygon([(x + 70 - w, y0), (x + 70, y0 - 160), (x + 70 + w, y0)], fill=(30, 100, 70), outline=OUTL)
    # logs to sit on
    for lx in (560, 1330):
        d.rounded_rectangle([lx - 110, 980, lx + 110, 1040], radius=28, fill=(140, 90, 50), outline=OUTL, width=5); d.ellipse([lx + 80, 980, lx + 130, 1040], fill=(210, 170, 110), outline=OUTL, width=4)
    K.grass(d, W, 1070, 0.0, (50, 105, 60), n=80)
    return img
NIGHT = make_night()

def light_map(fire=1.0, tent_glow=0.0, flash=None):
    """per-pixel multiplier (night = dark blue, warm glow around the fire/tent)."""
    yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
    base = np.stack([np.full_like(xx, 0.74), np.full_like(xx, 0.78), np.full_like(xx, 0.92)], -1)
    if fire > 0:
        g = np.exp(-(((xx - FIREX) / 620) ** 2 + ((yy - FL) / 520) ** 2)) * fire
        base += g[..., None] * np.array([0.48, 0.34, 0.12], np.float32)
    if tent_glow > 0:
        g = np.exp(-(((xx - TX) / 420) ** 2 + ((yy - (FL - 200)) / 420) ** 2)) * tent_glow
        base += g[..., None] * np.array([0.42, 0.30, 0.08], np.float32)
    m = np.clip(base, 0, 1.15)
    return np.array(Image.fromarray((m / 1.15 * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) * (1.15 / 255)
_LM = {}
def lm(key):
    if key not in _LM: _LM[key] = light_map(*key)
    return _LM[key]

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, maple=False, pip=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(-10, 4))
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if maple: sc.actor("maple", "maple", MX, FL, MS, z=2, arm=35 + 8 * br, t=t)
    if pip: sc.actor("pip", "pip", IX, FL, IS, z=2, arm=30 + 10 * br, arm_l=-30)
    if maple and frog: sc.A["frog"].update(x=1030)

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
    u, t = sc.u, sc.t; cast(sc); sc.fire = clamp((u - 6.0) / 1.5); sc.nmarsh = 6
    sc.A["kid"].update(arm=150, arm_l=-150, feet=FL - abs(math.sin(u * 7)) * 30 * (1 < u < 4))
    if u > 4.4 and u < 7.6: sc.A["papa"].update(arm=150, arm_l=-40, look=(-30, 10))
    if u > 8.0: sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 4)) * 50)
    if u > 6.2: sc.word("WHOOSH!", FIREX, 620, 90, (255, 160, 40), u - 6.2) if u < 8 else None
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 95, "Camping Night Mystery!", 112, pop(u - 0.3, 0.4) * (1 - clamp((u - 11.2) / 0.5))))

@v
def V_sub(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, tilt=6 * sw * (1 if nm == "kid" else -1), feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    sc.owl_hoo = li == 5
    if li == 6: sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi * 2)) * 140)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, (232, 52, 52), y=200))

@v
def V_tent(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "BUILD THE TENT!"); P = sc.A["papa"]; sc.fire = 1.0
    sc.A["kid"].update(x=1330, mirror=False); sc.A["frog"].update(x=1580)
    if u < 2.0: sc.tentk = 0.0
    if u < 6.0:
        P.update(x=PX - (PX - 640) * ease(clamp(u / 1.6)), mirror=False, arm=60 + 60 * abs(math.sin(u * 5)) * (u > 2))
        sc.tentk = clamp((u - 2.0) / 3.6); sc.tentwob = 0.3 * math.sin(u * 6) * (u > 3)
        if 2.0 < u < 5.6: sc.word("TAP! TAP!", 500, 360, 90, (255, 215, 60), u - 2.0)
    elif u < 7.4:
        k = clamp((u - 6.0) / 1.2); sc.tentk = 1.0; sc.tentflat = 0.0; P.update(x=640 - 300 * k, mirror=False)
        sc.tentwob = 0.8 * math.sin(u * 14)
    else:
        # the tent falls on Papa -> TENT GHOST wanders around
        P["hide"] = True; sc.tentk = 1.0; sc.tentflat = 1.0
        q = u - 7.4
        gx = TX + 40 + 420 * math.sin(q * 0.55) if q < 11.2 else 640
        sc.over.append(lambda img, d: tent_ghost(d, gx, FL, t, q))
        if q < 0.6: sc.shake = 16 * clamp(1 - q / 0.5); sc.word("FLOP!", TX, 420, 130, (232, 120, 60), q)
        if 7.0 < q < 11.0: sc.word("A TENT GHOST!", W / 2, 300, 110, (255, 215, 60), q - 7.0)
        if q > 11.2:
            P.pop("hide", None); P.update(x=640, mirror=False, laugh=True, arm=150, arm_l=-150)
            sc.over.append(lambda img, d: tent_cape(d, 640, FL, t))
            sc.tentk = 0.0
            if q < 12.0: sc.word("POP!", 640, 360, 110, (232, 52, 52), q - 11.2)
        sc.A["kid"].update(look=(-30, 0), arm=150 if q > 7 else 30, arm_l=-150 if q > 7 else -30, laugh=q > 7)
        if q > 14.4: sc.tentk = 1.0; sc.over.clear(); P.update(laugh=False, arm=150, arm_l=-40)

def tent_ghost(d, x, feet, t, q):
    h = 380; wob = 10 * math.sin(t * 8)
    P = [(x - 170, feet)]
    for i in range(7): P.append((x - 170 + i * 340 / 6, feet - 20 * (i % 2)))
    P += [(x + 170, feet), (x + 120 + wob, feet - h * 0.7), (x + 40, feet - h), (x - 40, feet - h), (x - 120 + wob, feet - h * 0.7)]
    d.polygon(P, fill=(232, 120, 60), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=8)
    for sx in (-1, 1): d.ellipse([x + sx * 50 - 26, feet - h * 0.72 - 30, x + sx * 50 + 26, feet - h * 0.72 + 30], fill=(40, 30, 50))
    d.line([(x - 20, feet - 20), (x - 40, feet + 10)], fill=OUTL, width=10); d.line([(x + 20, feet - 20), (x + 40, feet + 10)], fill=OUTL, width=10)

def tent_cape(d, x, feet, t):
    d.polygon([(x - 220, feet), (x - 150, feet - 480), (x + 150, feet - 480), (x + 220, feet)], fill=(232, 120, 60), outline=OUTL)
    d.line([(x - 220, feet), (x - 150, feet - 480)], fill=OUTL, width=6); d.line([(x + 150, feet - 480), (x + 220, feet)], fill=OUTL, width=6)

@v
def V_bag(sc):
    u, t = sc.u, sc.t; cast(sc); sc.fire = 1.0; P = sc.A["papa"]; sc.A["frog"].update(x=1800)
    if u < 2.0: P.update(arm=120, arm_l=-120, look=(0, 20))
    if u > 1.8:
        hop = abs(math.sin((u - 7.0) * math.pi * 2)) * 90 if 7.0 < u < 14.0 else 0
        x = PX if u < 7 else PX + 420 * math.sin(math.pi * clamp((u - 7.0) / 7.0))
        P.update(x=x, feet=FL - hop, arm=0, arm_l=0, brows=1 if u > 5 else 0, mouth=0.6 if 5 < u < 7 else None)
        if P["mouth"] is None: del P["mouth"]
        if u >= 14.2:
            k = clamp((u - 14.2) / 0.4); P.update(x=PX, feet=FL, rot=-85 * k, cy=FL - 330 + 230 * k)
            if u < 15.4: sc.word("THUD!", PX, 480, 110, (255, 215, 60), u - 14.4)
        sc.over.append(lambda img, d: bag_over(d, P) if abs(P.get("rot", 0)) < 1 else bag_lying(d, P["x"], FL))
        if 7.0 < u < 14: sc.word("HOP! HOP! HOP!", W / 2, 300, 110, (80, 200, 255), u - 7.0)
    if u > 12.0: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150, feet=FL - abs(math.sin(u * 8)) * 30)

def bag_lying(d, x, feet):
    d.rounded_rectangle([x - 360, feet - 150, x + 70, feet], radius=60, fill=(60, 140, 230), outline=OUTL, width=7)
    d.rounded_rectangle([x + 30, feet - 165, x + 100, feet + 10], radius=30, fill=(255, 215, 60), outline=OUTL, width=6)

def hand_shadow(d, kind, cx, cy, s, t):
    c = (30, 25, 45)
    if s < 0.25: return
    if kind == "bunny":
        d.ellipse([cx - 110 * s, cy - 60 * s, cx + 110 * s, cy + 90 * s], fill=c)
        for sx in (-1, 1): d.ellipse([cx + sx * 50 * s - 30 * s, cy - 230 * s + 10 * math.sin(t * 6 + sx), cx + sx * 50 * s + 30 * s, cy - 40 * s], fill=c)
        d.ellipse([cx + 40 * s, cy - 20 * s, cx + 70 * s, cy + 10 * s], fill=(255, 230, 160))
    elif kind == "bird":
        fl = math.sin(t * 10) * 80 * s
        d.ellipse([cx - 60 * s, cy - 40 * s, cx + 60 * s, cy + 40 * s], fill=c)
        d.polygon([(cx - 20 * s, cy), (cx - 200 * s, cy - 40 * s - fl), (cx - 160 * s, cy + 10 * s)], fill=c)
        d.polygon([(cx + 20 * s, cy), (cx + 200 * s, cy - 40 * s - fl), (cx + 160 * s, cy + 10 * s)], fill=c)
        d.polygon([(cx + 50 * s, cy - 10 * s), (cx + 100 * s, cy), (cx + 50 * s, cy + 12 * s)], fill=c)
    else:   # Papa's own face in the light: wide head + tiny ears + a HUGE curly mustache
        d.ellipse([cx - 140 * s, cy - 110 * s, cx + 140 * s, cy + 110 * s], fill=c)
        for sx in (-1, 1): d.polygon([(cx + sx * 50 * s, cy - 100 * s), (cx + sx * 75 * s, cy - 150 * s), (cx + sx * 105 * s, cy - 80 * s)], fill=c)
        for sx in (-1, 1):
            d.ellipse([cx + sx * 100 * s - 90 * s, cy + 20 * s, cx + sx * 100 * s + 90 * s, cy + 70 * s], fill=c)
            d.ellipse([cx + sx * 200 * s - 30 * s, cy - 10 * s, cx + sx * 200 * s + 30 * s, cy + 50 * s], fill=c)

@v
def V_shadow(sc):
    u, t = sc.u, sc.t; cast(sc); sc.fire = 0.25; sc.tglow = 1.0
    P = sc.A["papa"]; P.update(x=860, mirror=False, arm=120, arm_l=-120, look=(-20, -10))
    sc.A["kid"].update(x=1240, mirror=False, look=(-30, -10)); sc.A["frog"].update(x=1500)
    sc.under.append(lambda img, d: lantern(d, 760, FL + 40))
    kinds = [(3.0, "bunny"), (9.6, "bird"), (16.2, "duck")]
    for st, kind in kinds:
        if st < u < st + 6.4:
            k = clamp((u - st) / 0.4)
            sc.over.append(lambda img, d, kind=kind, st=st: hand_shadow(d, kind, TX + 10, FL - 220, 0.9 * k, t))
            if u > st + 0.5: sc.ui.append(lambda img, d, st=st: ST.caption(d, W, "What is it? Say it!", u - st - 0.5, 95, size=60))
    if u > 6.4: sc.A["kid"].update(arm=150, arm_l=-150)
    if 19.6 < u < 22.4: sc.word("A MUSTACHE?", TX, 330, 100, (255, 215, 60), u - 19.6)
    if u > 22.4: sc.word("IT'S PAPA!", TX, 330, 110, (232, 52, 52), u - 22.4); P.update(arm=150, arm_l=-150, laugh=u > 23.6); sc.A["kid"].update(laugh=u > 23.4)

@v
def V_bonk(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, PX + 10, B.head_y(PS, FL) - 250))

@v
def V_snack(sc):
    u, t = sc.u, sc.t; cast(sc); sc.nmarsh = 6
    sc.A["kid"].update(arm=150, arm_l=-40, look=(20, 10), feet=FL - abs(math.sin(u * 8)) * 30 * (u < 3))
    if u > 1.2: sc.ui.append(lambda img, d: B.big_text(d, (MBX, MBY - 260), "YUM!", 90, (255, 215, 60), pop(u - 1.2, 0.3) * (1 - clamp((u - 3.5) / 0.4))))
    P = sc.A["papa"]
    if u > 5.4:
        k = clamp((u - 5.4) / 3.0); P.update(x=PX + 900 * ease(k), mirror=True, feet=FL - abs(math.sin(u * 10)) * 25)
    if u > 8.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Keep an eye on the marshmallows!", u - 8.4, 95, size=58))

MBX, MBY = 470, FL + 70

@v
def V_gone(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    k = clamp(u / 1.4); P.update(x=PX + 900 * (1 - ease(k)), mirror=False, arm=150)
    hx, hy = hand(P); sc.over.append(lambda img, d: [stick(d, hx - 10, hy + 10, hx + 160 - j * 40, hy - 160 + j * 20) for j in range(3)])
    sc.nmarsh = 0
    if u > 4.2:
        for nm in ("kid", "papa"): sc.A[nm].update(brows=1, look=(-20, 20))
        sc.word("GONE?!", MBX, MBY - 300, 140, (232, 52, 52), u - 4.4)
        sc.shake = 10 * clamp(1 - (u - 4.4) / 0.4)
    if u > 9.2: sc.ui.append(lambda img, d: ST.caption(d, W, "Who took the marshmallows?", u - 9.2, 95, size=62))

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; sc.nmarsh = 0
    if u < 3.4: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.0, (60, 185, 80), y=200))
    HAT = (880, FL + 40)
    if u < 4.4:
        F.update(x=FX - (FX - HAT[0]) * clamp((u - 2.0) / 2.0), feet=FL + 5 - 160 * abs(math.sin(clamp((u - 2.0) / 2.0) * math.pi * 1.5)))
    elif u < 11.0:
        F["hide"] = True
        if 6.4 < u < 10.4:
            for j, (x0, y0) in enumerate([(300, 760), (HAT[0], FL - 120), (1700, 620)]):
                sc.over.append(lambda img, d, x0=x0, y0=y0, j=j: B.big_text(d, (x0, y0 - 60), "?", 90, (255, 215, 60), pop(u - 6.6 - j * 0.3, 0.3)))
            sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy? Can YOU see him?", u - 6.4, 95, size=58))
    else:
        F.pop("hide", None); F.update(x=HAT[0] + 260 * clamp((u - 11.0) / 0.6), feet=FL + 5 - 200 * math.sin(math.pi * clamp((u - 11.0) / 0.6)))
        if u < 12.4: sc.word("BOO!", HAT[0], 520, 110, (60, 185, 80), u - 11.0)
    hat_lift = 120 * math.sin(math.pi * clamp((u - 11.0) / 0.6)) if 11.0 < u < 11.6 else 0
    sc.under.append(lambda img, d: papa_hat(d, HAT[0], HAT[1] - hat_lift, 1.0, math.sin(u * 20) * 6 if 9.0 < u < 11 else 0))
    if u > 12.4:
        sc.under.append(lambda img, d: (prints(d, 300, 820, FL + 70, clamp((u - 12.6) / 1.6), "paw"), prints(d, 1000, 1500, FL + 90, clamp((u - 13.4) / 1.6), "flip")))
        sc.A["kid"].update(look=(10, 26), brows=1); sc.A["papa"].update(look=(-10, 26), brows=1)
        if u > 14.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Whose footprints are these?", u - 14.6, 95, size=58))

def papa_hat(d, x, y, s, rot):
    d.rounded_rectangle([x - 110 * s, y - 30 * s, x + 110 * s, y], radius=12, fill=(80, 60, 40), outline=OUTL, width=5)
    d.rounded_rectangle([x - 65 * s, y - 120 * s, x + 65 * s, y - 20 * s], radius=20, fill=(110, 80, 50), outline=OUTL, width=5)
    d.rectangle([x - 65 * s, y - 50 * s, x + 65 * s, y - 32 * s], fill=(232, 52, 52))

def bush(d, x, y, shake=0.0):
    for (dx, dy, r) in ((-110, -60, 110), (0, -120, 130), (110, -60, 110), (0, -20, 120)):
        d.ellipse([x + dx - r - shake, y + dy - r, x + dx + r - shake, y + dy + r], fill=OUTL)
    for (dx, dy, r), c in zip(((-110, -60, 104), (0, -120, 124), (110, -60, 104), (0, -20, 114)), ((40, 120, 70), (50, 135, 80), (40, 120, 70), (45, 128, 75))):
        d.ellipse([x + dx - r - shake, y + dy - r, x + dx + r - shake, y + dy + r], fill=c)

def firefly(d, x, y, t, i):
    g = 0.6 + 0.4 * math.sin(t * 6 + i)
    d.ellipse([x - 22 * g, y - 22 * g, x + 22 * g, y + 22 * g], fill=(255, 255, 160)); d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(230, 255, 90))

@v
def V_search(sc):
    u, t = sc.u, sc.t; cast(sc); sc.fire = 0.5; P = sc.A["papa"]; BU = (1500, FL + 20)
    sc.A["frog"].update(x=860); sc.A["kid"].update(x=760, mirror=True, look=(20, 0))
    P.update(x=1080, mirror=False, arm=80)
    hx, hy = hand(P)
    shake = 8 * math.sin(t * 40) if 9.6 < u < 13.6 else 0
    sc.under.append(lambda img, d: bush(d, BU[0], BU[1], shake))
    if u < 9.6:
        ang = math.pi + 0.3 if u < 5 else -0.2; ang = math.pi + 0.3 if u < 5 else -0.3
        if u > 5: P.update(mirror=True); hx, hy = hand(P)
        sc.flash_beam = (hx, hy, ang)
        sc.ui.append(lambda img, d: ST.caption(d, W, "Look LEFT!" if u < 5 else "Look RIGHT!", (u - 1.0) if u < 5 else (u - 5.0), 95, size=64))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(-30 if u < 5 else 30, 0))
    elif u < 13.6:
        P.update(mirror=True, brows=1, arm=150, arm_l=-150, feet=FL - abs(math.sin(u * 9)) * 20)
        sc.A["kid"].update(brows=1, arm=150, arm_l=-150)
        sc.over.append(lambda img, d: [d.ellipse([BU[0] + sx * 40 - 16, BU[1] - 140 - 16 * (0.2 if int(u * 2) % 4 == 0 else 1), BU[0] + sx * 40 + 16, BU[1] - 140 + 16 * (0.2 if int(u * 2) % 4 == 0 else 1)], fill=(255, 255, 120)) for sx in (-1, 1)])
        sc.word("EYES?!", BU[0], 500, 120, (255, 215, 60), u - 10.0)
    else:
        q = u - 13.6
        for i in range(8):
            a0 = i * 0.8; r = 80 + 300 * clamp(q / 3.0)
            x = BU[0] - 200 * clamp(q / 3.0) + r * math.cos(a0 + q * 0.7); y = BU[1] - 200 - 200 * clamp(q / 3.0) + 0.5 * r * math.sin(a0 * 1.7 + q)
            sc.ui.append(lambda img, d, x=x, y=y, i=i: firefly(d, x, y, t, i))
        if q < 3: sc.word("FIREFLIES!", W / 2, 260, 120, (230, 255, 90), q - 0.4)
        P.update(mirror=True, laugh=q > 2, arm=150); sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, look=(30, -20))

@v
def V_trap1(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "TRAP #1: THE BOX!", (255, 140, 40)); P = sc.A["papa"]
    BXX = 560
    sc.A["kid"].update(x=1360, mirror=False, look=(-30, 0)); sc.A["frog"].update(x=1600)
    if u < 10.6:
        sc.under.append(lambda img, d: (box_trap(d, BXX, FL + 30, 1.0), marsh(d, BXX, FL - 10, 0.9)))
        if u < 5.0: P.update(x=BXX + 300, mirror=False, arm=120)
        else:
            k = clamp((u - 7.4) / 2.6); P.update(x=BXX + 300 - 280 * ease(k), mirror=False, arm=60, look=(-30, 20), feet=FL - abs(math.sin(u * 6)) * 10)
            if 5.0 < u < 7.4: P.update(x=BXX + 300, arm=150, laugh=True)
    else:
        P["hide"] = True
        q = u - 10.6; bx = BXX + 20 + (500 * clamp((q - 1.6) / 4.0) if q > 1.6 else 0)
        sc.under.append(lambda img, d: box_walk(d, bx, FL + 30, t, q))
        if q < 0.5: sc.shake = 16
        if q < 1.6: sc.word("CLONK!", BXX, 500, 130, (255, 140, 40), q)
        sc.A["kid"].update(laugh=q > 4, arm=150, arm_l=-150)

def box_walk(d, x, y, t, q):
    if q > 1.6:
        for j, sx in enumerate((-50, 50)):
            off = 14 * math.sin(t * 12 + j * math.pi); d.rounded_rectangle([x + sx - 30, y - 30 + off * 0.3, x + sx + 30, y + 10], radius=12, fill=(240, 240, 245), outline=OUTL, width=5)
    d.rectangle([x - 130, y - 260, x + 130, y - 20], fill=(205, 160, 105), outline=OUTL, width=6)
    d.line([(x - 30, y - 150), (x + 30, y - 150)], fill=(160, 110, 60), width=8)
    B.big_text(d, (x, y - 200), "?!", 60, (232, 52, 52), 1.0)

@v
def V_trap2(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 2, "TRAP #2: KEEP WATCH!", (80, 200, 255)); P = sc.A["papa"]; sc.fire = 0.6
    n = 5
    for k in range(5):
        if u > 13.0 + k * 1.2: n = 4 - k
    sc.nmarsh = n
    sc.A["star"].update(x=MBX + 200, feet=520 + 20 * math.sin(t * 3)); sc.A["kid"].update(x=1400, mirror=False, look=(-30, 0)); sc.A["frog"].update(x=1640)
    P.update(x=1050, mirror=False, arm=60)
    hx, hy = hand(P)
    if u < 11.0:
        sc.over.append(lambda img, d: flashlight(d, hx, hy, math.pi + 0.25, True))
        if 6.4 < u < 11.0:
            for k in range(5):
                if u > 6.6 + k * 1.2: sc.word(str(k + 1), 320 + k * 80, 700, 90, (255, 215, 60), u - 6.6 - k * 1.2)
            sc.ui.append(lambda img, d: ST.caption(d, W, "Count with us! 1, 2, 3, 4, 5!", u - 6.4, 95, size=58))
    else:
        P.update(rot=-12 if u < 19.4 else 0, eyes="closed" if u < 19.4 else "normal", mouth=0.2 if u < 19.4 else None, arm=20)
        if P["mouth"] is None: del P["mouth"]
        sc.over.append(lambda img, d: flashlight(d, hx, hy + 40, math.pi * 0.55, u < 19.4))
        if u < 19.4: sc.over.append(lambda img, d: zzz(d, 1150, B.head_y(PS, FL) - 200, t))
        for k in range(4):
            st = 13.0 + k * 1.2
            if st - 0.4 < u < st + 0.4:
                x = MBX + 900 * (u - st) * (1 if k % 2 else -1)
                sc.over.append(lambda img, d, x=x: blur_pair(d, x, FL - 80))
        if 13.0 < u < 19: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 160), f"{n} left!", 100, (255, 215, 60), pop((u - 13.0) % 1.2, 0.25)))
        if u > 19.4: P.update(brows=1, look=(-30, 20)); sc.word("WHAT?!", 1050, 360, 110, (232, 52, 52), u - 19.6)
        if u > 21.0: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

def zzz(d, x, y, t):
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1; B.big_text(d, (x + 60 * ph, y - 140 * ph), "Z", int(40 + 40 * ph), (200, 220, 255), 1 - ph)

def blur_pair(d, x, y):
    for k in range(4):
        r = 60 - k * 10; d.ellipse([x - k * 50 - r * 1.4, y - r, x - k * 50 + r * 1.4, y + r], fill=(246, 132, 38) if k == 0 else (255, 200, 150))
    d.ellipse([x + 20, y - 110, x + 90, y - 40], fill=(44, 60, 112))
    ST.whoosh_lines(d, x, y, 1, 4, 220, (255, 255, 255))

@v
def V_trap3(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 3, "TRAP #3: SNEAK!", (150, 72, 205)); P = sc.A["papa"]; sc.fire = 0.6
    sc.owl_awake = u > 7.0; sc.owl_hoo = 8.0 < u < 9.0
    if u < 8.6:
        k = clamp((u - 1.0) / 6.0); P.update(x=PX + 380 * k, mirror=True, feet=FL - abs(math.sin(u * 5)) * 12, arm=-30, arm_l=30, look=(20, -10))
        if 3 < u < 7: sc.ui.append(lambda img, d: ST.caption(d, W, "Shh! Tip-toe with Papa...", u - 3.0, 95, size=58))
    elif u < 10.2:
        q = (u - 8.6) / 1.6; P.update(x=PX + 380 + 210 * q, feet=FL - 120 - 380 * math.sin(math.pi * q), mirror=True, arm=170, arm_l=-170, mouth=0.9, brows=1)
        sc.word("HOO!", OWL[0] - 120, OWL[1] - 160, 110, (255, 215, 60), u - 8.0)
        sc.word("AAAH!", PX + 380, 300, 130, (232, 52, 52), u - 8.6)
    else:
        q = u - 10.2; sc.lake_papa = True
        P.update(x=1760, feet=860 if q < 4.6 else FL, mirror=False, brows=1, mouth=None, arm=150, arm_l=-150)
        if q >= 4.6: P.update(x=1760 - 400 * clamp((q - 4.6) / 3.0), feet=FL - abs(math.sin(u * 7)) * 18); sc.lake_papa = False
        P.pop("mouth", None)
        if q < 1.6: sc.word("SPLASH!", 1700, 420, 140, (80, 200, 255), q); sc.over.append(lambda img, d: S.drops(d, 1760, 780, q, 26, 5, 1.8))
        sc.over.append(lambda img, d: S.drops(d, P["x"], B.head_y(PS, P["feet"]), (q * 0.8) % 1.6, 8, 2, 0.6))
        if q > 3.0: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); sc.fire = 0.5; sc.nmarsh = 0
    sc.A["kid"].update(arm=10, arm_l=-10, look=(-20, 20)); sc.A["papa"].update(arm=10, arm_l=-10, look=(-20, 16))
    sc.A["frog"].update(rot=80, feet=FL + 5); sc.A["star"].update(feet=420, rot=0.3)
    sc.over.append(lambda img, d: B.big_text(d, (MBX, MBY - 220), "empty...", 60, (170, 180, 210), pop(u - 1.6, 0.4)))

def monster_shadow(img, k, wob):
    """Maple carrying Pip on her shoulders -> silhouette on the glowing tent (clipped to the tent)."""
    if k <= 0.01: return img
    Lm = S.maple_layer(0.95, 0.0, arm=160, arm_l=-160); Lp = S.pip_layer(0.62, 0.0, arm=150, arm_l=-150)
    Wd = max(Lm.width, Lp.width); comb = Image.new("RGBA", (Wd, Lm.height + int(Lp.height * 0.72)), (0, 0, 0, 0))
    comb.paste(Lp, ((Wd - Lp.width) // 2, 0), Lp); comb.paste(Lm, ((Wd - Lm.width) // 2, int(Lp.height * 0.72)), Lm)
    a = np.array(comb); a[:, :, :3] = (40, 25, 50); a[:, :, 3] = (a[:, :, 3].astype(np.float32) * 0.92 * k).astype(np.uint8)
    sil = Image.fromarray(a).rotate(wob, resample=Image.BICUBIC, expand=True)
    f = 420 / sil.height; sz = (int(sil.width * f), int(sil.height * f)); sil = sil.resize(sz, Image.BILINEAR)
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(tent_poly(), fill=255)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer.paste(sil, (int(TX - sil.width / 2), int(TY - sil.height + 10)), sil)
    al = np.minimum(np.array(layer)[:, :, 3], np.array(mask)); layer.putalpha(Image.fromarray(al))
    img = img.convert("RGB"); img.paste(layer, (0, 0), layer); return img

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); sc.fire = 0.4; sc.tglow = clamp((u - 2.4) / 0.8); sc.nmarsh = 0
    P = sc.A["papa"]; P.update(x=1000, mirror=False); sc.A["kid"].update(x=1300, mirror=False); sc.A["frog"].update(x=1560)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(-30, -6))
    if u < MON_T: sc.A["kid"].update(brows=1)
    if MON_T < u < 14.0:
        k = clamp((u - MON_T) / 0.3); sc.monster = (k, 6 * math.sin(t * 3))
        q = u - MON_T
        P.update(feet=FL - 260 * math.sin(math.pi * clamp(q / 0.7)) if q < 0.7 else FL, arm=175, arm_l=-175, mouth=0.9 if q < 3 else 0.4, brows=1)
        sc.A["kid"].update(arm=170, arm_l=-170, mouth=0.6 if q < 2 else None, brows=1)
        if sc.A["kid"].get("mouth") is None: sc.A["kid"].pop("mouth", None)
        if q < 2.6:
            for j in range(5):
                mx = 1000 + (j - 2) * 90 + (j - 2) * 260 * q; my = 520 - 520 * q + 520 * q * q * 0.9
                sc.over.append(lambda img, d, mx=mx, my=my, j=j: marsh(d, mx, my, 0.9, 0, 0))
        if q < 3.0 and not sc.hook: sc.word("AAAAH!", 1000, 300, 150, (232, 52, 52), q - 0.3)
        if q > 0.2 and q < 2.2: sc.shake = 12
        if 4.4 < q < 9.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Who's that? Can YOU guess?", q - 4.4, 95, size=60))
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 9)) * 40 if q < 3 else FL + 5)
    if u >= 13.6:
        q = u - 13.6; sc.flap = clamp(q / 0.6); sc.tglow = 1.0 - 0.5 * clamp(q / 2.0)
        if q > 0.8:
            x = TX + 380 * ease(clamp((q - 0.8) / 1.0))
            sc.actor("maple", "maple", x, FL, MS, z=2, arm=160, arm_l=-160, laugh=q > 3, look=(20, 0))
            if q < 6.0: sc.actor("pip", "pip", x, FL - 470 * MS, IS * 0.92, z=2.5, arm=150, arm_l=-150, laugh=q > 3)
            else:
                k2 = clamp((q - 6.0) / 0.8)
                sc.actor("pip", "pip", x + 260 * k2, FL - 470 * MS * (1 - k2) - 200 * math.sin(math.pi * k2), IS, z=2.5, arm=150, arm_l=-150, laugh=True)
            if q < 2.4: sc.word("SURPRISE!", W / 2, 300, 140, S.MAPLE_PU, q - 1.4)
        P.update(brows=0, arm=150, arm_l=-40, look=(-30, 0)); sc.A["kid"].update(arm=150, arm_l=-150, laugh=q > 2.4)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True, pip=True); sc.fire = 1.0; sc.nmarsh = 0
    sc.A["maple"].update(x=TX + 380, mirror=False); sc.A["pip"].update(x=TX + 620)
    sc.A["kid"].update(x=1210, mirror=False, look=(-30, 0)); sc.A["papa"].update(x=1520, mirror=False, look=(-30, 0)); sc.A["frog"].update(x=1780)
    if u < 4.6: sc.ui.append(lambda img, d: (ST.name_card(d, TX + 380, 175, "MAPLE", "the speedy fox!", u - 0.6, S.MAPLE_OR)))
    if 1.6 < u < 6.0: sc.ui.append(lambda img, d: (ST.name_card(d, TX + 760, 360, "PIP", "the sliding penguin!", u - 1.8, S.PIP_RD)))
    if u > 0.8 and u < 4: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40)
    if 6.8 < u < 11.0:   # Maple + Pip roll a GIANT marshmallow out of the tent
        k = clamp((u - 6.8) / 3.8); gx = TX + 60 + 420 * k
        sc.over.append(lambda img, d: giant_marsh(d, gx, FL - 140, 1.0, t))
        sc.A["maple"].update(x=gx - 260, arm=-60, arm_l=60, run=1.0); sc.A["pip"].update(x=gx + 280, arm=60, arm_l=-60)
        sc.word("PUSH! PUSH!", W / 2, 300, 100, S.MAPLE_PU, u - 7.0)
    elif u >= 11.0:
        sc.over.append(lambda img, d: giant_marsh(d, TX + 480, FL - 140, 1.0 + 0.03 * math.sin(u * 6), t))
        sc.A["maple"].update(x=TX + 220, laugh=True, arm=150, arm_l=-150); sc.A["pip"].update(x=TX + 760, arm=160, arm_l=-160)
        if u < 13: sc.word("WOW!", TX + 480, 380, 120, (255, 215, 60), u - 11.0)
        if u > 16.0: sc.A["papa"].update(arm=150, laugh=u > 17.6); sc.A["maple"].update(mouth=0.0) if False else None

@v
def V_roast(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True, pip=True); sc.fire = 1.0
    sc.A["maple"].update(x=420, mirror=True); sc.A["kid"].update(x=680, mirror=True); sc.A["papa"].update(x=1180, mirror=False)
    sc.A["pip"].update(x=1440, mirror=False); sc.A["frog"].update(x=1660)
    for nm in ("kid", "maple", "papa", "pip"):
        a_ = sc.A[nm]; a_.update(arm=110 if nm in ("kid", "papa") else 120)
    for nm, (sx, ex) in (("kid", (760, 860)), ("maple", (500, 840)), ("pip", (1360, 1010))):
        a_ = sc.A[nm]; hy = FL - 330
        sc.over.append(lambda img, d, sx=sx, ex=ex, hy=hy: (stick(d, sx, hy + 60, ex, FL - 210), marsh(d, ex, FL - 210, 0.6, clamp((u - 2) / 6))))
    grow = 0.7 + 2.0 * ease(clamp((u - 9.4) / 3.4))
    hyp = B.head_y(PS, FL)
    if u < 13.0:
        sc.over.append(lambda img, d: (stick(d, 1080, FL - 270, 990, FL - 220), marsh(d, 980, FL - 220 - 40 * (grow - 0.7), grow, clamp((u - 2) / 6))))
        if u > 9.8: sc.A["papa"].update(brows=1, look=(-30, 10)); sc.word("PUFF! PUFF!", W / 2, 260, 100, (255, 215, 60), u - 9.8)
    else:
        k = clamp((u - 13.0) / 0.35)
        sc.over.append(lambda img, d: marsh(d, 980 + (1180 - 980) * k, FL - 280 + (hyp - FL + 280) * k, 2.7 - 0.3 * k, 0.4))
        if u > 13.35: sc.word("SPLAT!", 1180, 300, 130, (255, 215, 60), u - 13.35); sc.A["papa"].update(arm=170, arm_l=-170)
        if u > 13.6: sc.A["kid"].update(laugh=True); sc.A["maple"].update(laugh=True); sc.A["pip"].update(laugh=True, arm=160, arm_l=-160)

@v
def V_song2(sc):
    t = sc.t; cast(sc, maple=True, pip=True); sc.fire = 0.7; b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 4)
    L = K.line_at(L2, t)
    sc.A["maple"].update(x=420, mirror=True); sc.A["kid"].update(x=700, mirror=True); sc.A["papa"].update(x=1120, mirror=False); sc.A["pip"].update(x=1420, mirror=False); sc.A["frog"].update(x=1650)
    for nm in ("kid", "papa", "maple", "pip"):
        a_ = sc.A[nm]; a_.update(look=(0, -26), arm=140 + 12 * sw, arm_l=-140 + 12 * sw)
        if nm in ("kid", "papa"): a_.update(tilt=5 * sw)
    sc.twinkle = True
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "LOOK UP!", sc.u + 0.5, (80, 160, 255), y=200))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True, pip=True); sc.fire = 0.7
    sc.A["maple"].update(x=420, mirror=True); sc.A["kid"].update(x=700, mirror=True, arm=160); sc.A["papa"].update(x=1120, mirror=False); sc.A["pip"].update(x=1420, mirror=False)
    for nm in ("kid", "papa", "maple", "pip"): sc.A[nm].update(look=(0, -26))
    sc.mstars = clamp((u - 11.0) / 1.2) if u > 11.0 else 0.0; sc.mstars_on = True
    def icon(d, i, cx, cy, s):
        if i == 0: B.frog_img and d.ellipse([cx - 70 * s, cy - 50 * s, cx + 70 * s, cy + 40 * s], fill=(60, 185, 80), outline=OUTL, width=4)
        elif i == 1:
            d.polygon([(cx, cy + 50 * s), (cx - 80 * s, cy - 20 * s), (cx - 40 * s, cy - 60 * s), (cx, cy - 30 * s), (cx + 40 * s, cy - 60 * s), (cx + 80 * s, cy - 20 * s)], fill=(232, 80, 120), outline=OUTL)
        else:
            d.ellipse([cx - 100 * s, cy - 20 * s, cx - 4 * s, cy + 30 * s], fill=(90, 70, 60)); d.ellipse([cx + 4 * s, cy - 20 * s, cx + 100 * s, cy + 30 * s], fill=(90, 70, 60))
    if u < 10.6:
        sc.ui.append(lambda img, d: (B.big_text(d, (W / 2, 110), "What shape do the stars make?", 90, (255, 215, 60), pop(u - 0.4, 0.3)),
                                     ST.quiz_cards(img, d, W, 560, [("A", "Froggy"), ("B", "a heart"), ("C", "a mustache")], u - 2.0, None, icon, cw=330, ch=280)))
    if 8.0 < u < 11.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 980), str(3 - min(2, int(u - 8.0))), 120, (60, 185, 80), pop((u - 8.0) % 1, 0.25)))
    if u > 11.4:
        sc.word("PAPA'S MUSTACHE!", W / 2, 420, 110, (255, 215, 60), u - 11.4)
        sc.A["papa"].update(arm=150, arm_l=-150, laugh=True); sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_wish(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True, pip=True); sc.fire = 0.7
    sc.A["maple"].update(x=420, mirror=True); sc.A["kid"].update(x=700, mirror=True); sc.A["papa"].update(x=1120, mirror=False); sc.A["pip"].update(x=1420, mirror=False)
    for nm in ("kid", "papa", "maple", "pip"): sc.A[nm].update(look=(0, -26))
    if u < 3.0:
        k = clamp(u / 1.6); x = 300 + 1300 * k; y = 120 + 260 * k
        sc.over.append(lambda img, d: (B.star(d, x, y, 34, (255, 250, 200)), [d.line([(x - 70 * j - 40, y - 14 * j - 8), (x - 70 * j - 110, y - 14 * j - 22)], fill=(255, 250, 200), width=8 - 2 * j) for j in range(3)]))
    if 3.0 < u < 6.4:
        for nm in ("kid", "papa", "maple", "pip"): sc.A[nm].update(eyes="closed", arm=-20, arm_l=20)
        sc.ui.append(lambda img, d: ST.caption(d, W, "Close your eyes and make a wish!", u - 3.0, 95, size=58))
    if u > 6.6: sc.A["papa"].update(arm=150, arm_l=-150)
    if u > 9.4:
        for nm in ("kid", "maple", "pip"): sc.A[nm].update(laugh=True)

@v
def V_rain(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True, pip=True); sc.fire = 1.0 - clamp(u / 3.0) * 0.8; sc.rain = clamp(u / 1.0) * (1 - clamp((u - 24.0) / 1.0))
    sc.A["maple"].update(x=420, mirror=True); sc.A["kid"].update(x=700, mirror=True); sc.A["papa"].update(x=1120, mirror=False); sc.A["pip"].update(x=1420, mirror=False)
    for nm in ("kid", "papa", "maple", "pip"): sc.A[nm].update(look=(0, -26), brows=1)
    if 3.0 < u < 9.0:   # Maple zooms in first; Pip slides in
        k = clamp((u - 3.4) / 0.8); sc.A["maple"].update(x=420 - 100 * k, run=1.0, mirror=True)
        if k >= 1: sc.A["maple"]["hide"] = True
        k2 = clamp((u - 5.0) / 1.2); sc.A["pip"].update(x=1420 - 1100 * k2, slide=1.0 if k2 < 1 else 0)
        if k2 >= 1: sc.A["pip"]["hide"] = True
        if u > 3.4: sc.word("ZOOM!", 400, 500, 100, S.MAPLE_OR, u - 3.4) if u < 5 else None
    elif u >= 9.0:
        sc.A["maple"]["hide"] = True; sc.A["pip"]["hide"] = True
    if u > 7.0:   # Barsy + Froggy hop in bags
        k = clamp((u - 9.0) / 4.6)
        Kd = sc.A["kid"]; Kd.update(x=700 - 380 * k, feet=FL - abs(math.sin((u - 9.0) * math.pi * 2.2)) * 70 * (0 < k < 1), arm=0, arm_l=0)
        if k >= 1: Kd["hide"] = True
        else: sc.over.append(lambda img, d: bag_over(d, Kd, (232, 80, 150)))
        F = sc.A["frog"]; F.update(x=1450 - 1130 * clamp((u - 10.0) / 4.0), feet=FL + 5 - abs(math.sin(u * 7)) * 80)
        if u > 14.0: F["hide"] = True
    P = sc.A["papa"]
    if u > 15.6 and u < 19.6:
        k = clamp((u - 15.6) / 4.0); P.update(x=1120 - 520 * k, feet=FL - abs(math.sin((u - 15.6) * math.pi * 2)) * 80, arm=0, arm_l=0, mouth=0.5)
        sc.over.append(lambda img, d: bag_over(d, P))
        if u > 16.0: sc.word("HOP! HOP! HOP!", W / 2, 170, 110, (80, 200, 255), u - 16.0)
    elif u >= 19.6:
        k = clamp((u - 19.6) / 0.5); P.update(x=600, rot=-85 * k, cy=FL - 330 + 230 * k, mouth=0.7 if u < 22 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u < 22: sc.over.append(lambda img, d: bag_lying(d, 600, FL)); sc.word("SPLAT! MUD!", 700, 420, 110, (150, 100, 60), u - 19.8)
        if 22.0 <= u < 24.0:
            k3 = clamp((u - 22.0) / 1.6); P.update(x=600 - 200 * k3, rot=-85, cy=FL - 100)
            sc.over.append(lambda img, d: bag_lying(d, 600 - 200 * k3, FL))
            hands = [(TX + 100, FL - 120, S.MAPLE_OR), (TX + 160, FL - 60, (60, 185, 80))]
            for hx_, hy_, c in hands: sc.over.append(lambda img, d, hx_=hx_, hy_=hy_, c=c: d.ellipse([hx_ - 30, hy_ - 30, hx_ + 30, hy_ + 30], fill=c, outline=OUTL, width=5))
            sc.word("PULL!", TX + 100, 500, 110, S.MAPLE_PU, u - 22.0)
        if u >= 24.0: P["hide"] = True
    if u > 24.4:
        sc.tglow = 1.0
        sc.over.append(lambda img, d: [d.ellipse([TX - 140 + j * 70, FL - 260 + 20 * math.sin(t * 5 + j), TX - 90 + j * 70, FL - 210 + 20 * math.sin(t * 5 + j)], fill=(30, 25, 45)) for j in range(5)])

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, maple=True, pip=True); sc.fire = 1.0; sc.glow_party = True
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("maple", 400), ("kid", 660), ("papa", 1150), ("pip", 1430)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm in ("kid", "papa"): a_.update(tilt=8 * sw)
        if nm in ("kid", "papa"): hx, hy = hand(a_)
        else: hx, hy = x + (120 if nm == "maple" else 110), FL - (330 if nm == "maple" else 250) - a_["feet"] * 0 + (a_["feet"] - FL)
        col = GLOW[["maple", "kid", "papa", "pip"].index(nm)]
        sc.over.append(lambda img, d, hx=hx, hy=hy, col=col: glowstick(d, hx, hy - 50, math.pi / 2 + 0.5 * sw, col))
    if li == 5: sc.A["pip"].update(slide=1.0, x=1430 - 200 * math.sin(math.pi * ((t - L["t0"]) / 3 % 1)))
    if li == 6: sc.A["maple"].update(run=1.0, x=400 + 120 * math.sin(t * 6))
    sc.A["frog"].update(x=1680, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "GLOW PARTY!", sc.u + 0.4, (255, 80, 200), y=230))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, maple=True, pip=True); sc.fire = 1.0
    sc.A["maple"].update(x=420); sc.A["kid"].update(x=680); sc.A["papa"].update(x=1150); sc.A["pip"].update(x=1430)
    for nm in ("papa", "kid", "maple", "pip"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(x=1660, feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = u < 3.0
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))

# ---------------- frame ----------------
GRASS_SH = (40, 85, 50)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook
    sc.fire = 1.0; sc.tglow = 0.0; sc.nmarsh = 6 if beat in ("open", "sub", "song1", "tent", "bag", "shadow", "bonk") else 0
    sc.tentk = 1.0; sc.tentflat = 0.0; sc.tentwob = 0.0; sc.flap = 0.0; sc.monster = None; sc.owl_awake = False; sc.owl_hoo = False
    sc.flash_beam = None; sc.lake_papa = False; sc.rain = 0.0; sc.twinkle = False; sc.mstars = 0.0; sc.mstars_on = False; sc.glow_party = False
    V[beat](sc)
    img = NIGHT.copy(); d = ImageDraw.Draw(img)
    if sc.twinkle or sc.mstars_on:
        rnd = random.Random(9)
        for i in range(30):
            x, y = rnd.uniform(100, W - 100), rnd.uniform(60, 520); r = 4 + 3 * math.sin(t * 3 + i); B.star(d, x, y, max(2, r * 2), (255, 250, 200))
    if sc.mstars_on: mustache_stars(d, sc.mstars, t)
    owl(d, OWL[0] - 40, OWL[1], t, 1.0 if sc.owl_awake or beat in ("song1", "song2", "outro", "party") else 0.0, sc.owl_hoo)
    # tent
    if sc.tentk > 0.01:
        if sc.tentk < 1.0:
            P_ = tent_poly(1.0 - sc.tentk, sc.tentwob); d.polygon(P_, fill=(232, 120, 60), outline=OUTL); d.line(P_ + P_[:1], fill=OUTL, width=8)
        elif sc.tentflat < 0.5: tent(d, img, 0.0, sc.tentwob, sc.tglow, sc.flap)
    if sc.monster is not None:
        img = monster_shadow(img, *sc.monster); d = ImageDraw.Draw(img)
    campfire(d, FIREX, FL + 60, t, sc.fire)
    if sc.nmarsh >= 0: marsh_bag(d, MBX, MBY, sc.nmarsh)
    for f in sc.under: f(img, d)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts: ST.shadow(d, a, FL + 4, GRASS_SH)
    for a in acts: img = ST.draw_actor(img, a, t, MOUTH)
    d = ImageDraw.Draw(img)
    if sc.lake_papa:   # lake water in front of Papa's legs
        d.rectangle([1700, 840, W, 900], fill=(45, 80, 160)); d.ellipse([1690, 820, 2070, 870], fill=(45, 80, 160), outline=OUTL, width=4)
        d.rectangle([1600, 900, W, 960], fill=(60, 120, 70))
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    # night lighting
    key = (round(sc.fire, 1), round(sc.tglow, 1))
    arr = np.asarray(img, dtype=np.float32) * lm(key)
    if sc.rain > 0: arr = arr * (1 - 0.18 * sc.rain)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
    if sc.flash_beam is not None:
        bx, by, ba = sc.flash_beam; ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); flashlight(ImageDraw.Draw(ov), bx, by, ba, True, 640)
        a_ = np.array(ov); a_[:, :, 3] = (a_[:, :, 3] * 0.45).astype(np.uint8); ov = Image.fromarray(a_); img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        flashlight(d, bx, by, ba, False)
    if sc.glow_party:
        for i in range(10):
            x = (i * 211 + t * 60) % W; y = 120 + 80 * math.sin(t + i); r = 10 + 4 * math.sin(t * 5 + i); d.ellipse([x - r, y - r, x + r, y + r], fill=GLOW[i % 4])
    if sc.rain > 0:
        rnd = random.Random(int(t * 12))
        for i in range(int(160 * sc.rain)):
            x, y = rnd.uniform(0, W), rnd.uniform(0, H); d.line([(x, y), (x - 10, y + 40)], fill=(170, 200, 255), width=3)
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
        img = S.hook_cam(img, t, 760, 600, 1.3, 1.15, 0.8, (MON_T - HOOK_U + 0.5,), 30)
        img = ST.hook_ui(img, t, "MONSTER?!", (232, 52, 52))
        return B.cinematic(img, vignette=0.1)
    return B.cinematic(render(t), vignette=0.1)

# ---------------- thumbnails ----------------
def _night_burst(cx, cy):
    img = S.burst(W, H, (60, 70, 160), (25, 30, 90), cx, cy).convert("RGB"); d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    for i in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.6); r = rnd.choice([3, 4, 6]); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220))
    return img, d

def thumb_a(path):
    """MONSTER shadow on the glowing tent; Papa screams, marshmallows fly."""
    img, d = _night_burst(600, 500)
    d.ellipse([-300, 880, 2300, 1500], fill=(50, 110, 65), outline=OUTL, width=8)
    tx, ty, w, h = 560, 1060, 470, 860
    P = [(tx - w, ty), (tx, ty - h), (tx + w, ty)]
    d.polygon(P, fill=(255, 205, 110), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=12)
    Lm = S.maple_layer(0.95, 0.0, arm=165, arm_l=-165); Lp = S.pip_layer(0.62, 0.0, arm=160, arm_l=-160)
    Wd = max(Lm.width, Lp.width); comb = Image.new("RGBA", (Wd, Lm.height + int(Lp.height * 0.72)), (0, 0, 0, 0))
    comb.paste(Lp, ((Wd - Lp.width) // 2, 0), Lp); comb.paste(Lm, ((Wd - Lm.width) // 2, int(Lp.height * 0.72)), Lm)
    a = np.array(comb); a[:, :, :3] = (40, 25, 50); sil = Image.fromarray(a)
    f = 760 / sil.height; sil = sil.resize((int(sil.width * f), int(sil.height * f)), Image.BILINEAR)
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(P, fill=255)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer.paste(sil, (int(tx - sil.width / 2), int(ty - sil.height)), sil)
    layer.putalpha(Image.fromarray(np.minimum(np.array(layer)[:, :, 3], np.array(mask)))); img.paste(layer, (0, 0), layer); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.95, 1430, 1240, 16, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(-30, -10)); d = ImageDraw.Draw(img)
    for k, (mx, my) in enumerate([(1150, 200), (1330, 120), (1560, 160), (1750, 300), (1080, 420)]): marsh(d, mx, my, 1.6, 0, 0)
    S.thumb_words(d, ["WHO'S", "THERE?!"], 1440, 560, [130, 140], [(255, 255, 255), (255, 215, 60)]) if False else None
    S.thumb_words(d, ["MONSTER?!"], 560, 30, [150], [(255, 215, 60)])
    B.bubble(d, 1560, 480, "AAAH!", (232, 52, 52), 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """Papa with a GIANT marshmallow stuck on his face; Maple + Pip + Barsy laughing by the campfire."""
    img, d = _night_burst(960, 520)
    d.ellipse([-300, 880, 2300, 1500], fill=(50, 110, 65), outline=OUTL, width=8)
    S.sticker(img, "papa", 1.0, 960, 1260, 16, arm=175, arm_l=-175, mouth=1.0, brows=1); d = ImageDraw.Draw(img)
    hy = B.head_y(1.0, 1260); giant_marsh(d, 960, hy + 20, 1.45, 0.4)
    S.maple_sticker(img, 0.85, 300, 1150, 14, laugh=True, arm=160, arm_l=-120); S.pip_sticker(img, 0.72, 1640, 1130, 14, laugh=True, arm=160, arm_l=-160)
    d = ImageDraw.Draw(img); campfire(d, 1350, 1060, 0.3, 1.0)
    S.thumb_words(d, ["MARSHMALLOW", "FACE!"], 960, 30, [130, 150], [(255, 255, 255), (255, 215, 60)])
    return S.thumb_save(img, path)

def thumb_c(path):
    """WHO TOOK THE MARSHMALLOWS? empty bag, footprints, glowing eyes in the bush, Barsy shocked with a flashlight."""
    img, d = _night_burst(1300, 600)
    d.ellipse([-300, 820, 2300, 1500], fill=(50, 110, 65), outline=OUTL, width=8)
    bush(d, 1500, 900, 0); bush(d, 1820, 940, 0)
    for sx in (-1, 1): d.ellipse([1500 + sx * 60 - 30, 760 - 24, 1500 + sx * 60 + 30, 760 + 24], fill=(255, 255, 120), outline=OUTL, width=4)
    for sx in (-1, 1): d.ellipse([1820 + sx * 50 - 24, 820 - 18, 1820 + sx * 50 + 24, 820 + 18], fill=(255, 255, 120), outline=OUTL, width=4)
    d.polygon([(560, 1060), (780, 1060), (750, 880), (590, 880)], fill=(232, 80, 150), outline=OUTL); d.line([(560, 1060), (780, 1060), (750, 880), (590, 880), (560, 1060)], fill=OUTL, width=8)
    B.big_text(d, (670, 820), "0", 110, (255, 255, 255), 1.0)
    prints(d, 820, 1300, 1000, 1.0, "paw")
    S.sticker(img, "kid", 0.95, 300, 1250, 14, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(20, 0)); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHO TOOK", "THE MARSHMALLOWS?"], 1080, 40, [130, 110], [(255, 255, 255), (255, 215, 60)])
    return S.thumb_save(img, path)

def thumb_d(path):
    """Glowing tent with a two-headed MONSTER shadow + glowing eyes; Papa JUMPS in fright, Barsy hides behind him,
    marshmallows burst out of the bag; campfire + moon."""
    img, d = _night_burst(560, 520)
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([60, 80, 1060, 1100], fill=255)
    from PIL import ImageFilter
    glow = glow.filter(ImageFilter.GaussianBlur(120)); img = Image.composite(Image.new("RGB", (W, H), (255, 190, 90)), img, glow.point(lambda v: int(v * 0.55))); d = ImageDraw.Draw(img)
    d.ellipse([1540, 60, 1720, 240], fill=(255, 245, 200)); d.ellipse([1600, 40, 1760, 200], fill=(40, 50, 120))
    d.ellipse([-300, 900, 2300, 1500], fill=(50, 110, 65), outline=OUTL, width=8)
    tx, ty, w, h = 540, 1060, 470, 900
    P = [(tx - w, ty), (tx, ty - h), (tx + w, ty)]
    d.polygon(P, fill=(255, 205, 110), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=12)
    Lm = S.maple_layer(0.95, 0.0, arm=165, arm_l=-165); Lp = S.pip_layer(0.62, 0.0, arm=160, arm_l=-160)
    Wd = max(Lm.width, Lp.width); comb = Image.new("RGBA", (Wd, Lm.height + int(Lp.height * 0.72)), (0, 0, 0, 0))
    comb.paste(Lp, ((Wd - Lp.width) // 2, 0), Lp); comb.paste(Lm, ((Wd - Lm.width) // 2, int(Lp.height * 0.72)), Lm)
    a = np.array(comb); a[:, :, :3] = (40, 25, 50); sil = Image.fromarray(a)
    f = 800 / sil.height; sil = sil.resize((int(sil.width * f), int(sil.height * f)), Image.BILINEAR)
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(P, fill=255)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sx0, sy0 = int(tx - sil.width / 2), int(ty - sil.height); layer.paste(sil, (sx0, sy0), sil)
    layer.putalpha(Image.fromarray(np.minimum(np.array(layer)[:, :, 3], np.array(mask)))); img.paste(layer, (0, 0), layer); d = ImageDraw.Draw(img)
    for (ex, ey, r) in [(tx - 30, sy0 + 120, 22), (tx + 30, sy0 + 120, 22), (tx - 70, sy0 + 470, 30), (tx + 70, sy0 + 470, 30)]:
        d.ellipse([ex - r - 8, ey - r - 8, ex + r + 8, ey + r + 8], fill=(255, 250, 150)); d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 230, 40))
    campfire(d, 1080, 1020, 0.4, 1.0)
    S.sticker(img, "papa", 0.92, 1440, 1060, 16, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(-30, -10)); d = ImageDraw.Draw(img)
    for k in range(3):
        d.arc([1440 - 330 - 40 * k, 250 - 40 * k, 1440 + 330 + 40 * k, 950 + 40 * k], 200, 240, fill=(255, 255, 255), width=10)
        d.arc([1440 - 330 - 40 * k, 250 - 40 * k, 1440 + 330 + 40 * k, 950 + 40 * k], 300, 340, fill=(255, 255, 255), width=10)
    for k in range(3): d.line([(1460 - 100 + 100 * k, 1090), (1460 - 100 + 100 * k, 1150)], fill=(255, 255, 255), width=12)
    S.sticker(img, "kid", 0.6, 1800, 1180, 12, mirror=False, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(-30, -10)); d = ImageDraw.Draw(img)
    for (mx, my, r) in [(1060, 380, 1.5), (1180, 220, 1.7), (1330, 120, 1.4), (1760, 520, 1.5), (1840, 300, 1.3)]: marsh(d, mx, my, r)
    S.thumb_words(d, ["MONSTER?!"], 1450, 20, [150], [(255, 215, 60)])
    B.bubble(d, 1060, 620, "AAAH!", (232, 52, 52), 1.1)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_d(path)          # D kept (user wants exciting covers): glowing tent + monster shadow with glowing eyes, Papa jumping, flying marshmallows


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "camping_night_mystery", (W, H))
