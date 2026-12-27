"""Papa's Dinosaur Museum Mix-Up! — 16:9 STORY cartoon, ~8.2 min (2026-12-13, second long video of the day).
CLOVER THE BUNNY returns (debuted the same day in snow.py) and fixes everything with her THUMP THUMP.
Setting: the DINO HALL of a kids' museum (arched windows, DINO HALL banner, wall clock that ticks from 9:00 to 10:00,
BONE MAP poster, a cute T-REX skeleton made of 22 cream bone pieces on a stone stand, a DINO EGG in a nest on a white
pedestal), then a scrolling run through the OCEAN / SPACE / GEM halls for the chase.
Bone system: every bone piece has a HOME pose; layouts PILE / SWAP (legs as arms) / TOWER / XYLO (bone-a-phone) /
PAPA-SAURUS (taped onto Papa) are lists of poses (x, y, angle, scale) and pieces hop/fall between them.
Story: "Dino Day!" -> SONG 1 "Dino Day!" (original) -> tour (egg, bone map, clock: opens at TEN) -> Papa pulls a loose rib:
CLATTER! the T-rex falls apart, the skull lands on Papa's head -> plan card -> TRY 1 super-fast building (the legs end up as
ARMS: "SILLY-SAURUS!") -> TRY 2 tower of bones (topples, the bones land standing in a row: Little Star hops on them =
BONE-A-PHONE) -> call & response "Can you ROAR?" -> FROGGY hides in the skull (the skull hops by itself!) -> TRY 3 sticky
tape (everything sticks to Papa: PAPA-SAURUS, ROAR!) -> sub BONK -> TRY 4 the super vacuum (wrong button: BLOW!) -> sad
-> THUMP THUMP, the bones jump -> CLOVER is back -> lesson + mini quiz "Which bone is a LEG?" -> SONG 2 "Stomp Like a
Dino" (bones hop home line by line) -> TWIST: Papa adds the TAIL, it swishes and knocks the DINO EGG away -> CHASE on the
cleaning cart (fish mobile BONK, egg in SPACE, RAINBOW egg, WET FLOOR belly slide, "BEHIND YOU!") -> QUIZ "Where will the
egg land?" -> Papa catches it, it slips, rolls down the tail, Clover THUMPS, BOING into the nest: SAFE! -> 10:00, museum
OPEN, party hat on the T-rex -> "Dino Stomp" party (reprise, the skeleton dances) -> subscribe outro.
Hook (first 5 s): the CLATTER collapse with the skull landing on Papa's head -> "How did THIS happen?!"."""
import math, os, sys, random, colorsys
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
PX, PS = 700, 0.74
BX, KS = 330, 0.62
FX, FS = 540, 0.5
CX, CS = 520, 0.55
DX = 60
HIPX, HIPY = 1410 + DX, 590        # tail pivot
EGX, EGY = 1840, 470               # the dino egg on its nest (centre)
EGH = 150
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); CLVC = (110, 85, 210)
BONE = (250, 240, 215); BONE2 = (222, 205, 172)
EGGC = (190, 236, 200); EGGS = (110, 190, 135)
WALL1, WALL2 = (250, 240, 220), (236, 222, 196)

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Di ~no day, di ~no day, hoo ~ray!", "G4 C5 E5 G4 C5 E5 D5 C5", ".5 .5 1 .5 .5 1 2 2"),
    mel("Big old bones from long a ~go!", "A4 A4 C5 D5 E5 D5 C5", "1 .5 .5 1 1 1 3"),
    mel("Stomp, stomp, here they come,", "E5 E5 F5 E5 D5", "1 1 1 1 4"),
    mel("ROAR! Let's have some fun!", "G5 E5 D5 E5 C5", "2 .5 .5 1 4"),
    mel("Di ~no day, di ~no day, hoo ~ray!", "G4 C5 E5 G4 C5 E5 D5 C5", ".5 .5 1 .5 .5 1 2 2"),
    mel("Long, long tails and ti ~ny arms!", "A4 A4 C5 D5 E5 D5 C5", "1 .5 .5 1 1 1 3"),
    mel("Stomp, stomp, swish your tail,", "E5 E5 F5 E5 D5", "1 1 1 1 4"),
    mel("ROAR! Di ~no ~saur fun!", "G5 E5 D5 E5 C5", "2 .5 .5 1 4"),
]
SONG2 = [
    mel("Thump, thump, stomp, stomp!", "D5 D5 A4 A4", "1 1 1 1"),
    mel("Find the bones and put them back!", "B4 C5 D5 E5 D5 C5 D5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Legs go down and tails go swish!", "E5 F5 G5 E5 F5 G5 A5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Stomp like a di ~no!", "G5 F5 E5 D5 C5", ".5 .5 1 1 3"),
    mel("Thump, thump, stomp, stomp!", "D5 D5 A4 A4", "1 1 1 1"),
    mel("Ribs go here and arms go there!", "B4 C5 D5 E5 D5 C5 D5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Big round head goes on the top!", "E5 F5 G5 E5 F5 G5 A5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Stomp like a di ~no!", "G5 F5 E5 D5 C5", ".5 .5 1 1 3"),
]
SONG3 = [   # reprise, tune of song 1
    mel("Di ~no day, di ~no day, hoo ~ray!", "G4 C5 E5 G4 C5 E5 D5 C5", ".5 .5 1 .5 .5 1 2 2"),
    mel("Our T ~rex is stand ~ing tall!", "A4 A4 C5 D5 E5 D5 C5", "1 .5 .5 1 1 1 3"),
    mel("Stomp, stomp, egg is safe,", "E5 E5 F5 E5 D5", "1 1 1 1 4"),
    mel("ROAR! Let's have some fun!", "G5 E5 D5 E5 C5", "2 .5 .5 1 4"),
    mel("Di ~no day, di ~no day, hoo ~ray!", "G4 C5 E5 G4 C5 E5 D5 C5", ".5 .5 1 .5 .5 1 2 2"),
    mel("Clo ~ver thumps and Pa ~pa hops!", "A4 A4 C5 D5 E5 D5 C5", "1 .5 .5 1 1 1 3"),
    mel("Stomp, stomp, swish your tail,", "E5 E5 F5 E5 D5", "1 1 1 1 4"),
    mel("ROAR! Di ~no ~saur fun!", "G5 E5 D5 E5 C5", "2 .5 .5 1 4"),
]
BPM1, BPM2, BPM3 = 118, 108, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 16.0), ("sub", S.SUB_LEN), ("song1", slen(SONG1, BPM1) + 2.0), ("tour", 14.0),
         ("oops", 20.0), ("plan", 10.0), ("try1", 22.0), ("try2", 24.0), ("callresp", 14.0), ("froggy", 21.0),
         ("try3", 22.0), ("bonk", 3.4), ("try4", 22.0), ("sad", 9.0), ("meet", 34.0), ("lesson", 22.0),
         ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 16.0), ("chase", 46.0), ("quiz", 15.0), ("land", 26.0),
         ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
COL_T = 9.0                      # u in "oops" when the skeleton starts to fall
FALL = 0.55                      # fall time
HOOK_BEAT, HOOK_U = "oops", COL_T + 0.1
SPEED = 480.0                    # chase scroll px/s
OPEN_U = 11.0                    # u in "land" when the clock says 10:00

