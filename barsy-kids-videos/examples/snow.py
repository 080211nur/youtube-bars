"""Papa's Snow Day! (Meet Clover the Bunny) — 16:9 STORY cartoon, ~8.1 min. Debut of CLOVER THE BUNNY (new friend
2026-12-13): lavender bunny, green 4-leaf clover clip, BIG feet, "Thump, thump... HELLO!".
Setting: a snowy backyard (house with a snowy roof, fence, pines, bird feeder, the SNOWMAN SPOT, a contest sign with a
blue ribbon), a snowy HILL for sledding, and a snowy neighborhood strip for the chase. Falling snow all the time.
Story: "It's SNOWING! Snowman contest today!" -> SONG 1 "Snow Day!" (original) -> plan card (big ball, middle ball, head,
carrot, hat + scarf) -> TRY 1 roll a big snowball (it rolls back: Papa pancake) -> TRY 2 shake the tree for more snow
(WHUMP: Papa is a snow mound) -> TRY 3 the super-fast shovel (snow flies behind him and buries Barsy, Froggy and Star:
"Where is Barsy?") -> call & response "Can you say BRRR?" -> sub BONK -> FROGGY'S TURN (ice slide like a puck, "Where is
Froggy?" -> he pops out under Papa) -> TRY 4 the sled (down the hill, head-first into a snowdrift, count 1-2-3 and pull) ->
TRY 5 stack it up (the powdery snow crumbles) -> sad -> WHO'S THAT?! (THUMP THUMP, footprints: a bear? a kangaroo?) ->
CLOVER THE BUNNY pops out of the bush -> lesson "Pat pat, THUMP THUMP!" (packed snowballs, count 5) -> SONG 2 "Thump Thump
Hop" (original) -> the biggest bottom ball must come from the hill -> TWIST: the giant snowball rolls DOWN with Papa
inside -> CHASE on the sled (mailbox, snowman family gives Papa a carrot nose, birds ride along, spin on the frozen pond)
-> QUIZ "Where will the snowball stop?" -> Clover THUMPS a snow ramp, the ball flies and lands on the SNOWMAN SPOT: BOOM!
-> stack it, carrot, hat + scarf: BIGGEST SNOWMAN, blue ribbon -> hot cocoa party (reprise) -> subscribe outro.
Hook (first 5 s): close-up of the giant snowball with Papa landing on the snowman spot, BOOM! -> "How did THIS happen?!"."""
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
BX, KS = 430, 0.62
FX, FS = 1180, 0.5
CX, CS = 1400, 0.55           # Clover
SNX = 1560                    # the SNOWMAN SPOT
TREEX = 1640                  # big snowy pine (yard)
BUSHX = 1500                  # bush Clover hides behind
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
SNOWC = (250, 252, 255); SHADE = (200, 220, 245); ICE = (180, 225, 250)

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Snow day, snow day, it's a snow day!", "E5 G5 E5 G5 A5 G5 E5 C5", "1 1 1 1 .5 .5 1 2"),
    mel("Fluff ~y white snow fall ~ing down!", "D5 D5 E5 F5 E5 D5 C5", ".5 .5 1 1 .5 .5 2"),
    mel("Roll it, pat it, make it round,", "G5 G5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 .5 .5 2"),
    mel("Let's play in the snow!", "C6 B5 G5 A5 C6", "1 .5 .5 1 3"),
    mel("Snow day, snow day, it's a snow day!", "E5 G5 E5 G5 A5 G5 E5 C5", "1 1 1 1 .5 .5 1 2"),
    mel("Hats and scarves and mit ~tens too!", "D5 D5 E5 F5 E5 D5 C5", ".5 .5 1 1 .5 .5 2"),
    mel("Stomp your boots and shake, shake, shake,", "G5 G5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 .5 .5 2"),
    mel("Brrr! It's cold! Wa ~HOO!", "C6 B5 G5 A5 C6", "1 .5 .5 1 3"),
]
SONG2 = [
    mel("Thump, thump! Pat, pat!", "C5 C5 G5 G5", "1 1 1 1"),
    mel("Pack the snow up tight!", "A5 A5 G5 E5 G5", ".5 .5 1 .5 2.5"),
    mel("Hop, hop, hip ~pi ~ty hop!", "E5 G5 A5 G5 E5 G5", ".5 .5 .5 .5 .5 2.5"),
    mel("Make a snow ~man, just right!", "F5 E5 D5 E5 D5 C5", ".5 .5 1 1 .5 2.5"),
    mel("Thump, thump! Stomp, stomp!", "C5 C5 G5 G5", "1 1 1 1"),
    mel("Stamp your fun ~ny feet!", "A5 A5 G5 E5 G5", ".5 .5 1 .5 2.5"),
    mel("Hop, hop, hip ~pi ~ty hop!", "E5 G5 A5 G5 E5 G5", ".5 .5 .5 .5 .5 2.5"),
    mel("Clo ~ver's snow ~man treat!", "F5 E5 D5 E5 C5", ".5 .5 1 1 3"),
]
SONG3 = [   # reprise, tune of song 1
    mel("Snow day, snow day, what a snow day!", "E5 G5 E5 G5 A5 G5 E5 C5", "1 1 1 1 .5 .5 1 2"),
    mel("Big ~gest snow ~man in the town!", "D5 D5 E5 F5 E5 D5 C5", ".5 .5 1 1 .5 .5 2"),
    mel("Thump, thump, pat it, make it round,", "G5 G5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 .5 .5 2"),
    mel("Let's play in the snow!", "C6 B5 G5 A5 C6", "1 .5 .5 1 3"),
    mel("Snow day, snow day, it's a snow day!", "E5 G5 E5 G5 A5 G5 E5 C5", "1 1 1 1 .5 .5 1 2"),
    mel("Cups of co ~coa, warm and sweet!", "D5 D5 E5 F5 E5 D5 C5", ".5 .5 1 1 .5 .5 2"),
    mel("Clap your mit ~tens, stomp your feet,", "G5 G5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 .5 .5 2"),
    mel("Brrr! It's cold! Wa ~HOO!", "C6 B5 G5 A5 C6", "1 .5 .5 1 3"),
]
BPM1, BPM2, BPM3 = 120, 112, 128
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 16.0), ("sub", S.SUB_LEN), ("song1", slen(SONG1, BPM1) + 2.0), ("plan", 10.0),
         ("try1", 22.0), ("try2", 22.0), ("try3", 22.0), ("callresp", 14.0), ("bonk", 3.4), ("froggy", 21.0),
         ("try4", 22.0), ("try5", 20.0), ("sad", 9.0), ("meet", 38.0), ("lesson", 24.0), ("song2", slen(SONG2, BPM2) + 2.5),
         ("build", 18.0), ("twist", 16.0), ("chase", 46.0), ("quiz", 15.0), ("land", 29.0),
         ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
HOOK_BEAT, HOOK_U = "land", 4.2
LAND_T = 4.6                  # u in "land" when the giant snowball lands on the snowman spot

DLG = [
    ("open", 1.0, "kid", "It's SNOWING!"), ("open", 4.6, "star", "Snowman contest today!"),
    ("open", 8.6, "papa", "Let's build the BIGGEST snowman!"), ("open", 13.0, "frog", "Ribbit!"),
    ("plan", 0.6, "papa", "Step one: a BIG snowball!"), ("plan", 5.4, "kid", "Let's go, Papa!"),
    ("try1", 0.6, "papa", "Roll, roll, roll!"), ("try1", 5.6, "kid", "Bigger! Bigger!"), ("try1", 9.0, "papa", "Uh-oh... it's rolling back!"),
    ("try1", 14.6, "papa", "I'm a pancake!"),
    ("try2", 0.6, "papa", "More snow from the tree!"), ("try2", 4.6, "kid", "Careful, Papa!"), ("try2", 8.6, "kid", "Papa is a SNOWMAN!"),
    ("try2", 14.2, "papa", "Brrr! So cold!"),
    ("try3", 0.6, "papa", "The shovel! Super fast!"), ("try3", 5.6, "kid", "Papa! Stop! STOP!"), ("try3", 10.0, "papa", "Where is everybody?"),
    ("try3", 13.0, "kid", "Here we are!"), ("try3", 16.4, "papa", "My pile is... tiny."),
    ("callresp", 0.6, "kid", "Can you say BRRR?"), ("callresp", 8.6, "kid", "Louder! BRRR!"),
    ("froggy", 0.9, "frog", "Ribbit! My turn!"), ("froggy", 8.6, "star", "Where is Froggy?"), ("froggy", 16.6, "papa", "Found him!"),
    ("try4", 0.6, "papa", "The big snow is on the HILL!"), ("try4", 9.4, "kid", "Papa is stuck!"), ("try4", 11.4, "kid", "Pull! Count with me!"),
    ("try4", 17.6, "papa", "Thank you!"),
    ("try5", 0.6, "papa", "Now... stack it up!"), ("try5", 5.0, "kid", "Wobble, wobble..."), ("try5", 12.6, "papa", "The snow won't stick!"),
    ("sad", 1.0, "papa", "We can't win..."), ("sad", 4.6, "kid", "Our snow falls apart..."),
    ("meet", 1.0, "papa", "What was that?"), ("meet", 3.4, "kid", "Footprints! Look!"), ("meet", 7.6, "papa", "Is it a bear?"),
    ("meet", 9.8, "kid", "A kangaroo?"), ("meet", 15.6, "clover", "Thump, thump... HELLO!"), ("meet", 22.0, "clover", "Hi! I'm Clover! I LOVE snow!"),
    ("meet", 26.2, "kid", "Our snow won't stick..."), ("meet", 29.6, "clover", "I can help! Watch this!"),
    ("lesson", 0.6, "clover", "Pat it, then THUMP THUMP!"), ("lesson", 14.8, "papa", "Oops! Too hard!"), ("lesson", 19.6, "clover", "Great stomping, everyone!"),
    ("build", 0.6, "clover", "Now the BIGGEST bottom ball!"), ("build", 4.6, "papa", "Big snow is on the hill!"), ("build", 8.2, "kid", "Let's go!"),
    ("build", 14.4, "clover", "Careful, Papa!"),
    ("twist", 0.6, "papa", "It's SO big!"), ("twist", 3.0, "papa", "Whoa! WHOA!"), ("twist", 9.4, "clover", "Papa! Come back!"),
    ("twist", 12.2, "kid", "Follow that snowball!"),
    ("chase", 3.6, "clover", "Hop on the sled!"), ("chase", 9.6, "papa", "Sorry, mailbox!"), ("chase", 17.0, "kid", "Papa got a carrot nose!"),
    ("chase", 24.4, "papa", "Hello, birdies!"), ("chase", 31.0, "papa", "Wheee! Spinning!"), ("chase", 39.6, "clover", "He's rolling home!"),
    ("land", 0.4, "clover", "THUMP THUMP!"), ("land", 6.4, "kid", "The BIGGEST snowball!"), ("land", 9.6, "papa", "Am I the snowman?"),
    ("land", 18.4, "kid", "Our snowman is DONE!"), ("land", 24.4, "clover", "Thump, thump... HOORAY!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def brrr(seed=5, f=220, amp=0.5):
    w = K.word([(0, "u"), (1, "u")], [(0, f), (1, f * 0.9)], 0.8, amp, seed); tt = np.arange(len(w)) / K.SR
    return w * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 28 * tt)))
def crunch(mix, st, n=3, amp=0.2):
    for k in range(n): mix.add(st + k * 0.11, S.splat(amp * 0.5, seed=40 + k))
def whump(mix, st, amp=0.8): mix.thud(st, amp); mix.add(st, S.splat(amp * 0.7, seed=7)); mix.kick(st, amp * 0.5)
def jingle(mix, st, dur, amp=0.06):
    k = 0
    while k * 0.25 < dur: mix.sleigh(st + k * 0.25, amp); k += 1
