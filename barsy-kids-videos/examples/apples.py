"""Papa's Apple Picking Mix-Up! (Meet Gus the Giraffe) — 16:9 STORY cartoon, ~8.1 min (2026-12-15, first long video of the day).
GUS THE GIRAFFE debuts (stretchy neck, long purple tongue, "UP, UP, UP!").
Setting: a sunny apple ORCHARD (rolling hills, a red barn far away, fence, a haystack, one big apple tree with a branch, a
basket), a scrolling chase down the orchard hill (pumpkin patch, hay bale, mud puddle, scarecrow) and a pond with a picnic.
Story: "Let's pick apples!" -> PLAN: fill the basket with TEN apples -> the tree rustles: "Who's that?!" GUS pops his head out of
the top of the tree -> SONG 1 "Apples Up So High" -> apple COLORS (red / green / yellow) -> TRY 1 JUMP (boing x4, the branch
catapults Papa into the HAYSTACK: hay hair) -> TRY 2 the LADDER walks like stilts, Papa lands bottom-first in the basket ->
GIRAFFE STRETCH call & response ("Say UP, UP, UP!", reach, wiggle, jump, spin) -> FROGGY hides between the green apples ->
TRY 3 SHAKE the tree: APPLE RAIN, BONK BONK BONK on Papa (hook), the apples roll down the hill -> sub BONK -> TRY 4 the picker
pole: the big red "apple" is a BALLOON - POP! -> sad: zero apples -> Gus: stretch, pick gently, drop -> SONG 2 "Ten Big Apples"
(Gus picks, Papa runs to catch each apple in the basket, count 1..10) -> TWIST: Papa rests on the red wagon, it rolls DOWN the
hill -> CHASE (Barsy rides Gus; pumpkin helmet, hay explosion, mud SPLASH, the scarecrow's hat, Gus catches the jumping apples)
-> QUIZ "Who will stop the wagon?" -> Gus grabs the handle with his mouth at the pond, Papa flies SPLASH into the pond -> SORT
the apples by color -> picnic APPLE PIE, Gus picks the biggest apple from the very top for Barsy -> reprise party -> outro.
Hook (first 5 s): the APPLE RAIN bonks Papa -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE

W, H = 1920, 1080
FL = 950
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
GX, GS = 1730, 0.6
TRX = 1250                         # tree trunk x
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); GUC = (215, 135, 15)
APR = (225, 40, 45); APG = (120, 200, 60); APY = (255, 210, 50)
ACOL = {"r": APR, "g": APG, "y": APY}
HAYC = (240, 200, 90); HAYD = (205, 160, 60)

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Ap ~ples, ap ~ples, way up high!", "E4 G4 E4 G4 A4 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Red and round up in the sky!", "C5 B4 A4 G4 A4 B4 G4", "1 .5 .5 1 .5 .5 4"),
    mel("Reach up, reach up, on your toes,", "G4 C5 G4 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Up, up, up, the ap ~ple grows!", "E5 E5 E5 D5 C5 D5 C5", "1 1 1 .5 .5 1 3"),
    mel("Ap ~ples, ap ~ples, one, two, three!", "E4 G4 E4 G4 A4 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Hang ~ing on the ap ~ple tree!", "C5 B4 A4 G4 A4 B4 G4", "1 .5 .5 1 .5 .5 4"),
    mel("Pick one, pick one, just for you,", "G4 C5 G4 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Crunch, crunch, crunch! So yum ~my, too!", "E5 E5 E5 D5 C5 D5 C5", "1 1 1 .5 .5 1 3"),
]
SONG2 = [
    mel("One, two, three, in the bas ~ket, see!", "C5 D5 E5 C5 E5 G5 E5 C5", ".5 .5 1 .5 .5 .5 .5 4"),
    mel("Gus can reach the top for me!", "D5 D5 E5 F5 E5 D5 G4", "1 .5 .5 1 .5 .5 4"),
    mel("Four, five, six, so red and shi ~ny,", "E5 F5 G5 E5 G5 A5 G5 C5", ".5 .5 1 .5 .5 .5 .5 4"),
    mel("Big ones, small ones, ti ~ny, ti ~ny!", "F5 E5 D5 C5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 1 3"),
    mel("Sev ~en, eight, and nine, oh my!", "C5 D5 E5 C5 E5 G5 E5", ".5 .5 1 1 1 .5 3.5"),
    mel("Up, up, up in ~to the sky!", "G5 G5 G5 F5 E5 D5 C5", "1 1 1 .5 .5 .5 3.5"),
    mel("Ten big ap ~ples in a row!", "E5 E5 F5 G5 A5 G5 E5", "1 1 .5 .5 .5 .5 4"),
    mel("Team ~work, team ~work, here we go!", "D5 E5 D5 E5 D5 B4 C5", ".5 .5 .5 .5 1 1 4"),
]
SONG3 = [   # reprise, tune of song 1
    mel("Ap ~ples, ap ~ples, way up high!", "E4 G4 E4 G4 A4 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Gus can reach up to the sky!", "C5 B4 A4 G4 A4 B4 G4", "1 .5 .5 1 .5 .5 4"),
    mel("Reach up, reach up, on your toes,", "G4 C5 G4 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Up, up, up, the ap ~ple grows!", "E5 E5 E5 D5 C5 D5 C5", "1 1 1 .5 .5 1 3"),
    mel("Ap ~ples, ap ~ples, one, two, three!", "E4 G4 E4 G4 A4 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Thank you, Gus, for help ~ing me!", "C5 B4 A4 G4 A4 B4 G4", "1 .5 .5 1 .5 .5 4"),
    mel("Pick one, pick one, just for you,", "G4 C5 G4 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Crunch, crunch, crunch! So yum ~my, too!", "E5 E5 E5 D5 C5 D5 C5", "1 1 1 .5 .5 1 3"),
]
BPM1, BPM2, BPM3 = 120, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 10.0), ("meet", 16.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("colors", 14.0), ("try1", 22.0), ("try2", 20.0), ("stretch", 18.0), ("froggy", 18.0), ("try3", 20.0), ("bonk", 3.4),
         ("try4", 18.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 22.0), ("sort", 16.0), ("pie", 18.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
RAIN_U = 6.6                     # u in try3 when the apple rain starts
HOOK_BEAT, HOOK_U = "try3", RAIN_U + 0.1
SPEED = 430.0                    # chase scroll px/s

DLG = [
    ("open", 1.0, "kid", "Papa! Let's pick APPLES!"), ("open", 4.6, "papa", "Yes! Let's fill the basket!"),
    ("open", 8.0, "star", "Look! Apples way up high!"), ("open", 10.6, "frog", "Ribbit!"),
    ("plan", 0.6, "papa", "Our plan: TEN apples!"), ("plan", 5.6, "kid", "Ten apples for a picnic!"), ("plan", 8.0, "papa", "Easy peasy!"),
    ("meet", 0.8, "kid", "The tree is moving!"), ("meet", 3.0, "kid", "Who's that?!"), ("meet", 5.2, "gus", "Peek-a-boo!"),
    ("meet", 8.6, "gus", "Hi! I'm Gus the Giraffe!"), ("meet", 11.4, "kid", "Wow! Your neck is SO long!"), ("meet", 13.6, "gus", "UP, UP, UP!"),
    ("colors", 0.6, "star", "Apples come in colors!"), ("colors", 2.6, "star", "RED apples!"), ("colors", 5.4, "star", "GREEN apples!"),
    ("colors", 8.2, "star", "YELLOW apples!"), ("colors", 11.0, "kid", "Which one do YOU like?"),
    ("try1", 0.6, "papa", "I'll JUMP for them!"), ("try1", 4.2, "kid", "Higher, Papa! Higher!"), ("try1", 8.6, "papa", "Got the branch!"),
    ("try1", 13.4, "kid", "Papa is in the HAY!"), ("try1", 16.6, "papa", "I'm a scarecrow!"), ("try1", 19.4, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "A ladder! Up I go!"), ("try2", 8.2, "papa", "Whoa! WHOA!"), ("try2", 11.0, "kid", "The ladder is WALKING!"),
    ("try2", 15.0, "kid", "Papa is STUCK!"), ("try2", 17.4, "papa", "A little help, please?"),
    ("stretch", 0.6, "gus", "Let's do the GIRAFFE STRETCH!"), ("stretch", 3.2, "gus", "Say UP, UP, UP!"), ("stretch", 6.4, "gus", "Louder! UP, UP, UP!"),
    ("stretch", 9.6, "gus", "Now wiggle, wiggle!"), ("stretch", 12.4, "gus", "Jump! Jump!"), ("stretch", 15.0, "gus", "And SPIN around!"),
    ("froggy", 2.8, "frog", "Ribbit! Hide and seek!"), ("froggy", 5.0, "papa", "Where did Froggy go?"), ("froggy", 8.4, "kid", "I see him! Do YOU?"),
    ("froggy", 11.2, "gus", "A green apple? Yum!"), ("froggy", 14.6, "kid", "That's FROGGY!"),
    ("try3", 0.6, "papa", "Let's SHAKE the tree!"), ("try3", 3.0, "papa", "Shake, shake, SHAKE!"), ("try3", 10.0, "kid", "Papa! Are you OK?"),
    ("try3", 12.0, "papa", "I see apple STARS!"), ("try3", 14.6, "papa", "Come back, apples!"), ("try3", 17.2, "kid", "They rolled down the hill!"),
    ("try4", 0.6, "papa", "My apple picker pole!"), ("try4", 3.6, "papa", "The BIGGEST red apple!"), ("try4", 10.2, "kid", "That was a BALLOON!"),
    ("try4", 13.8, "papa", "Oops! Ha ha!"),
    ("sad", 1.0, "papa", "Our basket is empty..."), ("sad", 4.8, "kid", "Zero apples..."),
    ("lesson", 0.6, "gus", "I can help! UP, UP, UP!"), ("lesson", 3.6, "gus", "Stretch UP..."), ("lesson", 6.6, "gus", "Pick it GENTLY..."),
    ("lesson", 9.6, "gus", "And share it! For you, Barsy!"), ("lesson", 12.6, "kid", "CRUNCH! Yummy!"), ("lesson", 15.2, "papa", "Papa catches, Gus picks!"),
    ("lesson", 17.8, "gus", "Teamwork!"),
    ("twist", 0.6, "papa", "Ten apples! We did it!"), ("twist", 3.4, "papa", "Phew! Time to rest."), ("twist", 6.8, "papa", "Uh-oh... WHOA!"),
    ("twist", 9.6, "kid", "PAPA! The wagon!"), ("twist", 12.6, "gus", "Hop on, Barsy! UP, UP, UP!"),
    ("chase", 2.4, "papa", "Heeelp! Stop, wagon!"), ("chase", 8.4, "kid", "Papa has a pumpkin hat!"), ("chase", 15.6, "papa", "Hay in my nose!"),
    ("chase", 21.6, "papa", "Splash! Mud!"), ("chase", 28.0, "kid", "Hello, Mister Scarecrow!"), ("chase", 33.2, "gus", "I'll catch the apples!"),
    ("chase", 38.6, "kid", "Look! A POND!"), ("chase", 43.0, "gus", "Faster! UP, UP, UP!"),
    ("land", 0.8, "papa", "Stop! The POND!"), ("land", 4.6, "kid", "Gus got the wagon!"), ("land", 7.6, "papa", "Whoa-oa-oa!"),
    ("land", 11.6, "kid", "Papa went SPLASH!"), ("land", 14.4, "papa", "I'm a frog now! Ribbit!"), ("land", 18.2, "gus", "The apples are safe!"),
    ("sort", 0.6, "kid", "Let's sort the apples!"), ("sort", 3.6, "gus", "Red, green, yellow!"), ("sort", 7.6, "kid", "Where does GREEN go?"),
    ("sort", 12.6, "papa", "Great job, friends!"),
    ("pie", 0.6, "papa", "Apple pie for everyone!"), ("pie", 4.4, "kid", "Mmm! It smells yummy!"), ("pie", 7.6, "gus", "One more... UP, UP, UP!"),
    ("pie", 12.0, "gus", "The biggest apple! For you!"), ("pie", 15.2, "kid", "Thank you, Gus!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- apples on the tree ----------------
TOP = [(1030, 300, "r"), (1130, 288, "r"), (1330, 288, "y"), (1430, 300, "r"), (1500, 340, "g"),
       (1080, 345, "g"), (1180, 335, "r"), (1280, 340, "r"), (1380, 345, "y"), (1240, 296, "r")]     # Gus picks these in song 2
MID = [(1000, 410, "r"), (1110, 395, "g"), (1300, 400, "r"), (1460, 410, "r"), (1190, 455, "y"), (1390, 460, "g"),
       (1060, 505, "r"), (1250, 510, "r"), (1440, 500, "r"), (1150, 555, "r"), (1350, 560, "r")]     # fall in try 3
HERO = (1250, 228)
FROG_SPOT = (1110, 430)          # Froggy hides here (next to the green apple)
BAL = (1450, 196)                # the red balloon stuck in the tree (try 4)

# song-2 picks: (start time, TOP index); the apple lands in Papa's basket 1.25 s later
def song2_picks():
    out = []; b = 60 / BPM2
    for li, idxs in ((0, (0, 1, 2)), (2, (3, 4, 5)), (4, (6, 7, 8)), (6, (9,))):
        t0 = L2[li]["t0"]
        for k, i in enumerate(idxs): out.append((t0 + k * 1.2 - 0.4, i))
    return out
PICKS = song2_picks()
PICK_DUR = 1.3
LANDS = [st + PICK_DUR for st, _ in PICKS]

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def mmm(seed=4): return K.word([(0, "u"), (1, "u")], [(0, 300), (0.5, 360), (1, 320)], 0.7, 0.4, seed)
def noise(dur, amp, seed=1, lp=0.9):
    rnd = np.random.default_rng(seed); x = rnd.standard_normal(int(dur * K.SR))
    y = np.zeros_like(x); acc = 0.0
    for i in range(0, len(x), 64):
        seg = x[i:i + 64]; acc = acc * lp + seg.mean() * (1 - lp); y[i:i + 64] = seg * 0.35 + acc * 3
    return y * amp / (np.abs(y).max() + 1e-9)
def rustle(mix, st, dur, amp=0.1):
    for k in range(int(dur * 8)): mix.add(st + k / 8, noise(0.12, amp, 50 + k, 0.8))
def bonk(mix, st, amp=0.4): mix.tone(st, 900, 0.08, amp * 0.5, "wood"); mix.boing(st + 0.02, amp * 0.6)
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def crunch(mix, st, amp=0.3):
    for k in range(3): mix.add(st + k * 0.09, noise(0.07, amp, 70 + k, 0.5))
def creak(mix, st, n=3, amp=0.06):
    for k in range(n): mix.add(st + k * 0.5, S.whistle_slide(300 + 40 * (k % 2), 220, 0.35, amp))
def ding_dong(mix, st): mix.tone(st, 784.0, 0.7, 0.2, "bell"); mix.tone(st + 0.5, 622.25, 0.9, 0.2, "bell")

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
    ST.bed(mix, T, T + 12, "happy", 0.35, 120); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.add(T + 2.4, B.word_yay(), 0.9, mouth="kid"); mix.chime(T + 8.6, (1046.5, 1318.5, 1568.0), 0.1); mix.boing(T + 10.8, 0.4)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 10, "happy", 0.32, 120)
    for k in range(10): mix.tone(T + 1.6 + k * 0.3, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.1, "glock")
    mix.chime(T + 4.8, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 2.6, "sneaky", 0.4); rustle(mix, T + 0.4, 2.4)
    mix.add(T + 3.0, S.zoop(0.6, True, 0.3)); mix.pop(T + 3.6, 0.5); mix.chime(T + 4.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 3.6, T + 16, "happy", 0.34, 118); mix.add(T + 6.6, S.zoop(0.8, False, 0.22))
    for k in range(4): mix.thud(T + 6.8 + k * 0.4, 0.15)
    mix.add(T + 9.0, B.word_wow(), 0.8, mouth="kid"); S.zoop_sfx(mix, T + 13.6, 0.3)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["gus"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (3, 7): mix.add(L["t0"], S.zoop(0.5, True, 0.12))
        if L["li"] == 7:
            for k in range(3): crunch(mix, L["t0"] + k * 0.5, 0.2)
@a
def A_colors(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.32, 112)
    for k, st in enumerate((2.6, 5.4, 8.2)): mix.pop(T + st, 0.5); mix.chime(T + st, ((1046.5, 1318.5), (1174.7, 1480.0), (1318.5, 1568.0))[k], 0.1)
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 11.0, "happy", 0.34, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k, st in enumerate(JUMPS): mix.boing(T + st, 0.4 + 0.1 * k)
    mix.add(T + BIG_JUMP, S.whistle_slide(400, 1400, 0.9, 0.12)); creak(mix, T + 9.0, 3)
    mix.boing(T + 10.4, 0.9); mix.add(T + 10.4, S.whistle_slide(600, 1800, 1.2, 0.14)); mix.add(T + 10.5, S.whoosh(1.0, 0.3, seed=5))
    mix.thud(T + 11.8, 0.6); mix.add(T + 11.8, noise(0.5, 0.25, 9, 0.7))
    ST.bed(mix, T + 12.0, T + 22, "happy", 0.3); mix.add(T + 13.0, S.whistle_slide(800, 1200, 0.3, 0.1)); mix.pop(T + 13.2, 0.5)
    mix.add(T + 14.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 8.0, "happy", 0.34, 118); S.banner_sfx(mix, T + 0.2, 0.5); mix.thud(T + 3.0, 0.3)
    for k in range(7): mix.tone(T + 3.6 + k * 0.5, 300 + 40 * k, 0.08, 0.12, "wood")
    creak(mix, T + 8.0, 4, 0.08); ST.bed(mix, T + 8.0, T + 13.6, "chase", 0.36)
    for k in range(6): mix.thud(T + 10.2 + k * 0.5, 0.25); mix.tone(T + 10.2 + k * 0.5, 260 + 30 * (k % 2), 0.06, 0.1, "wood")
    mix.add(T + 13.0, S.whistle_slide(1200, 300, 0.7, 0.14)); mix.thud(T + 13.8, 0.7); mix.kick(T + 13.8, 0.5)
    ST.bed(mix, T + 14.0, T + 20, "happy", 0.3); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + 18.8, S.whistle_slide(300, 1200, 0.3, 0.12)); mix.pop(T + 19.1, 0.6)
@a
def A_stretch(mix, T):
    ST.bed(mix, T, T + 18, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for st in (3.2, 6.4): S.zoop_sfx(mix, T + st + 0.9, 0.3); mix.add(T + st + 1.0, B.word_yay(), 0.8, mouth="kid")
    for k in range(6): mix.add(T + 9.8 + k * 0.4, S.whistle_slide(700, 900, 0.18, 0.06))
    for k in range(4): mix.boing(T + 12.6 + k * 0.55, 0.4)
    for k in range(2): mix.add(T + 15.2 + k * 0.6, S.whoosh(0.5, 0.2, seed=30 + k))
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3); S.banner_sfx(mix, T + 0.2, 0.5); mix.boing(T + 1.8, 0.5)
    ST.bed(mix, T + 3.0, T + 12.0, "sneaky", 0.45, 112)
    mix.add(T + 12.0, S.zoop(0.5, True, 0.2)); mix.add(T + 12.6, S.whistle_slide(1400, 900, 0.3, 0.12))
    mix.boing(T + 13.4, 0.7); mix.chime(T + 14.0, (1046.5, 1318.5, 1568.0), 0.1)
    ST.bed(mix, T + 14.0, T + 18, "happy", 0.3); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 2.2, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    ST.bed(mix, T + 2.2, T + RAIN_U, "chase", 0.34); rustle(mix, T + 2.2, 4.4, 0.14)
    for k in range(int((RAIN_U - 2.2) / 0.3)): mix.thud(T + 2.2 + k * 0.3, 0.12)
    for st in BONKS: bonk(mix, T + st, 0.5)
    for k in range(14): mix.tone(T + RAIN_U + 0.1 + k * 0.2, 500 + 30 * (k % 5), 0.05, 0.1, "wood")
    ST.bed(mix, T + 9.8, T + 13.4, "sneaky", 0.35); mix.add(T + 10.0, S.whistle_slide(900, 1100, 1.6, 0.04))
    for k in range(10): mix.tone(T + 13.6 + k * 0.18, 400 - 15 * k, 0.06, 0.08, "wood")
    ST.bed(mix, T + 13.6, T + 20, "chase", 0.3)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 8.2, "happy", 0.34, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.tone(T + 5.0 + k * 0.5, 600 + 60 * k, 0.06, 0.08, "pluck")
    mix.add(T + 7.6, S.whistle_slide(500, 900, 0.5, 0.08)); mix.pop(T + POP_U, 1.0); mix.kick(T + POP_U, 0.6)
    mix.add(T + POP_U + 0.1, S.whoosh(0.8, 0.3, up=False, seed=8)); mix.thud(T + POP_U + 0.9, 0.6)
    ST.bed(mix, T + 9.0, T + 18, "happy", 0.3); mix.add(T + 11.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.34, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    S.zoop_sfx(mix, T + 1.0, 0.3); mix.add(T + 4.0, S.zoop(0.8, True, 0.2))
    mix.add(T + 6.8, S.whistle_slide(700, 1300, 0.3, 0.1)); mix.pop(T + 7.4, 0.5)
    mix.add(T + 9.0, S.whistle_slide(1300, 500, 0.6, 0.1)); mix.pop(T + 10.4, 0.4)
    crunch(mix, T + 12.4, 0.35); crunch(mix, T + 13.2, 0.3); mix.chime(T + 17.8, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["kid", "gus"] * 4, chords=("C", "G", "F", "C"), style="bouncy")
    for st, i in PICKS: mix.add(st + 0.2, S.whistle_slide(900, 1300, 0.25, 0.06))
    for st in LANDS: plop(mix, st, 0.3)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 6.0, "happy", 0.32, 116); mix.chime(T + 1.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    for k in range(4): mix.tone(T + 2.0 + k * 0.4, 200, 0.1, 0.1, "wood")
    mix.thud(T + 4.6, 0.3); creak(mix, T + 5.0, 3, 0.1)
    mix.add(T + 7.0, S.whistle_slide(400, 1300, 1.2, 0.14)); ST.bed(mix, T + 7.0, T + 18, "chase", 0.4)
    for k in range(12): mix.thud(T + 7.2 + k * 0.25, 0.08)
    S.zoop_sfx(mix, T + 13.4, 0.3); mix.boing(T + 14.4, 0.5)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    mix.boing(T + PUMP_U, 0.7); mix.boing(T + PUMP_U + 0.3, 0.5); mix.thud(T + PUMP_U + 1.4, 0.4); mix.tone(T + PUMP_U + 1.4, 300, 0.1, 0.1, "wood")
    mix.add(T + HAY_U, noise(0.8, 0.35, 61, 0.7)); mix.add(T + HAY_U, S.whoosh(0.6, 0.3, seed=62))
    mix.add(T + MUD_U, S.splash(1.0, 0.4, seed=40)); mix.add(T + MUD_U + 0.2, S.splat(0.4, seed=41))
    mix.add(T + CROW_U + 0.6, S.whistle_slide(600, 1200, 0.5, 0.1)); mix.pop(T + CROW_U + 1.3, 0.4)
    for k, st in enumerate(CATCHES): mix.add(T + st, S.zoop(0.3, True, 0.12)); plop(mix, T + st + 0.35, 0.25)
    mix.add(T + 39.0, B.word_wow(), 0.8, mouth="kid"); S.zoop_sfx(mix, T + 43.6, 0.3); mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + STOP_U, "chase", 0.4); mix.add(T + 2.2, S.zoop(1.0, True, 0.25))
    mix.thud(T + STOP_U, 0.7); mix.kick(T + STOP_U, 0.5); mix.add(T + STOP_U + 0.1, S.whistle_slide(400, 1600, 0.8, 0.14))
    mix.add(T + STOP_U + 0.3, whoa(5), 0.9, mouth="papa")
    mix.add(T + SPL_U, S.splash(1.6, 0.55, seed=44)); mix.add(T + SPL_U + 0.1, S.splat(0.3, seed=45))
    ST.bed(mix, T + SPL_U + 0.4, T + 22, "happy", 0.34, 124); mix.add(T + SPL_U + 1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(T + 18.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_sort(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.32, 116)
    for k, st in enumerate(SORTS): plop(mix, T + st + 0.6, 0.25)
    for k in range(3): mix.tone(T + 8.6 + k, 880, 0.2, 0.12, "toy")
    mix.chime(T + 11.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 11.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_pie(mix, T):
    ST.bed(mix, T, T + 18, "calm", 0.34, 96); mix.chime(T + 1.0, (1318.5, 1568.0, 2093.0), 0.1)
    mix.add(T + 4.0, mmm(5), 0.8, mouth="kid"); S.zoop_sfx(mix, T + 8.2, 0.3); mix.boing(T + 9.6, 0.4)
    mix.add(T + 10.2, S.whistle_slide(1300, 500, 0.6, 0.1)); mix.pop(T + 10.9, 0.5)
    mix.chime(T + 12.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); crunch(mix, T + 16.4, 0.35)
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.zoop_sfx(mix, e + 3.0, 0.3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.zoop_sfx(mix, T + 9.0, 0.3)

MOUTH = {}

# ---------------- drawing: props ----------------
def apple(d, x, y, r, col="r", rot=0.0, bite=False):
    c = ACOL.get(col, col) if isinstance(col, str) else col
    dk = tuple(int(v * 0.72) for v in c)
    d.ellipse([x - r - 4, y - r * 0.92 - 4, x + r + 4, y + r + 4], fill=OUTL)
    d.ellipse([x - r, y - r * 0.92, x + r, y + r], fill=c)
    d.ellipse([x - r * 0.2, y - r * 0.25, x + r * 0.85, y + r * 0.9], fill=dk)
    d.ellipse([x - r, y - r * 0.92, x + r * 0.55, y + r * 0.7], fill=c)
    d.ellipse([x - r * 0.62, y - r * 0.6, x - r * 0.22, y - r * 0.2], fill=(255, 255, 255))
    ca, sa = math.cos(rot), math.sin(rot)
    sx, sy = x + r * 0.05 * ca, y - r * 0.85
    d.line([(sx, sy), (sx + r * 0.25 * sa + 2, sy - r * 0.45)], fill=(110, 70, 40), width=max(3, int(r * 0.16)))
    lx, ly = sx + r * 0.22, sy - r * 0.32
    d.polygon([(lx, ly), (lx + r * 0.5, ly - r * 0.32), (lx + r * 0.65, ly - r * 0.05), (lx + r * 0.2, ly + r * 0.05)], fill=(70, 170, 70), outline=OUTL)
    if bite:
        d.ellipse([x + r * 0.45, y - r * 0.35, x + r * 1.25, y + r * 0.35], fill=(255, 250, 225), outline=OUTL, width=3)

def basket(d, x, base, n=0, s=1.0, cols=None):
    """wicker basket on the ground (feet at base). n apples inside (piled up)."""
    w, h = 170 * s, 120 * s; top = base - h
    cols = cols or (["r", "r", "y", "r", "g", "g", "r", "r", "y", "r"])
    if n > 0:
        pos = [(-0.55, 0), (0, 0), (0.55, 0), (-0.3, -0.55), (0.3, -0.55), (-0.75, -0.4), (0.75, -0.4), (0, -1.05), (-0.5, -1.0), (0.5, -1.0)]
        for k in range(min(n, 10)):
            px, py = pos[k]; apple(d, x + px * 85 * s, top + 8 * s + py * 50 * s, 34 * s, cols[k % len(cols)])
    d.polygon([(x - w / 2 - 12 * s, top), (x + w / 2 + 12 * s, top), (x + w / 2 - 10 * s, base), (x - w / 2 + 10 * s, base)], fill=(205, 145, 75), outline=OUTL)
    d.line([(x - w / 2 - 12 * s, top), (x + w / 2 + 12 * s, top), (x + w / 2 - 10 * s, base), (x - w / 2 + 10 * s, base), (x - w / 2 - 12 * s, top)], fill=OUTL, width=max(3, int(6 * s)))
    for k in range(1, 4):
        yy = top + h * k / 4; inset = 12 * s - 22 * s * k / 4
        d.line([(x - w / 2 - inset + 4, yy), (x + w / 2 + inset - 4, yy)], fill=(160, 105, 50), width=max(2, int(5 * s)))
    for k in range(-3, 4):
        d.line([(x + k * w / 8, top + 4), (x + k * w / 8 * 0.88, base - 4)], fill=(170, 112, 55), width=max(2, int(4 * s)))
    d.rounded_rectangle([x - w / 2 - 18 * s, top - 14 * s, x + w / 2 + 18 * s, top + 8 * s], radius=int(10 * s), fill=(185, 125, 60), outline=OUTL, width=max(3, int(5 * s)))

def ladder(d, x0, y0, x1, y1, w=90):
    """ladder from foot (x0, y0) to top (x1, y1)."""
    ang = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
    Ln = math.hypot(x1 - x0, y1 - y0)
    for k in range(1, int(Ln / 70) + 1):
        f = k * 70 / Ln
        if f > 0.97: break
        cx, cy = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        d.line([(cx - nx, cy - ny), (cx + nx, cy + ny)], fill=OUTL, width=16); d.line([(cx - nx, cy - ny), (cx + nx, cy + ny)], fill=(230, 180, 110), width=8)
    for sgn in (-1, 1):
        a, b = (x0 + sgn * nx, y0 + sgn * ny), (x1 + sgn * nx, y1 + sgn * ny)
        d.line([a, b], fill=OUTL, width=24); d.line([a, b], fill=(200, 140, 70), width=14)

def ladder_rung(x0, y0, x1, y1, f):
    return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f

def haystack(d, x, base, s=1.0, front=False):
    w, h = 340 * s, 230 * s
    if not front:
        d.chord([x - w / 2, base - h * 2, x + w / 2, base + 10], 180, 360, fill=HAYC, outline=OUTL, width=6)
    else:
        top = base - h * 1.1; mid = (top + base + 30) / 2
        d.rectangle([x - w / 2 + 10, mid, x + w / 2 - 10, base + 6], fill=HAYC)
        d.chord([x - w / 2 + 10, top, x + w / 2 - 10, base + 30], 180, 360, fill=HAYC)
        d.arc([x - w / 2 + 10, top, x + w / 2 - 10, base + 30], 180, 360, fill=OUTL, width=6)
        d.line([(x - w / 2 + 10, mid), (x - w / 2 + 10, base + 6)], fill=OUTL, width=6); d.line([(x + w / 2 - 10, mid), (x + w / 2 - 10, base + 6)], fill=OUTL, width=6)
    rnd = random.Random(int(x) + (7 if front else 0))
    for k in range(26 if not front else 16):
        ax = x + rnd.uniform(-0.42, 0.42) * w; ay = base - rnd.uniform(0.1, 0.85 if not front else 0.45) * h * (1.8 if not front else 1)
        d.line([(ax, ay), (ax + rnd.uniform(-22, 22), ay + rnd.uniform(-26, -6))], fill=HAYD, width=4)

def hay_hair(d, x, y, s=1.0, n=14, t=0.0):
    rnd = random.Random(3)
    for k in range(n):
        a = math.radians(rnd.uniform(-160, -20)); L = rnd.uniform(60, 120) * s
        x0 = x + rnd.uniform(-90, 90) * s; y0 = y + rnd.uniform(-10, 20) * s
        d.line([(x0, y0), (x0 + L * math.cos(a), y0 + L * math.sin(a) + 3 * math.sin(t * 6 + k))], fill=OUTL, width=int(11 * s) + 1)
        d.line([(x0, y0), (x0 + L * math.cos(a), y0 + L * math.sin(a) + 3 * math.sin(t * 6 + k))], fill=HAYC, width=int(6 * s) + 1)

def pole(d, x0, y0, x1, y1):
    d.line([(x0, y0), (x1, y1)], fill=OUTL, width=20); d.line([(x0, y0), (x1, y1)], fill=(190, 130, 70), width=11)
    ang = math.atan2(y1 - y0, x1 - x0); cx, cy = x1 + 30 * math.cos(ang), y1 + 30 * math.sin(ang)
    d.ellipse([cx - 40, cy - 32, cx + 40, cy + 32], fill=(255, 255, 255), outline=OUTL, width=5)
    for k in range(-2, 3): d.line([(cx + k * 14, cy - 28), (cx + k * 14, cy + 28)], fill=(170, 170, 190), width=2)

def balloon(d, x, y, r=56, col=RED, string=True):
    if string: d.line([(x, y + r), (x - 10, y + r + 80)], fill=OUTL, width=3)
    d.ellipse([x - r - 5, y - r * 1.15 - 5, x + r + 5, y + r + 5], fill=OUTL); d.ellipse([x - r, y - r * 1.15, x + r, y + r], fill=col)
    d.ellipse([x - r * 0.55, y - r * 0.8, x - r * 0.15, y - r * 0.35], fill=(255, 255, 255))
    d.polygon([(x - 10, y + r + 12), (x + 10, y + r + 12), (x, y + r - 2)], fill=col, outline=OUTL)

def wagon(d, x, base, s=1.0, rot=0.0, n=0, handle=True, back=True):
    """red wagon (wheels at base). rot = wheel rotation. handle points RIGHT."""
    w, h = 300 * s, 110 * s; wr = 46 * s; top = base - wr - h
    if handle:
        d.line([(x + w / 2 - 10, base - wr - h * 0.4), (x + w / 2 + 160 * s, base - wr - h * 1.2)], fill=OUTL, width=int(20 * s))
        d.line([(x + w / 2 - 10, base - wr - h * 0.4), (x + w / 2 + 160 * s, base - wr - h * 1.2)], fill=(60, 60, 70), width=int(10 * s))
        d.rounded_rectangle([x + w / 2 + 140 * s, base - wr - h * 1.2 - 16 * s, x + w / 2 + 190 * s, base - wr - h * 1.2 + 16 * s], radius=int(12 * s), fill=(60, 60, 70), outline=OUTL, width=4)
    if n > 0 and back: basket(d, x, top + 40 * s, n, 0.95 * s)
    d.rounded_rectangle([x - w / 2, top, x + w / 2, base - wr + 10 * s], radius=int(16 * s), fill=RED, outline=OUTL, width=int(7 * s))
    d.line([(x - w / 2 + 16, top + 22 * s), (x + w / 2 - 16, top + 22 * s)], fill=(255, 120, 120), width=int(7 * s))
    for wx in (x - w * 0.32, x + w * 0.32):
        d.ellipse([wx - wr, base - wr * 2, wx + wr, base], fill=(55, 55, 65), outline=OUTL, width=int(6 * s))
        d.ellipse([wx - wr * 0.45, base - wr * 1.45, wx + wr * 0.45, base - wr * 0.55], fill=(200, 200, 210))
        for k in range(3):
            a = rot + k * 2 * math.pi / 3
            d.line([(wx, base - wr), (wx + wr * 0.8 * math.cos(a), base - wr + wr * 0.8 * math.sin(a))], fill=(200, 200, 210), width=int(5 * s))
    return top

def pumpkin(d, x, base, r=60, rot=0.0):
    pts = []
    d.ellipse([x - r * 1.25 - 5, base - r * 1.9 - 5, x + r * 1.25 + 5, base + 5], fill=OUTL)
    for k, (dx, ww) in enumerate(((-0.6, 0.65), (0.6, 0.65), (0, 0.7))):
        d.ellipse([x + dx * r - ww * r, base - r * 1.9, x + dx * r + ww * r, base], fill=(250, 140, 30) if k < 2 else (255, 160, 45), outline=OUTL, width=4)
    d.line([(x, base - r * 1.9), (x + 10 + 10 * math.sin(rot), base - r * 2.3)], fill=(90, 140, 50), width=int(r * 0.22))

def pumpkin_hat(d, x, y, s=1.0, tilt=0.0):
    pumpkin(d, x, y + 40 * s, 70 * s, tilt)

def scarecrow(d, x, base, hat=True, t=0.0):
    d.line([(x, base), (x, base - 420)], fill=OUTL, width=26); d.line([(x, base), (x, base - 420)], fill=(170, 120, 70), width=14)
    d.line([(x - 170, base - 330), (x + 170, base - 330)], fill=OUTL, width=24); d.line([(x - 170, base - 330), (x + 170, base - 330)], fill=(170, 120, 70), width=12)
    d.polygon([(x - 110, base - 350), (x + 110, base - 350), (x + 90, base - 170), (x - 90, base - 170)], fill=(80, 150, 230), outline=OUTL)
    for k in range(-2, 3): d.line([(x + k * 40, base - 350), (x + k * 36, base - 170)], fill=(230, 70, 70), width=5)
    for sx in (-1, 1):
        for j in range(3): d.line([(x + sx * 165, base - 330), (x + sx * (190 + 10 * j), base - 320 + 14 * j)], fill=HAYD, width=5)
    d.ellipse([x - 70, base - 500, x + 70, base - 350], fill=(240, 220, 170), outline=OUTL, width=6)
    for sx in (-1, 1): d.ellipse([x + sx * 28 - 9, base - 450, x + sx * 28 + 9, base - 432], fill=OUTL)
    d.arc([x - 34, base - 440, x + 34, base - 395], 20, 160, fill=OUTL, width=5)
    if hat: straw_hat(d, x, base - 490, 1.0, 0.0)

def straw_hat(d, x, y, s=1.0, tilt=0.0):
    d.ellipse([x - 120 * s, y - 22 * s, x + 120 * s, y + 22 * s], fill=(240, 205, 110), outline=OUTL, width=5)
    d.chord([x - 62 * s, y - 80 * s, x + 62 * s, y + 30 * s], 180, 360, fill=(240, 205, 110), outline=OUTL, width=5)
    d.rectangle([x - 60 * s, y - 20 * s, x + 60 * s, y - 6 * s], fill=RED)

def mud(d, x, base=FL + 40):
    d.ellipse([x - 230, base - 40, x + 230, base + 40], fill=(120, 80, 50), outline=OUTL, width=5)
    d.ellipse([x - 160, base - 24, x + 120, base + 16], fill=(150, 105, 65))

def hay_bale(d, x, base):
    d.rounded_rectangle([x - 150, base - 170, x + 150, base], radius=20, fill=HAYC, outline=OUTL, width=6)
    for k in range(-1, 2): d.line([(x + k * 70, base - 168), (x + k * 70, base - 2)], fill=(200, 60, 50), width=6)
    rnd = random.Random(int(x))
    for k in range(18):
        ax, ay = x + rnd.uniform(-140, 140), base - rnd.uniform(10, 160); d.line([(ax, ay), (ax + rnd.uniform(-20, 20), ay - 12)], fill=HAYD, width=3)

def hay_burst(d, x, y, tt, n=26, seed=4):
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(0, 2 * math.pi); v = rnd.uniform(300, 700); L = rnd.uniform(16, 34)
        px = x + math.cos(a) * v * tt; py = y + math.sin(a) * v * tt + 500 * tt * tt
        b = a + tt * 5; d.line([(px, py), (px + L * math.cos(b), py + L * math.sin(b))], fill=HAYD, width=5)

def drops(d, x, y, tt, n=8, col=(120, 80, 50)):
    rnd = random.Random(int(x) % 97)
    for k in range(n):
        a = math.radians(rnd.uniform(200, 340)); v = rnd.uniform(250, 520)
        px, py = x + math.cos(a) * v * tt, y + math.sin(a) * v * tt + 900 * tt * tt
        r = rnd.uniform(8, 16); d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=OUTL, width=2)

def leaves(d, x0, x1, y0, tt, n=12, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1) + 40 * math.sin(tt * 3 + k); y = y0 + rnd.uniform(0, 80) + 260 * ((tt * rnd.uniform(0.6, 1.2) + k * 0.13) % 2.2)
        if y > FL: continue
        d.ellipse([x - 14, y - 7, x + 14, y + 7], fill=(80, 170, 60), outline=OUTL, width=2)

def pie(d, x, y, r=170, steam=0.0, t=0.0, cut=False):
    d.ellipse([x - r - 20, y - r * 0.42 - 6, x + r + 20, y + r * 0.42 + 26], fill=(200, 200, 210), outline=OUTL, width=6)
    d.ellipse([x - r, y - r * 0.42, x + r, y + r * 0.42], fill=(235, 175, 90), outline=OUTL, width=6)
    for k in range(-3, 4):
        d.line([(x + k * r / 4 - 30, y - r * 0.38 * math.sqrt(max(0.05, 1 - (k / 4) ** 2))), (x + k * r / 4 + 30, y + r * 0.38 * math.sqrt(max(0.05, 1 - (k / 4) ** 2)))], fill=(200, 135, 60), width=12)
    for k in range(-3, 4):
        d.line([(x - r * 0.9 * math.sqrt(max(0.05, 1 - (k / 4) ** 2)), y + k * r * 0.09), (x + r * 0.9 * math.sqrt(max(0.05, 1 - (k / 4) ** 2)), y + k * r * 0.09)], fill=(200, 135, 60), width=10)
    if cut: d.polygon([(x, y), (x + r * 0.9, y - r * 0.12), (x + r * 0.75, y + r * 0.3)], fill=(250, 220, 140), outline=OUTL)
    if steam > 0:
        for k in range(3):
            sx = x - 60 + k * 60
            pts = [(sx + 14 * math.sin(t * 3 + j * 0.8 + k), y - r * 0.4 - j * 26) for j in range(8)]
            d.line(pts, fill=(255, 255, 255), width=int(8 * steam) + 1)

# ---------------- backgrounds ----------------
def small_tree(d, x, base, s=1.0, apples=True, seed=1):
    d.rectangle([x - 14 * s, base - 120 * s, x + 14 * s, base], fill=(140, 95, 60), outline=OUTL, width=3)
    for (dx, dy, r) in ((-50, -150, 62), (40, -160, 66), (0, -210, 70), (-10, -130, 60)):
        d.ellipse([x + (dx - r - 4) * s, base + (dy - r - 4) * s, x + (dx + r + 4) * s, base + (dy + r + 4) * s], fill=OUTL)
    for (dx, dy, r) in ((-50, -150, 62), (40, -160, 66), (0, -210, 70), (-10, -130, 60)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=(95, 180, 75))
    if apples:
        rnd = random.Random(seed)
        for k in range(6):
            ax, ay = x + rnd.uniform(-80, 80) * s, base + rnd.uniform(-250, -110) * s
            d.ellipse([ax - 10 * s, ay - 10 * s, ax + 10 * s, ay + 10 * s], fill=APR, outline=OUTL, width=2)

def barn(d, x, base, s=1.0):
    w, h = 260 * s, 170 * s
    d.polygon([(x - w / 2, base - h), (x, base - h - 110 * s), (x + w / 2, base - h)], fill=(150, 50, 45), outline=OUTL)
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=(205, 60, 50), outline=OUTL, width=4)
    d.rectangle([x - 50 * s, base - 110 * s, x + 50 * s, base], fill=(250, 245, 235), outline=OUTL, width=4)
    d.line([(x - 50 * s, base - 110 * s), (x + 50 * s, base)], fill=OUTL, width=4); d.line([(x + 50 * s, base - 110 * s), (x - 50 * s, base)], fill=OUTL, width=4)
    d.rectangle([x - 26 * s, base - h - 60 * s, x + 26 * s, base - h - 14 * s], fill=(250, 245, 235), outline=OUTL, width=3)

def fence(d, x0, x1, y):
    for x in range(int(x0), int(x1), 110):
        d.rectangle([x - 9, y - 70, x + 9, y + 30], fill=(235, 220, 190), outline=OUTL, width=3)
    for yy in (y - 50, y - 10):
        d.rectangle([x0, yy - 8, x1, yy + 8], fill=(235, 220, 190), outline=OUTL, width=3)

def make_orchard():
    img = B.gradient(W, H, (140, 205, 255), (225, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([1650, 60, 1830, 240], fill=(255, 240, 150)); d.ellipse([1675, 85, 1805, 215], fill=(255, 225, 90))
    for (x, y, s) in [(240, 130, 0.9), (760, 90, 0.7), (1500, 170, 0.6)]: K.cloud(d, x, y, s)
    d.ellipse([-400, 560, 1000, 980], fill=(160, 215, 120), outline=OUTL, width=4)
    d.ellipse([700, 600, 2400, 1000], fill=(150, 205, 110), outline=OUTL, width=4)
    barn(d, 300, 690, 0.8)
    for k, x in enumerate(range(560, 1900, 170)):
        small_tree(d, x, 742 - 10 * (k % 2), 0.55, True, k)
    d.rectangle([0, 760, W, H], fill=(120, 200, 95)); d.line([(0, 760), (W, 760)], fill=OUTL, width=5)
    fence(d, 0, W, 815)
    K.flowers(d, W, 880, 1060, seed=11, n=18)
    return img
ORCHARD = make_orchard()

CROWN = [(-200, 20, 150), (-90, -110, 160), (70, -120, 165), (200, -10, 150), (150, 120, 150), (-130, 130, 150), (0, 30, 190), (10, 160, 140)]
CC = (TRX, 380)
def make_crown():
    L = Image.new("RGBA", (900, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(L); ox, oy = 450, 380
    for (dx, dy, r) in CROWN: d.ellipse([ox + dx - r - 7, oy + dy - r - 7, ox + dx + r + 7, oy + dy + r + 7], fill=OUTL)
    for (dx, dy, r) in CROWN: d.ellipse([ox + dx - r, oy + dy - r, ox + dx + r, oy + dy + r], fill=(75, 165, 70))
    for (dx, dy, r) in CROWN: d.ellipse([ox + dx - r * 0.75 - 18, oy + dy - r * 0.8 - 20, ox + dx + r * 0.6 - 18, oy + dy + r * 0.45 - 20], fill=(100, 190, 80))
    rnd = random.Random(5)
    for k in range(40):
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(60, 280); x, y = ox + rr * math.cos(a), oy + rr * 0.8 * math.sin(a)
        d.arc([x - 22, y - 12, x + 22, y + 12], 200, 340, fill=(55, 130, 55), width=4)
    return L
CROWN_L = make_crown()

def trunk(d, dx=0.0, bend=0.0):
    x = TRX + dx * 0.3
    d.polygon([(x - 70, FL + 5), (x - 42, 520), (x + 42, 520), (x + 70, FL + 5)], fill=(150, 100, 60), outline=OUTL)
    d.line([(x - 70, FL + 5), (x - 42, 520)], fill=OUTL, width=6); d.line([(x + 70, FL + 5), (x + 42, 520)], fill=OUTL, width=6)
    for k in range(5): d.arc([x - 30, 600 + k * 70, x + 20, 630 + k * 70], 200, 330, fill=(110, 70, 40), width=4)
    # the branch (left, try 1): tip at (BRX, BRY + bend)
    bx, by = branch_tip(bend, dx)
    d.line([(x - 30, 560), (960 + dx * 0.6, 420 + bend * 0.3), (bx, by)], fill=OUTL, width=40, joint="curve")
    d.line([(x - 30, 560), (960 + dx * 0.6, 420 + bend * 0.3), (bx, by)], fill=(150, 100, 60), width=26, joint="curve")
    for (ox_, oy_, r) in ((-10, -24, 40), (30, -34, 34), (-40, -10, 30)):
        d.ellipse([bx + ox_ - r - 5, by + oy_ - r - 5, bx + ox_ + r + 5, by + oy_ + r + 5], fill=OUTL)
    for (ox_, oy_, r) in ((-10, -24, 40), (30, -34, 34), (-40, -10, 30)):
        d.ellipse([bx + ox_ - r, by + oy_ - r, bx + ox_ + r, by + oy_ + r], fill=(90, 180, 75))
BRX, BRY = 830, 330
def branch_tip(bend=0.0, dx=0.0): return BRX + dx * 0.3, BRY + bend

def tree(img, d, dx=0.0, bend=0.0, top=(), mid=(), hero=True, bal=False):
    trunk(d, dx, bend)
    img.paste(CROWN_L, (int(CC[0] - 450 + dx), int(CC[1] - 380)), CROWN_L); d = ImageDraw.Draw(img)
    for i in mid: x, y, c = MID[i]; apple(d, x + dx, y, 30, c)
    for i in top: x, y, c = TOP[i]; apple(d, x + dx, y, 30, c)
    if hero: apple(d, HERO[0] + dx, HERO[1], 46, "r")
    if bal: balloon(d, BAL[0] + dx, BAL[1], 50, RED, string=False)
    return d

def make_tile(i):
    img = B.gradient(W, H, (140, 205, 255), (225, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([-300 + (i % 2) * 400, 560, 1400 + (i % 2) * 400, 980], fill=(160, 215, 120), outline=OUTL, width=4)
    for k, x in enumerate(range(100, W, 240)): small_tree(d, x, 760 - 8 * (k % 2), 0.75, True, i * 10 + k)
    d.rectangle([0, 770, W, H], fill=(120, 200, 95)); d.line([(0, 770), (W, 770)], fill=OUTL, width=5)
    d.rectangle([0, 870, W, H], fill=(205, 170, 120)); d.line([(0, 870), (W, 870)], fill=OUTL, width=5)
    for x in range(0, W, 260): d.ellipse([x + 60, 930 + (x // 260 % 2) * 60, x + 110, 950 + (x // 260 % 2) * 60], fill=(185, 150, 100))
    K.flowers(d, W, 790, 860, seed=i + 3, n=10)
    return img
_TILES = {}
def tile(i):
    key = i % 3
    if key not in _TILES: _TILES[key] = make_tile(key)
    return _TILES[key]
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    d = ImageDraw.Draw(img)
    for k, (x0, y, s) in enumerate([(300, 120, 0.8), (1100, 200, 0.6), (1700, 90, 0.7)]):
        x = (x0 - scroll * 0.3) % 2400 - 250; K.cloud(d, x, y, s)
    return img

POND_X = 1250
def make_pond():
    img = B.gradient(W, H, (140, 205, 255), (225, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    for (x, y, s) in [(300, 140, 0.8), (1400, 110, 0.7)]: K.cloud(d, x, y, s)
    d.ellipse([-300, 560, 1300, 980], fill=(160, 215, 120), outline=OUTL, width=4)
    for k, x in enumerate((160, 420, 1650)): small_tree(d, x, 770, 0.8, True, 40 + k)
    d.rectangle([0, 770, W, H], fill=(120, 200, 95)); d.line([(0, 770), (W, 770)], fill=OUTL, width=5)
    d.ellipse([POND_X - 40, 830, POND_X + 900, 1180], fill=(80, 165, 235), outline=OUTL, width=6)
    d.ellipse([POND_X + 60, 870, POND_X + 860, 1140], fill=(110, 190, 245))
    for k in range(5): d.arc([POND_X + 180 + k * 120, 930 + (k % 2) * 60, POND_X + 260 + k * 120, 960 + (k % 2) * 60], 200, 340, fill=(255, 255, 255), width=4)
    for (x, y) in ((POND_X + 420, 1000), (POND_X + 640, 1060)): d.ellipse([x - 50, y - 16, x + 50, y + 16], fill=(70, 170, 80), outline=OUTL, width=3)
    for x in range(POND_X - 30, POND_X + 40, 22): d.line([(x, 860), (x - 6, 770)], fill=(60, 140, 60), width=6)
    K.flowers(d, 1100, 800, 1060, seed=21, n=12)
    return img
POND = make_pond()

def make_picnic():
    img = B.gradient(W, H, (255, 200, 150), (255, 238, 200)).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([1500, 120, 1700, 320], fill=(255, 225, 120))
    for (x, y, s) in [(300, 140, 0.8), (1100, 100, 0.6)]: K.cloud(d, x, y, s)
    d.ellipse([-300, 560, 1300, 980], fill=(160, 215, 120), outline=OUTL, width=4)
    d.rectangle([0, 770, W, H], fill=(120, 200, 95)); d.line([(0, 770), (W, 770)], fill=OUTL, width=5)
    barn(d, 200, 770, 0.8)
    pts = [(560, 1000), (1360, 1000), (1260, 860), (660, 860)]
    d.polygon(pts, fill=(250, 250, 250), outline=OUTL)
    for i in range(8):
        for j in range(4):
            if (i + j) % 2 == 0:
                f0, f1 = i / 8, (i + 1) / 8; g0, g1 = j / 4, (j + 1) / 4
                def P(f, g): return (pts[0][0] + (pts[1][0] - pts[0][0]) * f + ((pts[3][0] + (pts[2][0] - pts[3][0]) * f) - (pts[0][0] + (pts[1][0] - pts[0][0]) * f)) * g, 1000 - 140 * g)
                d.polygon([P(f0, g0), P(f1, g0), P(f1, g1), P(f0, g1)], fill=(230, 60, 60))
    d.line(pts + [pts[0]], fill=OUTL, width=5)
    return img
PICNIC = make_picnic()

def bush(d):
    for (x, y, r) in ((1450, 760, 120), (1580, 700, 130), (1700, 770, 110), (1520, 860, 120), (1660, 870, 110)):
        d.ellipse([x - r - 6, y - r - 6, x + r + 6, y + r + 6], fill=OUTL)
    for (x, y, r) in ((1450, 760, 120), (1580, 700, 130), (1700, 770, 110), (1520, 860, 120), (1660, 870, 110)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(70, 160, 70))
        d.ellipse([x - r * 0.7, y - r * 0.8, x + r * 0.4, y + r * 0.2], fill=(95, 185, 85))
    for (x, y) in ((1500, 700), (1620, 640), (1700, 740), (1560, 800)): d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 255, 255), outline=OUTL, width=2)

BLANKET = [(520, 1040), (1240, 1040), (1150, 900), (610, 900)]
def blanket(d):
    pts = BLANKET; d.polygon(pts, fill=(250, 250, 250), outline=OUTL)
    def P(f, g):
        x0 = pts[0][0] + (pts[1][0] - pts[0][0]) * f; x1 = pts[3][0] + (pts[2][0] - pts[3][0]) * f
        return (x0 + (x1 - x0) * g, pts[0][1] + (pts[3][1] - pts[0][1]) * g)
    for i in range(8):
        for j in range(3):
            if (i + j) % 2 == 0: d.polygon([P(i / 8, j / 3), P((i + 1) / 8, j / 3), P((i + 1) / 8, (j + 1) / 3), P(i / 8, (j + 1) / 3)], fill=(230, 60, 60))
    d.line(pts + [pts[0]], fill=OUTL, width=5)

# ---------------- scene helpers ----------------
HAYX = 560
BASKX = 980
def cast(sc, papa=True, kid=True, frog=True, star=True, gus=None):
    t = sc.t; br = math.sin(t * 2.2)
    if gus is None: gus = sc.te >= TL["meet"] + 8.0
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 640 + 30 * math.sin(t * 0.9), 260 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if gus: sc.actor("gus", "gus", GX, FL, GS, z=2, mirror=True, arm=30 + 10 * br, arm_l=-30, look=(-10, 4), wig=0.6)

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]
def papa_top(a): return a["x"], B.head_y(a["s"], a["feet"]) - 230 * a["s"]

def gus_tip(a, t, tongue=1.0):
    return S.gus_tongue_tip(a["x"], a["feet"], a["s"], a.get("stretch", 0.0), a.get("mirror", False), t, a.get("wig", 1.0), a.get("lean", 0.0), tongue)
def gus_top(a, t): return S.gus_head_top(a["x"], a["feet"], a["s"], a.get("stretch", 0.0), a.get("mirror", False), t, a.get("wig", 1.0), a.get("lean", 0.0))
def reach(ax, ay, t, e=0.85, lean=0.6, wig=0.3, feet=FL):
    """mirrored Gus: (gx, stretch) so that his tongue tip (tongue=e) touches (ax, ay)."""
    st = clamp((feet - 950 + 548.1 - ay) / 270.0)
    tx, _ = S.gus_tongue_tip(0.0, feet, GS, st, True, t, wig, lean, e)
    return ax - tx, st

V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

def goal_bar(d, n, tt, y=70, glow=0.0):
    if tt < 0: return
    k = pop(tt, 0.35); w, h = 860 * k, 110 * k; x0 = W / 2 - w / 2
    if w < 20: return
    d.rounded_rectangle([x0 - 6, y - 6, x0 + w + 6, y + h + 6], radius=int(36 * k), fill=OUTL)
    d.rounded_rectangle([x0, y, x0 + w, y + h], radius=int(32 * k), fill=(255, 250, 235) if glow <= 0 else (255, 240, 160))
    for i in range(10):
        cx, cy = x0 + w * (i + 0.5) / 10, y + h / 2
        if i < n: apple(d, cx, cy + 6 * k, 30 * k, TOP[PICKS[i][1]][2])
        else: d.ellipse([cx - 28 * k, cy - 26 * k, cx + 28 * k, cy + 30 * k], outline=(200, 190, 170), width=max(2, int(5 * k)))
    B.big_text(d, (x0 + w + 70 * k, y + h / 2), f"{n}/10", int(56 * k) + 1, GREEN if n >= 10 else ORANGE, 1.0)

# per-time state (te = story time, so the hook re-uses it)
def top_left(te):
    out = []
    for (st, i) in PICKS:
        if te < st + 0.55: out.append(i)
    return out if te < TL["sort"] else []
def basket_n(te):
    if te < TL["song2"]: return 0
    return min(10, sum(1 for x in LANDS if te >= x + 0.35))

@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc)
    if 0.8 < u < 4.4: sc.A["kid"].update(arm=170, arm_l=-60, look=(10, -30), feet=hop(u, 7, 50), laugh=u > 2.4)
    if 4.6 < u < 8.0: sc.A["papa"].update(arm=160, arm_l=-160, laugh=u > 5.6)
    if 8.0 < u < 10.4:
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, -36))
        sc.ui.append(lambda img, d: S.ring(d, HERO[0], HERO[1], 80 + 6 * math.sin(u * 8), RED, 10))
    if u > 10.6: sc.A["frog"].update(feet=FL + 5 - abs(math.sin((u - 10.6) * 5)) * 120)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "Papa's Apple Picking!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, gus=False)
    if u < 5.0: sc.A["papa"].update(arm=150, arm_l=-60)
    nfill = 0
    def f(img, d):
        goal_bar(d, 0, u - 1.0)
        for i in range(10):
            if u > 1.6 + i * 0.3: B.big_text(d, (W / 2 - 430 + 86 * (i + 0.5), 230), str(i + 1), 52, ORANGE, pop(u - 1.6 - i * 0.3, 0.25) * (1 - clamp((u - 5.4) / 0.4)))
        if u > 4.8: B.big_text(d, (W / 2, 330), "GOAL: 10 APPLES!", 110, RED, pop(u - 4.8, 0.3))
    sc.ui.append(f)
    if u > 5.6: sc.A["kid"].update(arm=160, arm_l=-160, feet=hop(u), laugh=u > 6.6)
    if u > 8.0: sc.A["papa"].update(arm=150, arm_l=-150, laugh=True)

GHID = 1540                      # Gus hides behind the tree crown + bush here
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, gus=False)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -30), brows=1)
    if 0.4 < u < 2.8:
        k = clamp((u - 0.4) / 0.5) * clamp((2.8 - u) / 0.4); sc.tree_dx = 9 * k * math.sin(t * 40)
        sc.over.append(lambda img, d: leaves(d, 1000, 1500, 200, u - 0.4, 10))
    if 0.8 < u < 3.0: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u, 6, 30))
    if u < 8.0:
        if u < 2.0: st = -1
        elif u < 3.6: st = 0.42 + 0.06 * math.sin(u * 6)
        elif u < 6.6: st = 1.0 - 0.12 * math.exp(-(u - 3.6) * 6) * math.cos((u - 3.6) * 20)
        else: st = 1.0 - ease(clamp((u - 6.6) / 1.2))
        gx = GHID if u < 6.6 else GHID + (GX - GHID) * ease(clamp((u - 6.6) / 1.4))
        if st >= 0:
            def g(img, d, st=st, gx=gx):
                S.gus(img, gx, FL, GS, t, mirror=True, stretch=st, wig=0.4, look=(-12, 6) if u > 3.6 else (0, -10), laugh=4.0 < u < 5.0,
                      mouth=B.mouth_at(MOUTH.get("gus"), t) if u > 5.0 else 0.0, arm=150 if u > 3.6 else 30, arm_l=-30)
            sc.back.append(g)
        if 3.6 < u < 5.0: sc.over.append(lambda img, d: B.star(d, GHID - 60, 150, 30 + 10 * math.sin(u * 20), YEL))
        if 2.0 < u < 3.6: sc.word("?", GHID - 40, 120, 120, GUC, u - 2.0)
    else:
        sc.actor("gus", "gus", GX, FL, GS, z=2, mirror=True, arm=150 if u < 12.0 else 30, arm_l=-30, look=(-14, 4), wig=0.6,
                 stretch=(ease(clamp((u - 13.8) / 0.5)) * (1 - ease(clamp((u - 15.3) / 0.6)))) if u > 13.6 else 0.0, laugh=u > 15.4)
        if 8.4 < u < 12.6: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "GUS", "the Giraffe!", u - 8.4, GUC))
        if 11.4 < u < 14.0: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 12.4, brows=0)
        if 13.8 < u < 15.6: sc.word("UP, UP, UP!", 1300, 240, 110, GUC, u - 13.8)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1), ("gus", 0.5)):
        A_ = sc.A[nm]
        A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
        if nm != "gus": A_.update(tilt=6 * sw * (1 if nm == "kid" else -1))
    G = sc.A["gus"]
    if li in (2, 3, 6, 7) and L is not None:
        q = (t - L["t0"]) / (L["t1"] - L["t0"]); G.update(stretch=0.85 * math.sin(math.pi * clamp(q)) if li in (3, 7) else 0.25 * abs(sw))
    if li in (2, 3, 6, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(arm=175, arm_l=-175, feet=FL - 20 * abs(math.sin(ph * math.pi)))
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

COLS3 = [(2.6, "r", "RED", RED), (5.4, "g", "GREEN", GREEN), (8.2, "y", "YELLOW", (235, 170, 0))]
@v
def V_colors(sc):
    u, t = sc.u, sc.t; cast(sc); sc.A["star"].update(x=200 + 30 * math.sin(t), feet=420)
    def f(img, d):
        for k, (st, c, name, col) in enumerate(COLS3):
            if u < st: continue
            x = W / 2 + (k - 1) * 380; y = 300 + 10 * math.sin(t * 3 + k)
            sz = pop(u - st, 0.35)
            if sz <= 0.02: continue
            d.ellipse([x - 150 * sz, y - 150 * sz, x + 150 * sz, y + 150 * sz], fill=(255, 255, 255), outline=OUTL, width=6)
            apple(d, x, y + 10, 95 * sz, c)
            B.big_text(d, (x, y + 200), name, int(70 * sz) + 1, col, 1.0)
        if u > 11.0: B.big_text(d, (W / 2, 90), "Which one do YOU like?", 90, PURP, pop(u - 11.0, 0.3))
    sc.ui.append(f)
    if u > 11.0:
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=150, arm_l=-150, laugh=True)

# ---------------- TRY 1: jump ----------------
JUMPS = (2.0, 3.0, 4.0, 5.0)
BIG_JUMP = 6.4
HANG = 830
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    if not sc.hook: badge_ui(sc, 1, "JUMP!")
    bend = 0.0
    if u < 1.6:
        P.update(x=PX + (HANG - PX) * ease(clamp((u - 0.4) / 1.2)), feet=hop(u, 9, 10) if u > 0.4 else FL)
    elif u < BIG_JUMP:
        P.update(x=HANG, arm=170, arm_l=-170, look=(0, -30))
        for k, st in enumerate(JUMPS):
            if st <= u < st + 0.9:
                q = (u - st) / 0.9; P.update(feet=FL - (60 + 50 * k) * math.sin(math.pi * q))
        if 4.2 < u < 6.0: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=False)
    else:
        P.update(x=HANG, arm=175, arm_l=-175, look=(0, -30))
        hy0 = hand(dict(P, feet=FL))[1]; off = FL - hy0
        if u < 10.4:
            if u > 9.0: bend = 100 * ease(clamp((u - 9.0) / 1.4))
            bx, by = branch_tip(bend, 0.0); hang_feet = by + off
            if u < 7.2: q = ease((u - BIG_JUMP) / 0.8); P.update(feet=FL + (hang_feet - FL) * q - 80 * math.sin(math.pi * q))
            else: P.update(feet=hang_feet, tilt=8 * math.sin(u * 9), mouth=0.8 if 7.4 < u < 8.4 else None)
            if P.get("mouth") is None: P.pop("mouth", None)
            if 9.6 < u: P.update(brows=1)
        elif u < 11.8:      # catapult into the haystack
            q = (u - 10.4) / 1.4; bend = -70 * math.exp(-q * 3) * math.cos(q * 12)
            bx, by = branch_tip(100, 0.0); y0 = by + off - 330
            cx = HANG + (HAYX - HANG) * q; cy = y0 + (FL - 200 - y0) * q - 380 * math.sin(math.pi * q)
            P.update(x=cx, rot=-360 * q, cy=cy, arm=175, arm_l=-175, mouth=1.0, brows=1)
            if q < 0.5: sc.word("BOING!", 900, 260, 120, GREEN, q * 2)
        elif u < 13.2:      # head first in the hay: legs kicking
            q = u - 11.8; P.update(x=HAYX, rot=180 + 10 * math.sin(u * 14), cy=FL - 270, arm=175, arm_l=-175)
            sc.over.append(lambda img, d: haystack(d, HAYX, FL - 4, 1.0, front=True))
            sc.over.append(lambda img, d: hay_burst(d, HAYX, FL - 220, q, 22))
            if q < 1.0: sc.word("FLUMP!", HAYX, 300, 120, ORANGE, q)
        else:               # pops out with hay hair
            q = u - 13.2; P.update(x=HAYX + 120 * ease(clamp(q / 0.6)), feet=FL - 260 * math.sin(math.pi * clamp(q / 0.6)), mirror=True)
            sc.hayhair = True
            if q > 0.6 and u < 16.4: P.update(brows=1, look=(0, -20))
            if 16.4 < u < 19.0: P.update(arm=90, arm_l=-90, laugh=True, tilt=4 * math.sin(u * 5))
            if u > 19.0: P.update(laugh=True)
            if q > 1.0: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))
            if q < 0.6: sc.word("POP!", HAYX, 260, 110, PURP, q)
        if u > 10.4: sc.A["frog"].update(feet=FL + 5 - abs(math.sin((u - 10.4) * 4)) * 60)
    sc.bend = bend

def hay_hair_on(img, d, P, t):
    if P is None or abs(P.get("rot", 0.0)) > 0.5: return
    x, y = papa_top(P); hay_hair(d, x, y + 60, 1.0, 16, t)

# ---------------- TRY 2: ladder ----------------
LAD0 = (1020, FL, 1120, 420)
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    if not sc.hook: badge_ui(sc, 2, "LADDER!")
    if u < 3.0:          # carry it in
        x = PX - 100 + (980 - PX + 100) * ease(clamp((u - 0.8) / 2.0)); P.update(x=x, arm=170, arm_l=-170, feet=hop(u, 9, 8) if u > 0.8 else FL)
        hx, hy = hand(P); sc.over.append(lambda img, d: ladder(d, hx - 300, hy - 20, hx + 260, hy - 30, 80))
        return
    if u < 8.0:          # leaning on the tree, climbing
        x0, y0, x1, y1 = LAD0; sc.under.append(lambda img, d: ladder(d, x0, y0, x1, y1))
        f = 0.62 * ease(clamp((u - 3.6) / 3.8)); lx, ly = ladder_rung(x0, y0, x1, y1, f)
        P.update(x=lx - 40, feet=ly + 10, mirror=False, arm=170 if int(u * 3) % 2 else 120, arm_l=-120 if int(u * 3) % 2 else -170, look=(0, -30))
        if u > 7.4: P.update(arm=170, arm_l=-170, look=(30, -30))
        return
    x0, y0 = LAD0[0], FL; Ln = math.hypot(LAD0[2] - LAD0[0], LAD0[3] - LAD0[1])
    if u < 10.0:         # wobble
        q = (u - 8.0) / 2.0; ang = math.radians(-79 + (8 + 14 * q) * math.sin(u * 7))
        x1, y1 = x0 + Ln * math.cos(ang) * -1 * -1, y0 + Ln * math.sin(ang)
        x1 = x0 + Ln * math.cos(ang); y1 = y0 + Ln * math.sin(ang)
    elif u < 13.0:       # the ladder WALKS (stilts) to the right
        q = (u - 10.0) / 3.0; x0 = LAD0[0] + 430 * q; ang = math.radians(-90 + 10 * math.sin(u * 2 * math.pi))
        x1 = x0 + Ln * math.cos(ang); y1 = y0 + Ln * math.sin(ang) - 0; y0 = FL - 26 * abs(math.sin(u * math.pi * 2))
        x1 = x0 + Ln * math.cos(ang); y1 = y0 + Ln * math.sin(ang)
        if 10.4 < u < 12.8: sc.word("STOMP!", x0, 870, 70, ORANGE, (u - 10.4) % 0.5 * 2)
    else:                # tips over backwards; Papa flies into the basket
        q = clamp((u - 13.0) / 0.6); x0 = LAD0[0] + 430; ang = math.radians(-90 - 85 * q * q)
        x1 = x0 + Ln * math.cos(ang); y1 = y0 + Ln * math.sin(ang)
    sc.under.append(lambda img, d: ladder(d, x0, y0, x1, y1))
    if u < 13.0:
        lx, ly = ladder_rung(x0, y0, x1, y1, 0.62); P.update(x=lx - 40, feet=ly + 10, mirror=False, arm=170, arm_l=-170, mouth=0.9, brows=1, tilt=6 * math.sin(u * 8))
    elif u < 13.8:
        q = (u - 13.0) / 0.8; sx_, sy_ = LAD0[0] + 430 - 40, FL - 0.62 * Ln + 10
        P.update(x=sx_ + (BASKX - sx_) * q, rot=200 * q, cy=sy_ - 330 + (FL - 240 - sy_ + 330) * q - 300 * math.sin(math.pi * q), mouth=1.0, brows=1, arm=175, arm_l=-175)
    else:                # stuck in the basket
        q = u - 13.8
        if u < 18.8:
            P.update(x=BASKX, feet=FL + 120, mirror=True, arm=110 + 20 * math.sin(u * 7), arm_l=-110 - 20 * math.sin(u * 7), tilt=5 * math.sin(u * 3), brows=1,
                     mouth=0.8 if q < 0.6 else None, look=(10, -10))
            if P.get("mouth") is None: P.pop("mouth", None)
            sc.basket_front = True
            if q < 0.8: sc.word("THUMP!", BASKX, 300, 120, RED, q); sc.shake = 12 * (1 - q / 0.8)
            if q > 1.6: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))
            if u > 17.4: P.update(arm=170, arm_l=-170)
        else:            # Barsy pulls -> POP
            z = clamp((u - 18.8) / 0.8); P.update(x=BASKX, feet=FL + 120 - 120 * z - 220 * math.sin(math.pi * z), mirror=True, arm=170, arm_l=-170, laugh=z > 0.5)
            if z < 1: sc.basket_front = z < 0.3
            sc.A["kid"].update(x=BASKX - 230, arm=100, arm_l=-60, look=(20, -10)); sc.word("POP!", BASKX, 300, 110, PURP, u - 18.9)
    if 13.0 < u < 18.8: sc.A["kid"].update(x=BX + (BASKX - 230 - BX) * ease(clamp((u - 16.6) / 1.6)))

# ---------------- giraffe stretch (call & response) ----------------
@v
def V_stretch(sc):
    u, t = sc.u, sc.t; cast(sc); G = sc.A["gus"]
    for nm in ("kid", "papa", "gus"): sc.A[nm].update(look=(0, 6))
    for st in (3.2, 6.4):
        if st + 0.9 < u < st + 2.6:
            q = u - st - 0.9
            for nm in ("kid", "papa", "gus"): sc.A[nm].update(arm=175, arm_l=-175, mouth=0.9, feet=FL - 16 * abs(math.sin(q * 9)))
            G.update(stretch=math.sin(math.pi * clamp(q / 1.7)))
            for j in range(3):
                if q > j * 0.22: sc.word("UP!", 560 + j * 400, 330 - j * 50, 120 if st < 5 else 150, GUC, q - j * 0.22)
    if 9.8 < u < 12.2:
        for nm in ("kid", "papa", "gus"): sc.A[nm].update(tilt=12 * math.sin(u * 14), arm=120 + 40 * math.sin(u * 14), arm_l=-120 + 40 * math.sin(u * 14), laugh=True)
        G.update(wig=5.0, stretch=0.3); sc.word("WIGGLE!", W / 2, 300, 120, PURP, u - 9.8)
    if 12.6 < u < 14.8:
        for k, nm in enumerate(("kid", "papa", "gus")): sc.A[nm].update(feet=FL - abs(math.sin((u - 12.6) * 5.7 + k * 0.3)) * 120, arm=160, arm_l=-160, laugh=True)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin((u - 12.6) * 5.7)) * 160)
        sc.word("JUMP!", W / 2, 300, 120, GREEN, u - 12.6)
    if 15.2 < u < 17.6:
        for nm in ("kid", "papa", "gus"):
            a_ = sc.A[nm]; a_.update(mirror=(int(u * 5) % 2 == 0) == (nm != "gus"), arm=150, arm_l=-150, laugh=True)
        sc.A["frog"].update(rot=u * 400 % 360); sc.word("SPIN!", W / 2, 300, 120, RED, u - 15.2)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "GIRAFFE STRETCH!", u + 0.3, GUC, y=300))
    if u > 3.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Do it with us!", u - 3.0, 1000, size=56, t_left=18 - u))

# ---------------- Froggy hides in the tree ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; G = sc.A["gus"]
    gx, st = reach(FROG_SPOT[0] + 20, FROG_SPOT[1], t, 0.85, 0.6, 0.3)
    if u < 2.4:
        q = clamp((u - 0.8) / 1.0); F.update(x=FX + (FROG_SPOT[0] - FX) * q, feet=FL + 5 + (FROG_SPOT[1] + 30 - FL - 5) * q - 300 * math.sin(q * math.pi), s=FS - 0.18 * q)
    elif u < 12.4:
        F.update(x=FROG_SPOT[0], feet=FROG_SPOT[1] + 30, s=FS - 0.18, z=0)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, -10), brows=1)
        if 5.0 < u < 8.0: sc.A["papa"].update(look=(-40 if int(u) % 2 else 40, -10), x=PX + 60 * math.sin(u * 2))
        if 8.4 < u < 10.4: sc.A["kid"].update(arm=170, arm_l=-30, look=(30, -30))
        if 3.0 < u < 10.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy? Can YOU find him?", u - 3.0, 1000, size=56))
        if u > 10.4:
            z = ease(clamp((u - 10.4) / 1.2)); G.update(x=GX + (gx - GX) * z, stretch=st * z, lean=0.6 * z, wig=0.3, look=(-20, -10))
            if u > 11.6: G.update(tongue=ease(clamp((u - 11.6) / 0.6)) * 0.85)
    else:
        q = u - 12.4; G.update(x=gx, stretch=st * (1 - ease(clamp((q - 1.2) / 0.8))), lean=0.6, wig=0.3, tongue=0.85 * (1 - clamp(q / 0.4)), shock=q < 1.2, laugh=q > 2.4)
        hx, hy = gus_top(G, t)
        z = clamp(q / 0.9)
        if q < 1.6: F.update(x=FROG_SPOT[0] + (hx - FROG_SPOT[0]) * z, feet=FROG_SPOT[1] + 30 + (hy + 40 - FROG_SPOT[1] - 30) * z - 260 * math.sin(z * math.pi), s=FS - 0.18 + 0.06 * z, z=6)
        else: F.update(x=hx, feet=hy + 40 - abs(math.sin(q * 5)) * 20, s=FS - 0.12, z=6)
        if q < 1.2: sc.word("RIBBIT!", 1000, 280, 110, GREEN, q)
        if q > 2.0: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u)); sc.A["papa"].update(laugh=True)
        if u > 16.2:
            z2 = ease(clamp((u - 16.2) / 1.4)); G.update(x=gx + (GX - gx) * z2)
            hx, hy = gus_top(G, t); F.update(x=hx, feet=hy + 40)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.3, GREEN, y=300))

def frog_on_gus(sc, t):
    """after the froggy beat Froggy rides on Gus's head until the twist."""
    return TL["froggy"] + 17.6 <= sc.te < TL["try3"]