DLG = [
    ("open", 1.0, "kid", "Dino Day at the museum!"), ("open", 4.6, "star", "Look! A giant T-REX!"),
    ("open", 8.4, "papa", "Wow! It's SO big!"), ("open", 12.6, "frog", "Ribbit!"),
    ("tour", 0.6, "papa", "Look, a real DINO EGG!"), ("tour", 4.4, "kid", "Don't touch, Papa!"),
    ("tour", 7.6, "star", "And here's the bone map!"), ("tour", 11.0, "kid", "The museum opens at TEN!"),
    ("oops", 0.6, "papa", "Hmm? A loose bone!"), ("oops", 4.4, "kid", "Papa, don't pull it!"), ("oops", 6.6, "papa", "Just a tiny wiggle..."),
    ("oops", 13.0, "papa", "Oops..."), ("oops", 16.0, "kid", "Papa, you're a DINO!"),
    ("plan", 0.6, "papa", "We'll fix it before ten!"), ("plan", 5.4, "kid", "Let's go, Papa!"),
    ("try1", 0.6, "papa", "Super fast building!"), ("try1", 9.2, "kid", "The legs are ARMS!"), ("try1", 15.8, "papa", "Wrong way!"),
    ("try2", 0.6, "papa", "Stack them up! Up, up!"), ("try2", 6.2, "kid", "It's too TALL!"), ("try2", 8.8, "papa", "Whoa! WHOA!"),
    ("try2", 12.2, "kid", "Listen! Bone music!"), ("try2", 20.2, "papa", "That's not a dinosaur!"),
    ("callresp", 0.6, "kid", "Can you ROAR like a T-rex?"), ("callresp", 8.6, "kid", "Louder! ROAR!"),
    ("froggy", 0.9, "frog", "Ribbit! My turn!"), ("froggy", 6.4, "papa", "The skull is MOVING!"), ("froggy", 10.4, "kid", "Is it alive?!"),
    ("froggy", 16.6, "kid", "It's Froggy!"),
    ("try3", 0.6, "papa", "Sticky tape will help!"), ("try3", 7.0, "kid", "It's sticking to YOU!"), ("try3", 11.6, "kid", "Papa-saurus!"),
    ("try3", 15.2, "papa", "Help! Get it off!"),
    ("try4", 0.6, "papa", "The super vacuum!"), ("try4", 6.0, "kid", "The bones are inside!"), ("try4", 8.2, "papa", "Oops! Wrong button!"),
    ("try4", 15.6, "papa", "Uh-oh..."),
    ("sad", 1.0, "papa", "It's almost ten..."), ("sad", 4.6, "kid", "We can't fix it..."),
    ("meet", 1.0, "papa", "What was that?"), ("meet", 3.6, "kid", "The bones are jumping!"),
    ("meet", 11.4, "clover", "Thump, thump... HELLO!"), ("meet", 17.0, "kid", "Clover! You came!"), ("meet", 20.2, "clover", "I LOVE dinosaurs!"),
    ("meet", 23.6, "papa", "We broke the T-rex..."), ("meet", 27.6, "clover", "I can help! Look at the map!"),
    ("lesson", 0.6, "clover", "Legs go first!"), ("lesson", 3.6, "clover", "Which bone is a LEG?"), ("lesson", 11.4, "kid", "B! The long one!"),
    ("lesson", 13.4, "clover", "Yes! THUMP THUMP!"), ("lesson", 18.8, "papa", "Hooray, legs!"),
    ("twist", 0.6, "papa", "And now... the TAIL!"), ("twist", 5.2, "papa", "Ta-daa!"), ("twist", 9.4, "kid", "THE EGG!"),
    ("twist", 12.0, "clover", "Hop on the cart! Go!"),
    ("chase", 2.4, "papa", "Come back, egg!"), ("chase", 11.0, "papa", "Ouch! A fish!"), ("chase", 17.6, "kid", "The egg is in SPACE!"),
    ("chase", 24.4, "clover", "A rainbow egg!"), ("chase", 31.0, "papa", "Wheee! Slippery!"), ("chase", 34.6, "papa", "Where is the egg?"),
    ("chase", 36.4, "kid", "BEHIND YOU!"), ("chase", 42.0, "clover", "Back to the Dino Hall!"),
    ("land", 2.0, "papa", "GOT IT!"), ("land", 4.0, "papa", "Whoa... slippery egg!"), ("land", 5.6, "clover", "THUMP THUMP!"),
    ("land", 8.0, "kid", "It's SAFE!"), ("land", 11.6, "star", "Ten o'clock!"), ("land", 14.2, "papa", "The museum is OPEN!"),
    ("land", 20.0, "clover", "Thump, thump... HOORAY!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def roar(seed=3, f=170, amp=0.6, dur=0.9):
    w = K.word([(0, "o"), (0.4, "a"), (1, "a")], [(0, f), (0.3, f * 1.25), (1, f * 0.8)], dur, amp, seed); tt = np.arange(len(w)) / K.SR
    return w * (0.65 + 0.35 * np.sign(np.sin(2 * np.pi * 33 * tt)))
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def clatter(mix, st, n=16, amp=0.1):
    rnd = random.Random(int(st * 10) + 3)
    for k in range(n): mix.tone(st + k * 0.045 + rnd.uniform(0, 0.03), rnd.uniform(500, 1400), 0.09, amp, "pluck")
    mix.thud(st, amp * 4); mix.kick(st, amp * 3)
def clack(mix, st, amp=0.12): mix.tone(st, 900, 0.07, amp, "pluck"); mix.tone(st + 0.02, 1300, 0.05, amp * 0.6, "pluck")
def tick(mix, st, n, amp=0.05):
    for k in range(n): mix.tone(st + k * 0.5, 1800 if k % 2 else 1500, 0.03, amp, "toy")
def stomp(mix, st, amp=0.3): mix.kick(st, amp); mix.thud(st, amp * 0.8)
def hum(mix, st, dur, amp=0.05):
    k = 0
    while k * 0.25 < dur: mix.tone(st + k * 0.25, 110 + 6 * (k % 2), 0.3, amp, "bass"); k += 1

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
    ST.bed(mix, T, T + 16, "happy", 0.35, 118); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.add(T + 2.0, B.word_wow(), 0.9, mouth="kid"); mix.chime(T + 5.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    mix.add(T + 6.4, roar(4, 150, 0.4)); mix.riser(T + 10.0, 1.0, 0.1); mix.gong(T + 11.0, 0.15); mix.boing(T + 13.0, 0.4)
    mix.add(T + 14.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (2, 6):
            for k in range(2): stomp(mix, L["t0"] + k * 60 / BPM1, 0.3)
        if L["li"] in (3, 7): mix.add(L["t0"] + 0.05, roar(10 + L["li"], 160, 0.35))
@a
def A_tour(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.32, 112); mix.chime(T + 0.8, (1318.5, 1568.0, 2093.0), 0.1)
    mix.add(T + 3.6, S.whistle_slide(500, 900, 0.5, 0.1)); mix.boing(T + 5.4, 0.5); mix.add(T + 5.6, whoa(4), 0.8, mouth="papa")
    mix.pop(T + 8.0, 0.4); tick(mix, T + 11.0, 6)
@a
def A_oops(mix, T):
    ST.bed(mix, T, T + 6.0, "sneaky", 0.4, 104); tick(mix, T + 0.2, 8, 0.03)
    for k in range(5): clack(mix, T + 5.8 + k * 0.4, 0.1)
    mix.pop(T + 8.3, 0.7); mix.add(T + 8.4, S.whistle_slide(400, 1200, 0.5, 0.12))
    for k in range(6): clack(mix, T + 8.5 + k * 0.08, 0.12)
    mix.add(T + COL_T, S.whistle_slide(1200, 300, FALL, 0.14)); clatter(mix, T + COL_T + FALL, 22, 0.12); mix.gong(T + COL_T + FALL, 0.12)
    mix.add(T + COL_T + 0.95, S.splat(0.2, seed=3)); mix.boing(T + COL_T + 0.95, 0.5); mix.poof(T + COL_T + 0.7, 0.5)
    ST.bed(mix, T + 11.0, T + 20, "happy", 0.3, 100)
    mix.add(T + 14.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(T + 17.6, roar(5, 140, 0.6), 0.9, mouth="papa")
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 10, "happy", 0.32, 120)
    for k in range(6): mix.pop(T + 1.4 + k * 0.45, 0.3); mix.tone(T + 1.4 + k * 0.45, NOTE[["C5", "D5", "E5", "F5", "G5", "A5"][k]], 0.2, 0.1, "glock")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 22, "chase", 0.36, 140); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(22): clack(mix, T + 1.4 + k * 0.27 + 0.45, 0.08); mix.add(T + 1.4 + k * 0.27, S.whoosh(0.2, 0.12, seed=k))
    mix.gong(T + 7.6, 0.12); ST.bed(mix, T + 7.6, T + 12.6, "sneaky", 0.38)
    mix.add(T + 9.6, B.word_wow(), 0.8, mouth="kid")
    for k in range(4): mix.add(T + 10.4 + k * 0.4, S.whistle_slide(600, 900, 0.2, 0.08))
    mix.add(T + 12.6, S.whistle_slide(900, 300, 0.6, 0.12)); clatter(mix, T + 13.0 + FALL, 18, 0.1)
    mix.add(T + 17.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 9.4, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(21): clack(mix, T + 1.4 + k * 0.28 + 0.45, 0.07); mix.tone(T + 1.85 + k * 0.28, 300 + k * 30, 0.1, 0.05, "toy")
    for k in range(4): mix.add(T + 7.6 + k * 0.45, S.whistle_slide(500, 700, 0.2, 0.08)); mix.add(T + 7.8 + k * 0.45, S.whistle_slide(700, 500, 0.2, 0.08))
    mix.add(T + 9.2, whoa(6), 0.9, mouth="papa"); mix.add(T + 9.4, S.whistle_slide(1400, 400, 1.0, 0.14)); clatter(mix, T + 10.4, 22, 0.11)
    ST.bed(mix, T + 11.4, T + 24, "calm", 0.25, 100)
    for k, n in enumerate(XYLO_TUNE): mix.tone(T + XYLO_T0 + k * XYLO_DT, NOTE[n], 0.5, 0.2, "glock")
    mix.add(T + 19.4, B.word_wow(), 0.8, mouth="kid"); mix.add(T + 21.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.36, 120)
    for k, st in enumerate((3.4, 6.0, 11.0)):
        mix.add(T + st, roar(20 + k, 260, 0.5), 0.9, mouth="kid"); mix.add(T + st + 0.08, roar(30 + k, 140, 0.5), 0.8, mouth="papa"); stomp(mix, T + st, 0.3)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3); S.banner_sfx(mix, T + 0.2, 0.5); mix.boing(T + 2.6, 0.5); mix.poof(T + 3.2, 0.3)
    ST.bed(mix, T + 3.4, T + 15.6, "sneaky", 0.45, 112)
    for k in range(16): clack(mix, T + 4.2 + k * 0.7, 0.12); mix.boing(T + 4.2 + k * 0.7, 0.2)
    mix.add(T + 6.0, whoa(7), 0.9, mouth="papa")
    mix.boing(T + 15.6, 0.7); mix.add(T + 15.7, S.whistle_slide(400, 1800, 0.6, 0.15)); mix.chime(T + 16.0, (1046.5, 1318.5, 1568.0), 0.1)
    ST.bed(mix, T + 16.0, T + 21, "happy", 0.3); mix.add(T + 18.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 122); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.add(T + 1.6 + k * 0.5, S.whistle_slide(300, 600, 0.4, 0.08))
    for k in range(21): mix.pop(T + 2.4 + k * 0.22 + 0.4, 0.25)
    for k in range(10): stomp(mix, T + 8.0 + k * 0.6, 0.3)
    mix.add(T + 10.4, roar(8, 140, 0.7), 1.0, mouth="papa"); mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.add(T + 14.0 + k * 0.3, S.whoosh(0.25, 0.15, seed=40 + k))
    for k in range(10): mix.pop(T + 18.0 + k * 0.1, 0.3)
    clatter(mix, T + 18.8, 14, 0.08)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 22, "chase", 0.32, 130); S.banner_sfx(mix, T + 0.2, 0.5)
    hum(mix, T + 1.6, 6.0); mix.add(T + 2.0, S.whistle_slide(300, 1200, 4.0, 0.08))
    for k in range(10): mix.pop(T + 2.4 + k * 0.4, 0.3)
    mix.add(T + 6.2, S.whistle_slide(800, 300, 0.4, 0.1)); mix.tone(T + 8.0, 1200, 0.1, 0.15, "toy")
    hum(mix, T + 9.0, 3.0, 0.08); mix.add(T + 9.0, S.whistle_slide(300, 1800, 1.0, 0.14)); clatter(mix, T + 10.2, 22, 0.1)
    mix.add(T + 9.2, whoa(9), 0.9, mouth="papa"); mix.boing(T + 11.0, 0.5)
    mix.add(T + 17.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); clack(mix, T + 20.0, 0.12)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4); tick(mix, T + 0.5, 16, 0.03)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_meet(mix, T):
    for st in (0.2, 2.6, 5.0, 7.0): S.thump_sfx(mix, T + st, 0.4); clatter(mix, T + st + 0.15, 6, 0.06)
    ST.bed(mix, T + 1.2, T + 9.0, "sneaky", 0.45)
    mix.gong(T + 8.0, 0.12); mix.boing(T + 9.0, 0.5); mix.boing(T + 9.8, 0.5); S.thump_sfx(mix, T + 10.6, 0.35)
    mix.chime(T + 11.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 12.0, B.word_wow(), 0.8, mouth="kid")
    ST.bed(mix, T + 11.0, T + 34, "happy", 0.36, 120); mix.boing(T + 20.6, 0.4)
    mix.chime(T + 29.4, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.34, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(3): mix.pop(T + 4.6 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.chime(T + 11.4, (1046.5, 1318.5, 1568.0), 0.12)
    for k in range(3):
        S.thump_sfx(mix, T + 14.0 + k * 1.2, 0.3, 2); mix.tone(T + 14.6 + k * 1.2, NOTE[["C5", "E5", "G5"][k]], 0.3, 0.12, "glock"); clack(mix, T + 14.6 + k * 1.2)
    mix.add(T + 18.4, B.word_yay(), 0.9, mouth="kid")
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["clover", "clover", "all", "all"] * 2, chords=("G", "C", "F", "G"), style="bouncy")
    for L in L2:
        if L["li"] in (0, 4): S.thump_sfx(mix, L["t0"] + 0.05, 0.22, 2)
    for (st, i) in song2_hops(): clack(mix, st + 0.55, 0.08)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 6.0, "happy", 0.34, 120)
    for k in range(3): clack(mix, T + 3.2 + k * 0.5 + 0.55, 0.12)
    mix.chime(T + 5.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    mix.add(T + 6.0, S.whoosh(0.6, 0.4)); mix.boing(T + 6.4, 0.8); mix.add(T + 6.45, S.whistle_slide(500, 1900, 0.8, 0.18))
    mix.gong(T + 7.6, 0.15); ST.bed(mix, T + 7.6, T + 10, "sneaky", 0.4); mix.riser(T + 8.4, 1.0, 0.12)
    ST.bed(mix, T + 10.0, T + 16, "chase", 0.4)
    for k in range(8): mix.add(T + 10.0 + k * 0.25, S.whistle_slide(300, 320, 0.2, 0.04))
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 46, "chase", 0.42)
    for k in range(int(46 / 0.6)): mix.tone(T + k * 0.6, 220 if k % 2 else 180, 0.08, 0.05, "pluck")
    mix.tone(T + FISH_HIT, 600, 0.3, 0.2, "bell"); S.hit(mix, T + FISH_HIT, 0.5)
    mix.boing(T + SPACE_T, 0.7); mix.add(T + SPACE_T, S.whistle_slide(500, 1800, 1.2, 0.14)); mix.add(T + SPACE_T + 1.2, S.whistle_slide(1800, 500, 1.2, 0.14))
    mix.chime(T + SPACE_T + 0.6, (1568.0, 2093.0, 2637.0), 0.1)
    mix.chime(T + RAIN_T, (1046.5, 1318.5, 1568.0, 2093.0, 2637.0), 0.12)
    mix.add(T + SLIP_T, S.whistle_slide(400, 1500, 1.4, 0.12)); mix.add(T + SLIP_T + 0.1, whoa(11), 0.9, mouth="papa")
    mix.boing(T + 37.6, 0.6); mix.add(T + 37.7, S.whistle_slide(400, 1400, 0.8, 0.12))
    mix.add(T + 38.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.riser(T + 41.0, 4.0, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + 4.0, "chase", 0.4); mix.add(T + 0.4, S.whistle_slide(400, 900, 1.2, 0.1))
    mix.pop(T + 1.9, 0.8); mix.add(T + 3.9, whoa(12), 0.9, mouth="papa"); mix.boing(T + 4.0, 0.6)
    mix.add(T + 4.0, S.whistle_slide(500, 1500, 1.2, 0.14)); mix.thud(T + 5.2, 0.4); mix.add(T + 5.3, S.whistle_slide(1200, 500, 0.8, 0.1))
    S.thump_sfx(mix, T + 5.8, 0.5); mix.boing(T + 6.2, 0.8); mix.add(T + 6.2, S.whistle_slide(500, 1700, 0.7, 0.16))
    mix.chime(T + 7.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + 7.4, B.word_yay(), 1.0, mouth="kid")
    ST.bed(mix, T + 7.0, T + 26, "happy", 0.36, 126)
    for k in range(2): mix.tone(T + OPEN_U + k * 0.6, [784.0, 659.25][k], 0.9, 0.2, "bell")
    mix.chime(T + 14.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.pop(T + 16.2, 0.6); mix.add(T + 16.6, B.word_wow(), 0.8, mouth="kid")
    S.thump_sfx(mix, T + 21.0, 0.3)
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    for L in L3:
        if L["li"] in (2, 6):
            for k in range(2): stomp(mix, L["t0"] + k * 60 / BPM3, 0.3)
        if L["li"] in (3, 7): mix.add(L["t0"] + 0.05, roar(40 + L["li"], 170, 0.35))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.thump_sfx(mix, e + 3.0, 0.3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.thump_sfx(mix, T + 9.0, 0.3); mix.add(T + 10.0, roar(50, 160, 0.4))

MOUTH = {}

# ---------------- the bone system ----------------
PC, HOME = [], []
def _add(kind, x0, y0, x1, y1, w, grp):
    x0 += DX; x1 += DX
    PC.append(dict(kind=kind, L=math.hypot(x1 - x0, y1 - y0), w=w, grp=grp))
    HOME.append(((x0 + x1) / 2, (y0 + y1) / 2, math.atan2(y1 - y0, x1 - x0), 1.0))
_add("seg", 1680, 625, 1800, 650, 16, "tail"); _add("seg", 1550, 605, 1680, 625, 22, "tail"); _add("seg", 1410, 590, 1550, 605, 28, "tail")
_add("seg", 1080, 450, 1160, 500, 24, "back"); _add("seg", 1160, 500, 1280, 540, 32, "back"); _add("seg", 1280, 540, 1410, 590, 32, "back")
for _i, _rx in enumerate((1195, 1240, 1285, 1330, 1375)):
    _ys = 500 + (_rx - 1160) * 0.36
    _add("rib", _rx, _ys + 10, _rx + 22, _ys + 150 - _i * 16, 14, "ribs")
_add("seg", 1450, 600, 1440, 770, 28, "legs"); _add("seg", 1440, 770, 1500, 920, 24, "legs"); _add("seg", 1515, 935, 1430, 940, 18, "legs")
_add("seg", 1390, 600, 1350, 770, 30, "legs"); _add("seg", 1350, 770, 1410, 920, 26, "legs"); _add("seg", 1425, 935, 1335, 942, 20, "legs")
_add("seg", 1205, 590, 1190, 640, 12, "arms"); _add("seg", 1190, 640, 1162, 628, 10, "arms")
PC.append(dict(kind="skull", L=0, w=0, grp="head")); HOME.append((990 + DX, 420, 0.0, 0.9))
NP = len(PC)
IDX = {g: [i for i, p in enumerate(PC) if p["grp"] == g] for g in ("tail", "back", "ribs", "legs", "arms", "head")}
SK = IDX["head"][0]
LOOSE = IDX["ribs"][3]

def _pile():
    rnd = random.Random(11); out = []
    for i, p in enumerate(PC):
        if p["kind"] == "skull": out.append((1330 + DX, FL - 98, -0.12, 0.9)); continue
        x = rnd.uniform(1200, 1840); ang = rnd.choice((0.0, math.pi)) + rnd.uniform(-0.3, 0.3)
        if p["kind"] == "rib": ang = rnd.uniform(-0.4, 0.4)
        out.append((x, FL - p["w"] * 0.6 - rnd.uniform(0, 60), ang, 1.0))
    return out
PILE = _pile()

def _swap():
    """TRY 1: the legs end up as big ARMS waving up from the chest; the tiny arms are the legs (body sits low)."""
    out = list(HOME); dy = 290
    for g in ("back", "ribs", "tail", "head"):
        for i in IDX[g]: x, y, ang, s = HOME[i]; out[i] = (x, y + dy, ang, s)
    sx, sy = 1220 + DX, 590 + dy
    for j, i in enumerate(IDX["legs"]):
        arm, k = j // 3, j % 3; ox = sx - 50 * arm
        pts = [(ox, sy), (ox - 50, sy - 150), (ox - 80, sy - 300), (ox - 140, sy - 340)]
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        out[i] = ((x0 + x1) / 2, (y0 + y1) / 2, math.atan2(y1 - y0, x1 - x0), 1.0)
    a0, a1 = IDX["arms"]; hx = 1420 + DX
    out[a0] = (hx, 590 + dy + 30, math.pi / 2, 1.0); out[a1] = (hx - 14, FL - 8, math.pi, 1.0)
    return out
SWAP = _swap()

TWX = 1450
def _tower():
    order = sorted([i for i in range(NP) if i != SK], key=lambda i: -PC[i]["L"])
    out = [None] * NP; acc = 0.0
    for j, i in enumerate(order):
        th = PC[i]["w"] * 0.8 + 4 + (PC[i]["L"] * 0.16 if PC[i]["kind"] == "rib" else 0)
        out[i] = (TWX, FL - acc - th / 2, 0.0 if j % 2 else math.pi, 1.0); acc += th
    out[SK] = (TWX, FL - acc - 96, 0.0, 0.9)
    return out, order
TOWER, TORDER = _tower()
def _xylo():
    out = [None] * NP
    for j, i in enumerate(TORDER):
        out[i] = (TWX - 40 - j * 38, FL - PC[i]["L"] / 2 - 4, -math.pi / 2, 1.0)
    out[SK] = (TWX + 110, FL - 98, 0.0, 0.9)
    return out
XYLO = _xylo()
XYLO_TUNE = ["C5", "D5", "E5", "C5", "E5", "F5", "G5", "G5", "A5", "G5", "E5", "C6"]
XYLO_T0, XYLO_DT = 13.0, 0.5
XYLO_HOPS = [TORDER[min(len(TORDER) - 1, int(k * (len(TORDER) - 1) / (len(XYLO_TUNE) - 1)))] for k in range(len(XYLO_TUNE))]

def papasaurus(px, fy, t, wag=0.0):
    """TRY 3: every bone taped onto Papa (Papa faces left)."""
    out = [None] * NP; hy = B.head_y(PS, fy)
    out[SK] = (px - 6, hy - 118, 0.0, 0.8)
    for j, i in enumerate(IDX["ribs"]): out[i] = (px - 80 + j * 40, fy - 330, math.pi / 2 + 0.1, 0.7)
    for j, i in enumerate(IDX["back"]): out[i] = (px + 150 + j * 26, fy - 560 + j * 110, -0.9, 0.8)
    for j, i in enumerate(IDX["tail"]): out[i] = (px + 420 - j * 105, fy - 120 - (2 - j) * 0 - j * 40, 0.25 + wag, 1.0)
    for j, i in enumerate(IDX["legs"]):
        side = -1 if j < 3 else 1; k = j % 3
        out[i] = (px + side * 55, fy - 210 + k * 95, math.pi / 2 if k < 2 else 0.0, 0.6)
    a0, a1 = IDX["arms"]; out[a0] = (px - 170, fy - 420, 2.3, 1.0); out[a1] = (px + 170, fy - 420, 0.8, 1.0)
    return out

def lerp_pose(a_, b_, k, arc=0.0):
    k2 = ease(clamp(k))
    return (a_[0] + (b_[0] - a_[0]) * k2, a_[1] + (b_[1] - a_[1]) * k2 - arc * math.sin(clamp(k) * math.pi),
            a_[2] + (b_[2] - a_[2]) * k2, a_[3] + (b_[3] - a_[3]) * k2)

def hop_pose(a_, b_, tt, dur=0.6, arc=260):
    if tt <= 0: return a_
    if tt >= dur: return b_
    return lerp_pose(a_, b_, tt / dur, arc)

def fall_pose(a_, b_, tt, dur=FALL, spin=0.0):
    """gravity fall from a_ to b_ (x linear, y accelerating) + a small bounce."""
    if tt <= 0: return a_
    if tt < dur:
        k = tt / dur
        return (a_[0] + (b_[0] - a_[0]) * k, a_[1] + (b_[1] - a_[1]) * k * k, a_[2] + (b_[2] - a_[2] + spin) * k, a_[3] + (b_[3] - a_[3]) * k)
    q = tt - dur; bb = 36 * abs(math.sin(q * 11)) * math.exp(-q * 6)
    return (b_[0], b_[1] - bb, b_[2] + spin, b_[3])

def collapse(src, dst, tt, seed=5):
    rnd = random.Random(seed); out = []
    for i in range(NP):
        dl = rnd.uniform(0, 0.12); sp = rnd.uniform(-0.6, 0.6)
        out.append(fall_pose(src[i], dst[i], tt - dl, FALL, sp))
    return out

def rot_pose(p, th, cx, cy):
    c, s = math.cos(th), math.sin(th); dx, dy = p[0] - cx, p[1] - cy
    return (cx + dx * c - dy * s, cy + dx * s + dy * c, p[2] + th, p[3])

# --- drawing ---
def make_skull():
    L = Image.new("RGBA", (330, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([40, 132, 232, 200], radius=30, fill=BONE, outline=OUTL, width=6)            # jaw
    d.ellipse([140, 18, 312, 182], fill=BONE, outline=OUTL, width=6)                               # cranium
    d.rounded_rectangle([12, 58, 236, 162], radius=48, fill=BONE, outline=OUTL, width=6)           # snout
    d.ellipse([147, 25, 305, 175], fill=BONE); d.rectangle([150, 64, 226, 156], fill=BONE)
    d.arc([12, 58, 236, 162], 90, 135, fill=OUTL, width=6)
    d.ellipse([194, 48, 264, 118], fill=(85, 75, 90), outline=OUTL, width=5)                       # eye socket
    d.ellipse([206, 58, 228, 80], fill=(255, 255, 255)); d.ellipse([234, 92, 244, 102], fill=(255, 255, 255))
    d.arc([186, 24, 272, 78], 200, 340, fill=OUTL, width=7)                                         # brow ridge
    d.ellipse([146, 100, 184, 138], fill=BONE2, outline=OUTL, width=4)                              # cheek hole
    d.ellipse([34, 80, 56, 98], fill=OUTL)                                                          # nostril
    d.arc([30, 70, 222, 156], 25, 155, fill=OUTL, width=6)                                          # smile (no teeth)
    d.ellipse([228, 120, 262, 146], fill=(255, 190, 190))                                           # blush
    return L
SKULL = make_skull()
_SKC = {}
def skull_img(s, mirror=False):
    key = (round(s, 2), mirror)
    if key not in _SKC:
        L = SKULL.resize((max(2, int(330 * s)), max(2, int(240 * s))), Image.LANCZOS)
        if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
        if len(_SKC) > 60: _SKC.clear()
        _SKC[key] = L
    return _SKC[key]

def draw_skull(img, x, y, ang, s, mirror=False):
    if s < 0.05: return
    L = skull_img(s, mirror)
    if abs(ang) > 0.01: L = L.rotate(-math.degrees(ang), expand=True, resample=Image.BICUBIC)
    img.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)

def seg_bone(d, cx, cy, ang, L, w, col=BONE):
    if L < 4 or w < 2: return
    c, s = math.cos(ang), math.sin(ang); hx, hy = c * L / 2, s * L / 2; nx, ny = -s, c
    p0 = (cx - hx, cy - hy); p1 = (cx + hx, cy + hy); r = w * 0.55; off = w * 0.38; ow = max(2, w * 0.25)
    knobs = [(p[0] + sg * nx * off, p[1] + sg * ny * off) for p in (p0, p1) for sg in (-1, 1)]
    d.line([p0, p1], fill=OUTL, width=int(w + 2 * ow))
    for kx, ky in knobs: d.ellipse([kx - r - ow, ky - r - ow, kx + r + ow, ky + r + ow], fill=OUTL)
    d.line([p0, p1], fill=col, width=int(w))
    for kx, ky in knobs: d.ellipse([kx - r, ky - r, kx + r, ky + r], fill=col)

def rib_bone(d, cx, cy, ang, L, w, col=BONE):
    if L < 4 or w < 2: return
    c, s = math.cos(ang), math.sin(ang); nx, ny = -s, c; ow = max(2, w * 0.3)
    p0 = (cx - c * L / 2, cy - s * L / 2)
    pts = [(p0[0] + c * L * q + nx * math.sin(q * math.pi) * L * 0.16, p0[1] + s * L * q + ny * math.sin(q * math.pi) * L * 0.16) for q in [k / 8 for k in range(9)]]
    d.line(pts, fill=OUTL, width=int(w + 2 * ow), joint="curve")
    for (x, y), r in ((pts[0], w * 0.8 + ow), (pts[-1], w / 2 + ow)): d.ellipse([x - r, y - r, x + r, y + r], fill=OUTL)
    d.line(pts, fill=col, width=int(w), joint="curve")
    for (x, y), r in ((pts[0], w * 0.8), (pts[-1], w / 2)): d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def draw_piece(img, d, i, p, col=BONE, mirror_skull=False):
    if p is None: return
    k = PC[i]["kind"]; x, y, ang, s = p
    if k == "skull": draw_skull(img, x, y, ang, s, mirror_skull)
    elif k == "rib": rib_bone(d, x, y, ang, PC[i]["L"] * s, PC[i]["w"] * s, col)
    else: seg_bone(d, x, y, ang, PC[i]["L"] * s, PC[i]["w"] * s, col)

def draw_bones(img, poses, skip=(), mirror_skull=False, xform=None, col=BONE):
    d = ImageDraw.Draw(img)
    for i in range(NP):
        if i in skip or poses[i] is None: continue
        p = poses[i]
        if xform is not None:
            ox, oy, ax, ay, k = xform; p = (ox + (p[0] - ax) * k, oy + (p[1] - ay) * k, p[2], p[3] * k)
        draw_piece(img, d, i, p, col, mirror_skull)

# ---------------- props ----------------
def egg(img, x, cy, h=EGH, ang=0.0, tint=None):
    d = ImageDraw.Draw(img); R = h / 2; c, s = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + px * c - py * s, cy + px * s + py * c)
    pts = [P(0.74 * R * math.sin(th) * (1 - 0.14 * math.cos(th)), -R * math.cos(th)) for th in [2 * math.pi * k / 48 for k in range(48)]]
    col = tint or EGGC
    d.polygon(pts, fill=col); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(h * 0.035)))
    dark = tuple(int(v * 0.72) for v in col) if tint else EGGS
    for (px, py, r) in ((-0.3, -0.25, 0.12), (0.26, 0.08, 0.1), (-0.08, 0.48, 0.13), (0.28, -0.52, 0.07), (-0.38, 0.22, 0.08)):
        qx, qy = P(px * R, py * R); rr = r * R; d.ellipse([qx - rr, qy - rr, qx + rr, qy + rr], fill=dark)
    qx, qy = P(-0.3 * R, -0.55 * R); d.ellipse([qx - 0.1 * R, qy - 0.16 * R, qx + 0.1 * R, qy + 0.16 * R], fill=(255, 255, 255))

def nest(d, x, y, front=False):
    if not front:
        d.chord([x - 110, y - 50, x + 110, y + 40], 180, 360, fill=(150, 100, 60), outline=OUTL, width=5)
    else:
        d.chord([x - 120, y - 30, x + 120, y + 50], 0, 180, fill=(170, 115, 70), outline=OUTL, width=5)
        for k in range(6): xx = x - 95 + k * 38; d.line([(xx, y + 6), (xx + 30, y + 26)], fill=(120, 80, 45), width=5)

def pedestal(d, x=EGX):
    d.rectangle([x - 58, 560, x + 58, FL + 12], fill=(248, 248, 252), outline=OUTL, width=6)
    for k in (-30, 0, 30): d.line([(x + k, 580), (x + k, FL - 10)], fill=(220, 222, 235), width=6)
    d.rounded_rectangle([x - 86, 540, x + 86, 572], radius=8, fill=(240, 240, 248), outline=OUTL, width=6)
    d.rounded_rectangle([x - 86, FL - 10, x + 86, FL + 20], radius=8, fill=(240, 240, 248), outline=OUTL, width=6)
    d.rounded_rectangle([x - 50, 740, x + 50, 790], radius=8, fill=(255, 215, 90), outline=OUTL, width=4)
    d.text((x, 765), "EGG", font=B.font(30), fill=OUTL, anchor="mm")

def egg_home(img, d, wob=0.0):
    nest(d, EGX, EGY + 62); egg(img, EGX, EGY, EGH, wob); nest(ImageDraw.Draw(img), EGX, EGY + 62, True)

def clock(d, x, y, r, minute):
    d.ellipse([x - r - 10, y - r - 10, x + r + 10, y + r + 10], fill=(150, 100, 60), outline=OUTL, width=6)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 253, 240), outline=OUTL, width=4)
    for k in range(12):
        a_ = k / 12 * 2 * math.pi; L = 14 if k % 3 == 0 else 7
        d.line([(x + (r - 6) * math.sin(a_), y - (r - 6) * math.cos(a_)), (x + (r - 6 - L) * math.sin(a_), y - (r - 6 - L) * math.cos(a_))], fill=OUTL, width=5 if k % 3 == 0 else 3)
    ha = (9 + minute / 60.0) / 12 * 2 * math.pi; ma = minute / 60.0 * 2 * math.pi
    d.line([(x, y), (x + r * 0.5 * math.sin(ha), y - r * 0.5 * math.cos(ha))], fill=OUTL, width=9)
    d.line([(x, y), (x + r * 0.78 * math.sin(ma), y - r * 0.78 * math.cos(ma))], fill=RED, width=6)
    d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=OUTL)