def tweet(mix, st, amp=0.1):
    for k in range(3): mix.add(st + k * 0.12, S.whistle_slide(2400, 3200, 0.08, amp))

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
    ST.bed(mix, T, T + 16, "happy", 0.35, 118); jingle(mix, T, 3.0); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.add(T + 2.0, B.word_wow(), 0.9, mouth="kid"); mix.chime(T + 5.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    mix.riser(T + 10.4, 1.0, 0.1); mix.gong(T + 11.4, 0.15); mix.boing(T + 13.2, 0.4); crunch(mix, T + 13.6)
    mix.add(T + 14.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (2, 6):
            for k in range(4): mix.clap(L["t0"] + 2.0 + k * 0.5, 0.3)
    jingle(mix, L1[0]["t0"], L1[-1]["t1"] - L1[0]["t0"], 0.04)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 10, "happy", 0.32, 120)
    for k in range(5): mix.pop(T + 1.4 + k * 0.5, 0.3); mix.tone(T + 1.4 + k * 0.5, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.2, 0.1, "glock")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(14): crunch(mix, T + 2.0 + k * 0.5, 1, 0.16)
    mix.add(T + 6.0, B.word_wow(), 0.8, mouth="kid"); mix.add(T + 9.6, S.whistle_slide(900, 300, 1.0, 0.14))
    mix.add(T + 10.4, whoa(4), 0.9, mouth="papa"); whump(mix, T + 11.0, 0.8); mix.add(T + 11.1, S.whistle_slide(600, 200, 0.4, 0.12))
    mix.poof(T + 12.6, 0.5); crunch(mix, T + 12.6, 4, 0.3); mix.boing(T + 14.0, 0.5)
    mix.add(T + 16.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 22, "sneaky", 0.38, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(8): mix.add(T + 3.0 + k * 0.4, S.whoosh(0.3, 0.2, seed=k)); mix.sleigh(T + 3.0 + k * 0.4, 0.05)
    mix.add(T + 6.4, S.whistle_slide(1400, 400, 0.6, 0.14)); whump(mix, T + 7.0, 1.0)
    for k in range(3): mix.tone(T + 10.6 + k * 0.5, NOTE[["G5", "E5", "C5"][k]], 0.2, 0.1, "toy")
    mix.poof(T + 13.0, 0.7); mix.add(T + 13.2, brrr(6, 200), 0.9, mouth="papa"); mix.add(T + 16.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 22, "chase", 0.36, 140); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(16): mix.add(T + 2.2 + k * 0.44, S.whoosh(0.3, 0.18, seed=20 + k)); crunch(mix, T + 2.4 + k * 0.44, 1, 0.12)
    mix.gong(T + 9.4, 0.12); ST.bed(mix, T + 9.6, T + 12.6, "sneaky", 0.4)
    mix.poof(T + 12.6, 0.6); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
    mix.add(T + 16.0, S.whistle_slide(800, 300, 0.8, 0.1)); mix.add(T + 18.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.36, 120)
    for k, st in enumerate((3.4, 6.0, 11.0)): mix.add(T + st, brrr(10 + k, 420, 0.5), 0.9, mouth="kid"); mix.add(T + st + 0.1, brrr(20 + k, 200, 0.5), 0.8, mouth="papa")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.boing(T + 2.6, 0.5); mix.add(T + 3.0, S.whistle_slide(500, 1400, 1.4, 0.12)); mix.add(T + 4.6, S.whistle_slide(1400, 500, 1.4, 0.12))
    mix.add(T + 6.4, S.whistle_slide(500, 1600, 1.4, 0.12)); mix.poof(T + 8.0, 0.6); crunch(mix, T + 8.0, 3, 0.3)
    ST.bed(mix, T + 8.4, T + 15.6, "sneaky", 0.45, 112)
    mix.boing(T + 15.6, 0.7); mix.add(T + 15.7, S.whistle_slide(400, 1800, 0.6, 0.15)); mix.add(T + 15.8, whoa(7), 0.9, mouth="papa")
    whump(mix, T + 16.4, 0.6); ST.bed(mix, T + 16.6, T + 21, "happy", 0.3); mix.add(T + 18.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 3, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + 3.0, S.whistle_slide(300, 900, 4.0, 0.1)); jingle(mix, T + 3.0, 4.0, 0.08); mix.add(T + 6.0, whoa(8), 0.9, mouth="papa")
    mix.boing(T + 7.0, 0.5); mix.add(T + 7.1, S.whistle_slide(900, 1600, 0.8, 0.14)); whump(mix, T + 8.4, 0.9)
    ST.bed(mix, T + 9.0, T + 22, "happy", 0.32, 112)
    for k in range(3): mix.tone(T + 13.0 + k * 1.0, NOTE[["C5", "E5", "G5"][k]], 0.3, 0.14, "glock"); mix.add(T + 13.0 + k, S.whoosh(0.3, 0.2, seed=30 + k))
    mix.pop(T + 16.2, 0.9); mix.boing(T + 16.3, 0.5); mix.add(T + 18.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try5(mix, T):
    ST.bed(mix, T, T + 20, "calm", 0.35, 108); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.add(T + 3.4 + k * 0.6, S.whistle_slide(500, 700, 0.3, 0.08)); mix.add(T + 3.7 + k * 0.6, S.whistle_slide(700, 500, 0.3, 0.08))
    mix.poof(T + 9.0, 0.8); crunch(mix, T + 9.0, 5, 0.3); mix.add(T + 11.0, S.whistle_slide(800, 200, 1.2, 0.12)); mix.poof(T + 11.2, 0.5)
    for k, n in enumerate(["E5", "D5", "C5"]): mix.tone(T + 14.6 + k * 0.5, NOTE[n], 0.4, 0.1, "flute")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_meet(mix, T):
    S.thump_sfx(mix, T + 0.2, 0.4); ST.bed(mix, T + 1.6, T + 15.0, "sneaky", 0.48)
    for k in range(8): crunch(mix, T + 2.4 + k * 0.55, 1, 0.14)
    S.thump_sfx(mix, T + 11.0, 0.35); S.thump_sfx(mix, T + 12.4, 0.4); mix.add(T + 13.0, S.whistle_slide(400, 1400, 0.6, 0.12))
    mix.boing(T + 15.0, 0.6); S.thump_sfx(mix, T + 15.4, 0.3); mix.chime(T + 15.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    mix.add(T + 16.6, B.word_wow(), 0.8, mouth="kid"); ST.bed(mix, T + 16.0, T + 38, "happy", 0.38, 120)
    S.thump_sfx(mix, T + 32.0, 0.4); mix.chime(T + 34.4, (1318.5, 1568.0, 2093.0), 0.1); mix.add(T + 35.0, B.word_wow(), 0.8, mouth="kid")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 24, "happy", 0.34, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(5): S.thump_sfx(mix, T + 4.0 + k * 2.0, 0.3, 2); mix.tone(T + 4.8 + k * 2.0, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.3, 0.12, "glock")
    whump(mix, T + 14.4, 0.8); mix.add(T + 14.6, S.whistle_slide(600, 200, 0.6, 0.12)); mix.add(T + 16.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(T + 20.0, (1046.5, 1318.5, 1568.0), 0.1)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["clover", "clover", "all", "all"] * 2, chords=("F", "C", "G", "C"), style="bouncy")
    for L in L2:
        if L["li"] in (0, 4): S.thump_sfx(mix, L["t0"] + 0.05, 0.22, 2)
@a
def A_build(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.38, 126); mix.pop(T + 1.2, 0.4); mix.pop(T + 1.8, 0.4)
    mix.add(T + 8.8, S.whoosh(0.8, 0.4)); jingle(mix, T + 9.0, 2.0)
    for k in range(10): crunch(mix, T + 11.0 + k * 0.5, 1, 0.16)
@a
def A_twist(mix, T):
    mix.gong(T, 0.15); ST.bed(mix, T, T + 3, "sneaky", 0.4); mix.add(T + 2.2, S.whistle_slide(300, 900, 3.0, 0.12))
    for k in range(10): mix.thud(T + 2.4 + k * 0.4, 0.25)
    mix.add(T + 6.4, whoa(9), 1.0, mouth="papa"); whump(mix, T + 6.6, 0.7); mix.riser(T + 6.8, 2.0, 0.12)
    ST.bed(mix, T + 8.4, T + 16, "chase", 0.4)
    for k in range(8): mix.thud(T + 8.4 + k * 0.9, 0.3)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 46, "chase", 0.42); jingle(mix, T + 4.0, 42.0, 0.05)
    for k in range(int(46 / 0.8)): mix.thud(T + k * 0.8, 0.18)
    mix.tone(T + 9.0, 600, 0.3, 0.2, "bell"); mix.add(T + 9.2, S.whoosh(0.8, 0.3))
    mix.poof(T + 15.6, 0.5); mix.pop(T + 16.0, 0.6); mix.add(T + 18.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): tweet(mix, T + 23.0 + k * 0.8)
    mix.add(T + 30.0, S.whistle_slide(400, 1500, 1.4, 0.12)); mix.add(T + 31.6, S.whistle_slide(1500, 400, 1.4, 0.12))
    mix.riser(T + 41.0, 4.0, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + 3.0, "chase", 0.4); S.thump_sfx(mix, T + 0.8, 0.5); mix.add(T + 1.6, S.whistle_slide(300, 700, 0.5, 0.12))
    mix.boing(T + 3.0, 0.7); mix.add(T + 3.0, S.whistle_slide(500, 1700, 1.2, 0.2)); mix.add(T + 3.2, whoa(10), 1.0, mouth="papa")
    whump(mix, T + LAND_T, 1.1); mix.gong(T + LAND_T, 0.22); mix.poof(T + LAND_T + 0.05, 0.8)
    mix.chime(T + LAND_T + 1.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + LAND_T + 1.0, B.word_yay(), 1.0, mouth="kid")
    ST.bed(mix, T + 8.0, T + 29, "happy", 0.38, 126); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.pop(T + 12.2, 0.8); mix.boing(T + 12.3, 0.5)
    for k, st in enumerate((13.2, 14.6, 15.8, 17.0)): mix.pop(T + st, 0.5); mix.chime(T + st + 0.1, (NOTE[["C6", "D6", "E6", "G6"][k]],), 0.1)
    mix.riser(T + 20.0, 1.6, 0.12); mix.chime(T + 21.8, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); S.thump_sfx(mix, T + 24.0, 0.3)
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    jingle(mix, L3[0]["t0"], L3[-1]["t1"] - L3[0]["t0"], 0.04)
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.thump_sfx(mix, e + 3.0, 0.3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.thump_sfx(mix, T + 9.0, 0.3)

MOUTH = {}

# ---------------- props ----------------
def snowball(d, x, cy, r, rot=0.0, seed=1):
    """white ball with blue shade + a few rotating lumps (rolling)."""
    if r < 4: return
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=SNOWC, outline=OUTL, width=max(3, int(r * 0.03)))
    d.chord([x - r + 4, cy - r + 4, x + r - 4, cy + r - 4], 10, 120, fill=SHADE)
    rnd = random.Random(seed)
    for k in range(6):
        a_ = rot + rnd.uniform(0, 6.3); rr = r * rnd.uniform(0.3, 0.75); lr = r * 0.07
        px, py = x + rr * math.cos(a_), cy + rr * math.sin(a_)
        if lr >= 2: d.ellipse([px - lr, py - lr * 0.7, px + lr, py + lr * 0.7], fill=SHADE)
    d.ellipse([x - r * 0.55, cy - r * 0.62, x - r * 0.2, cy - r * 0.38], fill=(255, 255, 255))

def carrot(d, x, y, s=1.0, ang=0.0):
    c, sn = math.cos(ang), math.sin(ang); L = 90 * s; w = 16 * s
    pts = [(x - sn * w, y + c * w), (x + c * L, y + sn * L), (x + sn * w, y - c * w)]
    d.polygon(pts, fill=ORANGE, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(4 * s)))
    for k in (0.3, 0.55): px, py = x + c * L * k, y + sn * L * k; d.line([(px - sn * w * (1 - k), py + c * w * (1 - k)), (px - sn * w * 0.2, py + c * w * 0.2)], fill=OUTL, width=max(2, int(3 * s)))

def top_hat(d, x, y, s=1.0, tilt=0.0):
    """y = bottom of the hat brim."""
    sk = math.tan(math.radians(tilt)) * 120 * s
    d.polygon([(x - 60 * s, y - 20 * s), (x - 52 * s + sk, y - 140 * s), (x + 52 * s + sk, y - 140 * s), (x + 60 * s, y - 20 * s)], fill=(45, 40, 60), outline=OUTL)
    d.rectangle([x - 60 * s + sk * 0.15, y - 50 * s, x + 60 * s + sk * 0.15, y - 30 * s], fill=RED)
    d.rounded_rectangle([x - 92 * s, y - 22 * s, x + 92 * s, y], radius=int(8 * s), fill=(45, 40, 60), outline=OUTL, width=max(2, int(4 * s)))

def scarf(d, x, y, w, s=1.0):
    d.rounded_rectangle([x - w / 2, y - 22 * s, x + w / 2, y + 22 * s], radius=int(18 * s), fill=RED, outline=OUTL, width=max(2, int(4 * s)))
    for k in range(int(w / (36 * s))): xx = x - w / 2 + 14 * s + k * 36 * s; d.rectangle([xx, y - 20 * s, xx + 14 * s, y + 20 * s], fill=GREEN)
    d.polygon([(x + w * 0.25, y), (x + w * 0.25 + 30 * s, y + 110 * s), (x + w * 0.25 - 16 * s, y + 116 * s), (x + w * 0.25 - 28 * s, y)], fill=RED, outline=OUTL)

def snowman(d, x, base, parts=5, s=1.0, t=0.0, ribbon=False):
    """parts: 1 bottom, 2 middle, 3 head, 4 +carrot/eyes, 5 +hat/scarf/arms."""
    r1, r2, r3 = 150 * s, 110 * s, 80 * s
    c1 = base - r1; c2 = c1 - r1 - r2 + 30 * s; c3 = c2 - r2 - r3 + 24 * s
    if parts >= 5:
        for sx in (-1, 1):
            d.line([(x + sx * r2 * 0.8, c2 - 10 * s), (x + sx * (r2 + 110 * s), c2 - 80 * s)], fill=(120, 80, 50), width=int(12 * s))
            d.line([(x + sx * (r2 + 80 * s), c2 - 64 * s), (x + sx * (r2 + 100 * s), c2 - 110 * s)], fill=(120, 80, 50), width=int(9 * s))
    snowball(d, x, c1, r1, 0.3, 2)
    if parts >= 2: snowball(d, x, c2, r2, 1.3, 3)
    if parts >= 3: snowball(d, x, c3, r3, 2.3, 4)
    if parts >= 4:
        for sx in (-1, 1): d.ellipse([x + sx * 28 * s - 10 * s, c3 - 26 * s, x + sx * 28 * s + 10 * s, c3 - 6 * s], fill=OUTL)
        for k in range(5): a_ = math.pi * (0.2 + 0.6 * k / 4); d.ellipse([x + 40 * s * math.cos(a_) - 5 * s, c3 + 10 * s + 26 * s * math.sin(a_) - 5 * s, x + 40 * s * math.cos(a_) + 5 * s, c3 + 10 * s + 26 * s * math.sin(a_) + 5 * s], fill=OUTL)
        carrot(d, x, c3 + 2 * s, 1.0 * s, 0.15)
        for k in range(3): d.ellipse([x - 9 * s, c2 - 50 * s + k * 42 * s, x + 9 * s, c2 - 32 * s + k * 42 * s], fill=OUTL)
    if parts >= 5:
        scarf(d, x, c3 + r3 - 6 * s, r3 * 2.0, s); top_hat(d, x, c3 - r3 + 22 * s, s, 4 * math.sin(t * 2))
    if ribbon: rosette(d, x + r2 * 0.6, c2 + 10 * s, 0.8 * s, t)
    return c3 - r3

def rosette(d, x, y, s=1.0, t=0.0, txt="1st"):
    for k in (-1, 1): d.polygon([(x + k * 10 * s, y + 30 * s), (x + k * 44 * s, y + 130 * s), (x + k * 14 * s, y + 116 * s), (x, y + 140 * s)], fill=BLUE, outline=OUTL)
    for k in range(14):
        a_ = k * math.pi / 7 + 0.1 * math.sin(t * 3); d.ellipse([x + 52 * s * math.cos(a_) - 22 * s, y + 52 * s * math.sin(a_) - 22 * s, x + 52 * s * math.cos(a_) + 22 * s, y + 52 * s * math.sin(a_) + 22 * s], fill=BLUE, outline=OUTL, width=max(1, int(3 * s)))
    d.ellipse([x - 48 * s, y - 48 * s, x + 48 * s, y + 48 * s], fill=(255, 215, 60), outline=OUTL, width=max(2, int(5 * s)))
    if s > 0.3: d.text((x, y), txt, font=B.font(40 * s), fill=OUTL, anchor="mm")

def sled(d, x, y, s=1.0, tilt=0.0):
    """y = runner bottom."""
    c, sn = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def P(px, py): return (x + px * c - py * sn, y + px * sn + py * c)
    d.polygon([P(-150 * s, -60 * s), P(130 * s, -60 * s), P(150 * s, -34 * s), P(-150 * s, -34 * s)], fill=RED, outline=OUTL)
    d.line([P(-150 * s, -60 * s), P(130 * s, -60 * s), P(150 * s, -34 * s), P(-150 * s, -34 * s), P(-150 * s, -60 * s)], fill=OUTL, width=max(2, int(5 * s)))
    for px in (-100, 0, 90): d.line([P(px * s, -34 * s), P(px * s, -8 * s)], fill=OUTL, width=max(2, int(7 * s)))
    d.line([P(-160 * s, -6 * s), P(150 * s, -6 * s)], fill=OUTL, width=max(3, int(12 * s))); d.line([P(-160 * s, -6 * s), P(150 * s, -6 * s)], fill=(255, 215, 60), width=max(2, int(6 * s)))
    d.arc([P(130 * s, -50 * s)[0] - 30 * s, P(130 * s, -50 * s)[1] - 4 * s, P(130 * s, -50 * s)[0] + 30 * s, P(130 * s, -50 * s)[1] + 50 * s], 270, 90, fill=OUTL, width=max(3, int(10 * s)))

def snow_mound(d, x, base, w, h):
    if w < 6 or h < 4: return
    d.chord([x - w / 2, base - h, x + w / 2, base + h], 180, 360, fill=SNOWC, outline=OUTL, width=5)
    if w > 30 and h > 8: d.chord([x - w / 2 + 10, base - h * 0.6, x + w / 2 - 10, base + h * 0.6], 200, 340, fill=SHADE)
    d.line([(x - w / 2, base), (x + w / 2, base)], fill=SNOWC, width=8)

def snow_burst(d, x, y, tt, n=24, seed=3, spread=1.0, rmax=26):
    if tt < 0 or tt > 1.6: return
    rnd = random.Random(seed)
    for i in range(n):
        vx = rnd.uniform(-700, 700) * spread; vy = rnd.uniform(-1000, -300) * spread
        px, py = x + vx * tt, y + vy * tt + 1500 * tt * tt; r = rnd.uniform(8, rmax) * (1 - tt / 1.8)
        if py > FL + 60 or r < 2: continue
        d.ellipse([px - r, py - r, px + r, py + r], fill=SNOWC, outline=SHADE, width=2)

def footprint(d, x, y, s=1.0, k=1.0):
    if k <= 0.05: return
    col = (185, 205, 235)
    for sx in (-1, 1):
        d.ellipse([x + sx * 26 * s - 14 * s, y - 40 * s, x + sx * 26 * s + 14 * s, y + 14 * s], fill=col)
        d.ellipse([x + sx * 12 * s - 9 * s, y + 24 * s, x + sx * 12 * s + 9 * s, y + 44 * s], fill=col)

def pine(d, x, base, h, shake=0.0):
    d.rectangle([x - h * 0.05, base - h * 0.14, x + h * 0.05, base], fill=(110, 80, 60), outline=OUTL)
    for k in range(4):
        w_ = h * (0.42 - k * 0.08); top = base - h * (0.25 + k * 0.2) - h * 0.25; bot = base - h * (0.12 + k * 0.2)
        dx = shake * (k + 1) * 6
        d.polygon([(x - w_ + dx * 0.5, bot), (x + dx, top), (x + w_ + dx * 0.5, bot)], fill=(40, 115, 80), outline=OUTL)
        d.polygon([(x - w_ * 0.7 + dx * 0.6, top + (bot - top) * 0.7), (x + dx, top), (x + w_ * 0.7 + dx * 0.6, top + (bot - top) * 0.7),
                   (x + w_ * 0.3 + dx * 0.6, top + (bot - top) * 0.55), (x + dx * 0.8, top + (bot - top) * 0.72), (x - w_ * 0.3 + dx * 0.6, top + (bot - top) * 0.55)], fill=SNOWC, outline=OUTL)

def bush(d, x, base, shake=0.0, snow=1.0):
    for k, (dx, dy, r) in enumerate([(-90, -60, 80), (0, -100, 100), (90, -60, 80), (-40, -30, 70), (50, -30, 70)]):
        xx = x + dx + shake * 8 * math.sin(k * 2.3)
        d.ellipse([xx - r, base + dy - r, xx + r, base + dy + r], fill=(50, 140, 80), outline=OUTL, width=5)
    if snow > 0.05:
        for k, (dx, dy, r) in enumerate([(-80, -110, 46), (10, -170, 60), (95, -110, 44)]):
            rr = r * snow; d.chord([x + dx - rr, base + dy - rr * 0.7, x + dx + rr, base + dy + rr * 0.7], 180, 360, fill=SNOWC, outline=OUTL, width=4)

def bird(d, x, y, s=1.0, flap=0.0, mirror=False):
    m = -1 if mirror else 1
    d.ellipse([x - 26 * s, y - 20 * s, x + 26 * s, y + 20 * s], fill=RED, outline=OUTL, width=3)
    d.polygon([(x + m * 10 * s, y - 16 * s), (x + m * 18 * s, y - 34 * s), (x + m * 26 * s, y - 12 * s)], fill=RED, outline=OUTL)
    d.polygon([(x + m * 24 * s, y - 6 * s), (x + m * 40 * s, y), (x + m * 24 * s, y + 4 * s)], fill=(255, 190, 40), outline=OUTL)
    d.ellipse([x + m * 12 * s - 4 * s, y - 10 * s, x + m * 12 * s + 4 * s, y - 2 * s], fill=OUTL)
    wy = y - 30 * s * flap; d.polygon([(x - m * 6 * s, y - 4 * s), (x - m * 30 * s, wy), (x - m * 20 * s, y + 8 * s)], fill=(200, 35, 45), outline=OUTL)

def mailbox(d, x, base, k=1.0, tilt=0.0):
    d.rectangle([x - 8, base - 160, x + 8, base], fill=(120, 80, 50), outline=OUTL, width=3)
    d.rounded_rectangle([x - 60, base - 230, x + 60, base - 160], radius=30, fill=BLUE, outline=OUTL, width=5)
    d.chord([x - 60, base - 250, x + 60, base - 190], 180, 360, fill=SNOWC, outline=OUTL, width=3)
    d.rectangle([x + 40, base - 250 + 40 * (1 - k), x + 50, base - 210], fill=RED, outline=OUTL, width=2)

def letter(d, x, y, ang=0.0):
    c, s = math.cos(ang), math.sin(ang); pts = [(x + px * c - py * s, y + px * s + py * c) for px, py in [(-30, -20), (30, -20), (30, 20), (-30, 20)]]
    d.polygon(pts, fill=(255, 255, 255), outline=OUTL); d.line([pts[0], (x, y + 4), pts[1]], fill=OUTL, width=3)

def mug(d, x, y, col=RED, s=1.0, t=0.0):
    d.rounded_rectangle([x - 40 * s, y - 80 * s, x + 40 * s, y], radius=int(12 * s), fill=col, outline=OUTL, width=5)
    d.arc([x + 26 * s, y - 64 * s, x + 66 * s, y - 20 * s], 270, 90, fill=OUTL, width=int(10 * s))
    d.ellipse([x - 36 * s, y - 92 * s, x + 36 * s, y - 70 * s], fill=(130, 80, 50), outline=OUTL, width=3)
    for k in range(3): d.ellipse([x - 26 * s + k * 18 * s, y - 104 * s, x - 10 * s + k * 18 * s, y - 88 * s], fill=(255, 255, 255), outline=SHADE)
    for k in range(2):
        yy = y - 110 * s - 40 * s * ((t * 0.8 + k * 0.5) % 1); d.arc([x - 20 * s + k * 20 * s, yy - 20 * s, x + k * 20 * s, yy + 20 * s], 90, 270, fill=(255, 255, 255), width=4)

def shovel(d, x, y, ang, s=1.0):
    c, sn = math.cos(ang), math.sin(ang); ex, ey = x + c * 170 * s, y + sn * 170 * s
    d.line([(x, y), (ex, ey)], fill=OUTL, width=int(16 * s)); d.line([(x, y), (ex, ey)], fill=(200, 150, 90), width=int(8 * s))
    px, py = -sn, c
    blade = [(ex + px * 40 * s, ey + py * 40 * s), (ex + c * 80 * s + px * 46 * s, ey + sn * 80 * s + py * 46 * s), (ex + c * 80 * s - px * 46 * s, ey + sn * 80 * s - py * 46 * s), (ex - px * 40 * s, ey - py * 40 * s)]
    d.polygon(blade, fill=RED, outline=OUTL); d.line(blade + blade[:1], fill=OUTL, width=5)
    return ex + c * 60 * s, ey + sn * 60 * s

def contest_sign(d, x, base, t):
    d.rectangle([x - 10, base - 330, x + 10, base], fill=(120, 80, 50), outline=OUTL, width=3)
    d.rounded_rectangle([x - 150, base - 420, x + 150, base - 300], radius=16, fill=(255, 245, 225), outline=OUTL, width=6)
    d.chord([x - 150, base - 440, x + 150, base - 400], 180, 360, fill=SNOWC, outline=OUTL, width=3)
    d.text((x, base - 384), "SNOWMAN", font=B.font(46), fill=BLUE, anchor="mm"); d.text((x, base - 334), "CONTEST", font=B.font(46), fill=RED, anchor="mm")
    rosette(d, x + 120, base - 300, 0.5, t)

def spot_mark(d, x, base, k=1.0):
    if k <= 0.02: return
    d.ellipse([x - 160, base - 26, x + 160, base + 26], outline=(150, 190, 235), width=8)
    d.text((x, base + 54), "SNOWMAN SPOT", font=B.font(34), fill=(110, 150, 210), anchor="mm")

def peek(img, x, top, k, t):
    """Clover's ears + eyes peeking up from behind the bush (k 0..1 = how far up)."""
    if k <= 0.02: return
    L = S.clover_layer(CS, t, look=(-20, 0)).transpose(Image.FLIP_LEFT_RIGHT)
    vis = int(L.height * 0.42 * k)
    if vis < 4: return
    crop = L.crop((0, int(L.height * 0.04), L.width, int(L.height * 0.04) + vis))
    img.paste(crop, (int(x - L.width / 2), int(top - vis)), crop)

def bear_icon(d, x, y):
    d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=(255, 255, 255), outline=OUTL, width=5)
    for sx in (-1, 1): d.ellipse([x + sx * 34 - 16, y - 46, x + sx * 34 + 16, y - 14], fill=(150, 100, 60), outline=OUTL, width=3)
    d.ellipse([x - 40, y - 34, x + 40, y + 40], fill=(150, 100, 60), outline=OUTL, width=4); d.ellipse([x - 18, y + 4, x + 18, y + 30], fill=(230, 200, 160))
    for sx in (-1, 1): d.ellipse([x + sx * 16 - 5, y - 12, x + sx * 16 + 5, y - 2], fill=OUTL)
    d.text((x, y + 92), "?", font=B.font(60), fill=RED, anchor="mm")

def roo_icon(d, x, y):
    d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=(255, 255, 255), outline=OUTL, width=5)
    d.ellipse([x - 26, y - 20, x + 30, y + 50], fill=(210, 150, 90), outline=OUTL, width=4)
    d.ellipse([x - 12, y - 56, x + 26, y - 14], fill=(210, 150, 90), outline=OUTL, width=4)
    d.polygon([(x - 6, y - 50), (x - 14, y - 80), (x + 4, y - 56)], fill=(210, 150, 90), outline=OUTL)
    d.line([(x - 26, y + 40), (x - 60, y + 56)], fill=OUTL, width=10); d.ellipse([x + 10, y - 44, x + 18, y - 36], fill=OUTL)
    d.text((x, y + 92), "?", font=B.font(60), fill=RED, anchor="mm")