# ---------------- TRY 3: shake -> apple rain ----------------
BONK_IDX = (1, 4, 9, 7)
BONKS = (7.0, 7.4, 7.8, 8.2)
SHX = 1150
def mid_fall(i, u):
    """MID apple i during try 3 (u >= RAIN_U). returns (x, y, rolling)."""
    x0, y0, c = MID[i]
    if i in BONK_IDX:
        k = BONK_IDX.index(i); tb = BONKS[k]; t0 = tb - 0.45; hx, hy = SHX + 10, B.head_y(PS, FL) - 230 * PS + 10
        if u < t0: return x0, y0
        if u < tb: q = (u - t0) / 0.45; return x0 + (hx - x0) * q, y0 + (hy - y0) * q * q
        q = u - tb; sgn = -1 if k % 2 else 1
        if k == 3:   # the last one stays on Papa's head
            return (hx, hy - 10 - 120 * math.sin(math.pi * clamp(q / 0.5))) if u < 13.6 else roll(hx + 60, u)
        x = hx + sgn * 380 * min(q, 0.9); y = hy - 260 * q + 900 * q * q
        if y >= FL - 24: x = hx + sgn * 380 * 0.9 if q > 0.9 else x; y = FL - 24
        return (x, y) if u < 13.6 else roll(x, u)
    t0 = RAIN_U + 0.12 * i
    if u < t0: return x0, y0
    q = u - t0; y = y0 + 900 * q * q
    if y >= FL - 24: y = FL - 24 - 40 * abs(math.sin(q * 6)) * math.exp(-q * 3)
    return (x0, y) if u < 13.6 else roll(x0, u)