def clock_min(t):
    a0 = TL["open"]; a1 = TL["land"] + OPEN_U
    return 60.0 * clamp((t - a0) / (a1 - a0))

def party_hat(d, x, y, s=1.0, t=0.0):
    d.polygon([(x - 50 * s, y), (x, y - 140 * s), (x + 50 * s, y)], fill=(255, 120, 190), outline=OUTL)
    d.line([(x - 50 * s, y), (x, y - 140 * s), (x + 50 * s, y), (x - 50 * s, y)], fill=OUTL, width=max(2, int(5 * s)))
    for k in range(3): yy = y - 30 * s - k * 36 * s; d.ellipse([x - 9 * s, yy - 9 * s, x + 9 * s, yy + 9 * s], fill=YEL, outline=OUTL, width=2)
    d.ellipse([x - 20 * s, y - 160 * s, x + 20 * s, y - 120 * s], fill=YEL, outline=OUTL, width=3)

def tape_roll(d, x, y, s=1.0):
    d.ellipse([x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s], fill=(200, 230, 255), outline=OUTL, width=5)
    d.ellipse([x - 18 * s, y - 18 * s, x + 18 * s, y + 18 * s], fill=(255, 255, 255), outline=OUTL, width=4)

def vacuum(d, x, base, s=1.0, shake=0.0, nozzle=None):
    """museum vacuum cart: red canister on wheels with a hose to the nozzle (nx, ny, ang)."""
    sx = x + shake * 6; r = 90 * s
    if nozzle is not None:
        nx, ny, na = nozzle; mx = (sx + nx) / 2; my = min(base - 2 * r, ny) - 80
        pts = [((1 - q) ** 2 * sx + 2 * (1 - q) * q * mx + q * q * nx, (1 - q) ** 2 * (base - r * 1.4) + 2 * (1 - q) * q * my + q * q * ny) for q in [k / 14 for k in range(15)]]
        d.line(pts, fill=OUTL, width=int(30 * s), joint="curve"); d.line(pts, fill=(120, 120, 140), width=int(18 * s), joint="curve")
        c, sn = math.cos(na), math.sin(na)
        bl = [(nx - sn * 40, ny + c * 40), (nx + c * 50 - sn * 50, ny + sn * 50 + c * 50), (nx + c * 50 + sn * 50, ny + sn * 50 - c * 50), (nx + sn * 40, ny - c * 40)]
        d.polygon(bl, fill=(90, 90, 110), outline=OUTL); d.line(bl + bl[:1], fill=OUTL, width=5)
    d.ellipse([sx - r, base - 2.2 * r, sx + r, base - 0.2 * r], fill=RED, outline=OUTL, width=6)
    d.ellipse([sx - r * 0.5, base - 2.0 * r, sx - r * 0.1, base - 1.6 * r], fill=(255, 150, 150))
    d.rounded_rectangle([sx - 30 * s, base - 2.4 * r, sx + 30 * s, base - 2.1 * r], radius=8, fill=(60, 60, 80), outline=OUTL, width=4)
    for wx in (-0.6, 0.6): d.ellipse([sx + wx * r - 22 * s, base - 44 * s, sx + wx * r + 22 * s, base], fill=(60, 60, 80), outline=OUTL, width=4)