def papa_head(img, x, cy, s, mouth=0.6, brows=1, look=(0, 0), laugh=False):
    """paste only Papa's head (cropped layer) centred at (x, cy) — Papa peeking out of the snowball/snow."""
    L = B.char_layer("papa", s, mouth=mouth, brows=brows, look=look, laugh=laugh)
    hy = (390 + 0) * s; top = 0; bot = int(min(L.height, (B.LH - 390 + 175) * s))
    hy_rel = L.height - (B.LH - 390) * s
    crop = L.crop((0, 0, L.width, int(hy_rel + 165 * s)))
    img.paste(crop, (int(x - L.width / 2), int(cy - hy_rel)), crop)

def papa_ball(img, x, cy, r, rot, t, carrot_on=False, birds=False, face=True, mouth=0.7):
    """the giant snowball with Papa inside: head peeking out on top-front, arms + boots sticking out (rotating)."""
    d = ImageDraw.Draw(img)
    for k, a0 in enumerate((rot, rot + 2.3)):         # arms (behind the ball edge)
        ax, ay = x + (r + 10) * math.cos(a0), cy + (r + 10) * math.sin(a0)
        d.line([(x + r * 0.8 * math.cos(a0), cy + r * 0.8 * math.sin(a0)), (ax, ay)], fill=OUTL, width=46); d.line([(x + r * 0.8 * math.cos(a0), cy + r * 0.8 * math.sin(a0)), (ax, ay)], fill=(120, 165, 225), width=34)
        d.ellipse([ax - 26, ay - 26, ax + 26, ay + 26], fill=(240, 240, 245), outline=OUTL, width=5)
    for a0 in (rot + 4.0, rot + 4.6):                 # boots
        bx_, by_ = x + (r + 8) * math.cos(a0), cy + (r + 8) * math.sin(a0)
        d.ellipse([bx_ - 34, by_ - 26, bx_ + 34, by_ + 26], fill=(240, 240, 245), outline=OUTL, width=5)
    snowball(d, x, cy, r, rot, 9)
    if face: papa_head(img, x, cy - r * 0.15, 0.62 * r / 240, mouth=mouth, brows=1, look=(0, -6)); d = ImageDraw.Draw(img)
    if carrot_on: carrot(d, x - 10, cy - r * 0.15 + 30 * r / 240, 1.2 * r / 240, 0.2)
    if birds:
        for k in range(2): bird(d, x - 60 + k * 120, cy - r - 18, 0.9, abs(math.sin(t * 9 + k)), k == 1)