def roll(x, u): return (x + 380 * (u - 13.6) ** 2, FL - 24)

@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    if not sc.hook: badge_ui(sc, 3, "SHAKE!")
    if u < 2.0: P.update(x=PX + (SHX - PX) * ease(clamp((u - 0.6) / 1.4)), feet=hop(u, 9, 8) if u > 0.6 else FL)
    elif u < RAIN_U + 0.4:
        k = clamp((u - 2.0) / 3.5); P.update(x=SHX + 10 * k * math.sin(t * 35), arm=100, arm_l=-100, mouth=0.8, tilt=5 * k * math.sin(t * 35))
        sc.tree_dx = 22 * k * math.sin(t * 35)
        sc.over.append(lambda img, d: leaves(d, 950, 1550, 150, u - 2.0, 14))
        if not sc.hook:
            for j, st in enumerate((3.2, 4.4, 5.6)):
                if st < u < st + 1.0: sc.word("SHAKE!", (700, 1500, 1000)[j], (260, 320, 220)[j], 110 + 20 * j, (ORANGE, PURP, RED)[j], u - st)
    else:
        P.update(x=SHX)
        if u < 9.6: P.update(arm=160, arm_l=-160, brows=1, mouth=0.9, tilt=6 * math.sin(u * 12))
        elif u < 13.6: P.update(arm=60, arm_l=-60, tilt=8 * math.sin(u * 3), look=(-10, 0))
        else:
            z = ease(clamp((u - 13.8) / 3.0)); P.update(x=SHX + 520 * z, arm=170, arm_l=-60, feet=hop(u, 9, 14), look=(40, 0), brows=1)
    if u > RAIN_U - 0.2:
        def rain(front):
            def f(img, d):
                for i in range(len(MID)):
                    hit = i in BONK_IDX and u > BONKS[BONK_IDX.index(i)] - 0.25
                    if hit == front:
                        x, y = mid_fall(i, u); apple(d, x, y, 30, MID[i][2], rot=u * 3 * (i % 2))
            return f
        sc.under.append(rain(False)); sc.over.append(rain(True))
        for k, tb in enumerate(BONKS):
            if tb < u < tb + 0.7:
                if not sc.hook: sc.word("BONK!", SHX + (-200 if k % 2 else 200), 260 - 30 * k, 110 + 10 * k, (RED, ORANGE, PURP, BLUE)[k], u - tb)
                sc.shake = max(sc.shake, 10 * (1 - (u - tb) / 0.7))
        if 8.4 < u < 13.4:
            hx, hy = papa_top(P); sc.over.append(lambda img, d: ST.dizzy(d, hx, hy - 30, t, 150, 5))
    if 10.0 < u < 13.4: sc.A["kid"].update(x=BX + (SHX - 330 - BX) * ease(clamp((u - 10.0) / 1.2)), feet=hop(u, 9, 10) if u < 11.2 else FL, brows=1, arm=60, arm_l=-60)
    if u > 13.4: sc.A["kid"].update(x=SHX - 330, arm=170, arm_l=-60, look=(40, 0), brows=1)
    if u > 16.6: sc.ui.append(lambda img, d: ST.caption(d, W, "The apples rolled away!", u - 16.6, 1000, size=56, t_left=20 - u))

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; P.update(x=1000)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: picker pole -> balloon ----------------
POP_U = 8.0
POLEX = 1100
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    if not sc.hook: badge_ui(sc, 4, "APPLE PICKER!")
    if u < POP_U:
        P.update(x=PX + (POLEX - PX) * ease(clamp((u - 0.8) / 1.8)), arm=165, arm_l=-150, mirror=False, look=(20, -30), feet=hop(u, 9, 8) if 0.8 < u < 2.6 else FL)
        hx, hy = hand(P); k = clamp((u - 4.6) / 3.0)
        tx = BAL[0] - 90 + 60 * k + 40 * math.sin(u * 5) * (1 - k); ty = BAL[1] + 120 - 60 * k + 30 * math.cos(u * 4) * (1 - k)
        sc.over.append(lambda img, d: pole(d, hx, hy, tx, ty))
        if 3.6 < u < 6.0: sc.ui.append(lambda img, d: S.ring(d, BAL[0], BAL[1], 90 + 6 * math.sin(u * 8), RED, 10))
        if u > 4.6: P.update(tilt=-6 + 3 * math.sin(u * 6), arm=175)
    else:
        q = u - POP_U
        if q < 1.2:
            sc.over.append(lambda img, d: K.confetti(d, BAL[0], BAL[1], q, 40, seed=9))
            if q < 0.5:
                sc.over.append(lambda img, d: S.burst_ring(d, BAL[0], BAL[1], q) if hasattr(S, "burst_ring") else B.star(d, BAL[0], BAL[1], 120 * (1 - q * 2) + 10, YEL))
            sc.word("POP!", BAL[0] - 100, 330, 160, RED, q); sc.shake = 14 * (1 - q / 1.2)
        z = clamp(q / 0.9)
        if q < 5.8:
            P.update(x=POLEX - 100 * z, rot=80 * ease(z), cy=FL - 330 + 200 * ease(z), arm=175, arm_l=-175, mouth=0.9 if q < 2 else None, brows=1)
            if P.get("mouth") is None: P.pop("mouth", None)
            if q < 1.2:
                hx, hy = POLEX + 100 - 600 * q, 500 - 500 * q + 700 * q * q
                sc.over.append(lambda img, d: pole(d, hx, hy, hx + 400 * math.cos(q * 6), hy - 400 * math.sin(q * 6)))
            if 0.9 < q < 1.6: sc.word("THUD!", POLEX - 100, 860, 80, ORANGE, q - 0.9)
        else:
            z2 = ease(clamp((q - 5.8) / 0.6)); P.update(x=POLEX - 100, rot=80 * (1 - z2), cy=FL - 130 - 200 * z2, laugh=True, arm=150, arm_l=-150)
            if z2 >= 1: P.pop("rot", None); P.pop("cy", None)
        if q > 2.0: sc.A["kid"].update(arm=160, arm_l=-160, laugh=q > 3.4, feet=hop(u) if q > 3.4 else FL)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    P = sc.A["papa"]; P.update(x=BASKX - 200, arm=10, arm_l=-10, look=(20, 30), tilt=-4)
    sc.A["kid"].update(arm=10, arm_l=-10, look=(10, 30))
    sc.A["gus"].update(look=(-10, 30), stretch=0.0)
    sc.ui.append(lambda img, d: goal_bar(d, 0, u - 0.4))
    sc.veil = 0.0