def cart(d, x, base, s=1.0):
    """cleaning cart the team rides: yellow cart, blue bucket, mop."""
    d.line([(x + 90 * s, base - 150 * s), (x + 150 * s, base - 330 * s)], fill=(150, 110, 70), width=int(14 * s))
    d.ellipse([x + 130 * s, base - 360 * s, x + 190 * s, base - 320 * s], fill=(240, 240, 245), outline=OUTL, width=4)
    d.rounded_rectangle([x - 150 * s, base - 170 * s, x + 150 * s, base - 50 * s], radius=int(20 * s), fill=YEL, outline=OUTL, width=6)
    d.rectangle([x - 150 * s, base - 120 * s, x + 150 * s, base - 104 * s], fill=(235, 160, 40))
    d.polygon([(x + 50 * s, base - 160 * s), (x + 130 * s, base - 160 * s), (x + 120 * s, base - 90 * s), (x + 60 * s, base - 90 * s)], fill=BLUE, outline=OUTL)
    for wx in (-100, 100): d.ellipse([x + wx * s - 28 * s, base - 56 * s, x + wx * s + 28 * s, base], fill=(60, 60, 80), outline=OUTL, width=4)

def fish_mobile(d, x, y, t):
    d.line([(x, 0), (x, y - 40)], fill=(120, 120, 120), width=4)
    sw = 0.25 * math.sin(t * 3)
    for k, (dx, dy, col) in enumerate(((-70, 0, ORANGE), (70, 20, (90, 190, 230)))):
        fx, fy = x + dx * math.cos(sw), y + dy
        d.line([(x, y - 40), (fx, fy - 30)], fill=(120, 120, 120), width=3)
        d.ellipse([fx - 46, fy - 26, fx + 46, fy + 26], fill=col, outline=OUTL, width=4)
        d.polygon([(fx + 40, fy), (fx + 74, fy - 26), (fx + 74, fy + 26)], fill=col, outline=OUTL)
        d.ellipse([fx - 30, fy - 10, fx - 18, fy + 2], fill=OUTL)

def wet_sign(d, x, base):
    d.polygon([(x - 70, base), (x - 30, base - 230), (x + 30, base - 230), (x + 70, base)], fill=YEL, outline=OUTL)
    d.line([(x - 70, base), (x - 30, base - 230), (x + 30, base - 230), (x + 70, base), (x - 70, base)], fill=OUTL, width=6)
    d.text((x, base - 150), "WET", font=B.font(40), fill=OUTL, anchor="mm"); d.text((x, base - 104), "FLOOR", font=B.font(34), fill=OUTL, anchor="mm")
    d.text((x, base - 54), "!", font=B.font(54), fill=RED, anchor="mm")

def crystal(d, x, base, s=1.0, glow=0.0):
    cols = [(150, 110, 230), (110, 200, 240), (240, 120, 200)]
    d.rounded_rectangle([x - 70 * s, base - 120 * s, x + 70 * s, base], radius=10, fill=(245, 240, 250), outline=OUTL, width=5)
    for k, (dx, h, w) in enumerate(((-34, 170, 30), (0, 240, 38), (36, 150, 28))):
        cx = x + dx * s; top = base - 120 * s - h * s
        d.polygon([(cx - w * s, base - 120 * s), (cx - w * s, top + 40 * s), (cx, top), (cx + w * s, top + 40 * s), (cx + w * s, base - 120 * s)], fill=cols[k], outline=OUTL)
        d.line([(cx, top), (cx, base - 120 * s)], fill=(255, 255, 255), width=3)

def bone_cursor(d, x, y, s=0.6): seg_bone(d, x, y, -0.5, 120 * s, 18 * s)

# ---------------- backgrounds ----------------
def floor(d, x0, x1, off=0):
    d.rectangle([x0, 760, x1, H], fill=(232, 214, 182))
    for row, y in enumerate(range(760, H, 64)):
        for k, xx in enumerate(range(x0 - 200 + ((row % 2) * 60) - (off % 120), x1 + 120, 120)):
            if (k + row) % 2: d.rectangle([xx, y, xx + 120, y + 64], fill=(218, 196, 160))
    d.line([(x0, 760), (x1, 760)], fill=OUTL, width=5)
    d.rectangle([x0, 742, x1, 760], fill=(190, 150, 110)); d.line([(x0, 742), (x1, 742)], fill=OUTL, width=4)

def arch_window(d, x, top, w, h, sky=((170, 215, 250), (230, 245, 255))):
    d.rectangle([x - w / 2, top + w / 2, x + w / 2, top + h], fill=sky[0], outline=OUTL, width=6)
    d.pieslice([x - w / 2, top, x + w / 2, top + w], 180, 360, fill=sky[0], outline=OUTL, width=6)
    d.rectangle([x - w / 2 + 3, top + w / 2 - 2, x + w / 2 - 3, top + w / 2 + 6], fill=sky[0])
    K.cloud(d, x - 10, top + h * 0.45, 0.35, (255, 255, 255))
    d.line([(x, top + 6), (x, top + h)], fill=OUTL, width=5); d.line([(x - w / 2, top + h * 0.55), (x + w / 2, top + h * 0.55)], fill=OUTL, width=5)

def make_hall():
    img = B.gradient(W, H, WALL1, WALL2).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 40], fill=(205, 175, 130)); d.line([(0, 40), (W, 40)], fill=OUTL, width=5)
    d.rectangle([0, 640, W, 742], fill=(225, 205, 170)); d.line([(0, 640), (W, 640)], fill=OUTL, width=4)
    arch_window(d, 120, 150, 170, 420); arch_window(d, 1660, 130, 190, 440)
    for x in (470, 1040): d.rectangle([x - 26, 40, x + 26, 742], fill=(242, 232, 210), outline=OUTL, width=4)
    # banner
    d.line([(1080, 40), (1120, 70)], fill=OUTL, width=4); d.line([(1520, 40), (1480, 70)], fill=OUTL, width=4)
    d.polygon([(1100, 66), (1500, 66), (1500, 176), (1300, 200), (1100, 176)], fill=GREEN, outline=OUTL)
    d.line([(1100, 66), (1500, 66), (1500, 176), (1300, 200), (1100, 176), (1100, 66)], fill=OUTL, width=6)
    d.text((1300, 124), "DINO HALL", font=B.font(64), fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=OUTL)
    # bone map poster
    d.rounded_rectangle([590, 200, 930, 450], radius=10, fill=(150, 100, 60), outline=OUTL, width=6)
    d.rectangle([610, 220, 910, 430], fill=(240, 248, 255), outline=OUTL, width=3)
    d.text((760, 248), "BONE MAP", font=B.font(36), fill=BLUE, anchor="mm")
    draw_bones(img, HOME, xform=(760, 352, 1380, 640, 0.27), col=(230, 238, 250))
    # dais
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([1150, FL - 22, 1915, FL + 30], radius=14, fill=(205, 200, 196), outline=OUTL, width=6)
    d.rounded_rectangle([1240, FL - 6, 1380, FL + 22], radius=6, fill=(255, 215, 90), outline=OUTL, width=3)
    d.text((1310, FL + 8), "T-REX", font=B.font(24), fill=OUTL, anchor="mm")
    return img

HALL = make_hall()

def hall_bg(t, sc):
    img = HALL.copy(); d = ImageDraw.Draw(img)
    clock(d, 300, 150, 82, sc.clock if sc.clock is not None else clock_min(t))
    pedestal(d)
    if sc.egg == "home": egg_home(img, d, sc.egg_wob)
    elif sc.egg == "nest": nest(d, EGX, EGY + 62); nest(d, EGX, EGY + 62, True)
    return img

def _hall_floor():
    d = ImageDraw.Draw(HALL); floor(d, 0, W)
    d.rounded_rectangle([1150, FL - 22, 1915, FL + 30], radius=14, fill=(205, 200, 196), outline=OUTL, width=6)
    d.rounded_rectangle([1240, FL - 6, 1380, FL + 22], radius=6, fill=(255, 215, 90), outline=OUTL, width=3)
    d.text((1310, FL + 8), "T-REX", font=B.font(24), fill=OUTL, anchor="mm")
_hall_floor()

# chase world: tiles of 1920 px
def make_tile(kind, sign):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    wall = {"ocean": ((150, 205, 240), (110, 175, 225)), "space": ((40, 45, 95), (25, 30, 70)), "gems": ((200, 165, 235), (170, 130, 215)),
            "halls": (WALL1, WALL2), "dino": (WALL1, WALL2)}[kind]
    img.paste(B.gradient(W, 742, wall[0], wall[1]).convert("RGB"), (0, 0)); d = ImageDraw.Draw(img)
    rnd = random.Random(hash(kind) % 1000)
    if kind == "ocean":
        for k in range(14): x, y = rnd.uniform(0, W), rnd.uniform(250, 700); r = rnd.uniform(8, 22); d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255), width=3)
        d.line([(960, 0), (960, 110)], fill=(90, 90, 90), width=4); d.line([(1400, 0), (1400, 120)], fill=(90, 90, 90), width=4)
        d.ellipse([760, 100, 1500, 300], fill=(70, 120, 190), outline=OUTL, width=6)                     # friendly whale model
        d.polygon([(1480, 200), (1640, 110), (1640, 290)], fill=(70, 120, 190), outline=OUTL)
        d.chord([800, 180, 1460, 330], 0, 180, fill=(225, 235, 250), outline=OUTL, width=5)
        d.ellipse([860, 170, 890, 200], fill=OUTL); d.arc([840, 210, 930, 250], 20, 160, fill=OUTL, width=5)
        for k in range(3): d.rounded_rectangle([200 + k * 560, 420, 420 + k * 560, 600], radius=10, fill=(245, 250, 255), outline=OUTL, width=5)
        for k in range(3): d.ellipse([260 + k * 560, 480, 360 + k * 560, 540], fill=[ORANGE, YEL, (255, 120, 150)][k], outline=OUTL, width=4)
    elif kind == "space":
        for k in range(80): x, y = rnd.uniform(0, W), rnd.uniform(40, 700); r = rnd.uniform(2, 5); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 200))
        for (x, y, r, col, ring) in ((400, 260, 110, (240, 170, 80), True), (1150, 200, 70, (110, 200, 240), False), (1600, 330, 90, (230, 110, 100), False)):
            d.line([(x, 0), (x, y - r)], fill=(150, 150, 170), width=4)
            d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=6)
            if ring: d.arc([x - r * 1.7, y - r * 0.45, x + r * 1.7, y + r * 0.45], 340, 200, fill=(255, 225, 150), width=12)
        d.ellipse([820, 470, 1000, 650], fill=(240, 240, 250), outline=OUTL, width=5)
        for (cx, cy, r) in ((870, 520, 18), (950, 590, 24), (900, 610, 12)): d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(210, 210, 225))
    elif kind == "gems":
        for k in range(30): x, y = rnd.uniform(0, W), rnd.uniform(60, 650); d.polygon([(x, y - 10), (x + 6, y), (x, y + 10), (x - 6, y)], fill=(255, 255, 255))
        for x in (350, 1600): crystal(d, x, 742, 0.9)
    else:
        arch_window(d, 1500, 140, 170, 400)
        for k in range(2): d.rounded_rectangle([250 + k * 520, 300, 520 + k * 520, 520], radius=10, fill=(150, 100, 60), outline=OUTL, width=6); d.rectangle([270 + k * 520, 320, 500 + k * 520, 500], fill=(245, 240, 225))
        for k in range(2):
            for j in range(3): fx = 330 + k * 520 + j * 50; fy = 440 - j * 30; d.ellipse([fx - 18, fy - 26, fx + 18, fy + 26], fill=(190, 160, 120))
    d.rectangle([0, 0, W, 40], fill=(205, 175, 130) if kind in ("halls", "dino") else tuple(int(v * 0.7) for v in wall[1])); d.line([(0, 40), (W, 40)], fill=OUTL, width=5)
    floor(d, 0, W)
    if sign:
        txt = {"ocean": "OCEAN HALL", "space": "SPACE HALL", "gems": "GEM HALL", "halls": "THIS WAY", "dino": "DINO HALL"}[kind]
        col = {"ocean": BLUE, "space": PURP, "gems": (220, 70, 160), "halls": ORANGE, "dino": GREEN}[kind]
        d.rounded_rectangle([60, 90, 460, 170], radius=16, fill=col, outline=OUTL, width=6)
        d.text((260, 130), txt, font=B.font(48), fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=OUTL)
    return img
WORLD = [("dino", True), ("halls", True), ("ocean", True), ("ocean", False), ("space", True), ("space", False), ("gems", True), ("gems", False),
         ("halls", True), ("halls", False), ("halls", False), ("dino", True), ("halls", False), ("ocean", True), ("space", True), ("gems", True), ("halls", True), ("dino", True)]
_TILES = {}
def tile(i):
    key = WORLD[i % len(WORLD)]
    if key not in _TILES: _TILES[key] = make_tile(*key)
    return _TILES[key]