# ---------------- backgrounds ----------------
FLAKES = [(random.Random(k).uniform(0, W), random.Random(k + 999).uniform(0, H), random.Random(k + 77).uniform(0, 6.3), k % 3) for k in range(150)]
def snowfall(img, t, k=1.0):
    if k <= 0.02: return img
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for (x0, y0, ph, lay) in FLAKES:
        sp = [50, 90, 150][lay]; r = [3, 5, 8][lay]
        y = (y0 + t * sp) % (H + 40) - 20; x = (x0 + 30 * math.sin(t * 1.3 + ph) + t * 12) % W
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int((150 if lay == 0 else 220) * k)))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

def make_yard():
    img = B.gradient(W, H, (150, 190, 235), (225, 238, 252)).convert("RGB"); d = ImageDraw.Draw(img)
    K.cloud(d, 600, 110, 0.7, (240, 245, 252)); K.cloud(d, 1350, 80, 0.6, (240, 245, 252))
    for x, h in ((1000, 420), (1180, 360), (60, 460)): pine(d, x, 720, h)
    # house (left)
    d.rectangle([0, 330, 330, 760], fill=(235, 120, 90), outline=OUTL, width=6)
    d.polygon([(-40, 340), (165, 170), (370, 340)], fill=(150, 70, 60), outline=OUTL)
    d.polygon([(-40, 340), (165, 170), (370, 340), (330, 362), (165, 220), (0, 362)], fill=SNOWC, outline=OUTL)
    for k in range(7): xx = 10 + k * 50; d.polygon([(xx, 362), (xx + 16, 362), (xx + 8, 400 + (k % 3) * 14)], fill=(220, 240, 255), outline=OUTL)
    d.rectangle([60, 430, 170, 540], fill=(255, 235, 150), outline=OUTL, width=6); d.line([(115, 430), (115, 540)], fill=OUTL, width=5); d.line([(60, 485), (170, 485)], fill=OUTL, width=5)
    d.rectangle([210, 560, 300, 760], fill=(130, 80, 50), outline=OUTL, width=6); d.ellipse([280, 650, 294, 664], fill=(255, 215, 60))
    # fence
    d.rectangle([330, 610, W, 640], fill=(210, 170, 120), outline=OUTL, width=4)
    for x in range(350, W, 70):
        d.polygon([(x, 760), (x, 560), (x + 22, 540), (x + 44, 560), (x + 44, 760)], fill=(225, 185, 135), outline=OUTL)
        d.chord([x - 4, 530, x + 48, 570], 180, 360, fill=SNOWC)
    # snowy ground
    d.rectangle([0, 740, W, H], fill=SNOWC); d.line([(0, 740), (W, 740)], fill=OUTL, width=5)
    for k in range(12): xx = 80 + k * 170; d.ellipse([xx - 90, 760 + (k % 3) * 40, xx + 90, 790 + (k % 3) * 40], fill=(235, 242, 252))
    # bird feeder
    d.rectangle([820, 520, 834, 760], fill=(120, 80, 50), outline=OUTL, width=3)
    d.polygon([(770, 520), (827, 470), (884, 520)], fill=RED, outline=OUTL); d.rectangle([786, 520, 868, 560], fill=(255, 225, 150), outline=OUTL, width=4)
    d.chord([770, 456, 884, 500], 180, 360, fill=SNOWC)
    return img
YARD = make_yard()

def yard_bg(t, sc):
    img = YARD.copy(); d = ImageDraw.Draw(img)
    contest_sign(d, 1750, 760, t)
    for k in range(2): bird(d, 800 + k * 60, 512, 0.7, abs(math.sin(t * 6 + k)) * 0.3, k == 1)
    return img

HT = 660                      # hill top y
def hill_y(x):
    """the sled hill: flat top at the right, slope down to the left, flat at the bottom."""
    if x >= 1300: return float(HT)
    if x <= 520: return float(FL)
    q = (x - 520) / 780.0; return FL - (FL - HT) * (0.5 - 0.5 * math.cos(math.pi * q))

def make_hill():
    img = B.gradient(W, H, (150, 190, 235), (225, 238, 252)).convert("RGB"); d = ImageDraw.Draw(img)
    K.cloud(d, 420, 120, 0.7, (240, 245, 252)); K.cloud(d, 1200, 90, 0.5, (240, 245, 252))
    for x, h in ((200, 380), (340, 300), (700, 340)): pine(d, x, 700, h)
    pts = [(x, hill_y(x)) for x in range(0, W + 1, 20)]
    d.polygon(pts + [(W, H), (0, H)], fill=SNOWC); d.line(pts, fill=OUTL, width=6)
    for x, h in ((1840, 260),): pine(d, x, HT + 10, h)
    for k in range(6): xx = 600 + k * 220; yy = hill_y(xx) + 40; d.ellipse([xx - 70, yy, xx + 70, yy + 22], fill=(235, 242, 252))
    return img
HILL = make_hill()

def make_street():
    """3840-px snowy neighborhood strip for the chase (tiles horizontally)."""
    img = Image.new("RGB", (3840, H)); g = B.gradient(3840, H, (150, 190, 235), (225, 238, 252)).convert("RGB"); img.paste(g, (0, 0)); d = ImageDraw.Draw(img)
    cols = [(235, 120, 90), (110, 170, 230), (255, 205, 90), (150, 200, 120), (200, 140, 220), (235, 120, 90)]
    for k, x in enumerate(range(260, 3840, 640)):
        c = cols[k % 6]
        d.rectangle([x - 170, 420, x + 170, 720], fill=c, outline=OUTL, width=6)
        d.polygon([(x - 210, 430), (x, 280), (x + 210, 430)], fill=(150, 70, 60), outline=OUTL)
        d.polygon([(x - 210, 430), (x, 280), (x + 210, 430), (x + 170, 450), (x, 330), (x - 170, 450)], fill=SNOWC, outline=OUTL)
        d.rectangle([x - 130, 500, x - 40, 590], fill=(255, 235, 150), outline=OUTL, width=5); d.rectangle([x + 40, 560, x + 110, 720], fill=(130, 80, 50), outline=OUTL, width=5)
        # holiday lights
        for j in range(9): d.ellipse([x - 160 + j * 40 - 7, 448, x - 160 + j * 40 + 7, 462], fill=[RED, GREEN, (255, 215, 60), BLUE][j % 4], outline=OUTL)
    for x in range(580, 3840, 640): pine(d, x, 720, 320)
    d.rectangle([0, 700, 3840, H], fill=SNOWC); d.line([(0, 700), (3840, 700)], fill=OUTL, width=5)
    for x in range(100, 3840, 320):
        d.rectangle([x - 6, 560, x + 6, 760], fill=(60, 60, 80)); d.ellipse([x - 22, 530, x + 22, 574], fill=(255, 240, 160), outline=OUTL, width=4)
        d.chord([x - 24, 520, x + 24, 546], 180, 360, fill=SNOWC)
    d.rectangle([0, 900, 3840, 1010], fill=(230, 238, 250)); d.line([(0, 900), (3840, 900)], fill=(190, 210, 240), width=4)
    return img
STREET = make_street()

def street_bg(t, scroll):
    off = int(scroll) % 3840
    img = Image.new("RGB", (W, H)); img.paste(STREET.crop((off, 0, min(3840, off + W), H)), (0, 0))
    if off + W > 3840: img.paste(STREET.crop((0, 0, off + W - 3840, H)), (3840 - off, 0))
    d = ImageDraw.Draw(img)
    for k, (x0, y, s) in enumerate([(300, 110, 0.6), (1300, 160, 0.5)]): K.cloud(d, (x0 - scroll * 0.1) % 2300 - 200, y, s, (240, 245, 252))
    return img

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, clover=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(-10, 4))
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1100 + 30 * math.sin(t * 0.9), 330 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if clover: sc.actor("clover", "clover", CX, FL, CS, z=2, arm=30 + 10 * br, arm_l=-30, mirror=True, look=(-10, 4))

def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp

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
    u, t = sc.u, sc.t; cast(sc)
    if 0.8 < u < 4.4: sc.A["kid"].update(arm=160, arm_l=-160, look=(0, -24), feet=hop(u, 7, 40), laugh=u > 2.4)
    if 4.6 < u < 8.4:
        sc.over.append(lambda img, d: S.arrow(d, 1520, 300, 1700, 380, BLUE, 26))
        sc.word("BLUE RIBBON!", 1380, 240, 80, BLUE, u - 5.0)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, -12))
    if u > 8.6: sc.A["papa"].update(arm=155, arm_l=-155, laugh=u > 11.2, look=(0, -6))
    if 10.4 < u < 13.0: sc.word("BIGGEST!", PX, 250, 130, BLUE, u - 10.4)
    if u > 12.8:
        q = u - 12.8; fx = FX + 160 * clamp(q / 0.8); fy = FL + 5 - math.sin(clamp(q / 0.8) * math.pi) * 200
        sc.A["frog"].update(x=fx, feet=fy if q < 0.8 else FL + 5)
        if q > 0.8: sc.over.append(lambda img, d: snow_burst(d, FX + 160, FL - 20, q - 0.8, 14, 5, 0.5, 18))
    if u > 14.4: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 330, "Papa's Snow Day!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]
        if li in (2, 6): A_.update(arm=110 + 40 * abs(math.sin(ph * math.pi)), arm_l=-110 - 40 * abs(math.sin(ph * math.pi)), feet=FL - abs(math.sin(ph * math.pi)) * 22)
        elif li in (3, 7): A_.update(arm=160, arm_l=-160, feet=FL - abs(math.sin(ph * math.pi)) * 50, laugh=True)
        elif li == 5: A_.update(arm=150, arm_l=-150, tilt=10 * math.sin(ph * math.pi * 2))
        else: A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, tilt=6 * sw * (1 if nm == "kid" else -1), feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if li in (2, 6):
        r = 30 + 40 * ((t - L["t0"]) / max(0.1, L["t1"] - L["t0"]))
        sc.under.append(lambda img, d: snowball(d, 700, FL - r, r, t * 3, 3))
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=330))