# ---------------- lesson: Gus picks gently ----------------
DEMO = (1480, 430, "r")
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); G = sc.A["gus"]; Kd = sc.A["kid"]; P = sc.A["papa"]
    gx, st = reach(DEMO[0], DEMO[1], t, 0.85, 0.6, 0.3)
    if u < 2.6:
        G.update(stretch=math.sin(math.pi * clamp((u - 1.0) / 1.4)), arm=150, laugh=u < 1.0)
        if 1.0 < u < 2.6: sc.word("UP, UP, UP!", 1300, 200, 100, GUC, u - 1.0)
    elif u < 6.8:
        z = ease(clamp((u - 3.6) / 1.4)); G.update(x=GX + (gx - GX) * z, stretch=st * z, lean=0.6 * z, wig=0.3, look=(-20, -10))
    elif u < 9.0:
        G.update(x=gx, stretch=st, lean=0.6, wig=0.3, look=(-20, -10))
        G.update(tongue=0.85 * (ease(clamp((u - 6.8) / 0.5)) if u < 7.4 else 1 - ease(clamp((u - 7.6) / 0.8))))
    else:
        z = ease(clamp((u - 9.0) / 1.0)); G.update(x=gx, stretch=st * (1 - z), lean=0.6 * (1 - z), wig=0.3, look=(-20, 10))
    # the demo apple: on the tree -> on the tongue -> mouth -> drops to Barsy
    kx = gx - 330
    if u > 8.0: Kd.update(x=BX + (kx - BX) * ease(clamp((u - 8.0) / 1.6)), feet=hop(u, 9, 10) if u < 9.6 else FL, arm=150 if u > 9.6 else 40)
    def demo(img, d):
        if u < 7.4: apple(d, DEMO[0], DEMO[1], 30, "r"); return
        if u < 9.0:
            tx, ty = gus_tip(G, t, G.get("tongue", 0.0)); apple(d, tx, ty, 30, "r"); return
        hx_, hy_ = hand(Kd)
        if u < 10.4:
            tx, ty = gus_tip(G, t, 0.0); q = clamp((u - 9.6) / 0.8); apple(d, tx + (hx_ - tx) * q, ty + (hy_ - 30 - ty) * q - 120 * math.sin(math.pi * q), 30, "r"); return
        apple(d, hx_, hy_ - 30, 32, "r", bite=u > 12.4)
    sc.over.append(demo)
    if u > 12.4: Kd.update(laugh=u < 14.0, mouth=0.8 if 12.4 < u < 12.9 else None, look=(0, 10))
    if Kd.get("mouth") is None: Kd.pop("mouth", None)
    if 12.4 < u < 13.6: sc.word("CRUNCH!", kx, 280, 110, RED, u - 12.4)
    if u > 15.0:
        z = ease(clamp((u - 15.0) / 1.2)); P.update(x=PX + 140 * z, arm=95, arm_l=-95, mirror=True)
        sc.carry = True
    if u > 17.8:
        for nm in ("kid", "gus"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        sc.word("TEAMWORK!", W / 2, 300, 130, GREEN, u - 17.8)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "GUS CAN HELP!", u + 0.3, GUC, y=300))