def strip_bg(scroll):
    i0 = int(scroll // W); off = int(scroll - i0 * W)
    img = Image.new("RGB", (W, H)); img.paste(tile(i0).crop((off, 0, W, H)), (0, 0))
    if off > 0: img.paste(tile(i0 + 1).crop((0, 0, off, H)), (W - off, 0))
    return img

# chase event times (u in "chase")
FISH_T = 9.6; FISH_HIT = FISH_T + (1300 - 900) / SPEED
SPACE_T = 17.0
RAIN_T = 24.0
SLIP_T = 30.6

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, clover=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(-10, 4))
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 900 + 30 * math.sin(t * 0.9), 270 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if clover:
        sc.actor("clover", "clover", CX, FL, CS, z=2, arm=30 + 10 * br, arm_l=-30, look=(10, 4))
        if frog: sc.A["frog"].update(x=170)

def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def helmet(px, fy=FL): return (px - 6, B.head_y(PS, fy) - 118, 0.0, 0.8)

V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 270, ok)
        if u < 3.2: B.big_text(d, (W / 2, 330), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc); sc.bones = HOME
    if 0.8 < u < 4.4: sc.A["kid"].update(arm=160, arm_l=-160, look=(0, -24), feet=hop(u, 7, 40), laugh=u > 2.4)
    if 4.6 < u < 8.4:
        sc.over.append(lambda img, d: S.arrow(d, 960, 330, 1060, 420, RED, 26))
        sc.word("T-REX!", 1300, 300, 120, RED, u - 5.0)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, -14))
    if u > 8.4: sc.A["papa"].update(arm=155, arm_l=-155, mouth=0.9 if u < 10 else None, look=(30, -10), laugh=u > 11.0)
    if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
    if 9.6 < u < 12.4: sc.word("SO BIG!", PX, 230, 120, BLUE, u - 9.6)
    if u > 12.6:
        q = u - 12.6; sc.A["frog"].update(feet=FL + 5 - abs(math.sin(q * 4)) * 120)
    if u > 14.4: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 330, "Papa's Dino Museum!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc); sc.bones = HOME; sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_song1(sc):
    t = sc.t; cast(sc); sc.bones = HOME; b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]
        if li in (2, 6): A_.update(arm=60, arm_l=-60, feet=FL - abs(math.sin(ph * math.pi / 2)) * 40, tilt=8 * math.sin(ph * math.pi / 2))
        elif li in (3, 7): A_.update(arm=165, arm_l=-165, feet=FL - abs(math.sin(ph * math.pi)) * 30, mouth=0.9, brows=1)
        else: A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, tilt=6 * sw * (1 if nm == "kid" else -1), feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if li in (3, 7) and L is not None and t - L["t0"] < 1.4: sc.word("ROAR!", 1050, 250, 130, RED, t - L["t0"])
    if li in (2, 6) and L is not None: sc.shake = 6 * abs(math.sin(ph * math.pi / 2)) ** 8
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=330))

@v
def V_tour(sc):
    u, t = sc.u, sc.t; cast(sc); sc.bones = HOME; P = sc.A["papa"]
    if u < 3.6:
        sc.over.append(lambda img, d: S.arrow(d, 1640, 250, 1770, 380, RED, 26)) if 0.6 < u < 3.6 else None
        P.update(x=PX + (1500 - PX) * ease(clamp((u - 1.4) / 2.0)), feet=hop(u, 7, 14) if u > 1.4 else FL, mirror=u > 1.4, look=(30, -10), arm=60)
    elif u < 5.4: P.update(x=1500, mirror=True, arm=110, arm_l=-30, look=(30, -14))
    elif u < 7.0:
        q = u - 5.4; P.update(x=1500 - 500 * ease(clamp(q / 0.8)), feet=FL - 200 * math.sin(clamp(q / 0.8) * math.pi), mirror=False, brows=1, arm=160, arm_l=-160)
    else: P.update(x=1000, arm=20, arm_l=-20, look=(-20, 0))
    if 4.4 < u < 7.0: sc.A["kid"].update(arm=160, arm_l=60, brows=1)
    if 5.4 < u < 6.4: sc.word("DON'T TOUCH!", 1350, 330, 90, RED, u - 5.4)
    if 7.6 < u < 10.8:
        sc.over.append(lambda img, d: S.ring(d, 760, 325, 190, BLUE)); sc.A["star"].update(x=880, feet=330)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(-20, -20) if nm == "papa" else (30, -20))
    if 11.0 < u < 14.0:
        sc.over.append(lambda img, d: S.ring(d, 300, 150, 110, RED))
        sc.word("10:00", 300, 290, 90, RED, u - 11.4)

@v
def V_oops(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; poses = list(HOME)
    px = 1130
    if u < 2.6: P.update(x=PX + (px - PX) * ease(clamp((u - 0.4) / 2.0)), feet=hop(u, 7, 12) if u > 0.4 else FL, look=(-30, -6) if u > 1 else (30, -10), mirror=u > 0.4 and u < 2.4)
    else: P.update(x=px, mirror=True, look=(30, -4))
    lx, ly, la, ls = HOME[LOOSE]
    if u < 6.0: poses[LOOSE] = (lx, ly, la + 0.25 + 0.06 * math.sin(u * 9), ls)
    elif u < 8.4:
        q = u - 6.0; P.update(arm=80 + 10 * math.sin(q * 14), arm_l=-30, tilt=-4 * math.sin(q * 14), brows=1)
        poses[LOOSE] = (lx + 6 * math.sin(q * 20), ly, la + 0.25 + 0.2 * math.sin(q * 20), ls)
        if q > 0.4: sc.word("WIGGLE...", 1300, 260, 90, PURP, q - 0.4)
    if u >= 8.4:
        hx_, hy_ = hand(P) if u < COL_T + 1.0 else (0, 0)
        if u < COL_T + 1.2:
            P.update(arm=150, arm_l=-60, tilt=-6, brows=1, mouth=0.8)
            poses[LOOSE] = (hx_, hy_ - 40, -1.3, 1.0)
        if u < COL_T:
            q = u - 8.4; wob = 0.03 * math.sin(q * 30) * clamp(q / 0.3)
            for i in range(NP):
                if i != LOOSE: poses[i] = rot_pose(HOME[i], wob, 1430, FL)
            if q < 0.4: sc.word("POP!", 1300, 300, 110, RED, q)
        else:
            dst = list(PILE); dst[SK] = helmet(px); dst[LOOSE] = PILE[LOOSE]
            src = list(poses)
            q = u - COL_T
            fallen = collapse(src, dst, q)
            for i in range(NP):
                if i == LOOSE and u < COL_T + 1.2: continue
                poses[i] = fallen[i]
            if u >= COL_T + 1.2: poses[LOOSE] = fall_pose((hx_ if hx_ else px, 600, -1.3, 1.0), PILE[LOOSE], u - COL_T - 1.2)
            # skull lands on Papa a bit later
            sk0 = HOME[SK]; tt = q - 0.1
            if tt < 0.85: poses[SK] = (sk0[0] + (dst[SK][0] - sk0[0]) * clamp(tt / 0.85), sk0[1] + (dst[SK][1] - sk0[1]) * clamp(tt / 0.85) ** 2 - 160 * math.sin(clamp(tt / 0.85) * math.pi), 0.6 * math.sin(clamp(tt / 0.85) * math.pi), 0.85)
            else: poses[SK] = dst[SK]
            if q < 0.9: sc.shake = 20 * clamp((q - FALL) / 0.1) * (1 - clamp((q - FALL) / 0.35)) if q > FALL else 0
            if FALL < q < FALL + 1.2: sc.word("CLATTER!", 1450, 300, 140, RED, q - FALL)
            if 0.95 < q < 1.8: sc.word("BONK!", px, 200, 110, ORANGE, q - 0.95)
            if 0.95 < q < 3.6: sc.over.append(lambda img, d: ST.dizzy(d, px, B.head_y(PS, FL) - 260, t, 130))
            P.update(brows=1)
            if q > 1.2: P.update(arm=40, arm_l=-40, mouth=None, look=(0, -12), blink=int(q * 3) % 5 == 0)
            if P.get("mouth") is None: P.pop("mouth", None)
            if u > 13.0: P.update(look=(-20, 4))
            if u > 17.4:
                P.update(arm=165, arm_l=-165, mouth=0.9 if u < 18.6 else 0.3, feet=FL - abs(math.sin((u - 17.4) * 5)) * 20)
                if u < 19.0: sc.word("ROAR!", px, 200, 120, RED, u - 17.4)
            if u > 14.4: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150, feet=hop(u))
            if u > 14.4: sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 6)) * 60)
    if 4.4 < u < 8.4: sc.A["kid"].update(arm=160, arm_l=-160, brows=1)
    sc.bones = poses
    if u >= COL_T + 0.9: sc.bskip = {SK}; sc.over.append(lambda img, d, p=poses[SK]: draw_skull(img, *p))

PLAN = ["legs", "back", "ribs", "arms", "head", "tail"]
def plan_card(img, d, tt):
    s = pop(tt, 0.4)
    if s <= 0.05: return
    x, y = W / 2 + 330, 420; w, h = 700 * s, 560 * s
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=int(36 * s), fill=(255, 252, 240), outline=OUTL, width=7)
    d.text((x, y - h / 2 + 50 * s), "FIX THE T-REX!", font=B.font(56 * s), fill=GREEN, anchor="mm")
    for i, txt in enumerate(PLAN):
        k = pop(tt - 0.5 - 0.45 * i, 0.3)
        if k <= 0.05: continue
        yy = y - h / 2 + 125 * s + i * 66 * s
        d.text((x - w / 2 + 70 * s, yy), f"{i + 1}.", font=B.font(48 * s * k), fill=RED, anchor="mm")
        d.text((x - w / 2 + 120 * s, yy), txt, font=B.font(48 * s * k), fill=OUTL, anchor="lm")
        bone_cursor(d, x + w / 2 - 100 * s, yy, 0.5 * s * k)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; P.update(x=640, arm=150 if u < 4 else 40, arm_l=-30, look=(20, -6)); sc.A["kid"].update(x=300)
    poses = list(PILE); poses[SK] = hop_pose(helmet(640), PILE[SK], u - 0.4, 0.8, 200); sc.bones = poses
    if u < 1.2: sc.bskip = {SK}; sc.over.append(lambda img, d, p=poses[SK]: draw_skull(img, *p))
    if u < 9.4: sc.ui.append(lambda img, d: plan_card(img, d, u - 1.4))
    if u > 5.2: sc.A["kid"].update(arm=160, arm_l=-160, feet=hop(u), laugh=True)

def build_seq(src, dst, u, t0, dt, order, dur=0.5, arc=220):
    out = list(src)
    for j, i in enumerate(order): out[i] = hop_pose(src[i], dst[i], u - t0 - j * dt, dur, arc)
    return out

@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "SUPER FAST BUILDING!", BLUE); P = sc.A["papa"]
    order = IDX["legs"] + IDX["arms"] + IDX["back"] + IDX["ribs"] + IDX["tail"] + IDX["head"]
    sc.A["frog"].update(x=170)
    if u < 7.6:
        poses = build_seq(PILE, SWAP, u, 1.4, 0.27, order)
        if u > 1.4:
            P.update(x=1000 + 300 * math.sin((u - 1.4) * 5), feet=hop(u, 10, 30), arm=150 + 20 * math.sin(u * 20), arm_l=-150, mirror=math.cos((u - 1.4) * 5) > 0, look=(0, -10))
            px_ = P["x"]; sc.over.append(lambda img, d: ST.whoosh_lines(d, px_ - 160 * (1 if P["mirror"] else -1), FL - 300, -1 if P["mirror"] else 1, 4, 140))
    elif u < 13.0:
        poses = list(SWAP); q = u - 7.6
        P.update(x=760, mirror=True, arm=150, arm_l=-150, look=(30, -10), laugh=q > 1.4)
        if q > 2.0:
            wav = 0.18 * math.sin(q * 6)
            for j, i in enumerate(IDX["legs"]):
                sx_ = 1220 + DX - 50 * (j // 3); poses[i] = rot_pose(SWAP[i], wav * (1 if j < 3 else -1), sx_, 880)
        if 2.6 < q < 5.4: sc.word("SILLY-SAURUS!", 1350, 250, 110, PURP, q - 2.6)
        if 1.8 < q < 4.0: sc.over.append(lambda img, d: S.arrow(d, 1050, 400, 1120, 520, RED, 22))
        sc.A["kid"].update(arm=160, arm_l=-160, laugh=q > 2.4, feet=hop(u) if q > 2.4 else FL)
    else:
        q = u - 13.0; poses = collapse(SWAP, PILE, q, 7)
        P.update(x=760, mirror=True, brows=1, arm=60, arm_l=-60)
        if FALL < q < FALL + 1.2: sc.word("CLATTER!", 1450, 300, 120, RED, q - FALL); sc.shake = 12 * (1 - clamp((q - FALL) / 0.4))
        if q > 4.0: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150, feet=hop(u))
        if q > 2.6: P.update(look=(-30, 6), arm=20, arm_l=-150)
    sc.bones = poses

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 2, "STACK THEM UP!", GREEN); P = sc.A["papa"]
    order = TORDER + [SK]; sc.A["frog"].update(x=1760)
    if u < 7.6:
        poses = build_seq(PILE, TOWER, u, 1.4, 0.28, order, 0.45, 160)
        P.update(x=1180, mirror=True, arm=160 if int(u * 3.5) % 2 else 110, arm_l=-60, look=(20, -30 - 10 * clamp((u - 2) / 5)))
        if u > 6.0: sc.A["kid"].update(arm=160, arm_l=60, brows=1, look=(30, -30))
    elif u < 9.4:
        q = u - 7.6; th = 0.07 * math.sin(q * 6) * clamp(q / 0.5)
        poses = [rot_pose(p, th, TWX, FL) for p in TOWER]
        P.update(x=1180, mirror=True, arm=160, arm_l=-160, brows=1, look=(20, -30), tilt=-4 * math.sin(q * 6))
        sc.word("WOBBLE...", 1500, 180, 90, PURP, q)
    else:
        q = u - 9.4
        if q < 1.0:
            th = -(math.pi / 2) * clamp(q / 1.0) ** 2
            poses = [rot_pose(p, th, TWX, FL) for p in TOWER]
        else:
            rot = [rot_pose(p, -math.pi / 2, TWX, FL) for p in TOWER]
            poses = [lerp_pose(rot[i], XYLO[i], (q - 1.0) / 0.35) for i in range(NP)]
            if q < 1.6: sc.shake = 14 * (1 - clamp((q - 1.0) / 0.5))
            if 1.0 < q < 2.4: sc.word("CLATTER!", 1100, 300, 120, RED, q - 1.0)
        P.update(x=1180 - 820 * ease(clamp(q / 0.9)), feet=hop(q, 9, 30) if q < 0.9 else FL, mirror=False, arm=170, arm_l=-170, mouth=0.9 if q < 1.4 else 0.2, brows=1)
        sc.A["kid"].update(x=170)
        # bone-a-phone: Little Star hops on the bones
        k = int((u - XYLO_T0) / XYLO_DT)
        if u >= XYLO_T0 - 0.6:
            if u < XYLO_T0: sx_, sy_ = 1650, 260
            elif k < len(XYLO_HOPS):
                qq = (u - XYLO_T0 - k * XYLO_DT) / XYLO_DT; i0 = XYLO_HOPS[max(0, k - 1)] if k > 0 else None; i1 = XYLO_HOPS[k]
                x1, top1 = XYLO[i1][0], XYLO[i1][1] - PC[i1]["L"] / 2
                x0, top0 = (XYLO[i0][0], XYLO[i0][1] - PC[i0]["L"] / 2) if i0 is not None else (1650, 300)
                sx_ = x0 + (x1 - x0) * clamp(qq * 3); sy_ = top0 + (top1 - top0) * clamp(qq * 3) - 70 - 120 * math.sin(clamp(qq * 3) * math.pi) if qq < 0.34 else top1 - 70
                hit = XYLO_HOPS[k]; amt = math.exp(-qq * 5) if qq >= 0.33 else 0
                x_, y_, a_, s_ = poses[hit]; poses[hit] = (x_ + 6 * amt * math.sin(u * 50), y_, a_ + 0.08 * amt * math.sin(u * 50), s_)
                if qq > 0.33: sc.over.append(lambda img, d, x1=x1, top1=top1, qq=qq: B.big_text(d, (x1, top1 - 170 - 60 * qq), "♪", 70, [RED, BLUE, GREEN, PURP][k % 4], 1.0 - qq * 0.6))
            else: sx_, sy_ = XYLO[XYLO_HOPS[-1]][0] - 100, 360
            sc.A["star"].update(x=sx_, feet=sy_, rot=u * 2)
            if u > XYLO_T0 + 0.5 and u < XYLO_T0 + 3.6: sc.word("BONE-A-PHONE!", 960, 200, 110, BLUE, u - XYLO_T0 - 0.5)
            sc.A["kid"].update(arm=150 + 20 * math.sin(u * 8), arm_l=-150, feet=hop(u, 6, 26), laugh=u > XYLO_T0 + 1, look=(30, -10))
            P.update(arm=40, arm_l=-150 if u > 20 else -30, look=(30, -4))
    sc.bones = poses

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); sc.bones = XYLO; sc.A["frog"].update(x=1760); sc.A["papa"].update(x=360 + 300); sc.A["kid"].update(x=170 + 100)
    sc.A["kid"].update(arm=160, arm_l=-40)
    for k, st in enumerate((3.4, 6.0, 11.0)):
        nxt = (3.4, 6.0, 11.0, 99)[k + 1]
        if st < u < nxt:
            q = u - st; sc.word("ROAR!" if k < 2 else "ROAAAR!!!", W / 2, 330, 120 + 30 * k, [GREEN, PURP, RED][k], q)
            if q < 1.8:
                for nm in ("kid", "papa"): sc.A[nm].update(arm=165, arm_l=-165, mouth=0.9, brows=1, feet=FL - abs(math.sin(q * 6)) * 20)
                sc.A["frog"].update(feet=FL + 5 - abs(math.sin(q * 6)) * 60)
                if q < 0.4: sc.shake = 8
    if 2.6 < u < 3.6 or 5.4 < u < 6.4 or 10.2 < u < 11.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Your turn! Claws up and ROAR!", 0.5, 95, size=58))