PLAN = [("big ball", 1), ("middle ball", 2), ("head", 3), ("carrot nose", 4), ("hat + scarf", 5)]
def plan_card(img, d, tt, done=0):
    s = pop(tt, 0.4)
    if s <= 0.05: return
    x, y = W / 2 + 300, 430; w, h = 760 * s, 520 * s
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=int(36 * s), fill=(255, 252, 240), outline=OUTL, width=7)
    d.text((x, y - h / 2 + 50 * s), "OUR SNOWMAN PLAN", font=B.font(56 * s), fill=BLUE, anchor="mm")
    for i, (txt, p) in enumerate(PLAN):
        k = pop(tt - 0.5 - 0.5 * i, 0.3)
        if k <= 0.05: continue
        yy = y - h / 2 + 130 * s + i * 76 * s
        d.text((x - w / 2 + 60 * s, yy), f"{i + 1}.", font=B.font(50 * s * k), fill=RED, anchor="mm")
        d.text((x - w / 2 + 110 * s, yy), txt, font=B.font(50 * s * k), fill=OUTL, anchor="lm")
        if i < done: d.line([(x + w / 2 - 110 * s, yy), (x + w / 2 - 90 * s, yy + 20 * s), (x + w / 2 - 50 * s, yy - 24 * s)], fill=GREEN, width=12)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc); sc.A["papa"].update(x=640, arm=150 if u < 4 else 40, arm_l=-30, look=(20, -6)); sc.A["kid"].update(x=300)
    sc.A["frog"].update(x=1520)
    if u < 9.4: sc.ui.append(lambda img, d: plan_card(img, d, u - 0.8))
    if u > 5.2: sc.A["kid"].update(arm=160, arm_l=-160, feet=hop(u), laugh=True)

@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "ROLL A BIG SNOWBALL!", BLUE); P = sc.A["papa"]
    sc.A["frog"].update(x=1700); sc.A["kid"].update(x=250)
    if u < 9.4:
        k = clamp((u - 1.6) / 7.4); r = 40 + 190 * ease(k); bx = 760 + 440 * k
        P.update(x=bx - r - 90, arm=100, arm_l=-80, mirror=False, look=(30, 4), feet=FL - abs(math.sin(u * 6)) * 8, brows=1 if u > 6 else 0)
        sc.over.append(lambda img, d: snowball(d, bx, FL - r, r, bx / 60.0, 5))
        if 6.0 < u < 8.8: sc.word("BIGGER!", W / 2, 330, 110, BLUE, u - 6.0)
        sc.A["kid"].update(look=(30, -8), arm=150 if u > 5.4 else 40)
    elif u < 13.0:
        q = u - 9.4; r = 230; bx = 1200 - 760 * ease(clamp((q - 0.6) / 2.4)); rot = bx / 60.0
        if q < 1.6:
            P.update(x=1200 - r - 90, brows=1, mouth=0.9, arm=160, arm_l=-160, look=(30, -10))
            if q > 0.6: P.update(x=min(1200 - r - 90, bx - r - 60))
        else:
            P["hide"] = True
            sc.under.append(lambda img, d: S.lie(img, "papa", PS * 0.9, 680, FL - 70, mouth=0.8, brows=1, arm=170, arm_l=-170))
            if q < 2.2: sc.word("SQUISH!", 760, 380, 120, RED, q - 1.6)
        if q < 3.2: sc.over.append(lambda img, d: snowball(d, bx, FL - r, r, rot, 5))
        else: sc.over.append(lambda img, d: snow_burst(d, 330, FL - 200, q - 3.2, 30, 8, 1.0, 34))
        sc.A["kid"].update(arm=160, arm_l=-160, brows=1, look=(20, -10), x=300)
        if q > 3.2: sc.shake = 14 * (1 - clamp((q - 3.2) / 0.5))
    else:
        q = u - 13.0
        if q < 1.0:
            P["hide"] = True
            sc.under.append(lambda img, d: S.lie(img, "papa", PS * 0.9, 680, FL - 70, blink=True, arm=170, arm_l=-170))
        else:
            P.update(x=760, feet=hop(q, 6, 30) if q < 2.0 else FL, arm=150, arm_l=-150, laugh=q > 3, look=(0, -6))
            hx_, hy_ = P["x"], B.head_y(PS, P["feet"]) - 150
            sc.over.append(lambda img, d: snow_mound(d, hx_, hy_ + 30, 200, 70))
            if q < 3.0: sc.over.append(lambda img, d: ST.dizzy(d, hx_, hy_ - 40, t, 120))
        sc.A["kid"].update(x=300, laugh=q > 3.0, arm=150, arm_l=-150)

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 2, "SHAKE THE TREE!", GREEN); P = sc.A["papa"]
    sc.A["frog"].update(x=1080); sc.A["star"].update(x=700)
    shake = 0.0
    if u < 2.6: P.update(x=PX + (1440 - PX) * ease(clamp((u - 0.6) / 1.8)), feet=hop(u, 7, 14))
    else: P.update(x=1440)
    if 2.8 < u < 6.8:
        shake = math.sin(u * 22); P.update(arm=150 + 10 * shake, arm_l=-150, tilt=6 * shake, look=(30, -20))
        sc.word("SHAKE! SHAKE!", 1100, 300, 100, GREEN, u - 3.0)
        sc.over.append(lambda img, d: snow_burst(d, TREEX, 400, (u - 2.8) % 1.0, 10, int(u), 0.4, 14))
    sc.back.append(lambda img, d: pine(d, TREEX, FL - 20, 620, shake))
    if 6.8 <= u < 7.4:
        y = 220 + (FL - 380 - 220) * ((u - 6.8) / 0.6) ** 2
        sc.over.append(lambda img, d: snow_mound(d, 1440, y + 80, 360, 160))
        P.update(look=(0, -30), brows=1, mouth=0.9)
    if 7.4 <= u < 13.0:
        P["hide"] = True; q = u - 7.4
        sq = 1 + 0.15 * math.sin(q * 20) * (1 - clamp(q / 0.5))
        def mound(img, d):
            snow_mound(d, 1440, FL + 10, 400 * sq, 420 / sq)
            if q > 1.0:
                bl = int(q * 3) % 4 == 0
                for sx in (-1, 1):
                    ex, ey = 1440 + sx * 40, FL - 300
                    if bl: d.line([(ex - 18, ey), (ex + 18, ey)], fill=OUTL, width=6)
                    else: d.ellipse([ex - 18, ey - 22, ex + 18, ey + 22], fill=(255, 255, 255), outline=OUTL, width=4); d.ellipse([ex - 9, ey - 6, ex + 9, ey + 14], fill=OUTL)
        sc.under.append(mound)
        if q < 0.7: sc.word("WHUMP!", 1440, 360, 140, BLUE, q); sc.shake = 12 * (1 - q / 0.7)
        sc.A["kid"].update(arm=160, arm_l=-160, laugh=q > 1.4, feet=hop(q) if q > 1.4 else FL)
        if q > 2.6: sc.A["frog"].update(x=1440, feet=FL - 410 + 5 - abs(math.sin(q * 4)) * 30)
        if 3.0 < q < 5.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Is Papa in there? Knock knock!", q - 3.0, 95, size=58))
    if u >= 13.0:
        q = u - 13.0; P.update(tilt=10 * math.sin(q * 40) * (1 - clamp((q - 3.0) / 1.0)), arm=40, arm_l=-40, brows=1, mouth=0.4)
        sc.over.append(lambda img, d: snow_burst(d, 1440, FL - 300, q, 40, 11, 1.2, 34))
        if q < 3.6: sc.word("BRRRR!", 1440, 260, 130, BLUE, q - 0.2)
        if q > 0.3: sc.A["frog"].update(x=1650, feet=FL + 5)
        sc.A["kid"].update(laugh=q > 3.4, arm=150, arm_l=-150)

@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 3, "THE SUPER SHOVEL!", RED); P = sc.A["papa"]
    P.update(x=1150, mirror=False, look=(30, 10)); sc.A["frog"].update(x=640); sc.A["star"].update(x=520, feet=520)
    sc.A["kid"].update(x=330)
    bury = ease(clamp((u - 2.2) / 7.0))
    if u < 9.4:
        if u > 2.2:
            ph = (u - 2.2) * 2.27 * math.pi; ang = -0.4 + 1.2 * (0.5 + 0.5 * math.sin(ph))
            P.update(arm=110 + 40 * math.sin(ph), arm_l=-60, feet=FL - abs(math.sin(ph)) * 10)
            hx_, hy_ = hand(P)
            sc.over.append(lambda img, d: shovel(d, hx_, hy_, math.pi - ang + 0.2))
            for j in range(4):
                q = ((u - 2.2) * 2.27 + j * 0.25) % 1.0
                px = 1050 - 650 * q; py = FL - 260 - 420 * math.sin(q * math.pi)
                sc.over.append(lambda img, d, px=px, py=py: d.ellipse([px - 30, py - 26, px + 30, py + 26], fill=SNOWC, outline=SHADE, width=3))
        if u > 5.4: sc.A["kid"].update(arm=160, arm_l=-160, brows=1, mouth=0.8 if u < 7 else None)
        if sc.A["kid"].get("mouth") is None: sc.A["kid"].pop("mouth", None)
    else:
        P.update(mirror=True, look=(-30, 0), brows=1, arm=60 if u < 15 else 40)
        hx_, hy_ = hand(P); sc.over.append(lambda img, d: shovel(d, hx_, hy_, -1.2))
    # the buried friends
    if u < 12.6:
        for nm in ("kid", "frog", "star"): sc.A[nm]["hide"] = bury > 0.85
        def piles(img, d, b=bury):
            if b < 0.05: return
            snow_mound(d, 330, FL + 10, 380 * b, 560 * b); snow_mound(d, 640, FL + 10, 220 * b, 220 * b)
            if b > 0.4: d.ellipse([520 - 70 * b, 520 - 60 * b, 520 + 70 * b, 520 + 60 * b], fill=SNOWC, outline=OUTL, width=4)
        sc.over.append(piles)
        if 10.0 < u < 12.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Barsy? Can YOU find him?", u - 10.0, 95, size=58))
        if 11.0 < u < 12.6:
            k = int(u * 3) % 2
            sc.over.append(lambda img, d: S.arrow(d, 330 + 40 * k, 220, 330, 330, RED, 24))
    else:
        q = u - 12.6
        sc.over.append(lambda img, d: snow_burst(d, 330, FL - 250, q, 30, 4, 1.0, 30)); sc.over.append(lambda img, d: snow_burst(d, 640, FL - 80, q, 14, 6, 0.6, 20))
        sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(q))
        if q > 3.4:
            sc.over.append(lambda img, d: snow_mound(d, 1360, FL + 6, 90, 40))
            if q < 6: sc.word("TINY!", 1360, 650, 100, RED, q - 3.4); sc.over.append(lambda img, d: S.arrow(d, 1360, 740, 1360, 860, RED, 22))

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["kid"].update(arm=160, arm_l=-40)
    for k, st in enumerate((3.4, 6.0, 11.0)):
        nxt = (3.4, 6.0, 11.0, 99)[k + 1]
        if st < u < nxt:
            q = u - st; sc.word("BRRRR!" if k < 2 else "BRRRRRR!!!", W / 2, 330, 110 + 30 * k, [BLUE, PURP, RED][k], q)
            if q < 1.8:
                for nm, sg in (("kid", 1), ("papa", -1)): sc.A[nm].update(tilt=6 * math.sin(q * 50) * sg, arm=60, arm_l=-60, brows=1)
                sc.A["frog"].update(rot=10 * math.sin(q * 50))
    if 2.6 < u < 3.6 or 5.4 < u < 6.4 or 10.2 < u < 11.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Your turn! Shiver and say BRRR!", 0.5, 95, size=58))

