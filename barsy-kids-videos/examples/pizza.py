"""Papa's Pizza Party Mix-Up! — 16:9 STORY cartoon, ~8.1 min (2026-12-14, second long video of the day).
ELLIE THE ELEPHANT returns (debuted the same day in bounce.py) and brings Papa a CHEF HAT.
Setting: a warm KITCHEN (fridge, oven with a glass door, window at sunset, jar shelf, red front door at the right, a wooden
table with the pizza), then a scrolling run through town (puddle, curb bump, playground slide) and a park with a pond.
Pizza = one drawing function (dough / sauce / cheese / toppings in normalised coords) seen flat on the table (squashed
ellipse) or as a WHEEL rolling on its edge (front view, toppings rotate). Final toppings = a HAPPY FACE.
Story: "Can we make PIZZA?" -> DING-DONG: Ellie is back with a chef hat -> SONG 1 "Pizza, Pizza" -> ingredient tour ->
recipe card -> TRY 1 the dough spin (faster, faster ... it flies up and lands SPLAT on Papa's face, "Who turned off the
lights?", Ellie's trunk SHLOOPS it off: a hole!) -> TRY 2 the sauce bottle won't squeeze, Papa looks in ... SPLURT! (Ellie
washes his face with her trunk) -> call & response "Say PIZZA! ... SPIN like a pizza!" -> FROGGY hides between the green
peppers -> TRY 3 super-fast grating: a CHEESE SNOW STORM, Papa = cheese snowman -> sub BONK -> TRY 4 tossing the toppings
from far away: ZERO land on the pizza -> sad -> Ellie: step by step! (pat the dough flat, quiz "What goes on NEXT?",
sauce spiral, CHEESE RAIN from her trunk) -> SONG 2 "What Goes on Top?" (toppings plop on line by line = a happy face) ->
BAKE: count down 5..1, DING, the pizza is GIANT -> TWIST: Papa steps on the lost tomato, the giant pizza rolls on its edge
out of the door -> CHASE through town (puddle SPLASH, curb BOING, Froggy runs on top like a wheel, a bird steals an olive,
up the playground slide and FLYING) -> QUIZ "Who will catch the pizza?" -> at the pond Ellie catches it on her trunk and
spins it like a pizza chef -> 8 slices (count) -> SUPER stretchy cheese -> "Pizza, Pizza" party reprise -> subscribe outro.
Hook (first 5 s): the dough lands SPLAT on Papa's face -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
PX, PS = 860, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
EX, ES = 1740, 0.6
TBX, TBY = 1370, 752              # pizza centre on the table
PR = 200                          # pizza radius on the table
SQ = 0.3                          # table perspective squash
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); ELC = (60, 140, 215)
DOUGH = (248, 224, 172); CRUST = (226, 172, 96); SAUCE = (220, 50, 40); CHEESE = (255, 214, 70); CHEESE2 = (255, 236, 140)

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Pi ~zza, pi ~zza, yum, yum, yum!", "G4 C5 G4 C5 E5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Round and round, here we come!", "A4 C5 D5 E5 D5 C5", "1 .5 .5 1 1 4"),
    mel("Spin the dough up in the air,", "E5 F5 G5 E5 F5 G5 A5", ".5 .5 1 .5 .5 1 4"),
    mel("Pi ~zza par ~ty ev ~ery ~where!", "G5 E5 D5 C5 D5 E5 C5", "1 .5 .5 1 .5 .5 4"),
    mel("Pi ~zza, pi ~zza, yum, yum, yum!", "G4 C5 G4 C5 E5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sauce and cheese for ev ~ery ~one!", "A4 C5 D5 E5 D5 C5 C5", "1 .5 .5 1 1 1 3"),
    mel("Toss it high and catch it, too,", "E5 F5 G5 E5 F5 G5 A5", ".5 .5 1 .5 .5 1 4"),
    mel("Pi ~zza, pi ~zza, I love you!", "G5 E5 D5 C5 D5 E5 C5", "1 .5 .5 1 .5 .5 4"),
]
SONG2 = [
    mel("Toot, toot! What goes on top?", "E5 E5 C5 D5 E5 C5", "1 1 .5 .5 1 2"),
    mel("Red to ~ma ~toes, plop, plop, plop!", "C5 D5 E5 F5 G5 G5 G5", ".5 .5 .5 .5 1 1 2"),
    mel("Lit ~tle mush ~rooms, one, two, three!", "A5 G5 F5 E5 F5 G5 C5", ".5 .5 .5 .5 1 1 2"),
    mel("Green pep ~pers for you and me!", "G5 E5 D5 E5 D5 C5 C5", ".5 .5 .5 .5 1 1 2"),
    mel("Toot, toot! What goes on top?", "E5 E5 C5 D5 E5 C5", "1 1 .5 .5 1 2"),
    mel("Ol ~ives round like lit ~tle wheels!", "C5 D5 E5 F5 G5 G5 G5", ".5 .5 .5 .5 1 1 2"),
    mel("Yel ~low cheese, oh how it feels!", "A5 G5 F5 E5 F5 G5 C5", ".5 .5 .5 .5 1 1 2"),
    mel("Toot ~toot, pi ~zza time!", "G5 E5 D5 E5 C5", ".5 .5 1 1 3"),
]
SONG3 = [   # reprise, tune of song 1
    mel("Pi ~zza, pi ~zza, yum, yum, yum!", "G4 C5 G4 C5 E5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("El ~lie caught it, yum, yum!", "A4 C5 D5 E5 D5 C5", "1 .5 .5 1 1 4"),
    mel("Spin the dough up in the air,", "E5 F5 G5 E5 F5 G5 A5", ".5 .5 1 .5 .5 1 4"),
    mel("Pi ~zza par ~ty ev ~ery ~where!", "G5 E5 D5 C5 D5 E5 C5", "1 .5 .5 1 .5 .5 4"),
    mel("Pi ~zza, pi ~zza, yum, yum, yum!", "G4 C5 G4 C5 E5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Eight big slic ~es, one for you!", "A4 C5 D5 E5 D5 C5 C5", "1 .5 .5 1 1 1 3"),
    mel("Toss it high and catch it, too,", "E5 F5 G5 E5 F5 G5 A5", ".5 .5 1 .5 .5 1 4"),
    mel("Pi ~zza, pi ~zza, I love you!", "G5 E5 D5 C5 D5 E5 C5", "1 .5 .5 1 .5 .5 4"),
]
BPM1, BPM2, BPM3 = 120, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("door", 14.0), ("song1", slen(SONG1, BPM1) + 2.0), ("tour", 14.0),
         ("plan", 10.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 20.0),
         ("bonk", 3.4), ("try4", 20.0), ("sad", 9.0), ("lesson", 24.0), ("song2", slen(SONG2, BPM2) + 2.5),
         ("bake", 16.0), ("twist", 18.0), ("chase", 46.0), ("quiz", 15.0), ("land", 22.0), ("slices", 16.0),
         ("taste", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
SPLAT_U = 10.0                   # u in try1 when the dough lands on Papa's face
HOOK_BEAT, HOOK_U = "try1", SPLAT_U - 0.3
SPEED = 450.0                    # chase scroll px/s
HAT_T = TL["door"] + 11.0        # Papa wears the chef hat from here on
TOM_FLOOR = (1010, FL - 6)       # the lost tomato on the floor (from try4)

DLG = [
    ("open", 1.0, "kid", "Papa! Can we make PIZZA?"), ("open", 4.6, "papa", "Yes! A SUPER pizza!"),
    ("open", 8.0, "star", "Yummy! Pizza party!"), ("open", 10.4, "frog", "Ribbit!"),
    ("door", 0.6, "kid", "Who's at the door?"), ("door", 4.4, "ellie", "TOOT-TOOT! Hi, friends!"), ("door", 7.4, "kid", "Ellie is back! Hooray!"),
    ("door", 9.4, "ellie", "A chef hat for Papa!"), ("door", 12.0, "papa", "Thank you, Ellie!"),
    ("tour", 0.6, "star", "This is the DOUGH!"), ("tour", 3.4, "star", "Red SAUCE!"), ("tour", 6.2, "star", "Yellow CHEESE!"),
    ("tour", 9.0, "star", "And yummy TOPPINGS!"), ("tour", 12.0, "papa", "Let's cook!"),
    ("plan", 0.6, "papa", "Here's our recipe!"), ("plan", 7.4, "ellie", "Easy peasy!"),
    ("try1", 0.6, "papa", "Spin the dough! Wheee!"), ("try1", 4.6, "kid", "Faster, Papa! Faster!"), ("try1", 8.2, "papa", "Whoops!"),
    ("try1", 11.0, "papa", "Who turned off the lights?"), ("try1", 15.0, "papa", "Oops! A hole!"), ("try1", 17.8, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "Now the SAUCE!"), ("try2", 5.0, "papa", "Why won't it squeeze?"), ("try2", 10.0, "kid", "Papa is a TOMATO!"),
    ("try2", 12.2, "ellie", "I'll wash it! TOOT!"), ("try2", 16.6, "papa", "Thank you... I think!"),
    ("callresp", 0.6, "kid", "Can you say PIZZA?"), ("callresp", 5.0, "kid", "Louder! PIZZA!"), ("callresp", 8.6, "papa", "Now SPIN like a pizza!"),
    ("froggy", 0.9, "frog", "Ribbit! My turn!"), ("froggy", 5.0, "papa", "Where did Froggy go?"), ("froggy", 8.4, "kid", "I see him! Do YOU?"),
    ("froggy", 10.6, "papa", "A green pepper?"), ("froggy", 13.8, "kid", "It's FROGGY!"),
    ("try3", 0.6, "papa", "Cheese time! Grate, grate!"), ("try3", 4.8, "papa", "Super fast grating!"), ("try3", 10.4, "kid", "It's snowing CHEESE!"),
    ("try3", 14.2, "papa", "I'm a cheese snowman!"), ("try3", 17.0, "kid", "Ha ha ha!"),
    ("try4", 0.6, "papa", "Toppings! Toss, toss, toss!"), ("try4", 6.2, "kid", "You missed, Papa!"), ("try4", 9.6, "kid", "How many on the pizza?"),
    ("try4", 12.4, "kid", "ZERO!"), ("try4", 15.6, "papa", "Uh-oh..."),
    ("sad", 1.0, "papa", "Our pizza is a big mess..."), ("sad", 4.8, "kid", "The party is soon..."),
    ("lesson", 0.6, "ellie", "Let's start again, step by step!"), ("lesson", 3.8, "papa", "One more dough ball!"),
    ("lesson", 13.6, "kid", "B! The SAUCE!"), ("lesson", 15.4, "ellie", "Yes! Sauce goes next!"), ("lesson", 18.8, "ellie", "Cheese rain! TOOT!"),
    ("lesson", 22.0, "papa", "It looks great!"),
    ("bake", 0.6, "papa", "Into the oven!"), ("bake", 4.6, "kid", "Count with me!"), ("bake", 12.8, "papa", "Whoa! A GIANT pizza!"), ("bake", 14.8, "kid", "It's HUGE!"),
    ("twist", 0.6, "papa", "Pizza is ready!"), ("twist", 5.0, "papa", "Whoa! WHOA!"), ("twist", 8.4, "kid", "THE PIZZA!"),
    ("twist", 10.4, "papa", "Come back, pizza!"), ("twist", 12.6, "ellie", "Hop on, Barsy! Let's go!"),
    ("chase", 2.4, "papa", "Stop, pizza! STOP!"), ("chase", 8.0, "papa", "Splash! I'm all wet!"), ("chase", 13.4, "kid", "The toppings are jumping!"),
    ("chase", 17.6, "frog", "Ribbit-ribbit-ribbit!"), ("chase", 23.2, "papa", "Hey! That's my olive!"), ("chase", 29.2, "kid", "It's FLYING!"),
    ("chase", 35.6, "kid", "Look! A POND!"), ("chase", 40.6, "ellie", "Faster! TOOT-TOOT!"),
    ("land", 0.8, "papa", "Stop! The POND!"), ("land", 4.6, "kid", "Ellie CAUGHT it!"), ("land", 6.8, "ellie", "TOOT-TOOT! Pizza spin!"),
    ("land", 13.4, "papa", "Hooray! Thank you, Ellie!"), ("land", 16.8, "kid", "It's still smiling!"),
    ("slices", 0.6, "papa", "Let's cut the pizza!"), ("slices", 7.8, "kid", "Count the slices with me!"), ("slices", 13.0, "kid", "EIGHT slices!"),
    ("taste", 0.6, "papa", "Time to eat!"), ("taste", 3.6, "kid", "Papa's cheese is SO long!"), ("taste", 8.4, "ellie", "Yummy! TOOT-TOOT!"),
    ("taste", 11.0, "papa", "Best pizza EVER!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def mmm(seed=4): return K.word([(0, "u"), (1, "u")], [(0, 300), (0.5, 360), (1, 320)], 0.7, 0.4, seed)
def noise(dur, amp, seed=1, lp=0.9):
    rnd = np.random.default_rng(seed); x = rnd.standard_normal(int(dur * K.SR))
    y = np.zeros_like(x); acc = 0.0
    for i in range(0, len(x), 64):
        seg = x[i:i + 64]; acc = acc * lp + seg.mean() * (1 - lp); y[i:i + 64] = seg * 0.35 + acc * 3
    return y * amp / (np.abs(y).max() + 1e-9)
def fwoosh(dur=1.2, amp=0.4, seed=7):
    n = noise(dur, amp, seed, 0.97); tt = np.arange(len(n)) / K.SR
    return n * np.minimum(1, tt / 0.15) * np.minimum(1, (dur - tt) / 0.3)
def shloop(amp=0.3): return S.whistle_slide(300, 1400, 0.35, amp)
def grate(mix, st, dur, rate=10, amp=0.06):
    for k in range(int(dur * rate)): mix.add(st + k / rate, noise(0.05, amp, 30 + k))
def ding_dong(mix, st): mix.tone(st, 784.0, 0.7, 0.2, "bell"); mix.tone(st + 0.5, 622.25, 0.9, 0.2, "bell")
def tick(mix, st, n, amp=0.05):
    for k in range(n): mix.tone(st + k * 0.5, 1800 if k % 2 else 1500, 0.03, amp, "toy")
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def tweet(mix, st, amp=0.08):
    for k in range(3): mix.add(st + k * 0.13, S.whistle_slide(2600, 3400, 0.09, amp))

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
    mix.add(T + 2.4, B.word_yay(), 0.9, mouth="kid"); mix.chime(T + 5.6, (1046.5, 1318.5, 1568.0), 0.1); mix.boing(T + 10.8, 0.4)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_door(mix, T):
    ST.bed(mix, T, T + 1.6, "happy", 0.3); ding_dong(mix, T + 0.3); mix.add(T + 1.6, S.whistle_slide(400, 300, 0.5, 0.08))
    S.toot_sfx(mix, T + 2.4, 0.4); mix.chime(T + 3.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 3.4, T + 14, "happy", 0.36, 120); mix.add(T + 8.0, B.word_yay(), 0.9, mouth="kid")
    mix.add(T + 10.0, S.whistle_slide(500, 1200, 0.5, 0.1)); mix.add(T + 10.6, S.whistle_slide(1200, 600, 0.4, 0.1)); mix.pop(T + 11.0, 0.5)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (2, 6): mix.add(L["t0"], S.whistle_slide(400, 1000, 0.6, 0.06))
@a
def A_tour(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.32, 112)
    for k, st in enumerate((0.6, 3.4, 6.2, 9.0)): mix.chime(T + st, ((1046.5, 1318.5), (1174.7, 1480.0), (1318.5, 1568.0), (1568.0, 2093.0))[k], 0.1)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 10, "happy", 0.32, 120)
    for k in range(4): mix.pop(T + 2.0 + k * 0.45, 0.35); mix.tone(T + 2.0 + k * 0.45, NOTE[["C5", "E5", "G5", "C6"][k]], 0.2, 0.12, "glock")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 8.4, "happy", 0.34, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + 2.0, S.whistle_slide(300, 1400, 6.6, 0.07))
    for k in range(12): mix.add(T + 2.0 + k * 0.55, S.whoosh(0.25, 0.12, seed=k))
    mix.add(T + 8.4, S.whistle_slide(800, 1800, 0.6, 0.14)); mix.add(T + 9.2, S.whistle_slide(1800, 500, 0.8, 0.14))
    mix.add(T + SPLAT_U, S.splat(0.5, seed=3)); mix.thud(T + SPLAT_U, 0.5)
    ST.bed(mix, T + 10.4, T + 13.2, "sneaky", 0.4)
    mix.add(T + 13.4, fwoosh(0.6, 0.3, 8)); mix.add(T + 13.6, shloop(0.25)); mix.pop(T + 14.0, 0.6); mix.add(T + 14.4, S.splat(0.25, seed=4))
    ST.bed(mix, T + 14.4, T + 22, "happy", 0.3); mix.add(T + 18.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 8.2, "happy", 0.34, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.add(T + 2.2 + k * 0.7, S.whistle_slide(300, 280, 0.3, 0.06))
    for k in range(6): mix.tone(T + 5.2 + k * 0.25, 200 + 30 * k, 0.1, 0.06, "pluck")
    mix.add(T + 8.4, S.splat(0.6, seed=5)); mix.add(T + 8.45, S.whistle_slide(700, 300, 0.3, 0.1))
    ST.bed(mix, T + 8.6, T + 20, "happy", 0.3); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    S.toot_sfx(mix, T + 12.8, 0.3); mix.add(T + 13.4, S.splash(2.0, 0.35, seed=6))
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.36, 120)
    for st in (2.8, 6.6): mix.clap(T + st, 0.4); mix.add(T + st, B.word_yay(), 0.8, mouth="kid")
    for k in range(4): mix.add(T + 10.0 + k * 0.7, S.whistle_slide(500, 1500, 0.5, 0.1))
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3); S.banner_sfx(mix, T + 0.2, 0.5); mix.boing(T + 1.8, 0.5)
    ST.bed(mix, T + 3.0, T + 11.0, "sneaky", 0.45, 112)
    mix.boing(T + 11.2, 0.7); mix.add(T + 11.2, S.whistle_slide(400, 1800, 0.5, 0.15)); mix.chime(T + 11.8, (1046.5, 1318.5, 1568.0), 0.1)
    ST.bed(mix, T + 11.8, T + 18, "happy", 0.3); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 6.4, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    grate(mix, T + 2.0, 4.0, 6); mix.add(T + 6.4, S.whistle_slide(400, 1600, 0.8, 0.12)); grate(mix, T + 6.8, 4.4, 16, 0.08)
    ST.bed(mix, T + 6.8, T + 11.2, "chase", 0.36); mix.add(T + 7.0, fwoosh(4.0, 0.25, 9))
    ST.bed(mix, T + 11.2, T + 20, "happy", 0.3); mix.add(T + 15.6, fwoosh(0.8, 0.3, 10)); mix.add(T + 17.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 9.4, "happy", 0.34, 126); S.banner_sfx(mix, T + 0.2, 0.5)
    for k, st in enumerate(TOSS):
        mix.add(T + st[0], S.whoosh(0.3, 0.15, seed=20 + k)); plop(mix, T + st[0] + 0.7, 0.3)
    S.toot_sfx(mix, T + TOSS[5][0] + 0.8, 0.25)
    for k in range(3): mix.tone(T + 10.6 + k * 0.5, 880, 0.2, 0.12, "toy")
    mix.add(T + 12.4, S.whistle_slide(900, 300, 0.6, 0.1)); ST.bed(mix, T + 12.6, T + 20, "sad", 0.3)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 24, "happy", 0.34, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + 2.2, fwoosh(1.2, 0.35, 11)); mix.thud(T + 4.6, 0.3)
    for k in range(3): mix.thud(T + 5.4 + k * 0.7, 0.3); mix.pop(T + 5.45 + k * 0.7, 0.25)
    for k in range(3): mix.pop(T + 8.8 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 10.6 + k, 880, 0.25, 0.15, "toy")
    mix.chime(T + 13.6, (1046.5, 1318.5, 1568.0), 0.12)
    mix.add(T + 15.4, S.whistle_slide(400, 900, 2.4, 0.06)); S.toot_sfx(mix, T + 18.8, 0.3)
    for k in range(16): mix.tone(T + 19.2 + k * 0.17, 1800 + 200 * (k % 4), 0.05, 0.04, "glock")
    mix.chime(T + 22.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["ellie", "ellie", "all", "all"] * 2, chords=("F", "C", "G", "C"), style="bouncy")
    for L in L2:
        if L["li"] in (0, 4): S.toot_sfx(mix, L["t0"] + 0.02, 0.22)
    for st in song2_plops(): plop(mix, st, 0.25)
@a
def A_bake(mix, T):
    ST.bed(mix, T, T + 6.0, "happy", 0.32, 116); mix.add(T + 3.2, S.whoosh(0.4, 0.2, seed=30)); mix.thud(T + 3.8, 0.3)
    tick(mix, T + 4.4, 14, 0.05)
    for k in range(5): mix.tone(T + 6.0 + k, NOTE[["G5", "F5", "E5", "D5", "C5"][k]], 0.3, 0.14, "glock")
    mix.tone(T + 11.4, 1568.0, 1.0, 0.22, "bell"); mix.tone(T + 11.4, 2093.0, 1.0, 0.12, "bell")
    mix.add(T + 12.0, S.whistle_slide(300, 1200, 0.7, 0.15)); mix.boing(T + 12.4, 0.7); ST.bed(mix, T + 12.4, T + 16, "happy", 0.34, 124)
    mix.add(T + 13.6, B.word_wow(), 0.9, mouth="kid")
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 3.6, "happy", 0.34, 124)
    mix.add(T + 3.6, S.splat(0.4, seed=8)); mix.add(T + 3.7, S.whistle_slide(600, 1500, 0.4, 0.12)); mix.thud(T + 4.9, 0.5)
    ST.bed(mix, T + 5.0, T + 18, "chase", 0.4)
    for k in range(10): mix.thud(T + 5.0 + k * 0.25, 0.08)
    mix.thud(T + 7.4, 0.8); mix.kick(T + 7.4, 0.5); mix.add(T + 7.5, S.whistle_slide(900, 400, 0.5, 0.1))
    mix.gong(T + 8.2, 0.12); S.toot_sfx(mix, T + 13.6, 0.3); mix.boing(T + 14.4, 0.4)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 46, "chase", 0.42)
    for k in range(int(46 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    mix.add(T + PUD_U, S.splash(1.0, 0.4, seed=40)); mix.add(T + PUD_U + 0.9, S.splash(0.8, 0.4, seed=41))
    mix.boing(T + BUMP_U, 0.7); mix.add(T + BUMP_U, S.whistle_slide(500, 1500, 0.6, 0.12))
    mix.boing(T + 16.4, 0.5); mix.add(T + 17.6, S.whistle_slide(800, 820, 2.0, 0.03))
    tweet(mix, T + 21.6); tweet(mix, T + 22.6)
    mix.add(T + SLIDE_U, S.whistle_slide(300, 900, 1.0, 0.1)); mix.add(T + SLIDE_U + 1.0, S.whistle_slide(900, 1800, 1.2, 0.14))
    mix.add(T + SLIDE_U + 1.4, B.word_wee(), 0.8, mouth="kid"); mix.thud(T + FLY_END, 0.5)
    mix.add(T + 36.0, B.word_wow(), 0.8, mouth="kid"); S.toot_sfx(mix, T + 41.0, 0.3); mix.riser(T + 42.0, 3.5, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + 3.0, "chase", 0.4); mix.boing(T + 2.0, 0.5)
    mix.thud(T + 2.4, 0.5); mix.add(T + 2.45, S.whistle_slide(500, 1500, 0.7, 0.14)); mix.add(T + 3.1, S.whistle_slide(1500, 700, 0.6, 0.1))
    mix.pop(T + CATCH_U, 0.7); S.toot_sfx(mix, T + CATCH_U + 0.2, 0.4); mix.chime(T + CATCH_U + 0.3, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    mix.add(T + CATCH_U + 0.6, B.word_yay(), 1.0, mouth="kid"); ST.bed(mix, T + CATCH_U, T + 22, "happy", 0.36, 126)
    for k in range(8): mix.add(T + 6.0 + k * 0.3, S.whistle_slide(800, 1000, 0.2, 0.05))
    mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_slices(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.32, 116)
    for k, st in enumerate(CUTS): mix.add(T + st, S.whistle_slide(1200, 600, 0.4, 0.08)); mix.tone(T + st + 0.4, 1500, 0.05, 0.1, "pluck")
    for k in range(8): mix.tone(T + SLICE_T0 + k * 0.55, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6"][k]], 0.25, 0.12, "glock")
    mix.chime(T + 13.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 13.4, B.word_yay(), 0.9, mouth="kid")
@a
def A_taste(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.34, 120)
    mix.add(T + 2.0, S.whistle_slide(300, 1000, 2.6, 0.08)); mix.boing(T + 5.6, 0.7); mix.add(T + 5.7, S.whistle_slide(1000, 300, 0.4, 0.1))
    mix.add(T + 6.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(T + 7.6, mmm(5), 0.9, mouth="papa"); S.toot_sfx(mix, T + 9.6, 0.3)
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.toot_sfx(mix, e + 3.0, 0.3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.toot_sfx(mix, T + 9.0, 0.3)

MOUTH = {}

# ---------------- pizza ----------------
FACE = {   # happy face toppings (normalised coords) by song-2 line
    1: [(0.55 * math.cos(math.radians(a)), 0.18 + 0.36 * math.sin(math.radians(a)), "tom") for a in (20, 55, 90, 125, 160)],
    2: [(0.0, -0.02, "mush"), (-0.4, -0.66, "mush"), (0.4, -0.66, "mush")],
    3: [(-0.72, 0.02, "pep"), (0.72, 0.02, "pep")],
    5: [(-0.36, -0.34, "olive"), (0.36, -0.34, "olive")],
}
ALL_FACE = [p for k in sorted(FACE) for p in FACE[k]]

def topping(d, x, y, s, kind, sq=1.0):
    if kind == "tom":
        d.ellipse([x - 26 * s, y - 26 * s * sq, x + 26 * s, y + 26 * s * sq], fill=(225, 45, 45), outline=OUTL, width=3)
        d.ellipse([x - 17 * s, y - 17 * s * sq, x + 17 * s, y + 17 * s * sq], fill=(250, 110, 100))
        for j in range(3): a = j * 2.1; d.ellipse([x + 9 * s * math.cos(a) - 3 * s, y + 9 * s * math.sin(a) * sq - 3 * s, x + 9 * s * math.cos(a) + 3 * s, y + 9 * s * math.sin(a) * sq + 3 * s], fill=(255, 235, 150))
    elif kind == "mush":
        d.chord([x - 26 * s, y - 24 * s, x + 26 * s, y + 18 * s], 180, 360, fill=(240, 225, 200), outline=OUTL, width=3)
        d.rectangle([x - 9 * s, y - 4 * s, x + 9 * s, y + 16 * s], fill=(240, 225, 200), outline=OUTL, width=3)
    elif kind == "olive":
        d.ellipse([x - 18 * s, y - 18 * s * sq, x + 18 * s, y + 18 * s * sq], fill=(50, 50, 60), outline=OUTL, width=2)
        d.ellipse([x - 7 * s, y - 7 * s * sq, x + 7 * s, y + 7 * s * sq], fill=(250, 214, 80) if False else (235, 220, 200))
    elif kind == "pep":
        d.arc([x - 26 * s, y - 20 * s * sq, x + 26 * s, y + 20 * s * sq], 0, 360, fill=OUTL, width=int(14 * s) + 4)
        d.arc([x - 26 * s, y - 20 * s * sq, x + 26 * s, y + 20 * s * sq], 0, 360, fill=(70, 185, 70), width=int(11 * s))

def pizza(d, x, y, r, sq=SQ, sauce=1.0, cheese=1.0, tops=(), hole=False, rot=0.0, baked=0.0, mess=0.0):
    """flat pizza (sq < 1 = seen on the table) or a WHEEL (sq = 1, rot = turning angle)."""
    crust = tuple(int(c0 + (c1 - c0) * baked) for c0, c1 in zip(CRUST, (205, 130, 60)))
    d.ellipse([x - r - 5, y - r * sq - 5, x + r + 5, y + r * sq + 5], fill=OUTL)
    d.ellipse([x - r, y - r * sq, x + r, y + r * sq], fill=crust)
    d.ellipse([x - r * 0.86, y - r * 0.86 * sq, x + r * 0.86, y + r * 0.86 * sq], fill=DOUGH if baked < 0.5 else (250, 215, 150))
    if sauce > 0:
        rs = r * 0.82 * math.sqrt(clamp(sauce)); d.ellipse([x - rs, y - rs * sq, x + rs, y + rs * sq], fill=SAUCE)
    if cheese > 0:
        rnd = random.Random(5); n = int(26 * clamp(cheese))
        for j in range(n):
            a = rnd.uniform(0, 6.28) + rot; rr = r * 0.7 * math.sqrt(rnd.random()); cs = r * rnd.uniform(0.1, 0.16)
            cx, cy = x + rr * math.cos(a), y + rr * math.sin(a) * sq
            d.ellipse([cx - cs, cy - cs * sq * 0.8, cx + cs, cy + cs * sq * 0.8], fill=CHEESE if j % 3 else CHEESE2)
    if mess > 0:      # sauce splats + cheese piles all over (the mess)
        rnd = random.Random(9)
        for j in range(int(10 * mess)):
            a = rnd.uniform(0, 6.28); rr = r * rnd.uniform(0.2, 1.1); cs = r * rnd.uniform(0.08, 0.18)
            cx, cy = x + rr * math.cos(a), y + rr * math.sin(a) * sq
            d.ellipse([cx - cs, cy - cs * sq, cx + cs, cy + cs * sq], fill=[SAUCE, CHEESE, CHEESE2][j % 3], outline=OUTL, width=2)
    if hole:
        hr = r * 0.3; d.ellipse([x + r * 0.3 - hr, y - r * 0.1 * sq - hr * sq, x + r * 0.3 + hr, y - r * 0.1 * sq + hr * sq], fill=(140, 95, 55), outline=OUTL, width=4)
    ts = r / PR * (1.15 if sq > 0.9 else 1.3)
    for (nx, ny, kind) in tops:
        rx, ry = nx * math.cos(rot) - ny * math.sin(rot), nx * math.sin(rot) + ny * math.cos(rot)
        topping(d, x + rx * r * 0.8, y + ry * r * 0.8 * sq, ts, kind, 1.0 if sq > 0.9 else 0.5)

def dough_disc(d, x, y, r, t, spin=1.0):
    d.ellipse([x - r - 4, y - r * 0.3 - 4, x + r + 4, y + r * 0.3 + 4], fill=OUTL)
    d.ellipse([x - r, y - r * 0.3, x + r, y + r * 0.3], fill=DOUGH)
    for j in range(3):
        a = t * 20 * spin + j * 2.1; d.arc([x - r * 0.7, y - r * 0.21, x + r * 0.7, y + r * 0.21], math.degrees(a), math.degrees(a) + 50, fill=CRUST, width=5)

def dough_ball(d, x, y, r=46):
    d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.6], fill=DOUGH, outline=OUTL, width=4); d.arc([x - r * 0.6, y - r * 0.6, x, y - r * 0.1], 200, 280, fill=(255, 245, 220), width=5)

def sauce_bottle(d, x, y, s=1.0, ang=0.0):
    c, sn = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + px * c - py * sn, y + px * sn + py * c)
    body = [R(-28 * s, 0), R(28 * s, 0), R(28 * s, -120 * s), R(10 * s, -150 * s), R(-10 * s, -150 * s), R(-28 * s, -120 * s)]
    d.polygon(body, fill=SAUCE, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=4)
    tip = [R(-6 * s, -150 * s), R(6 * s, -150 * s), R(2 * s, -185 * s), R(-2 * s, -185 * s)]
    d.polygon(tip, fill=(250, 250, 250), outline=OUTL)
    d.polygon([R(-20 * s, -40 * s), R(20 * s, -40 * s), R(20 * s, -90 * s), R(-20 * s, -90 * s)], fill=(255, 255, 255))
    return R(0, -190 * s)

def cheese_block(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y), (x + 50 * s, y), (x + 50 * s, y - 50 * s), (x - 20 * s, y - 70 * s), (x - 50 * s, y - 50 * s)], fill=CHEESE, outline=OUTL)
    for (dx, dy, r) in ((-20, -25, 9), (20, -20, 7), (0, -45, 6)): d.ellipse([x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s], fill=(235, 180, 40))

def grater(d, x, y, s=1.0):
    d.polygon([(x - 40 * s, y), (x + 40 * s, y), (x + 26 * s, y - 130 * s), (x - 26 * s, y - 130 * s)], fill=(200, 205, 215), outline=OUTL)
    for j in range(5):
        for i in range(3): d.ellipse([x - 22 * s + i * 18 * s, y - 110 * s + j * 22 * s, x - 14 * s + i * 18 * s, y - 104 * s + j * 22 * s], fill=OUTL)
    d.rounded_rectangle([x - 14 * s, y - 160 * s, x + 14 * s, y - 128 * s], radius=int(8 * s), fill=RED, outline=OUTL, width=3)

def bowl(d, x, y, kind, n=4, s=1.0):
    d.chord([x - 70 * s, y - 50 * s, x + 70 * s, y + 40 * s], 0, 180, fill=(120, 190, 240), outline=OUTL, width=4)
    for j in range(n): topping(d, x - 36 * s + j * 24 * s, y - 6 * s - (j % 2) * 10 * s, 0.75 * s, kind, 0.6)

def chef_hat(d, x, y, s=1.0, tilt=0.0):
    """chef hat with its band bottom at (x, y)."""
    d.rounded_rectangle([x - 90 * s, y - 60 * s, x + 90 * s, y], radius=int(14 * s), fill=(255, 255, 255), outline=OUTL, width=5)
    for (dx, dy, r) in ((-70, -110, 62), (0, -140, 72), (70, -110, 62)):
        d.ellipse([x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s], fill=OUTL)
    for (dx, dy, r) in ((-70, -110, 56), (0, -140, 66), (70, -110, 56)):
        d.ellipse([x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s], fill=(255, 255, 255))
    d.rectangle([x - 84 * s, y - 70 * s, x + 84 * s, y - 52 * s], fill=(255, 255, 255))
    d.line([(x - 84 * s, y - 20 * s), (x + 84 * s, y - 20 * s)], fill=(230, 230, 240), width=int(6 * s))

def cutter(d, x, y, s=1.0):
    d.line([(x, y), (x + 70 * s, y - 70 * s)], fill=OUTL, width=int(18 * s)); d.line([(x, y), (x + 70 * s, y - 70 * s)], fill=RED, width=int(12 * s))
    d.ellipse([x - 30 * s, y - 30 * s, x + 30 * s, y + 30 * s], fill=(210, 215, 225), outline=OUTL, width=4)

def slice_(d, x, y, s=1.0, ang=0.0):
    pts = [(0, 60), (-40, -40), (40, -40)]; c, sn = math.cos(ang), math.sin(ang)
    P = [(x + (px * c - py * sn) * s, y + (px * sn + py * c) * s) for px, py in pts]
    d.polygon(P, fill=CHEESE, outline=OUTL); d.line(P + P[:1], fill=OUTL, width=4)
    d.line([P[1], P[2]], fill=CRUST, width=int(16 * s))
    cx, cy = x, y; topping(d, cx, cy, 0.7 * s, "tom")

def drops(d, x, y, tt, n=8, col=(120, 200, 255)):
    rnd = random.Random(int(x) % 97)
    for j in range(n):
        a = rnd.uniform(-2.6, -0.5); v = rnd.uniform(200, 380); q = tt
        px, py = x + math.cos(a) * v * q, y + math.sin(a) * v * q + 500 * q * q
        d.ellipse([px - 9, py - 12, px + 9, py + 10], fill=col, outline=OUTL, width=2)

def wind(d, x, y, dirx, t, n=5, L=240, spread=60, col=(255, 255, 255)):
    for k in range(n):
        ph = (t * 2.4 + k / n) % 1; xx = x + dirx * L * ph; yy = y + (k - n / 2) * spread / n * 2 + 10 * math.sin(t * 6 + k)
        a = 1 - ph; w = 70 * a + 20
        d.arc([xx - w, yy - 18, xx + w, yy + 18], 200 if dirx > 0 else -20, 340 if dirx > 0 else 160, fill=col, width=8)

def bird(d, x, y, s=1.0, t=0.0, col=(90, 170, 240)):
    fl = math.sin(t * 18)
    d.ellipse([x - 30 * s, y - 22 * s, x + 30 * s, y + 22 * s], fill=col, outline=OUTL, width=4)
    d.ellipse([x + 14 * s, y - 40 * s, x + 50 * s, y - 4 * s], fill=col, outline=OUTL, width=4)
    d.ellipse([x + 30 * s, y - 30 * s, x + 40 * s, y - 20 * s], fill=OUTL)
    d.polygon([(x + 48 * s, y - 24 * s), (x + 66 * s, y - 18 * s), (x + 48 * s, y - 12 * s)], fill=ORANGE, outline=OUTL)
    d.polygon([(x - 14 * s, y - 6 * s), (x + 10 * s, y - 6 * s), (x - 6 * s, y - 6 * s - 34 * s * fl)], fill=(150, 210, 255), outline=OUTL)

# ---------------- kitchen ----------------
def make_kitchen():
    img = Image.new("RGB", (W, H), (255, 240, 205)); d = ImageDraw.Draw(img)
    for x in range(0, W, 90): d.line([(x, 0), (x, 700)], fill=(250, 230, 190), width=30)
    d.rectangle([0, 700, W, H], fill=(235, 225, 210))
    for j, y in enumerate(range(700, H, 70)):
        for i, x in enumerate(range(-70 * (j % 2), W, 140)): d.rectangle([x, y, x + 70, y + 70], fill=(200, 185, 165))
    d.line([(0, 700), (W, 700)], fill=OUTL, width=6)
    # fridge
    d.rounded_rectangle([10, 230, 230, 720], radius=24, fill=(235, 245, 250), outline=OUTL, width=6); d.line([(10, 400), (230, 400)], fill=OUTL, width=5)
    for y in (300, 470): d.rounded_rectangle([190, y, 206, y + 70], radius=6, fill=(170, 180, 195), outline=OUTL, width=3)
    for k, col in enumerate((RED, YEL, GREEN)): d.ellipse([50 + k * 40, 430, 80 + k * 40, 460], fill=col, outline=OUTL, width=3)
    # oven + stove (left)
    d.rectangle([260, 430, 580, 720], fill=(210, 215, 225), outline=OUTL, width=6)
    d.rectangle([250, 410, 590, 440], fill=(80, 85, 100), outline=OUTL, width=4)
    for k in range(4): d.ellipse([280 + k * 78, 450, 312 + k * 78, 482], fill=(90, 95, 110), outline=OUTL, width=3)
    d.rounded_rectangle([290, 510, 550, 690], radius=14, fill=(120, 125, 140), outline=OUTL, width=5)
    d.rounded_rectangle([290, 498, 550, 512], radius=6, fill=(170, 175, 190), outline=OUTL, width=3)
    d.polygon([(280, 250), (560, 250), (520, 330), (320, 330)], fill=(190, 195, 210), outline=OUTL); d.rectangle([380, 0, 460, 252], fill=(190, 195, 210), outline=OUTL, width=5)
    # window with sunset sky + curtains
    sky = B.gradient(400, 280, (255, 170, 120), (255, 225, 160)).convert("RGB"); img.paste(sky, (700, 150)); d = ImageDraw.Draw(img)
    d.ellipse([930, 330, 1010, 410], fill=(255, 210, 80))
    d.rectangle([700, 150, 1100, 430], outline=OUTL, width=8); d.line([(900, 150), (900, 430)], fill=OUTL, width=6); d.line([(700, 290), (1100, 290)], fill=OUTL, width=6)
    for sx in (0, 1):
        x0 = 660 if sx == 0 else 1060
        d.polygon([(x0, 120), (x0 + 80, 120), (x0 + 60 if sx == 0 else x0 + 20, 470), (x0 + 10 if sx == 0 else x0 + 70, 470)], fill=(232, 80, 80), outline=OUTL)
        for j in range(3): d.ellipse([x0 + 20 + j * 14 - 6, 160 + j * 90, x0 + 20 + j * 14 + 6, 172 + j * 90], fill=(255, 255, 255))
    d.rectangle([650, 108, 1150, 124], fill=(150, 100, 60), outline=OUTL, width=4)
    d.rectangle([680, 430, 1120, 450], fill=(255, 255, 255), outline=OUTL, width=4)
    # jar shelf
    d.rectangle([1200, 300, 1600, 318], fill=(170, 120, 70), outline=OUTL, width=4)
    for k, (col, h) in enumerate([(RED, 90), (YEL, 70), (GREEN, 100), (PURP, 80), (ORANGE, 90)]):
        x = 1230 + k * 75; d.rounded_rectangle([x, 300 - h, x + 55, 300], radius=12, fill=(235, 245, 255), outline=OUTL, width=4)
        d.rounded_rectangle([x + 6, 300 - h * 0.7, x + 49, 296], radius=10, fill=col); d.rectangle([x + 4, 300 - h - 14, x + 51, 300 - h + 2], fill=(150, 100, 60), outline=OUTL, width=3)
    # clock
    d.ellipse([1340, 90, 1460, 210], fill=(255, 255, 255), outline=OUTL, width=6); d.line([(1400, 150), (1400, 110)], fill=OUTL, width=5); d.line([(1400, 150), (1430, 160)], fill=OUTL, width=5)
    # door frame (right)
    d.rectangle([1680, 250, 1900, 724], fill=(150, 100, 60), outline=OUTL, width=6)
    return img
KITCHEN = make_kitchen()

def door(d, k=0.0):
    """front door: k 0 closed .. 1 wide open (swings towards us)."""
    x0, x1, y0, y1 = 1695, 1885, 262, 720
    if k < 0.02:
        d.rectangle([x0, y0, x1, y1], fill=(220, 70, 60), outline=OUTL, width=6)
        d.ellipse([x0 + 55, y0 + 50, x1 - 55, y0 + 130], fill=(190, 230, 255), outline=OUTL, width=5)
        d.ellipse([x0 + 20, 500, x0 + 44, 524], fill=(255, 215, 60), outline=OUTL, width=3)
    else:
        sky = (170, 220, 255); d.rectangle([x0, y0, x1, y1], fill=sky); d.rectangle([x0, 600, x1, y1], fill=(120, 190, 100))
        w = (x1 - x0) * (1 - k) + 18
        d.polygon([(x1, y0), (x1 + w * 0.0 + 10, y0 - 20 * k), (x1 + 10 + 0, y1 + 30 * k), (x1, y1)], fill=(220, 70, 60), outline=OUTL)
        d.polygon([(x1, y0), (x1 - w, y0 + 20 * k), (x1 - w, y1 - 20 * k), (x1, y1)], fill=(220, 70, 60), outline=OUTL)
        d.line([(x1, y0), (x1 - w, y0 + 20 * k), (x1 - w, y1 - 20 * k), (x1, y1)], fill=OUTL, width=6)

def oven_glow(d, k, pizza_in=False, t=0.0):
    if pizza_in:
        d.rounded_rectangle([300, 520, 540, 680], radius=10, fill=(255, 150 + int(60 * k), 60))
        pizza(d, 420, 620, 100, 0.25, 1.0, 1.0, ALL_FACE, baked=k)

def table(d):
    d.rounded_rectangle([1060, 724, 1680, 790], radius=18, fill=(200, 150, 95), outline=OUTL, width=6)
    d.rectangle([1080, 790, 1660, 810], fill=(170, 120, 70), outline=OUTL, width=5)
    for x in (1110, 1610): d.rectangle([x - 16, 808, x + 16, FL], fill=(170, 120, 70), outline=OUTL, width=5)

def kitchen_bg(sc):
    img = KITCHEN.copy(); d = ImageDraw.Draw(img)
    door(d, sc.door); oven_glow(d, sc.oven, sc.oven_pizza, sc.t)
    table(d)
    return img

# ---------------- town + park ----------------
def house(d, x, base, w, h, wall, roof):
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=wall, outline=OUTL, width=6)
    d.polygon([(x - w / 2 - 30, base - h), (x + w / 2 + 30, base - h), (x, base - h - h * 0.55)], fill=roof, outline=OUTL)
    d.rounded_rectangle([x - 40, base - 150, x + 40, base], radius=8, fill=(150, 90, 60), outline=OUTL, width=5)
    for sx in (-1, 1):
        wx = x + sx * w * 0.3; d.rectangle([wx - 45, base - h + 50, wx + 45, base - h + 140], fill=(190, 230, 255), outline=OUTL, width=5)
        d.line([(wx, base - h + 50), (wx, base - h + 140)], fill=(255, 255, 255), width=5)

def tree(d, x, base, s=1.0):
    d.polygon([(x - 40 * s, base), (x - 28 * s, base - 340 * s), (x + 28 * s, base - 340 * s), (x + 44 * s, base)], fill=(150, 100, 60), outline=OUTL)
    parts = [(-110, -10, 130), (90, -40, 150), (0, -150, 160)]
    for (dx, dy, r) in parts: d.ellipse([x + (dx - r - 6) * s, base - 370 * s + (dy - r - 6) * s, x + (dx + r + 6) * s, base - 370 * s + (dy + r + 6) * s], fill=OUTL)
    for (dx, dy, r), col in zip(parts, [(80, 170, 70), (70, 160, 65), (95, 185, 80)]):
        d.ellipse([x + (dx - r) * s, base - 370 * s + (dy - r) * s, x + (dx + r) * s, base - 370 * s + (dy + r) * s], fill=col)

def make_tile(i):
    img = B.gradient(W, H, (255, 190, 140), (255, 232, 180)).convert("RGB"); d = ImageDraw.Draw(img)
    rnd = random.Random(i * 7 + 3)
    d.rectangle([0, 760, W, H], fill=(115, 195, 95)); d.line([(0, 760), (W, 760)], fill=OUTL, width=5)
    walls = [(255, 230, 190), (200, 230, 255), (255, 210, 220), (220, 245, 210), (250, 250, 235)]
    roofs = [(200, 80, 70), (90, 100, 140), (120, 160, 90), (160, 90, 160), (220, 140, 60)]
    for j in range(2):
        x = 480 + j * 960 + rnd.uniform(-80, 80)
        if (i + j) % 3 == 2 or i >= 4: tree(d, x, 770, 1.0)
        else: house(d, x, 770, rnd.uniform(380, 460), rnd.uniform(260, 320), walls[(i + j) % 5], roofs[(i * 2 + j) % 5])
    if i < 4:
        for x in range(0, W, 60): d.polygon([(x + 6, 800), (x + 26, 782), (x + 46, 800), (x + 46, 870), (x + 6, 870)], fill=(250, 248, 240), outline=OUTL)
    else: K.flowers(d, W, 780, 880, seed=i, n=16)
    d.rectangle([0, 890, W, H], fill=(215, 210, 200) if i < 4 else (225, 200, 150)); d.line([(0, 890), (W, 890)], fill=OUTL, width=5)
    for x in range(0, W, 240): d.line([(x, 890), (x - 40, H)], fill=(185, 180, 170) if i < 4 else (205, 180, 130), width=4)
    return img
_TILES = {}
def tile(i):
    i = min(i, 7); key = i if i < 4 else 4 + (i % 2)
    if key not in _TILES: _TILES[key] = make_tile(key)
    return _TILES[key]
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    d = ImageDraw.Draw(img)
    for k, (x0, y, s) in enumerate([(300, 120, 0.8), (1100, 200, 0.6), (1700, 90, 0.7)]):
        x = (x0 - scroll * 0.3) % 2400 - 250; K.cloud(d, x, y, s)
    return img

POND_X = 1380
def make_park():
    img = B.gradient(W, H, (255, 190, 140), (255, 232, 180)).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([-300, 560, 1300, 900], fill=(150, 205, 120), outline=OUTL, width=5)
    d.rectangle([0, 760, W, H], fill=(115, 195, 95)); d.line([(0, 760), (W, 760)], fill=OUTL, width=5)
    tree(d, 200, 770, 1.0); tree(d, 900, 760, 0.8)
    d.ellipse([POND_X - 60, 800, POND_X + 900, 1180], fill=(80, 165, 235), outline=OUTL, width=6)
    d.ellipse([POND_X + 40, 840, POND_X + 860, 1140], fill=(110, 190, 245))
    for k in range(5): d.arc([POND_X + 150 + k * 120, 900 + (k % 2) * 60, POND_X + 230 + k * 120, 930 + (k % 2) * 60], 200, 340, fill=(255, 255, 255), width=4)
    for (x, y) in ((POND_X + 300, 960), (POND_X + 560, 1020)): d.ellipse([x - 50, y - 16, x + 50, y + 16], fill=(70, 170, 80), outline=OUTL, width=3)
    d.ellipse([POND_X - 120, 880, POND_X + 20, 960], fill=(160, 160, 170), outline=OUTL, width=5)     # the rock at the edge
    K.flowers(d, 1200, 780, 1060, seed=21, n=14)
    return img
PARK = make_park()

# chase events (u in "chase")
PUD_U, BUMP_U, SLIDE_U, FLY_END = 6.0, 12.0, 27.6, 31.4
PZX = 1420                                    # pizza screen x in the chase
def world_x(u_event): return PZX + SPEED * u_event
def pizza_y(u, r):
    base = FL - r
    if BUMP_U - 0.1 < u < BUMP_U + 0.9: base -= 260 * math.sin((u - BUMP_U + 0.1) / 1.0 * math.pi)
    if SLIDE_U < u < SLIDE_U + 0.8: base -= 330 * (u - SLIDE_U) / 0.8
    if SLIDE_U + 0.8 <= u < FLY_END:
        q = (u - SLIDE_U - 0.8) / (FLY_END - SLIDE_U - 0.8); base = FL - r - 330 - 420 * math.sin(q * math.pi) + 330 * q * q
    return base - abs(math.sin(u * 6)) * 8

def puddle(d, x):
    d.ellipse([x - 170, 930, x + 170, 990], fill=(90, 170, 240), outline=OUTL, width=5); d.ellipse([x - 110, 945, x + 60, 970], fill=(160, 210, 250))
def bump(d, x):
    d.chord([x - 90, 900, x + 90, 1000], 180, 360, fill=(160, 160, 170), outline=OUTL, width=5)
def slide(d, x):
    """playground slide: ramp bottom at x (rising to the right), ladder and top platform."""
    d.line([(x, FL), (x + 360, FL - 330)], fill=OUTL, width=46); d.line([(x, FL), (x + 360, FL - 330)], fill=(255, 140, 40), width=34)
    d.rectangle([x + 350, FL - 350, x + 470, FL - 320], fill=(60, 140, 230), outline=OUTL, width=5)
    for xx in (x + 360, x + 460): d.rectangle([xx - 8, FL - 330, xx + 8, FL], fill=(60, 140, 230), outline=OUTL, width=4)
    for k in range(6): d.line([(x + 360, FL - 40 - k * 50), (x + 460, FL - 40 - k * 50)], fill=OUTL, width=6)

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, ellie=None):
    t = sc.t; br = math.sin(t * 2.2)
    if ellie is None: ellie = sc.t >= TL["door"] + 3.0 or sc.hook
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 640 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if ellie: sc.actor("ellie", "ellie", EX, FL, ES, z=2, mirror=True, arm=30 + 10 * br, arm_l=-30, look=(-10, 4))

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]

V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 300), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

def ingredients(sc, dough=True, sauce=True, cheese=True, bowls=True):
    def f(img, d):
        if bowls:
            for k, (kind, x) in enumerate((("tom", 1140), ("mush", 1250), ("pep", 1490), ("olive", 1600))): bowl(d, x, 712, kind, 4, 0.8)
        if dough: dough_ball(d, TBX, 740)
        if sauce: sauce_bottle(d, 1550, 722, 0.7)
        if cheese: cheese_block(d, 1190, 728, 0.8)
    sc.table.append(f)

@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc)
    if 0.8 < u < 4.4: sc.A["kid"].update(arm=160, arm_l=-160, look=(0, -24), feet=hop(u, 7, 50), laugh=u > 2.4)
    if 4.6 < u < 8.0: sc.A["papa"].update(arm=160, arm_l=-160, laugh=u > 5.6)
    if 5.4 < u < 7.6: sc.word("PIZZA!", 1370, 420, 140, RED, u - 5.4)
    if u > 10.4: sc.A["frog"].update(feet=FL + 5 - abs(math.sin((u - 10.4) * 5)) * 120)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "Papa's Pizza Party!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc); ingredients(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_door(sc):
    u, t = sc.u, sc.t; cast(sc, ellie=False); ingredients(sc)
    sc.door = ease(clamp((u - 1.6) / 0.6))
    if u < 1.6:
        for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1)
        sc.word("DING-DONG!", 1790, 200, 90, ORANGE, u - 0.3)
    if 2.0 < u:
        q = clamp((u - 2.0) / 2.4); x = 2050 + (EX - 2050) * ease(q)
        sc.actor("ellie", "ellie", x, FL, ES, z=2, mirror=True, arm=150 if u > 4.4 else 40, arm_l=-150 if u > 4.4 else -30, look=(-20, 0),
                 trunk=1.0 if 2.3 < u < 4.0 else 0.0, flap=1.0 if u > 4.0 else 0.0, run=1.0 if q < 1 else 0.0, laugh=6.0 < u < 8.0)
        if 2.3 < u < 4.0: sc.word("TOOT-TOOT!", 1480, 240, 110, ELC, u - 2.3)
        if 4.4 < u < 8.0: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "ELLIE", "is back to help!", u - 4.4, ELC))
    if 7.4 < u < 10.0: sc.A["kid"].update(arm=160, arm_l=-160, feet=hop(u), laugh=True)
    P = sc.A["papa"]
    if 9.4 < u < 11.0:   # the chef hat flies from Ellie's trunk to Papa's head
        q = clamp((u - 9.8) / 1.0); sx, sy = S.ellie_tip(EX, FL, ES, 1.0, True, t)
        hx, hy = P["x"], B.head_y(PS, FL) - 230 * PS + 18
        x = sx + (hx - sx) * q; y = sy + (hy - sy) * q - 260 * math.sin(q * math.pi)
        sc.over.append(lambda img, d: chef_hat(d, x, y, 0.62 * PS / 0.74))
        sc.A["ellie"].update(trunk=1.0 if u < 10.0 else 0.0)
    if u > 11.0:
        sc.hat = True; P.update(arm=150, arm_l=-150, laugh=u < 12.0)
        if u < 12.4: sc.word("PLOP!", P["x"], 230, 100, GREEN, u - 11.0)

@v
def V_song1(sc):
    t = sc.t; cast(sc); ingredients(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1), ("ellie", 0.5)):
        A_ = sc.A[nm]
        A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
        if nm != "ellie": A_.update(tilt=6 * sw * (1 if nm == "kid" else -1))
    sc.A["ellie"].update(flap=0.6, trunk=1.0 if li in (0, 4) else 0.0)
    if li in (2, 6):
        P = sc.A["papa"]; P.update(arm=170, arm_l=-40)
        hx, hy = hand(P); sc.over.append(lambda img, d: dough_disc(d, hx, hy - 40 - 20 * abs(math.sin(ph * math.pi)), 70, t))
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

TOUR = [(0.6, TBX, 730, "DOUGH", DOUGH), (3.4, 1550, 650, "SAUCE", RED), (6.2, 1190, 700, "CHEESE", YEL), (9.0, 1370, 700, "TOPPINGS", GREEN)]
@v
def V_tour(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc)
    for (st, x, y, word, col) in TOUR:
        if st < u < st + 2.8:
            sc.over.append(lambda img, d, x=x, y=y: S.ring(d, x, y, 110 if word != "TOPPINGS" else 260, BLUE))
            sc.word(word, x if word != "TOPPINGS" else 1370, 520, 100, col if col != DOUGH else ORANGE, u - st)
            sc.A["star"].update(x=x - 160, feet=560 + 20 * math.sin(t * 3))
            for nm in ("kid", "papa"): sc.A[nm].update(look=(30, 10))
    if u > 12.0: sc.A["papa"].update(arm=160, arm_l=-160, laugh=True)

PLAN = [("1", "dough"), ("2", "sauce"), ("3", "cheese"), ("4", "toppings")]
def plan_icon(d, i, cx, cy, s):
    if i == 0: dough_ball(d, cx, cy + 20 * s, 50 * s)
    elif i == 1: sauce_bottle(d, cx, cy + 90 * s, 0.7 * s)
    elif i == 2: cheese_block(d, cx, cy + 40 * s, 1.1 * s)
    else: topping(d, cx - 30 * s, cy, 1.2 * s, "tom"); topping(d, cx + 30 * s, cy + 10 * s, 1.2 * s, "mush"); topping(d, cx, cy + 40 * s, 1.2 * s, "olive")
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc)
    sc.A["papa"].update(arm=150, arm_l=-30, look=(20, -20))
    if 1.6 < u < 9.6: sc.ui.append(lambda img, d: ST.quiz_cards(img, d, W, 300, PLAN, u - 1.6, None, plan_icon, cw=280, ch=260))
    if 5.0 < u < 9.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 520), "...then BAKE!", 90, ORANGE, pop(u - 5.0, 0.3)))
    if u > 7.4: sc.A["ellie"].update(trunk=1.0, flap=1.0, arm=150, arm_l=-40)

# ---------------- the tries ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc, dough=u < 1.4 and not sc.hook); P = sc.A["papa"]
    if not sc.hook: badge_ui(sc, 1, "DOUGH SPIN!")
    if u < SPLAT_U:
        P.update(arm=170, arm_l=-40, look=(0, -30))
        hx, hy = hand(P)
        if 1.4 < u < 8.4:
            r = 50 + 100 * clamp((u - 2.0) / 6.4); spin = 1 + 2 * clamp((u - 2.0) / 6.4)
            P.update(tilt=4 * math.sin(u * 10) * clamp((u - 5) / 3), feet=FL - 10 * abs(math.sin(u * 8)) * (u > 5))
            sc.over.append(lambda img, d: dough_disc(d, hx + 6 * math.sin(u * 9), hy - 30, r, t, spin))
            if 4.6 < u < 8.4: sc.word("FASTER!", 1300, 380 + 30 * (int(u * 2) % 2), 110, RED, (u - 4.6) % 1.0)
        elif u >= 8.4:      # flies up ... and comes down
            q = u - 8.4
            if q < 0.8: y = hy - 30 - 900 * (q / 0.8) * (2 - q / 0.8)
            else: z = (q - 0.8) / (SPLAT_U - 9.2); y = hy - 930 + (B.head_y(PS, FL) + 30 - (hy - 930)) * z * z
            r = 150; sc.over.append(lambda img, d: dough_disc(d, P["x"] + 10, y, r, t, 2.5))
            P.update(arm=170, arm_l=-170, look=(0, -40), mouth=0.9 if q > 0.6 else None, brows=1)
            if P.get("mouth") is None: P.pop("mouth", None)
            if q > 0.5: sc.A["kid"].update(look=(30, -40), brows=1, arm=160, arm_l=60)
    else:
        q = u - SPLAT_U
        if q < 3.6:       # dough mask: Papa stumbles around
            x = PX + 90 * math.sin(q * 2.2); P.update(x=x, arm=110 + 20 * math.sin(q * 6), arm_l=-110 - 20 * math.sin(q * 6), tilt=6 * math.sin(q * 4), feet=FL - 12 * abs(math.sin(q * 7)))
            sc.over.append(lambda img, d: face_mask(d, P))
            if q < 0.8:
                if not sc.hook: sc.word("SPLAT!", P["x"], 230, 140, ORANGE, q)
                sc.shake = 16 * (1 - q / 0.8)
            sc.A["kid"].update(arm=160, arm_l=-160, laugh=q > 1.0, feet=hop(u) if q > 1.0 else FL)
            if q > 2.6:
                sc.A["ellie"].update(point=1.0, puff=0.0, flap=0.6, trunk=0.0)
                tx, ty = S.ellie_tip(EX, FL, ES, 0.0, True, t, point=1.0)
                sc.over.append(lambda img, d: wind(d, tx - 40, ty - 60, -1, -t, 5, 500, 120, (255, 245, 210)))
        elif q < 4.4:     # SHLOOP: the dough flies off Papa's face onto the table
            z = (q - 3.6) / 0.8; sx, sy = P["x"] + 10, B.head_y(PS, FL) + 30
            x = sx + (TBX - sx) * z; y = sy + (TBY - sy) * z - 200 * math.sin(z * math.pi)
            sc.over.append(lambda img, d: dough_disc(d, x, y, 150 - 20 * z, t, 1.0))
            sc.word("SHLOOP!", 1200, 360, 110, ELC, q - 3.6); sc.A["ellie"].update(point=1.0)
            P.update(brows=1, mouth=0.9, arm=160, arm_l=-160)
        else:
            sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.0, 0.0, (), hole=True))
            P.update(look=(40, 20), arm=110, brows=1)
            if q > 6.0: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))
            if q > 7.0: P.update(laugh=True, arm=150, arm_l=-150, brows=0)

def face_mask(d, P):
    hx = P["x"] + (6 if P.get("mirror") else -6); hy = B.head_y(PS, P["feet"])
    r = 190 * PS / 0.74
    d.ellipse([hx - r - 5, hy - r * 0.92 - 5, hx + r + 5, hy + r * 0.85 + 5], fill=OUTL)
    d.ellipse([hx - r, hy - r * 0.92, hx + r, hy + r * 0.85], fill=DOUGH)
    for j in range(3): a = j * 2.1 + 0.4; d.arc([hx - r * 0.7, hy - r * 0.6, hx + r * 0.7, hy + r * 0.6], math.degrees(a), math.degrees(a) + 40, fill=CRUST, width=6)
    d.ellipse([hx - 60, hy - 10, hx - 30, hy + 20], fill=(225, 200, 150)); d.ellipse([hx + 30, hy - 10, hx + 60, hy + 20], fill=(225, 200, 150))

def sauce_face(d, P, k=1.0):
    hx = P["x"]; hy = B.head_y(PS, P["feet"]); rnd = random.Random(3)
    for j in range(9):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0, 120) * k; cs = rnd.uniform(30, 60) * k
        cx, cy = hx + rr * math.cos(a), hy + 20 + rr * math.sin(a) * 0.8
        d.ellipse([cx - cs, cy - cs, cx + cs, cy + cs], fill=SAUCE)
    for j in range(5): x = hx - 100 + j * 50; d.ellipse([x - 10, hy + 120 + (j % 2) * 30, x + 10, hy + 150 + (j % 2) * 30], fill=SAUCE)

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc, dough=False, sauce=False); P = sc.A["papa"]; badge_ui(sc, 2, "SAUCE!")
    sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.25 if u > 8.4 else 0.0, 0.0, (), hole=True))
    P.update(x=1010)
    if u < 7.0:
        P.update(arm=30, arm_l=-80, look=(30, 10))
        hx, hy = hand(P, left=True)
        ang = 1.45 + 0.1 * math.sin(u * 8) * (u > 5)
        shake = 30 * math.sin(u * 22) if 5.0 < u < 7.0 else 0
        sc.over.append(lambda img, d: sauce_bottle(d, hx - 40 + shake, hy - 30, 0.9, ang))
        if 2.2 < u < 5.0: sc.word("SQUEEZE!", 1300, 420, 100, RED, (u - 2.2) % 0.7)
        if 5.0 < u < 7.0: sc.word("SHAKE!", 1300, 420, 100, ORANGE, u - 5.0)
    elif u < 8.4:     # looks into the nozzle
        P.update(arm=140, arm_l=-30, look=(0, -20), brows=1)
        sc.over.append(lambda img, d: sauce_bottle(d, P["x"] + 120, B.head_y(PS, FL) + 30, 0.9, -2.2 + 0.4))
    elif u < 13.0:
        P.update(arm=150, arm_l=-150, brows=1, mouth=0.9 if u < 10 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        hx, hy = hand(P)
        sc.over.append(lambda img, d: (sauce_face(d, P), sauce_bottle(d, hx - 30, hy, 0.9, -0.6)))
        if u < 9.6: sc.word("SPLURT!", P["x"], 230, 140, RED, u - 8.4); sc.shake = 12 * (1 - (u - 8.4) / 1.2)
        if u > 10.0: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))
    else:             # Ellie washes Papa's face with her trunk
        q = u - 13.0; k = 1 - clamp(q / 2.4)
        sc.A["ellie"].update(trunk=1.0, point=0.0, flap=0.6)
        tx, ty = S.ellie_tip(EX, FL, ES, 1.0, True, t)
        fx, fy = P["x"] + 30, B.head_y(PS, FL)
        def spray(img, d):
            if q < 2.6:
                for j in range(14):
                    z = ((q * 3 + j / 14) % 1); x = tx + (fx - tx) * z; y = ty + (fy - ty) * z - 260 * math.sin(z * math.pi)
                    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(120, 200, 255), outline=OUTL, width=2)
            if k > 0: sauce_face(d, P, k)
            if q > 1.0: drops(d, P["x"], fy + 40, (q - 1.0) % 1.0)
        sc.over.append(spray)
        P.update(brows=1, blink=q < 2.4, arm=40, arm_l=-40)
        if q < 1.6: sc.word("SPLOOSH!", 1300, 360, 110, BLUE, q)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc, dough=False, sauce=False)
    sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.25, 0.0, (), hole=True))
    for st in (2.8, 6.6):
        if st < u < st + 1.8:
            sc.word("PIZZA!", W / 2, 300, 170 if st > 5 else 140, RED, u - st)
            for nm in ("kid", "papa", "ellie"): sc.A[nm].update(arm=165, arm_l=-165, mouth=0.9)
    if 10.0 < u < 13.4:
        sc.word("SPIN!", W / 2, 300, 150, PURP, u - 10.0)
        for nm in ("kid", "papa", "ellie"):
            a_ = sc.A[nm]; a_.update(mirror=int(u * 6) % 2 == 0, arm=150, arm_l=-150, laugh=True)
        sc.A["frog"].update(rot=u * 400 % 360)

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc, dough=False, sauce=False); F = sc.A["frog"]
    sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.25, 0.0, (), hole=True))
    if u < 2.4:
        q = clamp((u - 0.8) / 1.0); F.update(x=FX + (1490 - FX) * q, feet=FL + 5 + (700 - FL - 5) * q - 300 * math.sin(q * math.pi), s=FS - 0.22 * q)
    elif u < 11.0:
        F.update(x=1490, feet=704, s=0.28, z=0)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, 10), brows=1)
        if 3.0 < u < 10.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy? Can YOU find him?", u - 3.0, 95, size=56))
        if 10.0 < u < 11.0:
            P = sc.A["papa"]; P.update(x=PX + 300 * ease(clamp((u - 10.0) / 0.6)), arm=70, look=(30, 20))
    else:
        q = u - 11.0; P = sc.A["papa"]; P.update(x=PX + 300, arm=150, arm_l=-150, brows=1, mouth=0.9 if q < 1.5 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        hx_, hy_ = P["x"], B.head_y(PS, FL) - 230 * PS - 105
        z = clamp(q / 0.7); F.update(x=1490 + (hx_ - 1490) * z, feet=704 + (hy_ - 704) * z - 280 * math.sin(z * math.pi), s=0.28 + 0.12 * z, z=6)
        if q < 1.4: sc.word("RIBBIT!", 1300, 330, 110, GREEN, q)
        if q > 2.0: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u)); P.update(laugh=True)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.3, GREEN, y=300))

CHEESE_STORM = (6.8, 11.2)
def cheese_snow(d, t, k=1.0, seed=3):
    rnd = random.Random(seed)
    for j in range(int(170 * k)):
        x0 = rnd.uniform(-100, W + 100); sp = rnd.uniform(120, 260); ph = rnd.uniform(0, 1)
        y = (ph * (H + 200) + t * sp) % (H + 200) - 100; x = x0 + 40 * math.sin(t * 2 + j)
        r = rnd.uniform(10, 22); d.rounded_rectangle([x - r, y - r * 0.4, x + r, y + r * 0.4], radius=4, fill=CHEESE if j % 2 else CHEESE2)
def cheese_piles(d, sc, k):
    if k <= 0: return
    for nm in ("papa", "kid", "ellie"):
        a_ = sc.A.get(nm)
        if not a_ or a_.get("hide"): continue
        hx, hy = ST.head_top(a_); r = 70 * k * (1.4 if nm == "papa" else 1.0)
        d.ellipse([hx - r * 1.3, hy - r * 0.6 + 20, hx + r * 1.3, hy + r * 0.5 + 20], fill=CHEESE, outline=OUTL, width=3)
    d.ellipse([TBX - 260 * k, 700 - 60 * k, TBX + 260 * k, 760], fill=CHEESE2, outline=OUTL, width=3)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc, dough=False, sauce=False, cheese=False); P = sc.A["papa"]; badge_ui(sc, 3, "CHEESE!")
    sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.25, 0.3 if u > 3 else 0.0, (), hole=True))
    P.update(x=1050, arm=100, arm_l=-60, look=(30, 20))
    hx, hy = hand(P); rate = 8 if u < 6.4 else 30
    if u < 11.2:
        g = math.sin(u * rate) * (1.0 if u > 2.0 else 0.0)
        sc.over.append(lambda img, d: (grater(d, hx + 30, hy + 60, 0.9), cheese_block(d, hx + 30 + 30 * g, hy - 10, 0.6)))
        if u > 6.4: P.update(tilt=5 * math.sin(u * 30), brows=1)
    if CHEESE_STORM[0] < u < CHEESE_STORM[1] + 1.5:
        k = clamp((u - CHEESE_STORM[0]) / 1.0) * (1 - clamp((u - CHEESE_STORM[1]) / 1.5))
        sc.over.append(lambda img, d: cheese_snow(d, t, k))
        if u < 8.6: sc.word("WHOOSH!", W / 2, 300, 130, YEL, u - CHEESE_STORM[0])
    pk = clamp((u - 7.6) / 3.0) * (1 - clamp((u - 15.4) / 0.6))
    sc.over.append(lambda img, d: cheese_piles(d, sc, pk))
    if 11.2 < u < 15.4:
        P.update(arm=20, arm_l=-20, brows=1, look=(0, 10))
        sc.over.append(lambda img, d: d.ellipse([P["x"] - 200, 380, P["x"] + 200, FL], fill=(255, 225, 110, 0), outline=None) if False else None)
    if 15.4 < u < 16.4:      # shakes it off like a puppy
        P.update(tilt=12 * math.sin(u * 40), laugh=True); sc.word("BRRR!", P["x"], 260, 110, ORANGE, u - 15.4)
    if u > 16.4: P.update(laugh=True, arm=150, arm_l=-150); sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))

@v
def V_bonk(sc):
    cast(sc); ingredients(sc, dough=False, sauce=False, cheese=False); P = sc.A["papa"]; P.update(x=1050)
    sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.25, 0.3, (), hole=True, mess=0.5))
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

TOSS = [(2.0, "tom", (1720, 380)), (2.8, "mush", (0, 0)), (3.6, "pep", (300, 250)), (4.4, "olive", (1450, 120)),
        (5.2, "tom", TOM_FLOOR), (6.0, "mush", (0, 0)), (6.8, "olive", (1000, 260)), (7.6, "tom", (600, 840))]
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc, dough=False, sauce=False, cheese=False); P = sc.A["papa"]; badge_ui(sc, 4, "TOPPINGS!")
    sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.25, 0.3, (), hole=True, mess=0.5))
    P.update(x=620, arm=70, arm_l=-30, look=(30, -10))
    hat_x, hat_y = P["x"], B.head_y(PS, FL) - 230 * PS - 110
    landed = []
    for j, (st, kind, tgt) in enumerate(TOSS):
        if kind == "mush" and tgt == (0, 0): tgt = (hat_x - 40 + j * 10, hat_y) if j == 1 else S.ellie_tip(EX, FL, ES, 1.0, True, t)
        if u < st: continue
        q = clamp((u - st) / 0.7); sx, sy = hand(P)
        x = sx + (tgt[0] - sx) * q; y = sy + (tgt[1] - sy) * q - 300 * math.sin(q * math.pi)
        landed.append((x, y, kind))
        if st < u < st + 0.3: P.update(arm=170)
    sc.over.append(lambda img, d: [topping(d, x, y, 1.3, k_) for (x, y, k_) in landed])
    if u > TOSS[5][0] + 0.7: sc.A["ellie"].update(trunk=1.0, brows=1)
    if 6.2 < u < 9.0: sc.A["kid"].update(arm=170, arm_l=-60)
    if 12.4 < u < 14.6: sc.word("ZERO!", TBX, 520, 160, RED, u - 12.4); sc.A["kid"].update(arm=160, arm_l=-160, laugh=True)
    if u > 15.0: P.update(brows=1, look=(30, 20), arm=20, arm_l=-20)

def floor_tomato(sc):
    if sc.t > TL["try4"] + TOSS[4][0] + 0.7 and sc.t < TL["twist"] + 3.6: sc.table.append(lambda img, d: topping(d, TOM_FLOOR[0], TOM_FLOOR[1], 1.3, "tom"))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc, dough=False, sauce=False, cheese=False)
    sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.25, 0.3, (), hole=True, mess=1.0))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(0, 14), arm=12, arm_l=-12, tilt=4 if nm == "kid" else -4)
    sc.A["papa"].update(x=620); sc.A["ellie"].update(look=(-20, 10))
    sc.A["frog"].update(feet=FL + 5); sc.A["star"].update(feet=420 + 10 * math.sin(t))

LEX = 1720
def lesson_pizza(u):
    """(r, sauce, cheese, show_ball) of the new pizza in the lesson."""
    if u < 4.6: return None
    flat = clamp((u - 5.4) / 2.1)
    if flat <= 0: return (0, 0, 0, True)
    return (60 + 140 * ease(flat), clamp((u - 15.4) / 2.6), clamp((u - 19.2) / 2.8), False)
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); ingredients(sc, dough=False, sauce=False, cheese=False)
    E_ = sc.A["ellie"]; P = sc.A["papa"]; E_.update(x=LEX); P.update(x=1000)
    if u < 2.2: sc.table.append(lambda img, d: pizza(d, TBX, TBY, 170, SQ, 0.25, 0.3, (), hole=True, mess=1.0))
    elif u < 3.4:     # Ellie blows the mess away
        q = u - 2.2; E_.update(point=1.0, flap=1.0)
        sc.table.append(lambda img, d: pizza(d, TBX - 900 * q * q, TBY - 300 * q, 170 * (1 - q * 0.5), SQ, 0.25, 0.3, (), hole=True, mess=1.0))
        sc.over.append(lambda img, d: wind(d, 1600, 700, -1, t, 6, 600, 120)); sc.word("FWOOSH!", 1200, 480, 100, ELC, q)
    lp = lesson_pizza(u)
    if lp is not None:
        r, sa, ch, ball = lp
        if ball: sc.table.append(lambda img, d: dough_ball(d, TBX, 740, 52))
        else: sc.table.append(lambda img, d: pizza(d, TBX, TBY, r, SQ, sa, ch, ()))
    if 3.8 < u < 4.8: P.update(arm=110, look=(30, 20))
    for k in range(3):     # PAT PAT PAT with the trunk
        st = 5.4 + k * 0.7
        if st < u < st + 0.7: E_.update(point=1.0 - abs(math.sin((u - st) / 0.7 * math.pi)) * 0.4); sc.word("PAT!", 1180 + 180 * k, 520, 90, ELC, u - st)
    if 5.0 < u < 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 150), "1  DOUGH", 110, ORANGE, pop(u - 5.0, 0.3)))
    def icon(d, i, cx, cy, s):
        if i == 0: cheese_block(d, cx, cy + 40 * s, 1.1 * s)
        elif i == 1: sauce_bottle(d, cx, cy + 90 * s, 0.7 * s)
        else: topping(d, cx - 30 * s, cy, 1.2 * s, "tom"); topping(d, cx + 30 * s, cy + 10 * s, 1.2 * s, "mush")
    def quiz(img, d):
        pick = 1 if u > 13.6 else None
        B.big_text(d, (W / 2, 110), "What goes on NEXT?", 96, RED, pop(u - 8.6, 0.3))
        ST.quiz_cards(img, d, W, 330, [("A", "cheese"), ("B", "sauce"), ("C", "toppings")], u - 9.0, pick, icon, cw=320, ch=260)
        if 10.6 < u < 13.6: B.big_text(d, (W / 2, 540), str(3 - min(2, int(u - 10.6))), 100, GREEN, pop((u - 10.6) % 1, 0.25))
    if 8.6 < u < 15.2: sc.ui.append(quiz)
    if 15.4 < u < 18.4:
        P.update(x=1060, arm=100, look=(30, 20)); hx, hy = hand(P)
        sc.over.append(lambda img, d: (d.line([(hx, hy), (hx + 60 + 30 * math.cos(u * 8), hy + 60 + 10 * math.sin(u * 8))], fill=OUTL, width=10), d.ellipse([hx + 40 + 30 * math.cos(u * 8), hy + 50 + 10 * math.sin(u * 8), hx + 80 + 30 * math.cos(u * 8), hy + 74 + 10 * math.sin(u * 8)], fill=SAUCE, outline=OUTL, width=3)))
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 150), "2  SAUCE", 110, RED, pop(u - 15.4, 0.3)))
    if 19.0 < u < 22.2:     # cheese rain from the trunk
        E_.update(trunk=1.0, flap=0.6); tx, ty = S.ellie_tip(LEX, FL, ES, 1.0, True, t)
        def rain(img, d):
            rnd = random.Random(7)
            for j in range(30):
                ph = (u * 1.4 + j / 30) % 1; x = tx + (TBX - tx) * ph + rnd.uniform(-120, 120) * ph; y = ty - 120 * math.sin(ph * math.pi) + (TBY - ty) * ph
                d.rounded_rectangle([x - 14, y - 6, x + 14, y + 6], radius=3, fill=CHEESE if j % 2 else CHEESE2, outline=OUTL, width=2)
        sc.over.append(rain)
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 150), "3  CHEESE", 110, (230, 170, 20), pop(u - 19.0, 0.3)))
    if u > 22.0:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        E_.update(trunk=1.0, flap=1.0)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "STEP BY STEP!", u + 0.3, ELC, y=300))

def song2_plops():
    out = []
    for li, items in FACE.items():
        L = L2[li]
        for j in range(len(items)): out.append(L["t0"] + j * (L["t1"] - L["t0"]) / (len(items) + 0.5))
    return out
def song2_tops(t):
    tops = []
    for li, items in FACE.items():
        L = L2[li]
        for j, it in enumerate(items):
            if t >= L["t0"] + j * (L["t1"] - L["t0"]) / (len(items) + 0.5): tops.append(it)
    return tops
@v
def V_song2(sc):
    t = sc.t; cast(sc); ingredients(sc, dough=False, sauce=False, cheese=False)
    b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t); li = L["li"] if L is not None else -1
    tops = song2_tops(t); extra = clamp((t - L2[6]["t0"]) / 2.0) if t > L2[6]["t0"] else 0.0
    sc.table.append(lambda img, d: pizza(d, TBX, TBY, 200, SQ, 1.0, 1.0 + extra * 0.0, tops))
    E_ = sc.A["ellie"]; E_.update(x=LEX, flap=0.5, arm=150 + 20 * sw, arm_l=-150 + 20 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20)
    if li in (1, 2, 3, 5): E_.update(point=0.7 + 0.3 * math.sin(ph * math.pi), arm=40, arm_l=-40)
    if li in (0, 4): E_.update(trunk=1.0)
    for nm, base in (("kid", 0), ("papa", 1)):
        sc.A[nm].update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, tilt=6 * sw * (1 if nm == "kid" else -1), feet=FL - abs(math.sin(ph * math.pi + base)) * 26, look=(30, 10))
    sc.A["papa"].update(x=1000); sc.A["kid"].update(x=600)
    sc.A["frog"].update(x=760, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    if li in (0, 4) and L is not None and t - L["t0"] < 1.6: sc.word("TOOT-TOOT!", 1500, 300, 110, ELC, t - L["t0"])
    sc.cam = (1.18, 1120, 620)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "TOPPING SONG!", sc.u + 0.5, ELC, y=300))

@v
def V_bake(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; ingredients(sc, dough=False, sauce=False, cheese=False)
    if u < 3.2:      # Papa carries the pizza to the oven
        q = ease(clamp((u - 0.4) / 2.6)); P.update(x=1100 - (1100 - 640) * q, arm=150, arm_l=-150, mirror=False, feet=hop(u, 8, 10))
        hx, hy = P["x"], B.head_y(PS, FL) - 260
        sc.over.append(lambda img, d: pizza(d, hx, hy, 150, 0.3, 1.0, 1.0, ALL_FACE))
    elif u < 4.0:
        q = (u - 3.2) / 0.8; P.update(x=640, arm=80, arm_l=-80, mirror=False)
        sc.over.append(lambda img, d: pizza(d, 640 - 220 * q, 600 - 20 * q, 150 - 50 * q, 0.3, 1.0, 1.0, ALL_FACE))
    else: P.update(x=640, mirror=False, look=(-30, 10))
    sc.oven_pizza = 4.0 <= u < 12.0; sc.oven = clamp((u - 4.0) / 7.0)
    for k in range(5):
        st = 6.0 + k
        if st < u < st + 1.0: sc.ui.append(lambda img, d, k=k, st=st: B.big_text(d, (W / 2, 260), str(5 - k), 180, [RED, ORANGE, YEL, GREEN, BLUE][k], pop(u - st, 0.25)))
    if 11.4 < u < 13.0: sc.word("DING!", 420, 380, 130, ORANGE, u - 11.4)
    if u > 12.0:      # the GIANT pizza pops out of the oven
        q = clamp((u - 12.0) / 0.8); r = 100 + 160 * ease(q); y = 600 - 260 * math.sin(q * math.pi / 2)
        sc.over.append(lambda img, d: pizza(d, 520 + 120 * q, y, r, 0.35 + 0.65 * q * 0, 1.0, 1.0, ALL_FACE, baked=1.0))
        P.update(arm=165, arm_l=-165, brows=1, mouth=0.9 if u < 14.4 else None, mirror=True)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u > 12.8: sc.word("GIANT!", 1000, 250, 140, RED, u - 12.8)
        sc.A["kid"].update(arm=170, arm_l=-170, brows=1, look=(30, -20))
    floor_tomato(sc)

def wheel(d, x, y, r, rot, frog=False):
    pizza(d, x, y, r, 1.0, 1.0, 1.0, ALL_FACE, rot=rot, baked=1.0)
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; ingredients(sc, dough=False, sauce=False, cheese=False)
    E_ = sc.A["ellie"]; floor_tomato(sc); R = 230
    if u < 3.6:       # carrying the giant pizza (front view) over his head
        P.update(x=640 + (TOM_FLOOR[0] - 640) * ease(clamp((u - 1.0) / 2.6)), arm=170, arm_l=-170, mirror=True, feet=hop(u, 8, 10), laugh=u < 2)
        sc.over.append(lambda img, d: wheel(d, P["x"], B.head_y(PS, FL) - 300, R, 0.0))
    elif u < 5.0:     # SQUISH: slips on the tomato
        q = (u - 3.6) / 1.4; P.update(x=TOM_FLOOR[0], rot=-60 * math.sin(q * math.pi / 2), cy=FL - 330, arm=175, arm_l=-175, mouth=1.0, brows=1)
        px_, py_ = TOM_FLOOR[0] + 200 * q, B.head_y(PS, FL) - 300 + (FL - R - B.head_y(PS, FL) + 300) * q * q
        sc.over.append(lambda img, d: wheel(d, px_, py_, R, q * 2))
        if q < 0.6: sc.word("SQUISH!", TOM_FLOOR[0], 860, 100, RED, q * 1.4)
    else:
        q = u - 5.0
        P.update(x=TOM_FLOOR[0], rot=-60 if q < 1.6 else 0, cy=FL - 330 if q < 1.6 else None, arm=175, arm_l=-175, mouth=0.9 if q < 4 else None, brows=1, feet=FL)
        if q >= 1.6: P.pop("rot", None); P.pop("cy", None)
        if P.get("mouth") is None: P.pop("mouth", None)
        x = TOM_FLOOR[0] + 200 + (1790 - TOM_FLOOR[0] - 200) * clamp(q / 2.4) ** 1.4
        if q < 3.0:
            if q > 2.4: x = 1790 + 400 * (q - 2.4)
            sc.over.append(lambda img, d: wheel(d, x, FL - R, R, x / R))
        if 2.4 < q < 3.0: sc.shake = 12; sc.word("BANG!", 1790, 300, 120, ORANGE, q - 2.4)
        sc.door = 1.0 if q > 2.4 else 0.0
        if 3.4 < q < 6.0: sc.word("THE PIZZA!", 1300, 260, 130, RED, q - 3.4)
        for nm in ("kid",): sc.A[nm].update(arm=170, arm_l=-170, brows=1, look=(30, -10))
        if q > 7.6:     # Barsy hops onto Ellie
            z = clamp((q - 7.6) / 0.8); E_.update(x=EX - 200, trunk=0.0, flap=1.0)
            sc.A["kid"].update(x=BX + (EX - 150 - BX) * ease(z), feet=FL - 250 * z - 300 * math.sin(z * math.pi), s=KS - 0.07 * z, z=3 if z < 0.6 else 1)
        if q > 10.4:    # everybody runs out of the door
            z = clamp((q - 10.4) / 2.4)
            P.update(x=TOM_FLOOR[0] + 1100 * z, feet=hop(u, 10, 20)); E_.update(x=EX - 200 + 700 * z, run=1.0)
            sc.A["kid"].update(x=EX - 150 + 700 * z); sc.A["star"].update(x=640 + 1500 * z)
            sc.A["frog"].update(x=FX + 1600 * z, feet=hop(u, 7, 120))

def chase_frog_on_pizza(u): return u > 16.4
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED; R = 170
    py = pizza_y(u, R); rot = sc.scroll / R
    def wl(img, d): wheel(d, PZX, py, R, rot)
    sc.over_first = wl
    # props in world coords
    for (ue, fn) in ((PUD_U, puddle), (BUMP_U, bump)):
        x = world_x(ue) - sc.scroll
        if -400 < x < W + 400: sc.back.append(lambda img, d, x=x, fn=fn: fn(d, x))
    sx = world_x(SLIDE_U) - sc.scroll
    if -600 < sx < W + 600: sc.back.append(lambda img, d: slide(d, sx))
    px = 1000 + 60 * math.sin(u * 0.7)
    sc.actor("papa", "papa", px, FL - abs(math.sin(u * 9)) * 26, PS, z=2, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), mirror=True, look=(30, 0),
             mouth=0.9 if u < 4 else None, brows=1)
    if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
    ex = 520 + (200 if u > 40 else 0) * clamp((u - 40) / 3)
    sc.actor("ellie", "ellie", ex, FL, ES, z=2, mirror=False, run=1.0, arm=60, arm_l=-60, flap=0.6, look=(20, -10), trunk=1.0 if 40.4 < u < 42.0 else 0.0)
    sc.actor("kid", "kid", ex - 20, FL - 170 - abs(math.sin(u * 8)) * 10, 0.55, z=1, mirror=True, arm=150, arm_l=-150, look=(30, -20), noshadow=True)
    sc.actor("star", "star", ex - 260 + 30 * math.sin(u * 2), 380 + 30 * math.sin(u * 3), 50, z=4, rot=u * 2)
    if not chase_frog_on_pizza(u):
        hx, hy = px, B.head_y(PS, FL) - 230 * PS - 120
        sc.actor("frog", "frog", hx, hy + 10 - abs(math.sin(u * 9)) * 26, 0.38, z=6, noshadow=True)
    else:
        q = clamp((u - 16.4) / 0.8)
        fx = px + (PZX - px) * q; fy = (B.head_y(PS, FL) - 140) + (py - R + 10 - B.head_y(PS, FL) + 140) * q - 250 * math.sin(q * math.pi)
        if q >= 1: fy = py - R + 12 - abs(math.sin(u * 14)) * 14
        sc.actor("frog", "frog", fx, fy, 0.42, z=6, noshadow=True, rot=8 * math.sin(u * 14))
    if PUD_U < u < PUD_U + 2.2:
        q = u - PUD_U; sc.over.append(lambda img, d: drops(d, PZX, FL - 20, q % 1.0, 10))
        if q > 1.0: sc.over.append(lambda img, d: drops(d, px, FL - 20, (q - 1.0) % 1.0, 10)); sc.word("SPLASH!", px, 300, 120, BLUE, q - 1.0)
    if PUD_U + 1.2 < u < PUD_U + 6.0: sc.over.append(lambda img, d: drops(d, px, B.head_y(PS, FL) - 100, ((u - PUD_U) * 1.5) % 1.0, 3))
    if BUMP_U < u < BUMP_U + 1.4: sc.word("BOING!", PZX, 260, 120, GREEN, u - BUMP_U)
    if 20.8 < u < 26.0:     # a bird steals an olive
        q = clamp((u - 20.8) / 1.2); bx = 2100 + (PZX + 60 - 2100) * ease(q); by = 120 + (py - 60 - 120) * ease(q)
        if u > 22.2: bx = PZX + 60 + (u - 22.2) * 500; by = py - 60 - (u - 22.2) * 300
        def bd(img, d, bx=bx, by=by):
            bird(d, bx, by, 1.1, t)
            if u > 22.2: topping(d, bx + 70, by - 10, 1.0, "olive")
        sc.over.append(bd)
        if 21.6 < u < 23.0: sc.word("TWEET!", PZX + 200, 160, 90, BLUE, u - 21.6)
    if SLIDE_U + 0.8 < u < FLY_END: sc.word("WHEEE!", PZX, 140, 120, ORANGE, u - SLIDE_U - 0.8)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 600, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT PIZZA!", u + 0.3, RED, y=300))
    if u > 42.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Into the park!", u - 42.0, 95, size=60))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; R = 170
    sc.over_first = lambda img, d: wheel(d, PZX, FL - R, R, sc.scroll / R)
    sc.veil = 0.55
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1:
            L = S.ellie_layer(0.4 * s, t, trunk=1.0); sc_img[0].paste(L, (int(cx - L.width / 2), int(cy + 150 * s - L.height)), L)
        else: bird(d, cx - 20 * s, cy + 20 * s, 1.4 * s, t)
    sc_img = []
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who will CATCH the pizza?", 96, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Ellie's trunk"), ("C", "the bird")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

CATCH_U = 3.8
LANDX = 1180
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "park"; R = 170
    ex = (300 + (LANDX - 300) * ease(clamp((u - 0.6) / 2.4))) if u < 10 else LANDX
    E_ = sc.actor("ellie", "ellie", ex, FL - 20, ES, z=2, mirror=False, run=1.0 if 0.6 < u < 3.0 else 0.0, arm=150 if u > CATCH_U else 60, arm_l=-150 if u > CATCH_U else -60,
                  flap=1.0 if u > CATCH_U else 0.4, look=(-10, -30), trunk=1.0 if u > 2.8 else 0.0)
    sc.actor("kid", "kid", ex - 20, FL - 190, 0.55, z=1, mirror=True, arm=160, arm_l=-160, look=(30, -30), noshadow=True, laugh=u > CATCH_U + 0.6)
    px = 200 + 500 * ease(clamp(u / 3.0)); sc.actor("papa", "papa", px, FL - 20, PS, z=3, mirror=True, arm=160, arm_l=-160, mouth=0.9 if u < 3.4 else None, brows=u < CATCH_U, look=(30, -20), laugh=u > CATCH_U + 0.8)
    if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
    sc.actor("star", "star", 900 + 200 * math.sin(t * 0.8), 300, 55, z=4, rot=t)
    tx, ty = S.ellie_tip(LANDX, FL - 20, ES, 1.0, False, t)
    if u < 2.4:
        q = u / 2.4; x = -250 + (POND_X - 120 - -250) * q; y = FL - 20 - R - abs(math.sin(u * 7)) * 10
        sc.over_first = lambda img, d: wheel(d, x, y, R, x / R)
        fx, fy = x, y - R + 12
        if u < 2.0: sc.actor("frog", "frog", fx, fy, 0.42, z=6, noshadow=True)
        else:
            z = (u - 2.0) / 0.4; sc.actor("frog", "frog", fx - 300 * z, fy + (FL - fy) * z - 200 * math.sin(z * math.pi), 0.45, z=6)
    elif u < CATCH_U:     # hits the rock, flies over the pond ... onto Ellie's trunk
        q = (u - 2.4) / (CATCH_U - 2.4); x0, y0 = POND_X - 120, FL - 20 - R
        x = x0 + (tx - x0) * q + 300 * math.sin(q * math.pi); y = y0 + (ty - 40 - y0) * q - 460 * math.sin(q * math.pi)
        rr = R * (1 - 0.15 * q); sq = 1 - 0.7 * q
        sc.over_first = None; sc.over.append(lambda img, d: pizza(d, x, y, rr, sq, 1.0, 1.0, ALL_FACE, rot=u * 6, baked=1.0))
        sc.actor("frog", "frog", POND_X - 420, FL - 10 - abs(math.sin(u * 6)) * 40, 0.45, z=6)
        if u < 3.2: sc.word("NOOO!", 700, 250, 120, RED, u - 2.4)
    else:     # spinning on Ellie's trunk like a pizza chef
        q = u - CATCH_U
        sc.over.append(lambda img, d: pizza(d, tx, ty - 40 - 10 * math.sin(q * 6), 150, 0.3, 1.0, 1.0, ALL_FACE, rot=q * 9, baked=1.0))
        if q < 1.6: sc.word("CAUGHT IT!", 560, 260, 130, GREEN, q)
        sc.actor("frog", "frog", POND_X - 420, FL - 10 - abs(math.sin(u * 6)) * 60, 0.45, z=6)
        if 2.6 < q < 5.0: sc.word("SPIN! SPIN!", 1500, 300, 100, ELC, q - 2.6)
        if q > 1.0: sc.over.append(lambda img, d: K.confetti(d, tx, ty - 100, q - 1.0, 40, seed=6))
    if 8.4 < u < 13.2: sc.ui.append(lambda img, d: ST.caption(d, W, "It's B: Ellie's trunk! Did YOU get it right?", u - 8.4, 95, size=58, t_left=13.2 - u))
    if u > 17.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Back home for pizza!", u - 17.0, 95, size=60))

SLICE_T0 = 8.2
CUTS = (1.8, 3.0, 4.2, 5.4)
@v
def V_slices(sc):
    u, t = sc.u, sc.t; cast(sc); sc.hat = True; P = sc.A["papa"]; P.update(x=1000, arm=100, look=(30, 20))
    R = 260
    def pz(img, d):
        pizza(d, TBX, TBY - 20, R, 0.32, 1.0, 1.0, ALL_FACE, baked=1.0)
        for k, st in enumerate(CUTS):
            if u > st:
                q = clamp((u - st) / 0.6); a = k * math.pi / 4
                x0, y0 = TBX - R * math.cos(a), TBY - 20 - R * math.sin(a) * 0.32
                x1, y1 = TBX + R * math.cos(a), TBY - 20 + R * math.sin(a) * 0.32
                d.line([(x0, y0), (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q)], fill=OUTL, width=5)
                if q < 1: cutter(d, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 10, 0.8)
        for k in range(8):
            st = SLICE_T0 + k * 0.55
            if u > st and u < 14.0:
                a = (k + 0.5) * math.pi / 4; x = TBX + R * 0.6 * math.cos(a); y = TBY - 20 + R * 0.6 * math.sin(a) * 0.32
                B.big_text(d, (x, y - 30), str(k + 1), 70, [RED, BLUE, GREEN, ORANGE, PURP, ELC, RED, BLUE][k], pop(u - st, 0.25))
    sc.table.append(pz)
    if 1.6 < u < 7.0: P.update(arm=130)
    if u > 13.0:
        for nm in ("kid", "papa", "ellie"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        sc.word("EIGHT!", W / 2, 260, 150, RED, u - 13.0)

@v
def V_taste(sc):
    u, t = sc.u, sc.t; cast(sc); sc.hat = True; P = sc.A["papa"]; Kd = sc.A["kid"]; E_ = sc.A["ellie"]
    sc.table.append(lambda img, d: pizza(d, TBX, TBY - 20, 260, 0.32, 1.0, 1.0, ALL_FACE[:6], baked=1.0))
    px = 1000 if u < 2.0 else 1000 - 360 * ease(clamp((u - 2.0) / 3.4))
    if u > 5.6: px = 640
    P.update(x=px, arm=150, arm_l=-30, look=(30, 0), mirror=True)
    mx, my = px + 40, B.head_y(PS, FL) + 90
    if 2.0 < u < 5.6:     # SUPER stretchy cheese from the pizza to Papa's mouth
        def str_(img, d):
            pts = [(TBX - 150 + (mx - TBX + 150) * q, TBY - 30 + (my - TBY + 30) * q - 60 * math.sin(q * math.pi) * (1 + 0.3 * math.sin(u * 5))) for q in [k / 14 for k in range(15)]]
            d.line(pts, fill=OUTL, width=22, joint="curve"); d.line(pts, fill=CHEESE, width=14, joint="curve")
        sc.over.append(str_); P.update(mouth=0.3, brows=1)
        if u > 3.0: sc.word("STRETCH!", 900, 300, 110, YEL, u - 3.0)
    if 5.6 < u < 7.0: sc.word("BOING!", px, 260, 110, GREEN, u - 5.6); P.update(laugh=True)
    if u > 5.6: sc.over.append(lambda img, d: slice_(d, mx + 40, my + 40, 1.0, 0.4))
    Kd.update(x=BX); sc.over.append(lambda img, d: slice_(d, hand(Kd)[0], hand(Kd)[1] - 20, 0.9, -0.3))
    if u > 7.6: P.update(mouth=None, blink=True, laugh=False); sc.word("MMM!", px, 260, 110, ORANGE, u - 7.6) if u < 9.0 else None
    if P.get("mouth") is None: P.pop("mouth", None)
    if u > 8.0: E_.update(trunk=1.0, flap=1.0, laugh=True)
    if u > 8.0: tx, ty = S.ellie_tip(EX, FL, ES, 1.0, True, t); sc.over.append(lambda img, d: slice_(d, tx, ty - 30, 0.9, 0.0))
    if u > 10.6:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.hat = True
    sc.table.append(lambda img, d: pizza(d, TBX, TBY - 20, 260, 0.32, 1.0, 1.0, ALL_FACE[:6], baked=1.0))
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", BX), ("papa", PX - 100), ("ellie", EX)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm != "ellie": a_.update(tilt=8 * sw)
    sc.A["ellie"].update(flap=0.8, trunk=1.0 if li in (1, 5) else 0.0)
    if li in (2, 6):
        P = sc.A["papa"]; P.update(arm=170, arm_l=-40); hx, hy = hand(P)
        sc.over.append(lambda img, d: dough_disc(d, hx, hy - 40 - 20 * abs(math.sin(ph * math.pi)), 70, t))
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=240)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PIZZA PARTY!", sc.u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.hat = True
    sc.table.append(lambda img, d: pizza(d, TBX, TBY - 20, 260, 0.32, 1.0, 1.0, ALL_FACE[:6], baked=1.0))
    for nm in ("papa", "kid", "ellie"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ellie will be back! TOOT-TOOT!", 80, ELC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["ellie"].update(trunk=1.0)

# ---------------- frame ----------------
def draw_hat(img, d, a):
    if a is None or a.get("hide") or abs(a.get("rot", 0.0)) > 0.5: return
    s = a["s"]; x = a["x"] + (8 if a.get("mirror") else -8) * s / PS; y = B.head_y(s, a["feet"]) - 230 * s + 26 * s
    tl = a.get("tilt", 0.0); x += -math.sin(math.radians(tl)) * (a["feet"] - y) * 0.9
    chef_hat(d, x, y, 0.62 * s / 0.74)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.bg = "kitchen"; sc.scroll = 0.0; sc.hook = hook; sc.back = []
    sc.veil = 0.0; sc.table = []; sc.door = 0.0; sc.oven = 0.0; sc.oven_pizza = False; sc.over_first = None
    sc.hat = t >= HAT_T or hook
    V[beat](sc)
    if sc.bg == "kitchen": img = kitchen_bg(sc)
    elif sc.bg == "park": img = PARK.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.table: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300: ST.shadow(d, a, FL + 4, (190, 175, 155) if sc.bg == "kitchen" else (90, 160, 75))
    if sc.over_first: sc.over_first(img, d); d = ImageDraw.Draw(img)
    for a in acts:
        img = ST.draw_actor(img, a, t, MOUTH)
        if a["kind"] == "papa" and sc.hat: draw_hat(img, ImageDraw.Draw(img), a)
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
                if who == "papa" and sc.hat: hy -= 150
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
        img = S.hook_cam(img, t, PX, 520, 1.5, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "SPLAT!", ORANGE)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- thumbnails ----------------
def thumb_a(path):
    """Papa HUGE with the pizza dough SPLAT on his face, dough flying, Ellie laughing; 'PIZZA FACE?!'."""
    img = S.burst(W, H, (255, 220, 120), (232, 90, 60), 1150, 480).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 990, W, H], fill=(200, 185, 165)); d.line([(0, 990), (W, 990)], fill=OUTL, width=8)
    S.sticker(img, "papa", 1.05, 1150, 1180, 14, arm=150, arm_l=-150, brows=1); d = ImageDraw.Draw(img)
    hx, hy = 1150, B.head_y(1.05, 1180)
    r = 260; d.ellipse([hx - r - 8, hy - r * 0.92 - 8, hx + r + 8, hy + r * 0.85 + 8], fill=OUTL); d.ellipse([hx - r, hy - r * 0.92, hx + r, hy + r * 0.85], fill=DOUGH)
    for j in range(3): a = j * 2.1 + 0.4; d.arc([hx - r * 0.7, hy - r * 0.6, hx + r * 0.7, hy + r * 0.6], math.degrees(a), math.degrees(a) + 40, fill=CRUST, width=9)
    chef_hat(d, hx - 10, hy - r * 0.85 + 10, 1.0)
    for (x, y, k) in ((1650, 600, "tom"), (1720, 760, "mush"), (1550, 860, "olive"), (720, 860, "pep")): topping(d, x, y, 2.6, k)
    S.ellie_sticker(img, 0.6, 300, 1080, 14, trunk=1.0, flap=1.0, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PIZZA", "FACE?!"], 390, 40, [160, 170], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1690, 120, "SPLAT!", ORANGE, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """GIANT smiling pizza wheel rolling at us, Papa chasing, Ellie with Barsy riding; 'RUNAWAY PIZZA!'."""
    img = S.burst(W, H, (255, 230, 150), (255, 140, 60), 1100, 520).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 990, W, H], fill=(215, 210, 200)); d.line([(0, 990), (W, 990)], fill=OUTL, width=8)
    S.sticker(img, "papa", 0.62, 1700, 1000, 12, mouth=1.0, brows=1, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    pizza(d, 1100, 600, 380, 1.0, 1.0, 1.0, ALL_FACE, rot=-0.3, baked=1.0)
    for k in range(4): d.line([(1520 + 30 * k, 380 + 120 * k), (1600 + 30 * k, 380 + 120 * k)], fill=(255, 255, 255), width=16)
    S.ellie_sticker(img, 0.55, 300, 1080, 14, arm=150, arm_l=-150, mouth=1.0, flap=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["RUNAWAY", "PIZZA!"], 400, 40, [150, 170], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1680, 120, "STOP!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """Ellie spinning the happy-face pizza on her trunk tip, Papa amazed; 'PIZZA SPIN!'."""
    img = S.burst(W, H, (180, 230, 255), (60, 140, 215), 1250, 420).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 990, W, H], fill=(115, 195, 95)); d.line([(0, 990), (W, 990)], fill=OUTL, width=8)
    S.ellie_sticker(img, 1.0, 1250, 1180, 16, trunk=1.0, flap=1.0, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    tx, ty = S.ellie_tip(1250, 1180, 1.0, 1.0, False, 0.0)
    pizza(d, tx, ty - 60, 300, 0.4, 1.0, 1.0, ALL_FACE, baked=1.0)
    for k in range(3): d.arc([tx - 360 - k * 30, ty - 150 - k * 20, tx + 360 + k * 30, ty + 30 + k * 20], 200, 340, fill=(255, 255, 255), width=10)
    S.sticker(img, "papa", 0.62, 280, 1090, 12, mouth=1.0, brows=1, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PIZZA", "SPIN!"], 380, 40, [170, 170], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1700, 120, "TOOT!", BLUE, 1.2)
    return S.thumb_save(img, path)

# ---- cover D (used) ----
from PIL import ImageFilter
def _stick(img, L, x, feet, outline=14, rot=0.0):
    if abs(rot) > 0.1: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
def _glow_bg(c0, c1, cx, cy):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 250, 210), (255, 220, 120), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 1100, cy - 900, cx + 1100, cy + 900], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(160))); return img

def thumb_d(path):
    """(used) RUNAWAY PIZZA with a googly-eyed laughing pizza face: giant happy-face pizza wheel rolling fast through town, Froggy riding on top, Papa (chef hat) chasing
    in shock, Ellie with Barsy on her back, toppings flying, puddle splash."""
    img = _glow_bg((255, 170, 120), (255, 232, 180), 1050, 420); d = ImageDraw.Draw(img)
    for (x, y, s) in [(260, 150, 1.0), (1500, 120, 0.8)]: K.cloud(d, x, y, s)
    house(d, 1700, 900, 420, 300, (200, 230, 255), (90, 100, 140)); tree(d, 120, 900, 0.9)
    d.rectangle([0, 900, W, H], fill=(215, 210, 200)); d.line([(0, 900), (W, 900)], fill=OUTL, width=8)
    for k in range(5): d.line([(1340 + 40 * k, 470 + 110 * k), (1520 + 40 * k, 470 + 110 * k)], fill=(255, 255, 255), width=16)
    pizza(d, 1030, 640, 400, 1.0, 1.0, 0.55, (), baked=1.0)
    for (nx, ny, k) in ((-0.62, 0.05, "pep"), (0.62, 0.0, "pep"), (-0.3, -0.72, "mush"), (0.3, -0.72, "mush"), (-0.65, 0.55, "olive"), (0.65, 0.55, "olive")): topping(d, 1030 + nx * 320, 640 + ny * 320, 2.0, k)
    for sx in (-1, 1):   # big googly eyes
        ex, ey = 1030 + sx * 135, 560
        d.ellipse([ex - 78, ey - 92, ex + 78, ey + 92], fill=(255, 255, 255), outline=OUTL, width=8)
        d.ellipse([ex - 30 + 22, ey - 40, ex + 30 + 22, ey + 34], fill=OUTL); d.ellipse([ex + 8, ey - 30, ex + 26, ey - 12], fill=(255, 255, 255))
    d.chord([1030 - 170, 600, 1030 + 170, 860], 0, 180, fill=(150, 30, 40), outline=OUTL, width=8)
    d.chord([1030 - 90, 740, 1030 + 90, 850], 180, 360, fill=(255, 120, 140))
    d.ellipse([1030 - 230, 640, 1030 - 160, 690], fill=(255, 150, 150)); d.ellipse([1030 + 160, 640, 1030 + 230, 690], fill=(255, 150, 150))
    S.frog_sticker(img, 1030, 255, 0.6, -10); d = ImageDraw.Draw(img)
    for (x, y, k, s) in ((1580, 440, "tom", 2.4), (1520, 270, "olive", 2.4), (560, 520, "mush", 2.2), (1500, 760, "pep", 2.2)): topping(d, x, y, s, k)
    drops(d, 1100, 1060, 0.35, 14)
    _stick(img, B.char_layer("papa", 0.62, mirror=True, mouth=1.0, brows=1, arm=178, arm_l=-150), 1620, 1080, 14, rot=8); d = ImageDraw.Draw(img)
    hx, hy = 1620 - 30, B.head_y(0.62, 1080) - 230 * 0.62 + 40; chef_hat(d, hx, hy, 0.62, 0)
    S.ellie_sticker(img, 0.72, 230, 1140, 16, trunk=1.0, flap=1.0, mouth=1.0, arm=150, arm_l=-150); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.52, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175), 560, 1090, 12, rot=-6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["RUNAWAY", "PIZZA!"], 380, 30, [140, 175], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1690, 90, "STOP!", (232, 52, 52), 1.25)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_d(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_pizza_party", (W, H))