def carried_basket(P):
    hx, hy = hand(P); hx2, hy2 = hand(P, True); return (hx + hx2) / 2, (hy + hy2) / 2 + 70

# ---------------- song 2: Gus picks, Papa catches ----------------
def pick_state(te, t):
    """(gx, stretch, tongue, Papa x, falling apple) for song 2."""
    tgt = []
    for (st, i) in PICKS:
        ax, ay, c = TOP[i]; gx, s_ = reach(ax, ay, t, 0.85, 0.6, 0.3); tgt.append((st, i, gx, s_, ax, ay, c))
    prev = (GX, 0.0, GX - 231); cur = None
    for k, (st, i, gx, s_, ax, ay, c) in enumerate(tgt):
        if te < st - 0.3: break
        cur = (k, st, i, gx, s_, ax, ay, c)
        if k > 0: prev = (tgt[k - 1][2], tgt[k - 1][3], tgt[k - 1][4])
    if cur is None: return GX, 0.0, 0.0, PX + 140, None
    k, st, i, gx, s_, ax, ay, c = cur
    q = clamp((te - st + 0.3) / 0.6); z = ease(q)
    gxx = prev[0] + (gx - prev[0]) * z; sst = prev[1] + (s_ - prev[1]) * z; pxx = prev[2] + (ax - prev[2]) * z
    if k == 0: pxx = PX + 140 + (ax - PX - 140) * z
    ph = te - st
    tong = 0.85 * (ease(clamp((ph - 0.25) / 0.3)) if ph < 0.6 else 1 - ease(clamp((ph - 0.6) / 0.3)))
    fall = None
    if 0.55 <= ph < PICK_DUR + 0.35: fall = (ax, ay, c, clamp((ph - 0.55) / (PICK_DUR + 0.35 - 0.55)))
    if k == len(tgt) - 1 and ph > PICK_DUR + 0.6:
        z2 = ease(clamp((ph - PICK_DUR - 0.6) / 1.2)); gxx += (GX - gxx) * z2; sst *= (1 - z2); pxx += (PX + 140 - pxx) * z2
    return gxx, sst, tong, pxx, fall