def froggy_skull(u):
    """the skull hopping by itself (Froggy inside) during the 'froggy' beat."""
    x0, y0, a0, s0 = PILE[SK]
    if u < 4.2: return PILE[SK]
    if u < 15.6:
        q = u - 4.2; n = int(q / 0.7); qq = (q % 0.7) / 0.7
        x = x0 - min(n, 9) * 52 - (52 * qq if n < 9 else 0)
        return (x, y0 - 90 * math.sin(qq * math.pi), 0.2 * math.sin(qq * math.pi * 2), s0)
    x = x0 - 9 * 52; q = u - 15.6
    return (x, y0 - 260 * math.sin(clamp(q / 0.9) * math.pi * 0.5) if q < 0.9 else y0 - 260 + 260 * clamp((q - 1.4) / 0.4) ** 2, 0.3 * math.sin(q * 6) * (1 - clamp(q / 2)), s0)

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; F = sc.A["frog"]; poses = list(PILE)
    P.update(x=620); sc.A["kid"].update(x=260)
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.2, GREEN, y=330))
    skp = froggy_skull(u); poses[SK] = skp
    if u < 3.2:
        q = clamp((u - 1.6) / 1.4); F.update(x=FX + (skp[0] - FX) * q, feet=FL + 5 - 220 * math.sin(q * math.pi))
    else:
        F["hide"] = u < 15.8
        if 3.0 < u < 3.6: sc.over.append(lambda img, d: B.big_text(d, (skp[0], skp[1] - 170), "?", 90, GREEN, pop(u - 3.0, 0.2)))
        if 4.2 < u < 15.6:
            x_, y_ = skp[0], skp[1]
            sc.over.append(lambda img, d: (d.ellipse([x_ + 110, y_ + 70, x_ + 160, y_ + 100], fill=(70, 190, 80), outline=OUTL, width=3)))
            P.update(brows=1, look=(40, 6), mouth=0.8 if u < 8 else None)
            if P.get("mouth") is None: P.pop("mouth", None)
            if 5.6 < u < 7.4: P.update(feet=FL - 220 * math.sin(clamp((u - 5.6) / 0.8) * math.pi), arm=170, arm_l=-170)
            if u > 7.4: P.update(x=620 - 120 * clamp((u - 7.4) / 1.0), arm=150, arm_l=-150)
            sc.A["kid"].update(brows=1, arm=160, arm_l=-60)
            if 8.8 < u < 15.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Who is inside? Can YOU guess?", u - 8.8, 95, size=58))
            if 11.0 < u < 15.4 and int(u * 2) % 2: sc.over.append(lambda img, d: S.arrow(d, x_ + 230, y_ - 60, x_ + 150, y_ + 60, RED, 22))
        if u > 15.6:
            q = u - 15.6; F.update(x=skp[0], feet=FL + 5 - 100 * math.sin(clamp(q / 0.6) * math.pi), rot=0)
            if q < 0.8: sc.word("RIBBIT!", skp[0], 520, 120, GREEN, q)
            if q > 0.6: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150, feet=hop(u)); P.update(laugh=q > 1.6, x=500, arm=150, arm_l=-60, brows=0)
    sc.bones = poses

@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 3, "STICKY TAPE!", ORANGE); P = sc.A["papa"]
    px = 860; fy = FL
    if 8.0 < u < 14.0:
        q = u - 8.0; px = 860 + 160 * math.sin(q * 1.1); fy = FL - abs(math.sin(q * 3.2)) * 26
    P.update(x=px, feet=fy, mirror=False)
    wag = 0.15 * math.sin(t * 7)
    PS_ = papasaurus(px, fy, t, wag)
    order = IDX["ribs"] + IDX["legs"] + IDX["back"] + IDX["arms"] + IDX["tail"] + [SK]
    if u < 18.0:
        poses = build_seq(PILE, PS_, u, 2.4, 0.22, order, 0.4, 200)
        if u > 2.4 + 0.22 * len(order) + 0.4: poses = list(PS_)
    else:
        poses = [hop_pose(PS_[i], PILE[i], u - 18.0 - (i % 7) * 0.08, 0.6, 300) for i in range(NP)]
    if u < 8.0:
        P.update(arm=120, arm_l=-40, look=(-20, -4))
        hx_, hy_ = hand(P)
        if u > 1.4: sc.over.append(lambda img, d: (d.line([(hx_, hy_), (hx_ + 160 * math.sin(u * 4), hy_ - 120), (hx_ + 300, hy_ - 40 + 60 * math.sin(u * 3))], fill=(200, 230, 255), width=14, joint="curve"), tape_roll(d, hx_, hy_, 0.9)))
        if u > 4.6: P.update(brows=1, mouth=0.6)
    elif u < 14.0:
        q = u - 8.0; P.update(arm=150 + 15 * math.sin(q * 3.2), arm_l=-150, mouth=0.9 if 2.4 < q < 3.8 else 0.4, brows=1, look=(-20, -6))
        if 2.4 < q < 4.0: sc.word("ROAR!", px, 180, 130, RED, q - 2.4); sc.shake = 6
        if q > 3.6: sc.word("PAPA-SAURUS!", 960, 200, 120, GREEN, q - 3.6) if q < 6.4 else None
        sc.A["kid"].update(laugh=q > 1.0, arm=160, arm_l=-160, feet=hop(u) if q > 3.0 else FL)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)
    else:
        q = u - 14.0; P.update(tilt=10 * math.sin(q * 30) * (1 if q < 4.0 else 0), arm=150, arm_l=-150, brows=1, mouth=0.7 if q < 4.2 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if q > 4.0:
            if q < 5.2: sc.word("POP POP POP!", 960, 220, 100, ORANGE, q - 4.0)
            sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)
    sc.bones = poses
    sc.bskip = {SK} if u < 18.2 else set()
    if u < 18.2: sc.over.append(lambda img, d, p=poses[SK]: draw_skull(img, *p))

@v
def V_bonk(sc):
    cast(sc); sc.bones = PILE; sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, PX + 10, B.head_y(PS, FL) - 250))

@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 4, "THE SUPER VACUUM!", RED); P = sc.A["papa"]
    P.update(x=820, mirror=True, look=(30, 8)); sc.A["frog"].update(x=170)
    vx = 1000; poses = list(PILE); hide = set(); infl = 1.0
    # suck
    nxp = 1180 + 660 * clamp((u - 2.0) / 4.0); ny = FL - 40
    noz = (nxp, ny, 0.0)
    order = sorted(range(NP), key=lambda i: PILE[i][0])
    for i in range(NP):
        ts = 2.0 + 4.0 * clamp((PILE[i][0] - 1180) / 660)
        if u < 9.0:
            if u > ts:
                k = clamp((u - ts) / 0.4)
                if k >= 1: hide.add(i)
                else: poses[i] = lerp_pose(PILE[i], (nxp, ny, PILE[i][2] + 3, 0.2), k)
        else:
            j = order.index(i); tb = 9.0 + j * 0.06; q = u - tb
            if q < 0: hide.add(i)
            elif q < 1.2:
                k = q / 1.2; x0_, y0_ = vx + 40, FL - 260
                poses[i] = (x0_ + (PILE[i][0] - x0_) * k, y0_ + (PILE[i][1] - y0_) * k - 520 * math.sin(k * math.pi), PILE[i][2] + 8 * k, 0.4 + 0.6 * k)
    if u > 2.0 and u < 9.0: infl = 1.0 + 0.3 * clamp((u - 2.0) / 4.4)
    if u > 9.0: infl = 1.3 - 0.3 * clamp((u - 9.0) / 1.6)
    if u >= 6.4: noz = (1840 if u < 7.0 else 1840 - 700 * ease(clamp((u - 7.0) / 1.0)), ny, 0.0)
    if u >= 8.8: noz = (vx + 40, FL - 260, -math.pi / 2)
    shake = math.sin(u * 40) if 9.0 < u < 11.0 else 0.0
    sc.under.append(lambda img, d: vacuum(d, vx, FL, infl, shake, noz))
    hx_, hy_ = hand(P)
    if u < 9.0: P.update(arm=80, arm_l=-30)
    if 2.0 < u < 6.4: sc.word("SLURP!", 1500, 300, 110, BLUE, u - 2.0) if u < 4.0 else None
    if 7.6 < u < 8.8:
        P.update(arm=60, look=(30, 30)); sc.over.append(lambda img, d: S.ring(d, vx, FL - 2.4 * 90 * infl, 50, RED))
    if 9.0 < u < 11.0:
        sc.word("WHOOSH!", 1200, 240, 130, RED, u - 9.0); P.update(x=820 - 200 * ease(clamp((u - 9.0) / 0.8)), arm=170, arm_l=-170, mouth=0.9, brows=1, mirror=True)
    if u > 11.0: P.update(x=620, arm=40, arm_l=-40, brows=1)
    # one bone lands on Papa's head and stays as a hat
    hb = IDX["tail"][0]
    if u > 10.2 and u < 20.0:
        hp = (P["x"] - 4, B.head_y(PS, FL) - 168, 0.05, 1.0)
        if u < 10.9:
            k = (u - 10.2) / 0.7; x0_, y0_ = vx + 40, FL - 260; poses[hb] = (x0_ + (hp[0] - x0_) * k, y0_ + (hp[1] - y0_) * k - 400 * math.sin(k * math.pi), 6 * k, 1.0)
        else: poses[hb] = hp
        hide.discard(hb)
        if 10.9 < u < 12.0: sc.word("BONK!", 620, 200, 100, ORANGE, u - 10.9)
    elif u >= 20.0: poses[hb] = fall_pose((P["x"] - 4, B.head_y(PS, FL) - 168, 0.05, 1.0), PILE[hb], u - 20.0)
    if u > 12.4: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150, feet=hop(u) if u > 16 else FL)
    sc.bones = poses; sc.bskip = hide | ({hb} if 10.2 < u < 20.0 else set())
    if 10.2 < u < 20.0: sc.over.append(lambda img, d, p=poses[hb]: draw_piece(img, d, hb, p))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); sc.bones = PILE
    for nm in ("kid", "papa"): sc.A[nm].update(look=(0, 14), arm=12, arm_l=-12, tilt=4 if nm == "kid" else -4)
    sc.A["frog"].update(feet=FL + 5); sc.A["star"].update(feet=380 + 10 * math.sin(t))
    if u > 1.0: sc.over.append(lambda img, d: S.ring(d, 300, 150, 110, RED)) if int(u * 2) % 2 else None