@v
def V_bonk(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, PX + 10, B.head_y(PS, FL) - 250))

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; P.update(x=720); sc.A["kid"].update(x=300)
    sc.under.append(lambda img, d: (d.ellipse([1000, FL - 30, 1820, FL + 40], fill=ICE, outline=(150, 200, 240), width=6),
                                    d.line([(1100, FL), (1250, FL - 6)], fill=(255, 255, 255), width=5), d.line([(1500, FL + 10), (1680, FL + 2)], fill=(255, 255, 255), width=5)))
    sc.over.append(lambda img, d: snow_mound(d, 720, FL + 30, 380, 70))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.2, GREEN, y=330))
    F = sc.A["frog"]
    if u < 2.6: F.update(x=1180, feet=FL + 5 - abs(math.sin(u * 3)) * 40)
    elif u < 8.0:
        q = u - 2.6; x = 1410 + 330 * math.sin(q * 1.15 - 0.7); F.update(x=x, rot=q * 300, feet=FL + 5)
        if 3.2 < u < 7.6: sc.word("WHEEE!", x, 600, 90, GREEN, u - 3.2)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x, FL - 40, 1 if math.cos(q * 1.15 - 0.7) > 0 else -1, 3, 100))
    else:
        F["hide"] = u < 15.6
        if u < 8.4: sc.over.append(lambda img, d: snow_burst(d, 1000, FL - 60, u - 8.0, 16, 9, 0.6, 22))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, -10) if int(u / 2) % 2 else (-30, -10))
        if 9.0 < u < 15.4:
            sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy? Can YOU see him?", u - 9.0, 95, size=58))
            if 11.0 < u < 15.4:
                wig = math.sin(u * 30) * 6
                sc.over.append(lambda img, d: (d.ellipse([840 + wig - 16, FL - 10, 840 + wig + 16, FL + 22], fill=(255, 255, 255), outline=OUTL, width=3),
                                               d.ellipse([884 + wig - 16, FL - 10, 884 + wig + 16, FL + 22], fill=(255, 255, 255), outline=OUTL, width=3),
                                               d.ellipse([844 + wig - 7, FL - 2, 844 + wig + 7, FL + 14], fill=OUTL), d.ellipse([888 + wig - 7, FL - 2, 888 + wig + 7, FL + 14], fill=OUTL)))
        if u > 15.6:
            q = u - 15.6
            lift = 300 * math.sin(clamp(q / 0.9) * math.pi)
            P.update(feet=FL - lift, arm=170, arm_l=-170, mouth=0.9 if q < 1.0 else 0.3, brows=1)
            F.update(x=860, feet=FL + 5 - 160 * math.sin(clamp(q / 0.6) * math.pi), rot=0)
            if q < 0.6: sc.word("BOING!", 760, 300, 120, GREEN, q)
            if q > 0.9: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_try4(sc):
    u, t = sc.u, sc.t; sc.bg = "hill"; badge_ui(sc, 4, "THE SLED!", RED)
    cast(sc, frog=False); P = sc.A["papa"]; K_ = sc.A["kid"]; K_.update(x=330, mirror=True)
    sc.A["star"].update(x=600)
    sc.actor("frog", "frog", 470, FL + 5, FS, z=3)
    if u < 3.0:
        x = 1700; P.update(x=x, feet=hill_y(x) - 30, arm=150, arm_l=-40, mirror=True, look=(-20, -6))
        sc.under.append(lambda img, d: sled(d, x, hill_y(x) + 6, 1.0, 0))
    elif u < 7.0:
        q = (u - 3.0) / 4.0; x = 1700 - 1000 * q ** 1.5; y = hill_y(x)
        dx = 1.0; slope = (hill_y(x - dx) - hill_y(x + dx)) / 2; ang = -math.degrees(math.atan(slope))
        P.update(x=x, feet=y - 30, mirror=True, arm=170, arm_l=-170, mouth=0.8 if u > 5.6 else 0.4, tilt=-ang * 0.6, look=(-20, 0))
        sc.under.append(lambda img, d: sled(d, x, y + 6, 1.0, ang))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 120, y - 120, -1, 4, 160))
        sc.over.append(lambda img, d: snow_burst(d, x + 140, y, (u * 2) % 0.6, 8, int(u * 2), 0.3, 14))
    elif u < 8.4:
        q = (u - 7.0) / 1.4; x = 700 - 520 * q; y = FL - 30 - 380 * math.sin(q * math.pi * 0.85)
        P.update(x=x, feet=y, rot=-200 * q, cy=y - 300, mirror=True, mouth=0.9, brows=1, arm=170, arm_l=-170)
        sc.under.append(lambda img, d: sled(d, 700 - 360 * q, FL - 10 - 200 * math.sin(q * math.pi), 1.0, 300 * q))
        if q < 0.5: sc.word("WHEEE!", 700, 300, 120, RED, q)
    else:
        q = u - 8.4; P["hide"] = True
        pull = 0.0 if q < 4.6 else clamp((q - 4.6) / 3.4)
        def drift(img, d, q=q):
            snow_mound(d, 700, FL + 10, 360, 260)
            if q < 7.8:
                kick = math.sin(q * 12) * 20
                for sx in (-1, 1):
                    lx = 700 + sx * 40; ly = FL - 250 - 40 * pull
                    d.line([(lx, ly + 40), (lx + kick * sx, ly - 90)], fill=OUTL, width=60); d.line([(lx, ly + 40), (lx + kick * sx, ly - 90)], fill=(120, 165, 225), width=48)
                    d.ellipse([lx + kick * sx - 40, ly - 150, lx + kick * sx + 40, ly - 80], fill=(240, 240, 245), outline=OUTL, width=5)
            if q < 1.0: snow_burst(d, 700, FL - 200, q, 36, 12, 1.1, 30)
        sc.under.append(drift)
        if q < 7.8: sc.under.append(lambda img, d: sled(d, 1000, FL - 10, 0.9, -20))
        K_.update(x=470 if q > 3 else 330, mirror=False, arm=160, arm_l=-160 if q < 3 else 160, look=(30, -20), brows=1)
        if q > 4.6 and q < 7.8:
            n = 1 + min(2, int((q - 4.6) / 1.0))
            sc.ui.append(lambda img, d: B.big_text(d, (700, 330), str(n), 200, [RED, BLUE, GREEN][n - 1], pop((q - 4.6) % 1.0, 0.25)))
            sc.A["frog"].update(x=300, feet=FL + 5 - abs(math.sin(q * 6)) * 30)
        if q >= 7.8:
            qq = q - 7.8; P.update(hide=False, x=700 + 200 * clamp(qq / 0.6), feet=FL - 300 * math.sin(clamp(qq / 0.7) * math.pi), arm=170, arm_l=-170, laugh=qq > 1.2, mouth=0.8 if qq < 1.2 else None, mirror=False)
            if P.get("mouth") is None: P.pop("mouth", None)
            hx_ = P["x"]; hy_ = B.head_y(PS, P["feet"])
            sc.over.append(lambda img, d: sled(d, hx_, hy_ - 130, 0.7, 180))
            sc.over.append(lambda img, d: d.chord([hx_ - 70, hy_ + 30, hx_ + 70, hy_ + 130], 0, 180, fill=SNOWC, outline=OUTL, width=4))
            if qq < 0.6: sc.word("POP!", 700, 300, 140, RED, qq)
            K_.update(laugh=qq > 1.2, x=470 - 120 * clamp(qq), arm=150, arm_l=-150)

@v
def V_try5(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 5, "STACK IT UP!", PURP); P = sc.A["papa"]
    sc.A["frog"].update(x=1760); P.update(x=1300, mirror=True, look=(-10, -20))
    bottom = 1.0 if u < 11.0 else 1.0 - clamp((u - 11.0) / 0.6)
    if bottom > 0: sc.under.append(lambda img, d: snowball(d, 1000, FL - 140 * bottom, 140, 0.4, 3) if bottom > 0.98 else snow_mound(d, 1000, FL + 10, 320, 280 * bottom))
    else: sc.under.append(lambda img, d: snow_mound(d, 1000, FL + 10, 360, 70))
    if u < 9.0:
        lift = ease(clamp((u - 1.2) / 2.0)); wob = math.sin(u * 7) * 30 * clamp((u - 3.2) / 1.0)
        P.update(arm=110 + 60 * lift, arm_l=-110 - 60 * lift, tilt=wob * 0.2, feet=FL - abs(math.sin(u * 4)) * 6 * lift, brows=1 if u > 4 else 0)
        bx = 1300 + wob - (300 * clamp((u - 6.0) / 2.6)); by = FL - 150 - 520 * lift
        sc.over.append(lambda img, d: snowball(d, bx, by, 110, 0.0, 4))
        if 3.4 < u < 8.6: sc.word("WOBBLE...", 1300, 240, 90, PURP, u - 3.4)
        if u > 6.0: P.update(x=1300 - 300 * clamp((u - 6.0) / 2.6))
    else:
        q = u - 9.0; P.update(x=1000, brows=1, arm=60, arm_l=-60, mouth=0.6 if q < 2.0 else 0.2)
        hx_, hy_ = 1000, B.head_y(PS, FL) - 160
        sc.over.append(lambda img, d: snow_burst(d, hx_, hy_, q, 34, 7, 1.0, 30))
        sc.over.append(lambda img, d: snow_mound(d, hx_, hy_ + 40, 230, 80))
        if q < 0.6: sc.word("POOF!", 1000, 300, 130, PURP, q)
        if 2.0 < q < 3.0: sc.word("CRUMBLE!", 1000, 300, 110, BLUE, q - 2.0)
        if q > 5.0: sc.A["kid"].update(droop=1) if False else sc.A["kid"].update(look=(20, 10), arm=20, arm_l=-20)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); sc.snow_k = 0.4
    sc.under.append(lambda img, d: snow_mound(d, 1000, FL + 10, 360, 70))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(0, 14), arm=12, arm_l=-12, tilt=4 if nm == "kid" else -4)
    sc.A["frog"].update(feet=FL + 5); sc.A["star"].update(feet=420 + 10 * math.sin(t))

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]
    P.update(x=600, mirror=True); Kd.update(x=190); sc.A["frog"].update(x=860)
    bush_shake = 0.0
    if u < 15.0:
        if u < 1.4: P.update(brows=1, look=(30, -10)); Kd.update(brows=1)
        n = int(clamp((u - 2.2) / 0.55, 0, 9))
        for i in range(n):
            px_, py_ = 900 + i * 62, FL + 40 - (i % 2) * 34
            sc.under.append(lambda img, d, px_=px_, py_=py_: footprint(d, px_, py_, 0.8))
        if 3.4 < u < 6.0: sc.over.append(lambda img, d: S.arrow(d, 920, 720, 960, 900, RED, 24))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, 10) if u < 7 else (40, -10), brows=1)
        if 4.6 < u < 11.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Who made these footprints? Can YOU guess?", u - 4.6, 95, size=54))
        if 7.4 < u < 9.6: sc.over.append(lambda img, d: bear_icon(d, 900, 480))
        if 9.6 < u < 11.8: sc.over.append(lambda img, d: roo_icon(d, 1150, 480))
        if 11.0 < u < 13.6: bush_shake = math.sin(u * 30)
        if 12.4 < u < 15.0:
            sc.word("WHO'S THAT?!", W / 2, 300, 130, RED, u - 12.4)
            ey = FL - 260 - 80 * ease(clamp((u - 13.2) / 0.5))
            if u > 13.2: sc.back.append(lambda img, d, k=ease(clamp((u - 13.2) / 0.5)): peek(img, BUSHX + 30, FL - 170, k, t))
        sc.under.append(lambda img, d, bs=bush_shake: bush(d, BUSHX, FL + 10, bs, 1.0 if u < 11.4 else 1.0 - clamp((u - 11.4) / 0.4)))
        if 11.4 < u < 12.6: sc.over.append(lambda img, d: snow_burst(d, BUSHX, FL - 160, u - 11.4, 20, 3, 0.6, 26))
    else:
        q = u - 15.0
        sc.under.append(lambda img, d: bush(d, BUSHX, FL + 10, 0.0, 0.0))
        for i in range(9):
            px_, py_ = 900 + i * 62, FL + 40 - (i % 2) * 34
            sc.under.append(lambda img, d, px_=px_, py_=py_: footprint(d, px_, py_, 0.8))
        if q < 1.0:
            k = q / 1.0; cx = BUSHX + (1150 - BUSHX) * k; cy = FL - 320 * math.sin(k * math.pi)
            sc.actor("clover", "clover", cx, cy, CS, z=2, mirror=True, arm=150, arm_l=-150, mouth=0.6, look=(-20, 0))
        else:
            sc.actor("clover", "clover", 1150, FL, CS, z=2, mirror=True, arm=40, arm_l=-30, look=(-20, 0))
            C_ = sc.A["clover"]
            if q < 3.0: C_.update(thump=abs(math.sin(q * 6)) if q < 2.0 else 0.0, arm=150, arm_l=-150)
            if q < 2.0: sc.word("THUMP THUMP!", 960, 170, 120, S.CLV_LV2, q - 0.4)
            if 2.0 < q < 6.2: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "CLOVER", "the thumping bunny!", q - 2.0, (110, 85, 210)))
            if 6.4 < q < 10.0: C_.update(arm=150, arm_l=-40, laugh=q > 8.6)
            if 14.4 < q < 17.0: C_.update(arm=150, arm_l=-150, hop=1.0)
            if 17.0 < q < 19.2:
                C_.update(thump=abs(math.sin((q - 17.0) * 7)))
                sc.over.append(lambda img, d: snow_burst(d, 1150, FL - 20, (q - 17.0) % 0.7, 10, int(q * 3), 0.4, 18))
            if q > 18.6:
                sc.over.append(lambda img, d: snowball(d, 950, FL - 70, 70, 0.3, 6))
                if q < 21: sc.word("PERFECT!", 950, 640, 100, GREEN, q - 18.8); sc.over.append(lambda img, d: S.ring(d, 950, FL - 70, 100, GREEN))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, 0), brows=0, laugh=1 < q < 5)
        if 0.8 < q < 5: Kd.update(arm=160, arm_l=-160, feet=hop(u)); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 6)) * 60)
        if q > 19.6: Kd.update(arm=160, arm_l=-160, feet=hop(u)); P.update(arm=150, arm_l=-150, laugh=True)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc, clover=True); P = sc.A["papa"]; C_ = sc.A["clover"]
    P.update(x=820); C_.update(x=1250); sc.A["frog"].update(x=1530); sc.A["kid"].update(x=420)
    if u < 3.2: sc.ui.append(lambda img, d: S.banner(d, W, "PAT PAT, THUMP THUMP!", u + 0.3, (110, 85, 210), y=330))
    n = 0
    if 3.6 < u < 14.0:
        st = (u - 3.6) / 2.0; n = int(st) + 1; ph = st % 1.0
        for nm in ("kid", "papa", "clover"):
            a_ = sc.A[nm]
            if ph < 0.4: a_.update(arm=100 + 30 * math.sin(ph * 30), arm_l=-100 - 30 * math.sin(ph * 30))
            elif nm == "clover": a_.update(thump=abs(math.sin(ph * 10)))
            else: a_.update(feet=FL - abs(math.sin(ph * 10)) * 20, arm=40, arm_l=-40)
        sc.ui.append(lambda img, d: ST.caption(d, W, "Stomp with us! THUMP THUMP!", u - 3.6, 95, size=58))
        if ph > 0.4: sc.word("THUMP!", 960, 300, 100 + 10 * n, [RED, BLUE, GREEN, ORANGE, PURP][(n - 1) % 5], (ph - 0.4) * 2)
    cnt = min(5, n if u < 14 else 5)
    for i in range(cnt):
        sc.under.append(lambda img, d, i=i: snowball(d, 560 + i * 180, 1000, 62, i, 10 + i))
        if u < 14.0 and i == cnt - 1: sc.ui.append(lambda img, d, i=i: B.big_text(d, (560 + i * 180, 990), str(i + 1), 80, RED, pop(((u - 3.6) / 2.0) % 1.0, 0.25)))
    if 14.2 < u < 19.0:
        q = u - 14.2; sink = 240 * ease(clamp(q / 0.4)) * (1 - ease(clamp((q - 3.4) / 0.8)))
        P.update(feet=FL + sink, arm=160, arm_l=-160, brows=1, mouth=0.7 if q < 1.6 else 0.2)
        sc.over.append(lambda img, d: snow_mound(d, 820, FL + 14, 420, 70 + sink * 0.2))
        if q < 0.6: sc.word("OOPS!", 820, 280, 120, RED, q)
        if q > 1.8: C_.update(laugh=True); sc.A["kid"].update(laugh=True)
    if u > 19.4: C_.update(arm=150, arm_l=-150); P.update(arm=150, arm_l=-150, laugh=True)