@v
def V_song2(sc):
    t, te = sc.t, sc.te; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    G = sc.A["gus"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    gx, st, tong, pxx, fall = pick_state(te, t)
    G.update(x=gx, stretch=st, tongue=tong, lean=0.6 if st > 0.05 else 0.0, wig=0.3, look=(-20, -10), arm=120 + 30 * sw, arm_l=-60)
    P.update(x=pxx, arm=95, arm_l=-95, mirror=True, look=(30, -30), feet=FL - 10 * abs(math.sin(ph * math.pi)))
    sc.carry = True
    if fall is not None:
        ax, ay, c, q = fall; bx, by = carried_basket(P); by -= 60
        x = ax + (bx - ax) * q; y = ay + (by - ay) * q * q
        if q < 1: sc.over.append(lambda img, d: apple(d, x, y, 30, c))
    Kd.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 26, tilt=6 * sw)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    n = basket_n(te)
    sc.ui.append(lambda img, d: goal_bar(d, n, 1.0, 60, glow=1.0 if n >= 10 else 0.0))
    for x_ in LANDS:
        if x_ + 0.35 <= te < x_ + 1.0: sc.word(str(LANDS.index(x_) + 1), carried_basket(P)[0], 380, 110, ORANGE, te - x_ - 0.35)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT WITH US!", sc.u + 0.5, RED, y=300))

# ---------------- twist: the wagon rolls away ----------------
WAGX = 760
def wagon_papa(sc, x, base, rot, t, n=10, frog=True, papa_kw=None, bounce=0.0):
    """Papa standing in the wagon (legs hidden by the box), basket behind him, Froggy on the basket."""
    top = base - 46 - 110
    kw = dict(arm=160, arm_l=-160, mirror=True, look=(40, -10)); kw.update(papa_kw or {})
    sc.actor("papa", "papa", x + 60, top + 150 - bounce, PS, z=1, **kw)
    def wg(img, d): wagon(d, x, base - bounce * 0.5, 1.0, rot, n, True, True)
    sc.over.append(wg)
    if frog: sc.actor("frog", "frog", x - 90, top - 70 - bounce - abs(math.sin(t * 7)) * 20, 0.34, z=7, noshadow=True)

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: goal_bar(d, 10, u + 1.0, 60, 1.0))
    if u < 3.0:
        sc.carry = True; P.update(x=PX + 140 + (WAGX + 60 - PX - 140) * ease(clamp((u - 0.4) / 2.0)), arm=95, arm_l=-95, laugh=u < 1.6)
        sc.under.append(lambda img, d: wagon(d, WAGX, FL, 1.0, 0.0, 0))
        return
    if u < 4.6:
        sc.under.append(lambda img, d: wagon(d, WAGX, FL, 1.0, 0.0, 10))
        P.update(x=WAGX + 200, arm=40, arm_l=-40, look=(-20, 10))
        if u > 3.4: P.update(arm=150, arm_l=-60, laugh=True)
        return
    x = WAGX
    if u > 5.0: q = u - 5.0; x = WAGX + 20 * q * q + (250 * (q - 2.0) ** 2 if q > 2.0 else 0)
    del sc.A["papa"]; del sc.A["frog"]
    wagon_papa(sc, x, FL, x / 46, t, 10, frog=u > 5.0, papa_kw=dict(laugh=u < 6.6, arm=150 if u < 6.6 else 170, mouth=0.9 if u > 6.8 else None, brows=u > 6.8),
               bounce=6 * abs(math.sin(u * 9)) if u > 5.4 else 0.0)
    if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
    if u < 5.0:
        q = clamp((u - 4.6) / 0.4); sc.A["papa"].update(feet=FL - 150 * (1 - q) + (FL - 46 - 110 + 150 - FL) * q - 150 * math.sin(math.pi * q))
    for nm in ("kid",): sc.A[nm].update(look=(40, -10), brows=1, arm=170 if u > 9.4 else 40, arm_l=-170 if u > 9.4 else -30)
    G = sc.A["gus"]; Kd = sc.A["kid"]
    if u > 12.6: G.update(x=GX - 400 * ease(clamp((u - 12.6) / 1.0)), mirror=False, look=(20, 0))
    if u > 13.6:
        z = clamp((u - 13.6) / 0.8); gx_ = G["x"]; tx_ = gx_ - 110
        Kd.update(x=BX + (tx_ - BX) * ease(z), feet=FL + (GBACK - FL) * z - 300 * math.sin(z * math.pi), s=KS - 0.1 * z, z=3 if z < 0.7 else 1, arm=160, arm_l=-160, noshadow=z > 0.5)
    if u > 15.0:
        z = clamp((u - 15.0) / 2.4); G.update(x=G["x"] + 1400 * z * z, run=1.0); Kd.update(x=G["x"] - 110)
        sc.A["star"].update(x=640 + 1500 * z * z)