THUMPS = (0.2, 2.6, 5.0, 7.0)
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; poses = list(PILE)
    P.update(x=620); Kd.update(x=280); sc.A["frog"].update(x=480)
    if u < 10.6:
        jump = 0.0
        for st in THUMPS:
            if st < u < st + 0.6: jump = math.sin((u - st) / 0.6 * math.pi)
            if st < u < st + 1.0: sc.word("THUMP!", 1500, 260 + 40 * THUMPS.index(st) % 80, 100, CLVC, u - st)
        if jump > 0:
            for i in range(NP): x_, y_, a_, s_ = PILE[i]; poses[i] = (x_, y_ - 40 * jump * (0.6 + 0.4 * ((i * 7) % 5) / 4), a_ + 0.1 * jump * (1 if i % 2 else -1), s_)
            sc.shake = 6 * jump
        for nm in ("kid", "papa"): sc.A[nm].update(brows=1, look=(30, 6))
        if 3.0 < u < 7.8: sc.ui.append(lambda img, d: ST.caption(d, W, "What's making that sound? Can YOU guess?", u - 3.0, 95, size=54))
        if 8.0 < u < 10.6: sc.word("WHO'S THAT?!", W / 2, 300, 130, RED, u - 8.0)
        if u > 9.0:
            q = u - 9.0; k = clamp(q / 1.6); cx = 2050 - (2050 - 1000) * k
            sc.actor("clover", "clover", cx, FL - abs(math.sin(k * math.pi * 2)) * 260, CS, z=2, mirror=True, arm=150, arm_l=-150, mouth=0.6, look=(-20, 0))
    else:
        q = u - 10.6
        sc.actor("clover", "clover", 1000, FL, CS, z=2, mirror=True, arm=40, arm_l=-30, look=(-20, 0))
        C_ = sc.A["clover"]
        if q < 2.4: C_.update(thump=abs(math.sin(q * 6)), arm=150, arm_l=-150)
        if 1.2 < q < 6.0: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "CLOVER", "the thumping bunny is back!", q - 1.2, CLVC))
        if 9.6 < q < 12.0: C_.update(hop=1.0, arm=150, arm_l=-150, laugh=True)
        if 12.8 < q < 16.0:
            P.update(look=(0, 14), arm=12, arm_l=-12, mouth=None); C_.update(look=(-30, 6))
            if P.get("mouth") is None: P.pop("mouth", None)
        if q > 17.0:
            C_.update(arm=150, arm_l=-40, look=(-40, -20))
            if q < 22.0: sc.over.append(lambda img, d: S.arrow(d, 940, 380, 870, 360, RED, 24)); sc.over.append(lambda img, d: S.ring(d, 760, 325, 190, BLUE))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, 0), brows=0)
        if 0.6 < q < 9.6: Kd.update(arm=160, arm_l=-160, feet=hop(u), laugh=q < 6); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 6)) * 60)
    sc.bones = poses

LEG_THUMP = 14.0
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc, clover=True); P = sc.A["papa"]; C_ = sc.A["clover"]
    P.update(x=620); C_.update(x=1000, mirror=True, look=(-20, 4)); sc.A["frog"].update(x=170); sc.A["kid"].update(x=330)
    if u < 3.2: sc.ui.append(lambda img, d: S.banner(d, W, "LEGS GO FIRST!", u + 0.3, CLVC, y=330))
    def icon(d, i, cx, cy, s):
        if i == 0: draw_skull(sc_img[0], cx, cy, 0.0, 0.42 * s) if sc_img else None
        elif i == 1: seg_bone(d, cx, cy, -0.2, 200 * s, 30 * s)
        else: seg_bone(d, cx, cy, -0.4, 60 * s, 12 * s)
    sc_img = []
    def quiz(img, d):
        sc_img.clear(); sc_img.append(img)
        pick = 1 if u > 11.4 else None
        ST.quiz_cards(img, d, W, 250, [("A", "skull"), ("B", "long bone"), ("C", "tiny bone")], u - 4.4, pick, icon, cw=300, ch=240)
        if 8.0 < u < 11.4: B.big_text(d, (W / 2, 470), str(3 - min(2, int(u - 8.0))), 100, GREEN, pop((u - 8.0) % 1, 0.25))
    if 4.4 < u < 13.6: sc.ui.append(quiz)
    poses = list(PILE)
    legs = IDX["legs"]
    for j, i in enumerate(legs):
        st = LEG_THUMP + (j // 2) * 1.2
        poses[i] = hop_pose(PILE[i], HOME[i], u - st - 0.1, 0.6, 320)
    for k in range(3):
        st = LEG_THUMP + k * 1.2
        if st < u < st + 0.5: C_.update(thump=math.sin((u - st) / 0.5 * math.pi), arm=150, arm_l=-150)
        if st < u < st + 1.0: sc.ui.append(lambda img, d, k=k, st=st: B.big_text(d, (1500, 260), str(k + 1), 150, [RED, BLUE, GREEN][k], pop(u - st, 0.25)))
    if u > 18.0:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, feet=hop(u), laugh=True)
        C_.update(hop=1.0 if u < 19.5 else 0.0, arm=150, arm_l=-150)
    sc.bones = poses

S2G = [("back", (0, 1)), ("ribs", (2, 3)), ("arms", (4, 5)), ("head", (6, 7))]
def song2_hops():
    out = []
    for g, (la, lb) in S2G:
        t0 = L2[la]["t0"]; t1 = L2[lb]["t1"]; n = len(IDX[g]); dt = (t1 - t0 - 1.0) / max(1, n)
        for j, i in enumerate(IDX[g]): out.append((t0 + 0.3 + j * dt, i))
    return out
S2H = song2_hops()

def song2_poses(t):
    poses = list(PILE)
    for i in IDX["legs"]: poses[i] = HOME[i]
    for (st, i) in S2H: poses[i] = hop_pose(PILE[i], HOME[i], t - st, 0.6, 300)
    return poses

@v
def V_song2(sc):
    t, u = sc.t, sc.u; cast(sc, clover=True); C_ = sc.A["clover"]; C_.update(x=960, mirror=True)
    b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; L = K.line_at(L2, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        sc.A[nm].update(arm=110 + 40 * abs(math.sin(ph * math.pi / 2)), arm_l=-110 - 40 * abs(math.sin(ph * math.pi / 2)),
                        feet=FL - abs(math.sin(ph * math.pi / 2 + base)) * 30, tilt=7 * math.sin(ph * math.pi / 2) * (1 if nm == "kid" else -1))
    sc.A["papa"].update(x=640)
    if li in (0, 4): C_.update(thump=abs(math.sin(ph * math.pi)), arm=150, arm_l=-150)
    else: C_.update(feet=FL - abs(math.sin(ph * math.pi)) * 60, arm=140, arm_l=-140, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    sc.bones = song2_poses(t)
    for g, (la, lb) in S2G:
        if L is not None and li == la and t - L["t0"] < 1.6: sc.word(g.upper() + "!", 1450, 230, 110, [BLUE, GREEN, ORANGE, PURP][S2G.index((g, (la, lb)))], t - L["t0"])
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "STOMP LIKE A DINO!", u + 0.5, CLVC, y=330))

def tail_swish(poses, phi):
    for i in IDX["tail"]: poses[i] = rot_pose(HOME[i], phi, HIPX, HIPY)
    return poses