@v
def V_song2(sc):
    t = sc.t; cast(sc, clover=True); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t); li = L["li"] if L is not None else -1
    sc.A["papa"].update(x=820); sc.A["clover"].update(x=1250); sc.A["frog"].update(x=1540); sc.A["kid"].update(x=420)
    for nm in ("kid", "papa", "clover"):
        a_ = sc.A[nm]
        if li in (0, 4):
            if nm == "clover": a_.update(thump=abs(math.sin(ph * math.pi)), arm=120, arm_l=-120)
            else: a_.update(feet=FL - abs(math.sin(ph * math.pi)) * 20, arm=100 + 30 * abs(sw), arm_l=-100 - 30 * abs(sw))
        elif li in (2, 6): a_.update(feet=FL - abs(math.sin(ph * math.pi)) * 60, arm=150, arm_l=-150)
        else: a_.update(arm=130 + 30 * sw, arm_l=-130 + 30 * sw, tilt=6 * sw)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 90)
    for i in range(5): sc.under.append(lambda img, d, i=i: snowball(d, 560 + i * 170, 1020 - abs(math.sin(ph * math.pi + i)) * 30, 48, i, 10 + i))
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "THUMP THUMP HOP!", sc.u + 0.5, (110, 85, 210), y=330))

@v
def V_build(sc):
    u, t = sc.u, sc.t
    if u < 9.0:
        cast(sc, clover=True); P = sc.A["papa"]; C_ = sc.A["clover"]
        P.update(x=760); C_.update(x=1340); sc.A["kid"].update(x=380); sc.A["frog"].update(x=1760)
        sc.under.append(lambda img, d: (snowball(d, 1060, FL - 110, 110, 1.0, 3), snowball(d, 1060, FL - 290, 80, 2.0, 4)))
        sc.under.append(lambda img, d: spot_mark(d, SNX, FL + 20))
        if u < 4.2:
            C_.update(arm=150, arm_l=-40); sc.over.append(lambda img, d: S.arrow(d, 1480, 700, SNX + 40, FL - 30, BLUE, 22))
        if 4.4 < u < 8.0: P.update(arm=160, arm_l=-30, look=(30, -20)); sc.word("THE HILL!", 1300, 300, 100, BLUE, u - 5.2)
        if u > 8.0:
            for nm in ("kid", "papa"): sc.A[nm].update(feet=hop(u), arm=160, arm_l=-160, laugh=True)
    else:
        q = u - 9.0; sc.bg = "hill"
        k = clamp(q / 8.0); r = 50 + 190 * ease(k); bx = 1520 - 120 * k
        sc.actor("papa", "papa", bx + r + 70, HT + 6 - abs(math.sin(q * 6)) * 8, PS * 0.85, z=1, mirror=True, arm=100, arm_l=-80, look=(-30, 4), brows=1 if q > 5 else 0)
        sc.over.append(lambda img, d: snowball(d, bx, HT + 6 - r, r, -bx / 60.0, 7))
        hill_team(sc, look=(40, -24))
        if 3.0 < q < 7.0: sc.word("BIGGER... BIGGER!", 900, 250, 100, BLUE, q - 3.0)

def hill_team(sc, look=(40, -20), jump=0.0):
    """Barsy, Clover and Froggy at the bottom-left of the hill looking up."""
    sc.actor("kid", "kid", 220, FL - jump, KS * 0.85, z=2, mirror=True, arm=150, arm_l=-150, look=look)
    sc.actor("clover", "clover", 480, FL - jump * 0.9, CS * 0.85, z=2, mirror=False, arm=150, arm_l=-40, look=look)
    sc.actor("frog", "frog", 70, FL + 5 - jump * 1.1, FS * 0.85, z=3)