GBACK = FL - 230                  # Barsy's feet when riding on Gus's back

# ---------------- chase ----------------
WX = 1330                          # wagon screen x in the chase
PUMP_U, HAY_U, MUD_U, CROW_U = 6.0, 14.0, 20.0, 26.0
CATCHES = (31.0, 33.6, 36.2)
def world_x(u_event): return WX + SPEED * u_event
def gus_runner(sc, x, u, t, **kw):
    g = dict(z=2, mirror=False, run=1.0, arm=60, arm_l=-60, look=(20, -6), wig=0.6); g.update(kw)
    sc.actor("gus", "gus", x, FL - abs(math.sin(u * 8)) * 6, GS, **g)
    sc.actor("kid", "kid", x - 110, GBACK - abs(math.sin(u * 8)) * 10, KS - 0.1, z=1, mirror=True, arm=150, arm_l=-150, look=(30, -20), noshadow=True)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED; sc.tree = False
    bounce = 10 * abs(math.sin(u * 9))
    if PUMP_U < u < PUMP_U + 0.9: bounce += 160 * math.sin(math.pi * (u - PUMP_U) / 0.9)
    pk = dict(arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), mouth=0.9 if u < 4 else None, brows=1)
    wagon_papa(sc, WX, FL, sc.scroll / 46, t, 10, frog=True, papa_kw=pk, bounce=bounce)
    if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
    P = sc.A["papa"]
    # world props
    for k, (ue, fn) in enumerate(((PUMP_U, lambda d, x: [pumpkin(d, x + j * 150, FL + 30, 55) for j in (-1, 1)]), (HAY_U, None), (MUD_U, lambda d, x: mud(d, x)), (CROW_U, None))):
        x = world_x(ue) - sc.scroll
        if fn is not None and -500 < x < W + 500: sc.back.append(lambda img, d, x=x, fn=fn: fn(d, x))
    xh = world_x(HAY_U) - sc.scroll
    if u < HAY_U and xh < W + 300: sc.back.append(lambda img, d: hay_bale(d, xh, FL + 20))
    xc = world_x(CROW_U) - sc.scroll + 200
    if -400 < xc < W + 400: sc.back.append(lambda img, d: scarecrow(d, xc, 900, hat=u < CROW_U + 0.6))
    gx = 600 + 50 * math.sin(u * 0.6) + (200 if u > 44 else 0) * clamp((u - 44) / 3)
    gkw = {}
    for st in CATCHES:
        if st - 0.6 < u < st + 1.4:
            q = u - st; gkw = dict(stretch=0.35, lean=0.8, tongue=ease(clamp((q + 0.5) / 0.4)) * (1 - ease(clamp((q - 0.3) / 0.4))), look=(30, -10))
    gus_runner(sc, gx, u, t, **gkw)
    sc.actor("star", "star", gx - 260 + 30 * math.sin(u * 2), 330 + 30 * math.sin(u * 3), 50, z=4, rot=u * 2)
    hx, hy = papa_top(P)
    # Papa's head gear: pumpkin -> hay -> mud -> straw hat
    if PUMP_U < u < PUMP_U + 1.4:
        q = (u - PUMP_U) / 1.4; px_, py_ = WX + 150 - 50 * q, FL - 60 - 500 * math.sin(math.pi * q) + (hy + 30 - FL + 60) * q
        sc.over.append(lambda img, d: pumpkin(d, px_, py_ + 60, 55, u * 4))
        sc.word("BOING!", WX + 100, 230, 120, GREEN, u - PUMP_U)
    if PUMP_U + 1.4 <= u < HAY_U + 0.2: sc.over.append(lambda img, d: pumpkin(d, hx, hy + 70, 62, 0.3 * math.sin(u * 9)))
    if HAY_U <= u < HAY_U + 1.4:
        sc.over.append(lambda img, d: hay_burst(d, WX, FL - 200, u - HAY_U, 30, 7)); sc.word("CRASH!", WX, 260, 130, ORANGE, u - HAY_U); sc.shake = 10 * (1 - (u - HAY_U) / 1.4)
        q = u - HAY_U; sc.over.append(lambda img, d: pumpkin(d, hx - 300 * q, hy + 70 - 400 * q + 900 * q * q, 62, q * 6))
    if HAY_U <= u: sc.hayhair = u < CROW_U + 1.3
    if MUD_U < u < MUD_U + 1.6:
        q = u - MUD_U; sc.over.append(lambda img, d: drops(d, WX, FL - 20, q % 1.0, 14)); sc.word("SPLASH!", WX + 120, 300, 120, (140, 90, 50), q)
    if u > MUD_U + 0.3: sc.mudface = True
    if CROW_U + 0.6 < u < CROW_U + 1.3:
        q = (u - CROW_U - 0.6) / 0.7; sx_, sy_ = xc, 410
        sc.over.append(lambda img, d: straw_hat(d, sx_ + (hx - sx_) * q, sy_ + (hy + 10 - sy_) * q - 200 * math.sin(math.pi * q), 0.8))
    if u >= CROW_U + 1.3: sc.strawhat = True
    for k, st in enumerate(CATCHES):     # an apple jumps out of the basket, Gus catches it and flicks it back
        if st - 1.0 < u < st + 1.6:
            q = u - st + 1.0; G = sc.A["gus"]
            if q < 1.0: ax_, ay_ = WX - 80 + (0 - 0) - 900 * q * 0.9, FL - 300 - 500 * math.sin(math.pi * q * 0.6)
            if q < 1.0:
                tx, ty = gus_tip(G, t, max(0.05, G.get("tongue", 0.0))); z = clamp(q / 1.0)
                ax_ = WX - 80 + (tx - WX + 80) * z; ay_ = FL - 300 + (ty - FL + 300) * z - 300 * math.sin(math.pi * z)
            elif q < 1.3: ax_, ay_ = gus_tip(G, t, max(0.05, G.get("tongue", 0.0)))
            else:
                z = clamp((q - 1.3) / 0.3); tx, ty = gus_tip(G, t, max(0.05, G.get("tongue", 0.0)))
                ax_ = tx + (WX - 80 - tx) * z; ay_ = ty + (FL - 300 - ty) * z - 250 * math.sin(math.pi * z)
            c = "rgy"[k]
            if q < 1.6: sc.over.append(lambda img, d, ax_=ax_, ay_=ay_, c=c: apple(d, ax_, ay_, 30, c, rot=q * 5))
            if 1.0 < q < 1.8: sc.word("GOT IT!", gx + 200, 280, 90, GUC, q - 1.0)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 600, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "STOP THAT WAGON!", u + 0.3, RED, y=300))
    if u > 44.0: sc.ui.append(lambda img, d: ST.caption(d, W, "To the pond!", u - 44.0, 1000, size=60))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.tree = False
    wagon_papa(sc, WX, FL, sc.scroll / 46, t, 10, True, dict(arm=170, arm_l=-170, brows=1), 10 * abs(math.sin(u * 9)))
    sc.strawhat = True; sc.mudface = True
    gus_runner(sc, 800, u, t)
    sc.veil = 0.55
    sc_img = []
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1:
            L = S.gus_layer(0.22 * s, t, stretch=1.0, laugh=True); bb = L.getbbox(); L = L.crop((0, bb[1], L.width, L.height))
            sc_img[0].paste(L, (int(cx - L.width / 2), int(cy + 150 * s - L.height)), L)
        else: K.frog(sc_img[0], cx, cy + 110 * s, 0.4 * s)
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who will STOP the wagon?", 96, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Gus's long neck"), ("C", "Froggy")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Gus stops the wagon at the pond, Papa SPLASH ----------------
STOP_U = 3.4
SPL_U = 5.0
STOPX = POND_X - 260
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "pond"; sc.tree = False
    if u < STOP_U: x = -300 + (STOPX + 300) * (u / STOP_U) ** 0.8
    else: x = STOPX - 30 * math.exp(-(u - STOP_U) * 5) * math.cos((u - STOP_U) * 20) + 0
    inw = u < STOP_U + 0.2
    pkw = dict(arm=170, arm_l=-170, brows=1, mouth=0.9)
    wagon_papa(sc, x, FL, x / 46, t, 10, frog=u < STOP_U + 0.2, papa_kw=pkw, bounce=8 * abs(math.sin(u * 9)) if u < STOP_U else 0.0)
    P = sc.A["papa"]
    sc.strawhat = u < STOP_U + 0.2; sc.mudface = u < SPL_U
    gxr = x - 700 + 260 * ease(clamp((u - 1.4) / 2.0)) if u < STOP_U else STOPX - 440
    gkw = dict(stretch=0.25 * ease(clamp((u - 2.0) / 1.0)), lean=1.0 * ease(clamp((u - 2.0) / 1.0)), tongue=ease(clamp((u - 2.4) / 0.8)))
    if u > STOP_U + 2.0: gkw = dict(stretch=0.25 * (1 - ease(clamp((u - STOP_U - 2.0) / 1.0))), lean=1.0, tongue=1 - ease(clamp((u - STOP_U - 2.0) / 0.6)))
    G = sc.actor("gus", "gus", gxr, FL, GS, z=2, mirror=False, run=1.0 if u < STOP_U else 0.0, arm=60 if u < STOP_U else 150, arm_l=-60, look=(30, 0), wig=0.3, laugh=u > SPL_U + 1, **gkw)
    ky = GBACK if u < 6.0 else FL
    kx = gxr - 110 if u < 6.0 else gxr - 110 - 200 * ease(clamp((u - 6.0) / 0.8))
    sc.actor("kid", "kid", kx, ky if u < 6.0 else FL - 200 * math.sin(math.pi * clamp((u - 6.0) / 0.8)), KS - 0.1 if u < 6.0 else KS, z=1 if u < 6.3 else 3, mirror=True, arm=160, arm_l=-160, laugh=u > SPL_U + 0.8, noshadow=u < 6.0)
    sc.actor("star", "star", 900 + 200 * math.sin(t * 0.8), 300, 55, z=4, rot=t)
    if STOP_U <= u:
        del sc.A["papa"]
        if u < SPL_U:     # Papa flies out into the pond
            q = (u - STOP_U) / (SPL_U - STOP_U); sx_, sy_ = x + 60, FL - 160
            sc.actor("papa", "papa", sx_ + (POND_X + 380 - sx_) * q, FL, PS, z=5, rot=-300 * q, cy=sy_ - 300 + (FL - 120 - sy_ + 300) * q - 380 * math.sin(math.pi * q), arm=175, arm_l=-175, mouth=1.0, brows=1, mirror=True)
            if q < 0.6: sc.word("WHOA!", 1500, 200, 120, RED, q)
        else:
            q = u - SPL_U
            sc.actor("papa", "papa", POND_X + 380, FL + 150 - 40 * ease(clamp((q - 1.0) / 0.6)), PS, z=5, mirror=True, arm=150 if q > 2.0 else 60, arm_l=-150 if q > 2.0 else -60,
                     laugh=q > 8.0, brows=q < 2.0, look=(-10, -10), mouth=0.9 if q < 1.0 else None)
            if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
            sc.pondfront = True; sc.lily = q > 0.4
            if q < 1.4: sc.word("SPLASH!", POND_X + 380, 300, 150, BLUE, q); sc.over.append(lambda img, d: drops(d, POND_X + 380, FL - 30, q * 0.8, 18, (120, 200, 255)))
        if u > STOP_U + 0.2:     # froggy hops onto Papa in the pond
            q = clamp((u - SPL_U - 6.0) / 1.0)
            fx0, fy0 = x - 90, FL - 220
            hx, hy = POND_X + 380, B.head_y(PS, FL + 110) - 230 * PS + 10
            if u < SPL_U + 6.0: sc.actor("frog", "frog", x - 90 - 250 * clamp((u - STOP_U) / 0.6), FL + 5 - 200 * math.sin(math.pi * clamp((u - STOP_U) / 0.6)) if u < STOP_U + 0.6 else FL + 5 - abs(math.sin(u * 4)) * 40, 0.45, z=6)
            else: sc.actor("frog", "frog", (x - 340) + (hx - x + 340) * q, FL + 5 + (hy - FL - 5) * q - 300 * math.sin(math.pi * q), 0.4, z=7, noshadow=True)
        # apples hop out of the basket and fall back in
        if STOP_U < u < STOP_U + 2.4:
            def aps(img, d):
                for k in range(10):
                    q = clamp((u - STOP_U - 0.1 * k) / 1.2)
                    if q <= 0 or q >= 1: continue
                    ax_ = STOPX - 60 + (k - 4.5) * 18 + 120 * math.sin(math.pi * q) * (1 if k % 2 else -1); ay_ = FL - 230 - 420 * math.sin(math.pi * q)
                    apple(d, ax_, ay_, 28, TOP[k][2], rot=q * 6)
            sc.over.append(aps)
    if u < STOP_U + 0.6 and u > 2.6: sc.word("GOT IT!", 360, 200, 110, GUC, u - 2.6)
    if 8.0 < u < 11.4: sc.ui.append(lambda img, d: ST.caption(d, W, "It's B: Gus's long neck! Did YOU get it right?", u - 8.0, 1000, size=56, t_left=11.4 - u))
    if u > 18.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Back to the orchard!", u - 18.0, 1000, size=60))