HIT_U = 6.4
def flying_egg(q):
    """egg after the tail hits it (q = seconds since hit)."""
    return EGX + 700 * q, EGY - 520 * q + 500 * q * q, q * 9

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc, clover=True); P = sc.A["papa"]; C_ = sc.A["clover"]; poses = list(HOME)
    C_.update(x=520, mirror=False); sc.A["frog"].update(x=170)
    tail = IDX["tail"]
    if u < 3.2:
        P.update(x=620 + 700 * ease(clamp((u - 0.8) / 2.2)), mirror=u > 0.8, feet=hop(u, 7, 14) if u > 0.8 else FL, arm=100, arm_l=-100, look=(30, -6))
        hx_, hy_ = P["x"] + (40 if P["mirror"] else -40), FL - 380
        for j, i in enumerate(tail): poses[i] = (hx_, hy_ - j * 34, 0.0, 1.0)
    else:
        P.update(x=1320 - 200 * ease(clamp((u - 4.8) / 0.6)), mirror=False, arm=100, arm_l=-100, look=(30, -10))
        for j, i in enumerate(tail):
            src = (1360, FL - 380 - j * 34, 0.0, 1.0); poses[i] = hop_pose(src, HOME[i], u - 3.2 - j * 0.5, 0.55, 200)
        if u > 5.2: P.update(arm=165, arm_l=-165, laugh=5.8 < u < 6.4, mouth=None if 5.8 < u < 6.4 else None)
        P.pop("mouth", None)
    phi = 0.0
    if u > 6.0: phi = -0.55 * math.sin(clamp((u - 6.0) / 0.8) * math.pi)
    if 6.0 < u < 6.8: tail_swish(poses, phi)
    if 5.4 < u < 6.4: sc.word("TA-DAA!", 1300, 250, 120, ORANGE, u - 5.4)
    if u < HIT_U: sc.egg = "home"
    else:
        sc.egg = "nest"; q = u - HIT_U
        if q < 1.6:
            ex, ey, ea = flying_egg(q); sc.over.append(lambda img, d: egg(img, ex, ey, EGH, ea))
        if q < 0.8: sc.word("BOING!", EGX - 80, 300, 120, RED, q)
        for nm in ("kid", "clover", "papa"): sc.A[nm].update(look=(40, -20), brows=1)
        if q > 0.6: P.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
        if 9.2 < u < 12.0: sc.word("THE EGG!!", W / 2, 300, 150, RED, u - 9.2)
    if u > 10.0:
        cx_ = -300 + 680 * ease(clamp((u - 10.0) / 1.4))
        if u > 13.0: cx_ = 380 + 1700 * ease(clamp((u - 13.0) / 2.6)) ** 1.5
        sy = FL - 6 + 4 * math.sin(t * 9)
        sc.under.append(lambda img, d: cart(d, cx_, sy + 6, 1.0))
        if u > 12.6:
            for nm, dx, dz in (("clover", -60, 2), ("kid", 50, 3)):
                k = clamp((u - 12.6) / 0.5)
                ox = sc.A[nm]["x"]; sc.A[nm].update(x=ox + (cx_ + dx - ox) * k, feet=FL - 140 * k - 180 * math.sin(k * math.pi) if k < 1 else sy - 120, s=(CS if nm == "clover" else KS) * (1 - 0.15 * k), mirror=False, z=dz, arm=150, arm_l=-150)
            fk = clamp((u - 12.6) / 0.5); sc.A["frog"].update(x=170 + (cx_ + 130 - 170) * fk, feet=FL + 5 - 160 * fk - 200 * math.sin(fk * math.pi) if fk < 1 else sy - 160, z=4)
        if u > 13.0: P.update(x=1120 + 1200 * clamp((u - 13.0) / 2.6), mirror=True, feet=hop(u, 10, 30), arm=170, arm_l=-170, mouth=0.6)
    sc.bones = poses

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    ex = 1300; eh = 170; ey = FL - eh / 2 - abs(math.sin(u * 7)) * 18; tint = None
    if SPACE_T < u < SPACE_T + 2.4:
        q = (u - SPACE_T) / 2.4; ey = FL - eh / 2 - 560 * math.sin(q * math.pi)
        sc.over.append(lambda img, d: [B.star(d, ex + 120 * math.cos(u * 4 + k * 2.1), ey + 120 * math.sin(u * 4 + k * 2.1), 22, YEL) for k in range(3)])
        if q < 0.7: sc.word("EGG IN SPACE!", 960, 200, 110, PURP, u - SPACE_T)
    if RAIN_T < u < RAIN_T + 5.0:
        hue = (u * 0.8) % 1.0; r_, g_, b_ = colorsys.hsv_to_rgb(hue, 0.45, 1.0); tint = (int(r_ * 255), int(g_ * 255), int(b_ * 255))
        if u < RAIN_T + 2.8: sc.word("RAINBOW EGG!", 960, 220, 110, (220, 70, 160), u - RAIN_T)
    ea = sc.scroll / (eh * 0.4)
    sc.over.append(lambda img, d: egg(img, ex, ey, eh, ea, tint))
    if RAIN_T - 0.6 < u < RAIN_T + 5.0:
        wx3 = RAIN_T * SPEED + ex - 200; cxs = wx3 - sc.scroll
        sc.back.append(lambda img, d: (crystal(d, cxs, 742, 1.1), d.polygon([(cxs, 380), (cxs + 600, 742), (cxs + 400, 742)], fill=(255, 240, 250))))
    # fish mobile
    wfx = FISH_T * SPEED + ex; fxs = wfx - sc.scroll
    if -200 < fxs < W + 200: sc.over.append(lambda img, d: fish_mobile(d, fxs, 300, t))
    # wet floor sign
    wwx = SLIP_T * SPEED + 900 + 120; wxs = wwx - sc.scroll
    if -200 < wxs < W + 200: sc.under.append(lambda img, d: wet_sign(d, wxs, FL + 10))
    # Papa
    px = 900; run = math.sin(u * 10)
    pk = dict(arm=120 + 45 * run, arm_l=-120 + 45 * run, mirror=True, look=(30, -6), tilt=6 * run, mouth=0.5)
    if SLIP_T < u < SLIP_T + 2.0:
        q = (u - SLIP_T) / 2.0; lx = 900 + 700 * ease(q)
        sc.under.append(lambda img, d: S.lie(img, "papa", PS * 0.9, lx + 180, FL - 70, mirror=True, mouth=0.9, brows=1, arm=170, arm_l=-170))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, lx - 60, FL - 80, -1, 3, 140))
        sc.actor("papa", "papa", -999, FL, PS, z=1, hide=True)
    elif SLIP_T + 2.0 <= u < 37.6:
        sc.actor("papa", "papa", 1600, FL, PS, z=1, mirror=True, look=(40, -10) if u < 36.8 else (-40, -6), arm=60, arm_l=-60, brows=1)
        if u > 36.6 and u < 37.6: sc.A["papa"].update(mirror=False, arm=170, arm_l=-170, mouth=0.9)
        if 35.4 < u < 37.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Help Papa! Shout: BEHIND YOU!", u - 35.4, 95, size=58))
        if 36.4 < u < 37.6: sc.over.append(lambda img, d: S.arrow(d, 1450, 560, 1350, 700, RED, 24))
    elif 37.6 <= u < 38.6:
        q = u - 37.6; sc.actor("papa", "papa", 1600 - 700 * ease(q), FL - 380 * math.sin(q * math.pi), PS, z=5, rot=-300 * q, cy=FL - 380 * math.sin(q * math.pi) - 330, mirror=True, arm=170, arm_l=-170, mouth=0.9)
        if q < 0.6: sc.word("BOING!", 1300, 300, 110, GREEN, q)
    else:
        sc.actor("papa", "papa", px, FL - abs(run) * 24, PS, z=1, **pk)
        if FISH_HIT < u < FISH_HIT + 1.6:
            q = u - FISH_HIT; sc.A["papa"].update(brows=1, mouth=0.9)
            sc.over.append(lambda img, d: ST.dizzy(d, px, B.head_y(PS, FL) - 260, t, 120))
            if q < 0.8: sc.word("BONK!", px, 200, 110, ORANGE, q)
    # the team on the cleaning cart
    sy = FL - 6 + 6 * math.sin(t * 9)
    sc.under.append(lambda img, d: cart(d, 380, sy + 6, 1.0))
    sc.actor("clover", "clover", 270, sy - 120, CS * 0.85, z=2, arm=150 if u < 6 else 120, arm_l=-150, look=(30, -6), mirror=False)
    sc.actor("kid", "kid", 450, sy - 120, KS * 0.85, z=3, arm=160, arm_l=-40, look=(30, -10), mirror=True)
    sc.actor("frog", "frog", 560, sy - 170, FS * 0.8, z=4)
    sc.actor("star", "star", 700 + 60 * math.sin(t * 2), 360 + 30 * math.sin(t * 3), 50, z=4, rot=t)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, sy - 80, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT EGG!", u + 0.3, RED, y=330))
    if u > 41.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Back to the Dino Hall!", u - 41.0, 95, size=60))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    eh = 170; ex, ey = 1300, FL - eh / 2 - abs(math.sin(u * 7)) * 18
    sc.over.append(lambda img, d: egg(img, ex, ey, eh, sc.scroll / (eh * 0.4)))
    sc.veil = 0.55
    def icon(d, i, cx, cy, s):
        if i == 0:
            hx_, hy_ = cx, cy + 30 * s
            d.ellipse([hx_ - 70 * s, hy_ - 90 * s, hx_ + 70 * s, hy_ + 50 * s], fill=(240, 220, 190), outline=OUTL, width=4)
            d.ellipse([hx_ - 30 * s, hy_ - 40 * s, hx_ - 14 * s, hy_ - 24 * s], fill=OUTL); d.ellipse([hx_ + 14 * s, hy_ - 40 * s, hx_ + 30 * s, hy_ - 24 * s], fill=OUTL)
            d.arc([hx_ - 30 * s, hy_ - 20 * s, hx_ + 30 * s, hy_ + 20 * s], 20, 160, fill=OUTL, width=4)
            d.text((hx_, hy_ + 70 * s), "", font=B.font(10), fill=OUTL)
        elif i == 1:
            d.chord([cx - 90 * s, cy - 10 * s, cx + 90 * s, cy + 70 * s], 0, 180, fill=(160, 110, 65), outline=OUTL, width=4)
            d.ellipse([cx - 34 * s, cy - 70 * s, cx + 34 * s, cy + 30 * s], fill=EGGC, outline=OUTL, width=4)
        else:
            seg_bone(d, cx - 20 * s, cy + 20 * s, -0.3, 180 * s, 26 * s); seg_bone(d, cx + 30 * s, cy - 20 * s, 0.2, 130 * s, 20 * s)
    sc.ui.append(lambda img, d: (B.big_text(d, (W / 2, 120), "Where will the egg land?", 100, RED, pop(u - 0.2, 0.3)),
                                 ST.quiz_cards(img, d, W, 470, [("A", "Papa's arms"), ("B", "the nest"), ("C", "the bones")], u - 1.0, None, icon, cw=420)))
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# land path: (time, x, y) keyframes for the egg after it slips out of Papa's arms
TAIL_PTS = [(1640, 600), (1880, 645)]
@v
def V_land(sc):
    u, t = sc.u, sc.t; cast(sc, clover=True); P = sc.A["papa"]; C_ = sc.A["clover"]; Kd = sc.A["kid"]; poses = list(HOME)
    C_.update(x=1560, mirror=True, look=(-20, -10)); Kd.update(x=280); sc.A["frog"].update(x=170)
    sc.egg = "nest" if u < 7.0 else "home"
    eh = EGH
    if u < 2.0:
        q = u / 2.0; ex = -100 + 900 * q; ey = FL - eh / 2; ea = ex / 50
        lx = -500 + 1100 * q
        sc.under.append(lambda img, d: S.lie(img, "papa", PS * 0.9, lx + 180, FL - 70, mirror=True, mouth=0.9, brows=1, arm=170, arm_l=-170))
        P["hide"] = True; sc.over.append(lambda img, d: ST.whoosh_lines(d, lx - 60, FL - 80, -1, 3, 140))
        egg_draw = (ex, ey, ea)
    elif u < 4.0:
        q = u - 2.0; P.update(x=780, mirror=True, arm=70, arm_l=-70, look=(20, 10), laugh=q > 0.4, feet=FL - 120 * math.sin(clamp(q / 0.5) * math.pi))
        hx_, hy_ = hand(P); egg_draw = (P["x"] + 60, FL - 380 - 120 * math.sin(clamp(q / 0.5) * math.pi), 0.2 * math.sin(q * 8))
        if q < 0.8: sc.word("CATCH!", 780, 220, 110, GREEN, q)
    else:
        q = u - 4.0; P.update(x=780, mirror=True, arm=170, arm_l=-170, mouth=0.9, brows=1, tilt=8 * math.sin(q * 10) * (1 - clamp(q / 1.5)))
        x0_, y0_ = 840, FL - 380
        if q < 1.2:
            k = q / 1.2; egg_draw = (x0_ + (TAIL_PTS[0][0] - x0_) * k, y0_ + (TAIL_PTS[0][1] - 80 - y0_) * k - 380 * math.sin(k * math.pi), q * 8)
        elif q < 2.0:
            k = (q - 1.2) / 0.8; egg_draw = (TAIL_PTS[0][0] + (TAIL_PTS[1][0] - TAIL_PTS[0][0]) * k, TAIL_PTS[0][1] - 80 + (TAIL_PTS[1][1] - TAIL_PTS[0][1]) * k, 1.2 * 8 + k * 6)
        elif q < 3.0:
            k = q - 2.0; sx_, sy_ = TAIL_PTS[1][0], TAIL_PTS[1][1] - 80
            egg_draw = (sx_ + (EGX - sx_) * k, sy_ + (EGY - sy_) * k - 300 * math.sin(k * math.pi), 15.6 + 6.28 * k - 15.6 * 0 if k < 1 else 0)
            if k > 0.8: egg_draw = (egg_draw[0], egg_draw[1], 0.0)
        else: egg_draw = None
        # Clover THUMPS at 5.8 -> the tail bounces like a springboard at 6.0..6.4
        if 1.6 < q < 2.4: C_.update(thump=math.sin((q - 1.6) / 0.8 * math.pi), arm=150, arm_l=-150)
        if 1.8 < q < 2.8:
            phi = -0.35 * math.sin(clamp((q - 1.9) / 0.6) * math.pi); tail_swish(poses, phi)
        if 1.8 < q < 2.8: sc.word("THUMP THUMP!", 1450, 260, 100, CLVC, q - 1.8)
        if 2.2 < q < 3.0: sc.word("BOING!", 1700, 200, 120, GREEN, q - 2.2)
        if q > 3.0:
            qq = q - 3.0; sc.egg_wob = 0.15 * math.sin(qq * 12) * math.exp(-qq * 2)
            if qq < 1.4: sc.word("SAFE!", EGX - 160, 260, 130, GREEN, qq)
            if 1.0 < qq < 5.0: sc.ui.append(lambda img, d: ST.caption(d, W, "It's B: the nest! Did YOU get it right?", qq - 1.0, 95, size=58))
            P.update(arm=150, arm_l=-150, laugh=True, mouth=None, brows=0, tilt=0)
            if P.get("mouth") is None: P.pop("mouth", None)
            for nm in ("kid",): sc.A[nm].update(arm=160, arm_l=-160, feet=hop(u), laugh=True)
            C_.update(hop=1.0 if 3.2 < q < 5 else 0.0, arm=150, arm_l=-150, laugh=True)
            sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 6)) * 70)
    if egg_draw is not None and u < 7.0:
        ex_, ey_, ea_ = egg_draw; sc.over.append(lambda img, d: egg(img, ex_, ey_, eh, ea_))
    # 10:00 -> open!
    if OPEN_U < u < OPEN_U + 2.0: sc.over.append(lambda img, d: S.ring(d, 300, 150, 110, GREEN)); sc.word("DING DONG!", 300, 300, 90, ORANGE, u - OPEN_U)
    if u > OPEN_U + 2.6:
        if u < OPEN_U + 6.0: sc.word("OPEN!", W / 2, 260, 150, GREEN, u - OPEN_U - 2.6)
        P.update(arm=165, arm_l=-165, laugh=True)
    # Little Star brings a party hat to the T-rex
    sx0, sy0 = HOME[SK][0] + 40, HOME[SK][1] - 92
    if u > 15.0:
        k = ease(clamp((u - 15.0) / 1.2)); sc.A["star"].update(x=900 + (sx0 + 60 - 900) * k, feet=270 + (sy0 - 140 - 270) * k)
        hx_, hy_ = (900 + (sx0 - 900) * k, 300 + (sy0 - 300) * k) if k < 1 else (sx0, sy0)
        sc.over.append(lambda img, d: party_hat(d, hx_, hy_, 0.8, t))
        if u > 16.4 and u < 20.0: sc.word("BEST DINO EVER!", 960, 200, 110, BLUE, u - 16.4)
    sc.clock = 60.0 if u > OPEN_U else None
    sc.bones = poses

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, clover=True); sc.egg = "home"; sc.clock = 60.0
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    poses = []
    for i in range(NP):
        x_, y_, a_, s_ = HOME[i]; poses.append(rot_pose((x_, y_ - 10 * abs(math.sin(ph * math.pi / 2)), a_, s_), 0.025 * sw, 1430, FL))
    if li in (2, 6): tail_swish(poses, -0.25 * abs(math.sin(ph * math.pi / 2)))
    sc.bones = poses
    sx0, sy0 = poses[SK][0] + 40, poses[SK][1] - 92
    sc.over.append(lambda img, d: party_hat(d, sx0, sy0, 0.8, t))
    for nm, x in (("kid", BX), ("papa", PX - 60), ("clover", 960)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm != "clover": a_.update(tilt=8 * sw)
    sc.A["clover"].update(mirror=True)
    if li in (2, 6): sc.A["clover"].update(thump=abs(math.sin(ph * math.pi)), feet=FL); sc.shake = 5 * abs(math.sin(ph * math.pi / 2)) ** 8
    if li in (3, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(arm=165, arm_l=-165)
        if L is not None and t - L["t0"] < 1.4: sc.word("ROAR!", 1200, 250, 130, RED, t - L["t0"])
    sc.A["frog"].update(x=170, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=240)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "DINO STOMP PARTY!", sc.u + 0.4, RED, y=330))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, clover=True); sc.egg = "home"; sc.clock = 60.0; sc.bones = HOME
    sx0, sy0 = HOME[SK][0] + 40, HOME[SK][1] - 92
    sc.over.append(lambda img, d: party_hat(d, sx0, sy0, 0.8, t))
    sc.A["papa"].update(x=PX - 60); sc.A["clover"].update(x=960, mirror=True)
    for nm in ("papa", "kid", "clover"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Clover will be back! THUMP THUMP!", 76, CLVC, pop(u - 9.0, 0.3)))

# ---------------- frame ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.bg = "hall"; sc.scroll = 0.0; sc.hook = hook; sc.back = []
    sc.veil = 0.0; sc.bones = None; sc.bskip = set(); sc.egg = "home"; sc.egg_wob = 0.0; sc.clock = None
    V[beat](sc)
    img = hall_bg(t, sc) if sc.bg == "hall" else strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    if sc.bones is not None and sc.bg == "hall": draw_bones(img, sc.bones, sc.bskip)
    d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300: ST.shadow(d, a, FL + 4, (205, 185, 150))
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
        img = S.hook_cam(img, t, 1250, 600, 1.35, 1.4, 0.8, (FALL - 0.1,), 34)
        img = ST.hook_ui(img, t, "CLATTER!", RED)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- thumbnails ----------------
def _flying_bones(img, seed, n, box, smin=1.2, smax=1.8):
    rnd = random.Random(seed); d = ImageDraw.Draw(img)
    for _ in range(n):
        i = rnd.choice([j for j in range(NP) if j != SK]); s = rnd.uniform(smin, smax)
        draw_piece(img, d, i, (rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]), rnd.uniform(0, 6.3), s))

def thumb_a(path):
    """Papa HUGE and shocked with the T-rex skull on his head, bones flying everywhere; 'DINO PAPA?!' + 'OOPS!'."""
    img = S.burst(W, H, (255, 220, 110), (60, 185, 80), 1150, 520).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 960, W, H], fill=(232, 214, 182)); d.line([(0, 960), (W, 960)], fill=OUTL, width=8)
    _flying_bones(img, 3, 9, (650, 120, 1850, 520))
    S.sticker(img, "papa", 1.05, 1180, 1200, 14, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(0, -10)); d = ImageDraw.Draw(img)
    draw_skull(img, 1170, B.head_y(1.05, 1200) - 170, -0.12, 1.25)
    _flying_bones(img, 8, 4, (1500, 600, 1850, 900), 1.4, 1.9)
    S.clover_sticker(img, 0.6, 280, 1100, 14, arm=150, arm_l=-150, laugh=True, thump=0.6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["DINO", "PAPA?!"], 420, 40, [150, 170], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1680, 110, "OOPS!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """GIANT spotted dino egg rolling at us, Papa chasing behind, Clover + Barsy on the cart; 'EGG CHASE!'."""
    img = S.burst(W, H, (180, 235, 255), (150, 75, 200), 1000, 560).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 960, W, H], fill=(232, 214, 182)); d.line([(0, 960), (W, 960)], fill=OUTL, width=8)
    for k in range(4): d.line([(1500 + 40 * k, 420 + 110 * k), (1800 + 40 * k, 420 + 110 * k)], fill=(255, 255, 255), width=18)
    S.sticker(img, "papa", 0.62, 1620, 1000, 12, mirror=False, mouth=1.0, brows=1, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    egg(img, 1000, 600, 780, -0.35)
    S.clover_sticker(img, 0.55, 260, 1090, 14, mirror=False, arm=150, arm_l=-150, mouth=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["EGG", "CHASE!"], 360, 40, [170, 170], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1660, 120, "COME BACK!", RED, 1.0)
    return S.thumb_save(img, path)

def thumb_c(path):
    """the SILLY-SAURUS (legs as arms) big in the middle, Barsy laughing, Clover; 'SILLY DINO!' + 'ROAR?'."""
    img = S.burst(W, H, (255, 200, 120), (232, 90, 60), 1150, 560).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 960, W, H], fill=(232, 214, 182)); d.line([(0, 960), (W, 960)], fill=OUTL, width=8)
    draw_bones(img, SWAP, xform=(1300, 560, 1400, 700, 1.45))
    S.sticker(img, "kid", 0.75, 300, 1150, 14, mirror=True, laugh=True, arm=165, arm_l=-160); d = ImageDraw.Draw(img)
    S.clover_sticker(img, 0.5, 1780, 1100, 12, mirror=True, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SILLY", "DINO!"], 330, 40, [160, 170], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1640, 120, "ROAR?", RED, 1.2)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_dino_museum", (W, H))