@v
def V_twist(sc):
    u, t = sc.u, sc.t; sc.bg = "hill"; r = 240
    if u < 2.4:
        hill_team(sc, (40, -24)); bx = 1400; sc.over.append(lambda img, d: snowball(d, bx, HT + 6 - r, r, 0.0, 7))
        sc.actor("papa", "papa", bx + r + 70, HT + 6, PS * 0.85, z=1, mirror=True, arm=150, arm_l=-150, look=(-30, -10), laugh=True)
    elif u < 6.6:
        q = u - 2.4; bx = 1400 - 90 * q - 30 * q * q; rot = -bx / r
        top = hill_y(bx) - 2 * r
        hill_team(sc, (40, -10)); sc.A["kid"].update(brows=1, arm=160, arm_l=-160); sc.A["clover"].update(shock=True)
        sc.over.append(lambda img, d: snowball(d, bx, hill_y(bx) - r + 10, r, rot, 7))
        px_ = bx - r - 60 + 30 * clamp(q / 4.2); py_ = hill_y(px_) - abs(math.sin(q * 12)) * 24
        sc.actor("papa", "papa", px_, py_, PS * 0.8, z=1, mirror=True, arm=170 + 10 * math.sin(q * 12), arm_l=-170, mouth=0.9, brows=1, look=(30, -6), tilt=-8)
        sc.over.append(lambda img, d: ST.sweat(d, px_ + 120, py_ - 560, q))
        if q > 1.0: sc.word("RUN, PAPA, RUN!", 960, 250, 100, RED, q - 1.0)
    else:
        q = u - 6.6; bx = 1400 - 90 * 4.2 - 30 * 4.2 ** 2 - 300 * q; rot = -bx / r
        jump = 400 * math.sin(clamp((q - 0.2) / 1.0) * math.pi)
        hill_team(sc, (-40, 10) if q > 1.0 else (20, 10), jump)
        if 0.1 < q < 1.0:
            for nm in ("kid", "clover"): sc.A[nm].update(arm=170, arm_l=-170, mouth=0.9, shock=True) if nm == "clover" else sc.A[nm].update(arm=170, arm_l=-170, mouth=0.9, brows=1)
        if q > 3.0:
            for nm in ("kid", "clover"): sc.A[nm].update(mirror=nm == "clover" and False, arm=160, arm_l=-40)
        if bx > -400: sc.over.append(lambda img, d: papa_ball(img, bx, FL - r + 10, r, rot, t))
        if q < 0.6: sc.word("GULP!", 700, 300, 140, BLUE, q)
        if 0.8 < q < 3.6: sc.word("SNOWBALL PAPA!", 960, 250, 120, RED, q - 0.8)
        if q < 1.2 and jump > 20: sc.word("JUMP!", 330, 420, 90, GREEN, q - 0.15)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "street"; sc.scroll = u * 520
    r = 240 + 20 * clamp(u / 40); bx = 1180 + 40 * math.sin(t * 0.7); cy = FL - r
    rot = sc.scroll / r
    events = []
    # props on the street (world x relative to the screen)
    def wx(at): return 1180 + (at - u) * 520         # a prop placed so the ball reaches it at time `at`
    mx = wx(9.0)
    if -200 < mx < W + 200:
        hitk = clamp((u - 9.0) / 0.4)
        sc.back.append(lambda img, d: mailbox(d, mx, 960, 1 - hitk))
        if u > 9.0:
            for j in range(4): sc.over.append(lambda img, d, j=j: letter(d, mx - 120 - j * 60 * (u - 9.0) * 3, 600 - 300 * math.sin(clamp((u - 9.0) / 2.0) * math.pi) + j * 30, (u - 9.0) * 4 + j))
    sx_ = wx(16.0)
    if -300 < sx_ < W + 300:
        sc.back.append(lambda img, d: (snowman(d, sx_ - 160, 960, 3 if u > 16.0 else 5, 0.7, t), snowman(d, sx_ + 80, 960, 5, 0.5, t)))
    carrot_on = u > 16.0
    birds = u > 23.6
    fx_ = wx(23.4)
    if -200 < fx_ < W + 200:
        sc.back.append(lambda img, d: (d.rectangle([fx_ - 7, 700, fx_ + 7, 960], fill=(120, 80, 50), outline=OUTL, width=3), d.polygon([(fx_ - 60, 700), (fx_, 650), (fx_ + 60, 700)], fill=RED, outline=OUTL)))
        if u < 23.6:
            for k in range(2): sc.back.append(lambda img, d, k=k: bird(d, fx_ - 30 + k * 60, 690, 0.8, 0.2, k == 1))
    pond = 29.0 < u < 35.0
    if 28.0 < u < 36.0:
        px0 = wx(29.0); px1 = wx(35.0) + 600
        sc.back.append(lambda img, d: d.ellipse([px0 - 200, 900, px1, 1010], fill=ICE, outline=(150, 200, 240), width=6))
    hx_ = wx(44.0)
    if -300 < hx_ < W + 300:
        sc.back.append(lambda img, d: (d.rectangle([hx_ - 10, 650, hx_ + 10, 960], fill=(120, 80, 50), outline=OUTL, width=3),
                                       d.rounded_rectangle([hx_ - 120, 600, hx_ + 120, 690], radius=14, fill=GREEN, outline=OUTL, width=5),
                                       d.text((hx_, 645), "HOME", font=B.font(56), fill=(255, 255, 255), anchor="mm")))
    spin = (u - 29.0) * 8 if pond else 0.0
    sc.over.append(lambda img, d: papa_ball(img, bx, cy, r, rot, t, carrot_on, birds, mouth=0.9 if pond or 8.6 < u < 10 else 0.5))
    if pond: sc.over.append(lambda img, d: (ST.dizzy(d, bx, cy - r - 40, t, 140), ST.whoosh_lines(d, bx - r, cy, 1, 3, 140)))
    # the sled team chasing on the left
    sy = FL - 6 + 6 * math.sin(t * 9)
    sc.under.append(lambda img, d: sled(d, 380, sy + 6, 1.1, 0))
    sc.actor("clover", "clover", 300, sy - 30, CS * 0.8, z=2, arm=150 if u < 6 else 120, arm_l=-150, look=(30, -6), mirror=False)
    sc.actor("kid", "kid", 420, sy - 30, KS * 0.8, z=3, arm=160, arm_l=-40, look=(30, -10), mirror=False)
    sc.actor("frog", "frog", 520, sy - 20, FS * 0.8, z=4)
    sc.actor("star", "star", 700 + 60 * math.sin(t * 2), 360 + 30 * math.sin(t * 3), 50, z=4, rot=t)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 220, sy - 80, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT SNOWBALL!", u + 0.3, RED, y=330))
    if 16.0 < u < 19.4: sc.word("CARROT NOSE!", bx, 300, 100, ORANGE, u - 16.0)
    if 23.6 < u < 27.0: sc.word("TWEET TWEET!", bx, 280, 100, RED, u - 23.6)
    if 29.4 < u < 34.6: sc.word("WHEEE!", bx, 280, 120, BLUE, u - 29.4)
    if u > 41.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Back to our yard!", u - 41.0, 95, size=60))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "street"; sc.scroll = (TL.dur["chase"] + u) * 520
    r = 260; bx = 1180; cy = FL - r; rot = sc.scroll / r
    sc.over.append(lambda img, d: papa_ball(img, bx, cy, r, rot, t, True, True))
    sc.veil = 0.55
    def icon(d, i, cx, cy, s):
        if i == 0: d.ellipse([cx - 110 * s, cy - 30 * s, cx + 110 * s, cy + 40 * s], fill=ICE, outline=OUTL, width=4)
        elif i == 1: snowman(d, cx, cy + 50 * s, 5, 0.38 * s, t)
        else:
            d.rectangle([cx - 80 * s, cy - 40 * s, cx + 80 * s, cy + 50 * s], fill=(235, 120, 90), outline=OUTL, width=4)
            d.polygon([(cx - 100 * s, cy - 40 * s), (cx, cy - 110 * s), (cx + 100 * s, cy - 40 * s)], fill=(150, 70, 60), outline=OUTL)
            d.rectangle([cx - 20 * s, cy, cx + 20 * s, cy + 50 * s], fill=(130, 80, 50))
    sc.ui.append(lambda img, d: (B.big_text(d, (W / 2, 120), "Where will the snowball stop?", 100, RED, pop(u - 0.2, 0.3)),
                                 ST.quiz_cards(img, d, W, 470, [("A", "the pond"), ("B", "snowman spot"), ("C", "the house")], u - 1.0, None, icon, cw=420)))
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; cast(sc, clover=True); P = sc.A["papa"]; C_ = sc.A["clover"]; Kd = sc.A["kid"]
    sc.under.append(lambda img, d: spot_mark(d, SNX, FL + 20, 1.0 if u < LAND_T else 0.0))
    C_.update(x=760, mirror=False, look=(-30, 0)); Kd.update(x=300); sc.A["frog"].update(x=500)
    r = 260
    ramp_k = ease(clamp((u - 1.0) / 0.6))
    if u < LAND_T + 0.01:
        P["hide"] = True
        if u < 1.8: C_.update(thump=abs(math.sin(u * 7)), arm=150, arm_l=-150)
        if ramp_k > 0: sc.under.append(lambda img, d: snow_mound(d, 1000, FL + 12, 420, 150 * ramp_k))
        if u < 3.0:
            q = u / 3.0; bx = -300 + 1300 * q; cy = FL - r
        else:
            q = (u - 3.0) / (LAND_T - 3.0); bx = 1000 + (SNX - 1000) * q; cy = FL - r - 120 - 420 * math.sin(q * math.pi) + 120 * q
        rot = bx / r
        sc.over.append(lambda img, d: papa_ball(img, bx, cy, r, rot, t, True, False, mouth=0.9))
        if 2.9 < u < LAND_T: sc.word("WHOOSH!", 1100, 240, 110, BLUE, u - 2.9)
        for nm in ("kid", "clover"): sc.A[nm]["look"] = (40, -16)
        if u < 2.0: sc.word("THUMP!", 1150, 300, 110, S.CLV_LV2, u - 0.4)
    else:
        q = u - LAND_T
        sc.under.append(lambda img, d: snow_mound(d, 1000, FL + 12, 420, 150))
        if q < 7.6:
            P["hide"] = True
            sq = 1 + 0.18 * math.sin(q * 26) * (1 - clamp(q / 0.6))
            sc.under.append(lambda img, d: snowball(d, SNX, FL - r / sq, r, 0.4, 9))
            sc.under.append(lambda img, d: (papa_head(img, SNX, FL - 2 * r / sq - 40, 0.62 * 1.08, mouth=0.9 if q < 2 else (0.0 if q < 5 else 0.6), brows=1, laugh=2.0 < q < 5.0), carrot(ImageDraw.Draw(img), SNX - 10, FL - 2 * r / sq - 40 + 34, 1.2, 0.2)))
            if q < 1.6: sc.over.append(lambda img, d: snow_burst(d, SNX, FL - r, q, 60, 21, 1.6, 40)); sc.shake = 22 * (1 - clamp(q / 0.6))
            if q < 1.2: sc.word("BOOM!", SNX, 300, 170, BLUE, q)
            if 1.4 < q < 4.0: sc.word("PERFECT!", 1100, 260, 110, GREEN, q - 1.4)
        else:
            qq = q - 7.6
            parts = 1 + (qq > 1.0) + (qq > 2.4) + (qq > 3.6) + (qq > 4.8)
            if qq < 0.8: P.update(x=SNX - 300 * ease(clamp(qq / 0.8)), feet=FL - 360 * math.sin(clamp(qq / 0.8) * math.pi), arm=170, arm_l=-170, laugh=True)
            else: P.update(x=SNX - 300, laugh=qq > 6, arm=150, arm_l=-150 if qq > 5 else -30)
            def sm(img, d, parts=parts):
                snowman(d, SNX, FL + 2, parts, 1.65, t, ribbon=qq > 15.6 - 7.6 + 0.0 and qq > 9.0)
            sc.under.append(sm)
            if qq < 0.6: sc.word("POP!", SNX, 300, 130, RED, qq)
            for i, (lab, at) in enumerate((("MIDDLE!", 1.0), ("HEAD!", 2.4), ("CARROT!", 3.6), ("HAT + SCARF!", 4.8))):
                if at < qq < at + 1.2: sc.word(lab, SNX - 420, 260, 90, [BLUE, GREEN, ORANGE, RED][i], qq - at)
            if qq > 9.0 and qq < 12.0:
                k = ease(clamp((qq - 9.0) / 1.0)); sc.A["star"].update(x=1100 + (SNX + 160 - 1100) * k, feet=330 + 200 * k)
            if qq > 10.0: sc.word("BIGGEST SNOWMAN!", 960, 200, 120, BLUE, qq - 10.0) if qq < 14.0 else None
            if qq > 5.6:
                for nm in ("kid", "clover"): sc.A[nm].update(arm=160, arm_l=-160, feet=hop(u), laugh=True)
                sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 6)) * 70)
                if qq > 16: sc.A["clover"].update(thump=abs(math.sin(u * 7)))

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, clover=True)
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    sc.under.append(lambda img, d: snowman(d, SNX, FL + 2, 5, 1.65, t, True))
    sc.under.append(lambda img, d: (d.rectangle([1050, FL - 150, 1250, FL - 130], fill=(180, 120, 70), outline=OUTL, width=4),
                                    d.rectangle([1070, FL - 130, 1084, FL], fill=(150, 100, 60)), d.rectangle([1216, FL - 130, 1230, FL], fill=(150, 100, 60)),
                                    mug(d, 1100, FL - 150, RED, 0.7, t), mug(d, 1200, FL - 150, BLUE, 0.7, t + 0.4)))
    for nm, x in (("kid", BX), ("papa", PX - 60), ("clover", 1360)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm != "clover": a_.update(tilt=8 * sw)
    if li in (0, 4): sc.A["clover"].update(thump=abs(math.sin(ph * math.pi)), feet=FL)
    if li in (5,):
        for nm in ("kid", "papa"): sc.A[nm].update(arm=110, arm_l=-40)
        hx_, hy_ = hand(sc.A["kid"]); hx2, hy2 = hand(sc.A["papa"])
        sc.over.append(lambda img, d: (mug(d, hx_, hy_ + 20, BLUE, 0.6, t), mug(d, hx2, hy2 + 20, RED, 0.6, t)))
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "HOT COCOA PARTY!", sc.u + 0.4, RED, y=330))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, clover=True)
    sc.under.append(lambda img, d: snowman(d, SNX, FL + 2, 5, 1.65, t, True))
    sc.A["papa"].update(x=PX - 60); sc.A["clover"].update(x=1300)
    for nm in ("papa", "kid", "clover"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Clover will be back! THUMP THUMP!", 76, (110, 85, 210), pop(u - 9.0, 0.3)))

# ---------------- frame ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.bg = "yard"; sc.scroll = 0.0; sc.hook = hook; sc.back = []
    sc.veil = 0.0; sc.snow_k = 1.0
    V[beat](sc)
    if sc.bg == "yard": img = yard_bg(t, sc)
    elif sc.bg == "hill": img = HILL.copy()
    else: img = street_bg(t, sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        gy = FL + 4 if sc.bg != "hill" else hill_y(a["x"]) + 4
        if sc.bg != "hill" or a["feet"] > gy - 400: ST.shadow(d, a, gy, (205, 220, 240))
    for a in acts: img = ST.draw_actor(img, a, t, MOUTH)
    d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    img = snowfall(img, t, sc.snow_k); d = ImageDraw.Draw(img)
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
        img = S.hook_cam(img, t, SNX - 100, 560, 1.35, 1.4, 0.8, (LAND_T - HOOK_U,), 34)
        img = ST.hook_ui(img, t, "BOOM!", BLUE)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- thumbnails ----------------
def thumb_a(path):
    """HUGE snowball with Papa's shocked face rolling at us, carrot nose + birds riding; Clover thumping; 'SNOWBALL PAPA!'."""
    img = S.burst(W, H, (170, 220, 255), (45, 110, 230), 1100, 560).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 960, W, H], fill=SNOWC); d.line([(0, 960), (W, 960)], fill=OUTL, width=8)
    for k in range(4): d.line([(300 - 40 * k, 500 + 90 * k), (560 - 40 * k, 500 + 90 * k)], fill=(255, 255, 255), width=18)
    papa_ball(img, 1120, 620, 430, 0.6, 0.2, True, True, mouth=1.0); d = ImageDraw.Draw(img)
    snow_burst(d, 1120, 1000, 0.25, 30, 4, 1.2, 40)
    S.clover_sticker(img, 0.62, 300, 1080, 14, arm=150, arm_l=-150, mouth=1.0, thump=0.8); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SNOWBALL", "PAPA!"], 420, 40, [130, 170], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1650, 120, "HELP!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """Papa buried in a snow mound (only eyes + a carrot), Froggy on top, Barsy laughing; 'SNOW PAPA?!'."""
    img = S.burst(W, H, (255, 230, 120), (45, 110, 230), 1000, 520).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 980, W, H], fill=SNOWC)
    snow_mound(d, 1000, 1110, 900, 860)
    for sx in (-1, 1):
        ex, ey = 1000 + sx * 90, 560; d.ellipse([ex - 54, ey - 66, ex + 54, ey + 66], fill=(255, 255, 255), outline=OUTL, width=7); d.ellipse([ex - 26, ey - 16, ex + 26, ey + 40], fill=OUTL)
        d.arc([ex - 50, ey - 130, ex + 50, ey - 80], 200, 340, fill=OUTL, width=10)
    carrot(d, 990, 660, 2.4, 0.25)
    S.frog_sticker(img, 1000, 330, 1.0, 0.1); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.7, 300, 1120, 14, mirror=True, laugh=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SNOW", "PAPA?!"], 350, 40, [150, 170], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1660, 160, "BRRR!", BLUE, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """NEW FRIEND Clover huge, thumping, footprints; Papa stuck head-first in a snowdrift with legs kicking."""
    img = S.burst(W, H, (220, 200, 255), (110, 85, 210), 1250, 520).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 960, W, H], fill=SNOWC)
    for i in range(5): footprint(d, 260 + i * 150, 1020 - (i % 2) * 30, 1.2)
    snow_mound(d, 420, 990, 520, 330)
    for sx in (-1, 1):
        lx = 420 + sx * 50; d.line([(lx, 720), (lx + sx * 30, 520)], fill=OUTL, width=80); d.line([(lx, 720), (lx + sx * 30, 520)], fill=(120, 165, 225), width=64)
        d.ellipse([lx + sx * 30 - 52, 440, lx + sx * 30 + 52, 530], fill=(240, 240, 245), outline=OUTL, width=6)
    S.clover_sticker(img, 1.15, 1300, 1110, 18, mirror=True, arm=150, arm_l=-150, mouth=1.0, thump=0.7); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["NEW", "FRIEND!"], 330, 40, [150, 160], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1640, 120, "THUMP!", (110, 85, 210), 1.2)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_snow_day", (W, H))