# ---------------- sort the apples by color ----------------
SORTB = {"r": 700, "y": 960, "g": 1220}
SORT_ORDER = [0, 1, 3, 6, 7, 9, 2, 8, 4, 5]
SORTS = [1.0 + 0.5 * k for k in range(6)] + [4.6, 5.1] + [11.6, 12.1]
BIGB = (1500, FL)
@v
def V_sort(sc):
    u, t = sc.u, sc.t; cast(sc); sc.blanket = True
    sc.A["papa"].update(x=1660); sc.A["gus"].update(x=1820); sc.A["frog"].update(x=420)
    def f(img, d):
        landed = {"r": 0, "g": 0, "y": 0}; flying = []
        for k, i in enumerate(SORT_ORDER):
            c = TOP[i][2]; st = SORTS[k]
            if u >= st + 0.6: landed[c] += 1
            elif u >= st: flying.append((i, c, (u - st) / 0.6))
        n_left = 10 - sum(landed.values()) - len(flying)
        basket(d, BIGB[0], BIGB[1] - 20, n_left, 1.0, [TOP[i][2] for i in SORT_ORDER[::-1]])
        for c, x in SORTB.items():
            d.ellipse([x - 120, FL + 0, x + 120, FL + 40], fill=ACOL[c], outline=OUTL, width=4)
            basket(d, x, FL + 10, landed[c], 0.8, [c] * 10)
        for (i, c, q) in flying:
            x0, y0 = BIGB[0], BIGB[1] - 160; x1, y1 = SORTB[c], FL - 110
            apple(d, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 300 * math.sin(math.pi * q), 30, c, rot=q * 6)
        if 7.6 < u < 11.6:
            apple(d, BIGB[0], BIGB[1] - 330 - 10 * math.sin(t * 6), 50, "g")
            B.big_text(d, (W / 2, 110), "Where does GREEN go?", 90, GREEN, pop(u - 7.6, 0.3))
            if u > 8.6: B.big_text(d, (BIGB[0] - 220, BIGB[1] - 330), str(3 - min(2, int(u - 8.6))), 120, ORANGE, pop((u - 8.6) % 1, 0.25))
    sc.under.append(f)
    if u > 11.6: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "SORT BY COLOR!", u + 0.3, PURP, y=300))

# ---------------- apple pie + the biggest apple ----------------
PIEX, PIEY = 880, 960
@v
def V_pie(sc):
    u, t = sc.u, sc.t; cast(sc); sc.blanket = True; P = sc.A["papa"]; G = sc.A["gus"]; Kd = sc.A["kid"]
    if u < 2.2:
        P.update(x=1500 - 520 * ease(clamp(u / 2.0)), arm=170, arm_l=-170, feet=hop(u, 9, 8), mirror=True)
        hx, hy = papa_top(P); sc.over.append(lambda img, d: pie(d, hx, hy - 50, 120, 1.0, t))
    else:
        P.update(x=1100, laugh=u < 4.0)
        sc.under.append(lambda img, d: pie(d, PIEX, PIEY, 150, 1.0, t, cut=u > 14.0))
    Kd.update(x=600)
    if 4.4 < u < 6.4: Kd.update(look=(30, 20), laugh=True)
    gx, st = reach(HERO[0], HERO[1] + 50, t, 0.85, 0.6, 0.3)
    if 7.4 < u < 13.4:
        z = ease(clamp((u - 7.8) / 1.0)) * (1 - ease(clamp((u - 12.0) / 1.0)))
        G.update(x=GX + (gx - GX) * ease(clamp((u - 7.8) / 1.0)) if u < 12.0 else gx + (GX - gx) * ease(clamp((u - 12.0) / 1.2)), stretch=st * z, lean=0.6 * z, wig=0.3, look=(-20, -10))
        if 9.4 < u < 10.6:
            G.update(tongue=0.85 * math.sin(math.pi * clamp((u - 9.4) / 1.0)), feet=FL - 50 * math.sin(math.pi * clamp((u - 9.4) / 1.0)))
    sc.hero = u < 9.9
    if u > 9.9:
        def hero(img, d):
            hx_, hy_ = hand(Kd)
            if u < 11.2:
                q = clamp((u - 9.9) / 1.3); x = HERO[0] + (hx_ - HERO[0]) * q; y = HERO[1] + (hy_ - 40 - HERO[1]) * q - 220 * math.sin(math.pi * q)
                apple(d, x, y, 46, "r", rot=q * 6)
            else: apple(d, hx_, hy_ - 40, 46, "r", bite=u > 16.4)
        sc.over.append(hero); Kd.update(arm=150, arm_l=-60)
        if 11.2 < u < 12.6: sc.word("WOW!", 600, 300, 120, RED, u - 11.2)
    if u > 15.2: Kd.update(laugh=True)
    if 16.4 < u < 17.6: sc.word("CRUNCH!", 600, 300, 100, RED, u - 16.4)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.blanket = True; sc.hero = False
    sc.under.append(lambda img, d: pie(d, PIEX, PIEY, 150, 1.0, t, cut=True))
    sc.under.append(lambda img, d: basket(d, 1500, FL - 10, 10))
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", BX + 100), ("papa", PX + 300), ("gus", GX)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm != "gus": a_.update(tilt=8 * sw)
    if L is not None and li in (1, 3, 7):
        q = (t - L["t0"]) / (L["t1"] - L["t0"]); sc.A["gus"].update(stretch=math.sin(math.pi * clamp(q)))
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=220)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "APPLE PARTY!", sc.u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.blanket = True; sc.hero = False
    sc.under.append(lambda img, d: pie(d, PIEX, PIEY, 150, 1.0, t, cut=True))
    for nm in ("papa", "kid", "gus"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Gus will be back! UP, UP, UP!", 80, GUC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["gus"].update(stretch=math.sin(math.pi * (u - 9.0) / 2.0))

# ---------------- frame ----------------
def mud_face(d, P):
    x, y = P["x"], B.head_y(P["s"], P["feet"])
    for (dx, dy, r) in ((-60, 10, 26), (50, -30, 20), (20, 60, 18), (-20, -70, 16), (80, 40, 14)):
        d.ellipse([x + dx - r, y + dy - r * 0.8, x + dx + r, y + dy + r * 0.8], fill=(130, 85, 50))

def lily_pad(d, x, y):
    d.pieslice([x - 80, y - 26, x + 80, y + 26], 30, 330, fill=(70, 170, 80), outline=OUTL, width=4)
    d.ellipse([x + 20, y - 40, x + 50, y - 10], fill=(255, 170, 210), outline=OUTL, width=3)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "orchard"; sc.scroll = 0.0; sc.back = []; sc.veil = 0.0; sc.tree = True; sc.tree_dx = 0.0; sc.bend = 0.0; sc.hero = True
    sc.hayhair = False; sc.basket_front = False; sc.carry = False; sc.mudface = False; sc.strawhat = False; sc.pondfront = False
    sc.lily = False; sc.blanket = False
    V[beat](sc)
    if frog_on_gus(sc, t) and "frog" in sc.A and "gus" in sc.A:
        hx, hy = gus_top(sc.A["gus"], t); sc.A["frog"].update(x=hx, feet=hy + 40 - abs(math.sin(t * 3)) ** 8 * 30, s=FS - 0.12, z=6, noshadow=True)
    if sc.bg == "orchard": img = ORCHARD.copy()
    elif sc.bg == "pond": img = POND.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    if sc.bg == "orchard":
        if sc.tree:
            mid = list(range(len(MID))) if (te < TL["try3"] + RAIN_U - 0.2) else []
            d = tree(img, d, sc.tree_dx, sc.bend, top_left(te), mid, sc.hero and te < TL["pie"] + 9.9, te < TL["try4"] + POP_U)
            if te < TL["lesson"] + 7.4: apple(d, DEMO[0] + sc.tree_dx, DEMO[1], 30, "r")
        bush(d); haystack(d, HAYX, FL - 4)
        if sc.blanket: blanket(d)
        if not sc.carry and te < TL["lesson"] + 15.0: basket(d, BASKX, FL, 0)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not (sc.pondfront and a["kind"] == "papa"): ST.shadow(d, a, FL + 4, (90, 160, 75) if sc.bg != "strip" else (170, 140, 95))
    for a in acts:
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.hayhair: hay_hair_on(img, d, a, t)
            if sc.mudface: mud_face(d, a)
            if sc.strawhat: x, y = papa_top(a); straw_hat(d, x, y + 40, 0.8)
            if sc.carry: bx, by = carried_basket(a); basket(d, bx, by + 60, basket_n(te))
            if sc.pondfront:
                d.ellipse([POND_X + 60, 870, POND_X + 860, 1140], fill=(110, 190, 245))
                for k in range(3): d.arc([a["x"] - 120 - 30 * k, 868 - 8 * k, a["x"] + 120 + 30 * k, 900 + 8 * k], 0, 180, fill=(255, 255, 255), width=4)
                if sc.lily: x, y = papa_top(a); lily_pad(d, x, y + 40)
    if sc.basket_front: basket(d, BASKX, FL, 0)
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
                if who == "papa" and (sc.strawhat or sc.hayhair): hy -= 80
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
            elif t0 <= t < t1 and b == "meet" and beat == "meet" and who == "gus":
                pass
        if beat == "meet" and sc.u < 8.0:     # Gus is not an actor yet: balloon above the tree
            for (t0, t1, who, txt, b) in DLGT:
                if b == "meet" and who == "gus" and t0 <= t < t1:
                    ST.say(d, W, H, GHID - 60, 300, txt, t - t0, who, t1 - t)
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
        img = S.hook_cam(img, t, SHX, 470, 1.5, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "BONK! BONK!", RED)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
def _stick(img, L, x, feet, outline=14, rot=0.0):
    if abs(rot) > 0.1: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((0, bb[1], L.width, L.height))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
def _glow_bg(c0, c1, cx, cy):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 250, 210), (255, 230, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 1100, cy - 900, cx + 1100, cy + 900], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(160))); return img
def _ground(d, y=900):
    d.ellipse([-300, y - 260, 1100, y + 200], fill=(160, 215, 120), outline=OUTL, width=5)
    d.rectangle([0, y, W, H], fill=(120, 200, 95)); d.line([(0, y), (W, y)], fill=OUTL, width=6)
def _crown(img, cx, cy, s=1.0):
    L = CROWN_L.resize((int(900 * s), int(760 * s)), Image.LANCZOS); img.paste(L, (int(cx - 450 * s), int(cy - 380 * s)), L)

def thumb_a(path):
    """(debut) WHO'S THAT?! - Gus pops his long neck out of the apple tree with an apple on his tongue, Papa gets BONKed by apples,
    Barsy laughing, Froggy on Gus's head."""
    img = _glow_bg((150, 215, 255), (230, 248, 255), 1250, 380); d = ImageDraw.Draw(img)
    for (x, y, s_) in [(180, 520, 0.8), (1000, 120, 0.6)]: K.cloud(d, x, y, s_)
    _ground(d, 930); d.polygon([(1260, 930), (1290, 560), (1390, 560), (1430, 930)], fill=(150, 100, 60), outline=OUTL)
    _crown(img, 1200, 420, 1.12); d = ImageDraw.Draw(img)
    for (x, y, c) in ((980, 330, "r"), (1080, 470, "y"), (1180, 300, "g"), (1300, 520, "r"), (1420, 360, "r"), (1010, 560, "r"), (1180, 640, "r")): apple(d, x, y, 40, c)
    GXc, GF, GSc, GST = 1470, 1230, 0.9, 0.45
    gL = S.gus_layer(GSc, 0.4, stretch=GST, laugh=True, arm=150, arm_l=-30, tongue=0.9, lean=0.3, wig=0.0)
    gL = gL.transpose(Image.FLIP_LEFT_RIGHT); _stick(img, gL, GXc, GF, 16); d = ImageDraw.Draw(img)
    gx, gy = S.gus_tongue_tip(GXc, GF, GSc, GST, True, 0.4, 0.0, 0.3, 0.9)
    apple(d, gx - 10, gy, 58, "r")
    hx, hy = S.gus_head_top(GXc, GF, GSc, GST, True, 0.4, 0.0, 0.3)
    S.frog_sticker(img, hx + 10, hy + 70, 0.5, 8); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.8, mirror=False, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(10, -30)), 760, 1180, 14, rot=-6); d = ImageDraw.Draw(img)
    phy = B.head_y(0.8, 1180) - 230 * 0.8
    for (x, y, k) in ((690, phy - 40, 0), (870, phy - 80, 1), (560, phy + 60, 2)):
        apple(d, x, y, 46, "rgy"[k], rot=k); B.star(d, x + 50, y + 60, 24, YEL)
    _stick(img, B.char_layer("kid", 0.55, mirror=True, laugh=True, arm=170, arm_l=-40), 250, 1100, 12, rot=4); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHO'S", "THAT?!"], 400, 30, [150, 175], [(255, 255, 255), (255, 200, 40)])
    B.bubble(d, 1720, 90, "UP, UP!", GUC, 1.15)
    return S.thumb_save(img, path)

def thumb_b(path):
    """APPLE RAIN! - Papa HUGE in the middle bonked by a rain of apples (stars), Gus laughing tall at right, Barsy laughing, Froggy."""
    img = _glow_bg((255, 200, 120), (255, 240, 190), 960, 360); d = ImageDraw.Draw(img)
    _crown(img, 960, 120, 1.5); d = ImageDraw.Draw(img)
    _ground(d, 960)
    _stick(img, B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160), 1000, 1230, 16); d = ImageDraw.Draw(img)
    hx, hy = 1000, B.head_y(1.0, 1230) - 230
    rnd = random.Random(4)
    for k in range(16):
        x, y = rnd.uniform(560, 1500), rnd.uniform(260, 620)
        if abs(x - hx) < 230 and y > hy - 40: continue
        apple(d, x, y, rnd.uniform(34, 50), "rrgy"[k % 4], rot=k)
    for (x, y) in ((hx - 120, hy + 10), (hx + 90, hy - 20)): apple(d, x, y, 52, "r"); B.star(d, x + 40, y - 60, 28, YEL)
    ST.dizzy(d, hx, hy + 30, 0.3, 230, 6)
    gL = S.gus_layer(0.8, 0.3, stretch=0.6, laugh=True, arm=160, arm_l=-160).transpose(Image.FLIP_LEFT_RIGHT); _stick(img, gL, 1680, 1110, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.56, mirror=True, laugh=True, arm=170, arm_l=-170), 280, 1100, 12, rot=6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 520, 1060, 0.55, -8); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["APPLE", "RAIN!"], 360, 30, [150, 175], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1700, 90, "BONK!", RED, 1.25)
    return S.thumb_save(img, path)

def thumb_c(path):
    """RUNAWAY WAGON! - Papa standing in the red wagon, apples flying out, pumpkin on his head, Gus running with Barsy on his back."""
    img = _glow_bg((150, 215, 255), (230, 248, 255), 1150, 420); d = ImageDraw.Draw(img)
    for k, x in enumerate(range(80, W, 260)): small_tree(d, x, 800, 0.9, True, k)
    d.rectangle([0, 800, W, H], fill=(205, 170, 120)); d.line([(0, 800), (W, 800)], fill=OUTL, width=6)
    for k in range(5): d.line([(1550 + 40 * k, 420 + 110 * k), (1760 + 40 * k, 420 + 110 * k)], fill=(255, 255, 255), width=16)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 1260, 940, 14); d = ImageDraw.Draw(img)
    pumpkin(d, 1240, B.head_y(0.8, 940) - 120, 70, 0.3)
    wagon(d, 1180, 1050, 1.5, 0.4, 0)
    for (x, y, c) in ((900, 330, "r"), (1500, 260, "y"), (1600, 560, "g"), (980, 560, "r"), (1420, 440, "r")): apple(d, x, y, 48, c)
    gL = S.gus_layer(0.8, 0.2, run=1.0, mouth=1.0, arm=60, arm_l=-60, stretch=0.3, lean=0.6, tongue=0.7); _stick(img, gL, 430, 1120, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.46, mirror=True, mouth=1.0, arm=170, arm_l=-170), 330, 860, 12, rot=6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 1080, 760, 0.45, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["RUNAWAY", "WAGON!"], 420, 30, [140, 165], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1700, 90, "STOP!", RED, 1.25)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_apple_picking", (W, H))
