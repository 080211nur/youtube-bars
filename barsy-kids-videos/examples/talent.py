"""Papa's Wobbly Talent Show (Meet Lulu the Flamingo) — 16:9 STORY cartoon, ~8.3 min. Debut of LULU THE FLAMINGO
(new friend 2026-12-12). An outdoor park stage: red curtains, light-bulb sign, spotlights, a gold-star trophy and a
cheering BALLOON AUDIENCE (round balloon friends with faces bobbing below the stage).
Story: "TALENT SHOW today! Win the Gold Star!" -> SONG 1 "Show Time!" (original, clap / stomp / spin / bow) -> Papa's acts:
TRY 1 the GIANT BUBBLE (it swallows Papa, he floats up... POP, BUMP) -> TRY 2 SPINNING PLATES (they fly off like
frisbees, the last one lands on Papa's head as a hat) -> TRY 3 STILTS (wobble, wobble... into the curtain: Papa burrito)
-> call & response "Can you say WOBBLE WOBBLE?" -> sub BONK -> FROGGY'S TURN (drum hops BOOM BOOM, a super jump, "Where is
Froggy?" -> he's on the sign, drops on Papa) -> TRY 4 HULA HOOPS (count 1-5, they all drop, hop hop BUMP) -> sad, no act
-> WHO'S THAT?! (lights go down, a shadow on the curtain balancing on ONE LEG: a lamp? a broom?) -> curtain opens: LULU
THE FLAMINGO "Stand on one leg... TA-DAA!" + twirl -> balance lesson (kids copy, count to 5; Froggy is the best) ->
SONG 2 "Stand on One Leg" (original) -> plan the BIG SHOW together, Papa's grand finale: the UNICYCLE -> TWIST: the
unicycle goes faster and faster, off the stage, out into the park -> CHASE (duck pond, popcorn cart, balloon seller,
flower arch) -> QUIZ "Where will Papa land?" -> a ramp! Papa flies over everyone and lands ON THE STAGE in the spotlight,
on one leg: TA-DAA! -> everyone wins the Gold Star -> party (reprise) -> subscribe outro.
Hook (first 5 s): close-up of Papa flying onto the stage on the unicycle, TA-DAA! -> "How did THIS happen?!"."""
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
PX, PS = 900, 0.74
BX, KS = 470, 0.62
FX, FS = 1220, 0.5
LX, LS = 1380, 0.6            # Lulu
MX = 1080                     # where Lulu appears (meet)
SEAT = FL - 200               # Papa's feet on the unicycle
TRX = 1625                    # trophy stand
GOLD = (255, 200, 40)
PURP = (150, 75, 200)
BCOLS = [(232, 52, 52), (45, 110, 230), (255, 205, 40), (60, 185, 80), (150, 75, 200), (255, 140, 40)]

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("It's show time, show time!", "C5 E5 G5 E5 G5", "1 1 2 1 3"),
    mel("Come and see what we can do!", "G5 A5 G5 E5 D5 E5 C5", ".5 .5 1 .5 .5 1 3"),
    mel("Clap your hands and stomp your feet,", "E5 E5 F5 G5 G5 A5 G5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Show time, just for you!", "C6 A5 G5 E5 C5", "1 1 .5 .5 3"),
    mel("It's show time, show time!", "C5 E5 G5 E5 G5", "1 1 2 1 3"),
    mel("Spin a ~round and take a bow!", "G5 A5 G5 E5 D5 E5 C5", ".5 .5 1 .5 .5 1 3"),
    mel("Ev ~ery ~one shout HIP HOO ~RAY!", "E5 E5 F5 G5 G5 A5 G5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Show time, just for you!", "C6 A5 G5 E5 C5", "1 1 .5 .5 3"),
]
SONG2 = [
    mel("Stand on one leg, one leg, one leg!", "C5 E5 G5 G5 A5 G5 A5 G5", ".5 .5 .5 1 .5 1 .5 2.5"),
    mel("Arms out like wings and wob ~ble, wob ~ble!", "F5 F5 E5 D5 E5 F5 E5 D5 C5", ".5 .5 .5 .5 .5 1 .5 1 2"),
    mel("Count with me: one, two, three!", "E5 F5 G5 A5 B5 C6", ".5 .5 1 1 1 2"),
    mel("Ta ~DAA! Ta ~DAA!", "G5 C6 G5 C6", "1 2 1 3"),
    mel("Hop on one leg, one leg, one leg!", "C5 E5 G5 G5 A5 G5 A5 G5", ".5 .5 .5 1 .5 1 .5 2.5"),
    mel("Flap your wings and twirl a ~round!", "F5 F5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 .5 2.5"),
    mel("Count with me: one, two, three!", "E5 F5 G5 A5 B5 C6", ".5 .5 1 1 1 2"),
    mel("Ta ~DAA! Ta ~DAA!", "G5 C6 G5 C6", "1 2 1 3"),
]
SONG3 = [   # reprise, tune of song 1
    mel("Hoo ~ray, it's show time!", "C5 E5 G5 E5 G5", "1 1 2 1 3"),
    mel("Pa ~pa rode the u ~ni ~cycle!", "G5 A5 G5 E5 D5 E5 C5", ".5 .5 1 .5 .5 1 3"),
    mel("Stand on one leg and wob ~ble,", "E5 E5 F5 G5 G5 A5 G5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Ta ~DAA, just for you!", "C6 A5 G5 E5 C5", "1 1 .5 .5 3"),
    mel("Hoo ~ray, it's show time!", "C5 E5 G5 E5 G5", "1 1 2 1 3"),
    mel("Twirl like Lu ~lu, take a bow!", "G5 A5 G5 E5 D5 E5 C5", ".5 .5 1 .5 .5 1 3"),
    mel("Ev ~ery ~one shout HIP HOO ~RAY!", "E5 E5 F5 G5 G5 A5 G5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Show time, just for you!", "C6 A5 G5 E5 C5", "1 1 .5 .5 3"),
]
BPM1, BPM2, BPM3 = 120, 108, 128
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 14.0), ("sub", S.SUB_LEN), ("song1", slen(SONG1, BPM1) + 2.0), ("plan", 10.0),
         ("try1", 22.0), ("try2", 22.0), ("try3", 22.0), ("callresp", 14.0), ("bonk", 3.4), ("froggy", 21.0),
         ("try4", 24.0), ("try5", 18.0), ("sad", 9.0), ("meet", 36.0), ("lesson", 24.0), ("song2", slen(SONG2, BPM2) + 2.5),
         ("build", 16.0), ("twist", 16.0), ("chase", 46.0), ("quiz", 15.0), ("land", 27.0),
         ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
HOOK_BEAT, HOOK_U = "land", 4.0
LAND_T = 4.6                  # u in "land" when Papa lands on the stage

DLG = [
    ("open", 2.6, "kid", "Look! A TALENT SHOW!"), ("open", 6.0, "star", "Win the Gold Star!"), ("open", 9.4, "papa", "Easy! I'm VERY talented!"),
    ("plan", 0.6, "papa", "Act number one..."), ("plan", 4.6, "kid", "Go, Papa, go!"),
    ("try1", 0.6, "papa", "The GIANT bubble!"), ("try1", 8.6, "kid", "Papa's in the bubble!"), ("try1", 12.6, "papa", "I'm flying!"),
    ("try1", 18.0, "papa", "Ouch... ta-da?"),
    ("try2", 0.6, "papa", "Spinning plates!"), ("try2", 6.0, "kid", "Wow! Three plates!"), ("try2", 9.6, "papa", "Uh-oh... wobbly!"),
    ("try2", 17.4, "papa", "Do you like my hat?"),
    ("try3", 0.6, "papa", "Now... STILTS!"), ("try3", 5.0, "kid", "Papa, you're SO tall!"), ("try3", 9.6, "papa", "Wobble... wobble..."),
    ("try3", 16.6, "papa", "I'm a burrito!"),
    ("callresp", 0.6, "kid", "Can you say WOBBLE WOBBLE?"), ("callresp", 8.6, "kid", "Louder! WOBBLE WOBBLE!"),
    ("froggy", 0.9, "frog", "Ribbit! My turn!"), ("froggy", 8.6, "star", "Where is Froggy?"), ("froggy", 16.4, "papa", "Found him!"),
    ("try4", 0.6, "papa", "Hula hoops! Let's count!"), ("try4", 13.4, "papa", "Look at me go!"), ("try4", 19.2, "kid", "Hop, Papa, hop!"),
    ("try5", 0.6, "papa", "My best act... TAP DANCE!"), ("try5", 7.6, "kid", "Faster, Papa!"), ("try5", 14.4, "papa", "I'm a spinning top..."),
    ("sad", 1.2, "kid", "We have no act..."), ("sad", 4.8, "papa", "No Gold Star for us..."),
    ("meet", 1.4, "papa", "Who turned off the lights?"), ("meet", 7.0, "kid", "Is it a lamp?"), ("meet", 9.4, "papa", "Is it a broom?"),
    ("meet", 11.8, "frog", "Ribbit?"), ("meet", 16.0, "lulu", "Stand on one leg... TA-DAA!"), ("meet", 23.4, "lulu", "Hi! I'm Lulu! I LOVE to dance!"),
    ("meet", 27.6, "kid", "Can you help us win?"), ("meet", 31.0, "lulu", "Let's practice! Come on!"),
    ("lesson", 0.6, "lulu", "Stand on one leg, like me!"), ("lesson", 4.2, "lulu", "Arms out like wings!"), ("lesson", 11.0, "papa", "Whoa... whoa... WHOA!"),
    ("lesson", 16.4, "kid", "Froggy is the best!"), ("lesson", 20.0, "lulu", "Great job, everyone!"),
    ("build", 0.6, "lulu", "Let's do a show TOGETHER!"), ("build", 4.4, "kid", "I'll stand on one leg!"), ("build", 8.0, "papa", "And I'll ride... the UNICYCLE!"),
    ("twist", 0.6, "papa", "Look! One wheel!"), ("twist", 7.4, "papa", "Too fast! TOO FAST!"), ("twist", 11.4, "lulu", "Papa! Come back!"),
    ("chase", 4.0, "lulu", "Follow that wheel!"), ("chase", 13.0, "papa", "Sorry, ducks!"), ("chase", 22.6, "kid", "Popcorn rain!"),
    ("chase", 31.4, "papa", "Balloons, hold me!"), ("chase", 40.0, "lulu", "He's going back to the stage!"),
    ("land", 6.0, "papa", "TA-DAA!"), ("land", 10.0, "kid", "Papa did it!"), ("land", 13.6, "lulu", "Best show EVER!"),
    ("land", 19.6, "star", "A Gold Star for everyone!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def ooh(seed=4): return K.word([(0, "u"), (1, "u")], [(0, 520), (1, 640)], 0.6, 0.4, seed)
def applause(mix, st, dur=2.5, amp=0.35, seed=1):
    rnd = random.Random(seed)
    for k in range(int(dur * 22)):
        t = st + rnd.uniform(0, dur); fade = 1 - clamp((t - st) / dur) * 0.6
        mix.clap(t, amp * rnd.uniform(0.25, 0.6) * fade)
def drumroll(mix, st, dur=2.0, amp=0.12):
    n = int(dur / 0.045)
    for k in range(n): mix.thud(st + k * 0.045, amp * (0.6 + 0.4 * k / n))
def wobble_sfx(mix, st, n=4, amp=0.12):
    for k in range(n): mix.add(st + k * 0.45, S.whistle_slide(500, 700, 0.22, amp)); mix.add(st + k * 0.45 + 0.22, S.whistle_slide(700, 500, 0.22, amp))
def bubble_blow(dur=2.0, amp=0.25):
    tt = np.arange(int(dur * K.SR)) / K.SR; f = 250 + 250 * tt / dur
    return amp * np.sin(2 * np.pi * np.cumsum(f) / K.SR) * np.sin(np.pi * tt / dur) * (0.6 + 0.4 * np.sin(tt * 40))
def wheel_sfx(mix, st, dur, rate=6.0, amp=0.06):
    k = 0
    while k / rate < dur: mix.tone(st + k / rate, 1800 + 200 * (k % 2), 0.03, amp, "pluck"); k += 1
def quack(mix, st, amp=0.3):
    mix.add(st, S.honk(560, 0.12, amp)); mix.add(st + 0.16, S.honk(520, 0.14, amp))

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
    ST.bed(mix, T, T + 14, "happy", 0.35, 118); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    for k in range(8): mix.tone(T + 0.8 + k * 0.12, 1568 if k % 2 else 1318.5, 0.08, 0.05, "glock")
    mix.add(T + 3.6, B.word_wow(), 0.9, mouth="kid"); mix.chime(T + 6.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    applause(mix, T + 11.6, 2.0, 0.3)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (2, 6):
            for k in range(4): mix.clap(L["t0"] + 2.0 + k * 0.5, 0.35)
    applause(mix, L1[-1]["t1"], 1.8, 0.3, 2)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 2.4, "happy", 0.3, 120); drumroll(mix, T + 2.4, 1.8); mix.gong(T + 4.2, 0.2); applause(mix, T + 4.3, 1.6, 0.3, 3)
    ST.bed(mix, T + 6.0, T + 10, "happy", 0.32, 124)
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.35, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + 2.6, bubble_blow(4.0, 0.25)); mix.add(T + 6.8, S.whoosh(0.6, 0.3)); mix.boing(T + 7.0, 0.4)
    mix.add(T + 9.0, S.whistle_slide(300, 1200, 3.0, 0.1)); mix.add(T + 10.0, ooh(), 0.6, mouth="kid")
    mix.pop(T + 15.0, 0.9); mix.add(T + 15.1, S.whistle_slide(1400, 300, 0.8, 0.15)); mix.thud(T + 15.9, 0.8); mix.boing(T + 15.95, 0.5)
    mix.add(T + 16.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 22, "happy", 0.35, 126); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.add(T + 2.4 + k * 1.2, S.whistle_slide(600, 1200, 0.5, 0.1)); mix.tone(T + 2.6 + k * 1.2, NOTE[["C5", "E5", "G5"][k]], 0.3, 0.1, "glock")
    mix.add(T + 6.6, B.word_wow(), 0.8, mouth="kid"); wobble_sfx(mix, T + 9.4, 3, 0.1)
    for k in range(3): mix.add(T + 12.0 + k * 0.6, S.whoosh(0.5, 0.35, seed=k)); mix.add(T + 12.0 + k * 0.6, S.whistle_slide(900, 1600, 0.4, 0.1))
    mix.tone(T + 15.4, 1300, 0.4, 0.15, "bell"); mix.thud(T + 15.4, 0.4); mix.add(T + 16.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 22, "sneaky", 0.4, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.add(T + 2.0 + k * 0.4, S.whistle_slide(300 + 120 * k, 420 + 120 * k, 0.35, 0.08))
    wobble_sfx(mix, T + 8.0, 7, 0.12); mix.add(T + 11.6, whoa(5), 0.9, mouth="papa")
    mix.add(T + 12.4, S.whoosh(1.0, 0.5)); mix.thud(T + 13.2, 0.8); mix.add(T + 13.3, S.whoosh(1.0, 0.3, up=False, seed=2))
    for k in range(4): mix.add(T + 13.6 + k * 0.3, S.whoosh(0.3, 0.2, seed=10 + k))
    mix.add(T + 18.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.38, 120)
    for k, st in enumerate((3.4, 6.0, 11.0)): wobble_sfx(mix, T + st, 2, 0.12); mix.add(T + st + 0.1, B.word_yay() if k == 2 else B.word_wee(), 0.7, mouth="kid"); applause(mix, T + st + 0.6, 1.0, 0.2, k)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(6): mix.kick(T + 3.2 + k * 0.55, 0.6); mix.thud(T + 3.2 + k * 0.55, 0.3)
    mix.kick(T + 6.6, 0.9); mix.add(T + 6.7, S.whistle_slide(400, 2000, 0.9, 0.15))
    ST.bed(mix, T + 7.6, T + 15.6, "sneaky", 0.45, 112)
    mix.add(T + 15.6, S.whistle_slide(1800, 500, 0.6, 0.15)); mix.thud(T + 16.2, 0.6); mix.boing(T + 16.25, 0.5)
    ST.bed(mix, T + 16.4, T + 21, "happy", 0.3); mix.add(T + 17.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); applause(mix, T + 18.0, 2.0, 0.3, 4)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 24, "happy", 0.35, 128); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.pop(T + 3.0 + k * 1.6, 0.35); mix.tone(T + 3.0 + k * 1.6, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.3, 0.12, "glock")
    for k in range(12): mix.add(T + 11.4 + k * 0.28, S.whoosh(0.25, 0.12, seed=k))
    mix.add(T + 15.4, S.whistle_slide(1200, 300, 0.8, 0.15))
    for k in range(5): mix.boing(T + 17.0 + k * 0.42, 0.3)
    mix.thud(T + 19.8, 0.8); mix.add(T + 20.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try5(mix, T):
    S.banner_sfx(mix, T + 0.2, 0.5); ST.bed(mix, T + 2.0, T + 10.6, "happy", 0.32, 112)
    st, k = T + 2.4, 0
    while st < T + 10.4:
        mix.tone(st, 2600 + 300 * (k % 2), 0.03, 0.12, "pluck"); mix.hat(st, 0.1); k += 1
        st += max(0.09, 0.42 - (st - T - 2.4) * 0.05)
    mix.add(T + 10.4, S.whistle_slide(500, 1800, 1.6, 0.14)); mix.add(T + 10.6, whoa(11), 0.9, mouth="papa")
    for k in range(6): mix.add(T + 11.0 + k * 0.3, S.whoosh(0.3, 0.2, seed=20 + k))
    mix.kick(T + 13.0, 0.9); mix.thud(T + 13.0, 0.7); mix.boing(T + 13.05, 0.5); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_meet(mix, T):
    mix.tone(T + 0.1, 200, 0.4, 0.2, "bass"); mix.add(T + 0.2, S.whistle_slide(900, 200, 0.6, 0.12)); mix.add(T + 0.6, whoa(8), 0.7, mouth="papa")
    ST.bed(mix, T + 2.6, T + 14.0, "sneaky", 0.5); mix.tone(T + 3.4, 140, 0.6, 0.15, "bass")
    drumroll(mix, T + 12.6, 1.6, 0.14); mix.add(T + 14.2, S.whoosh(0.8, 0.4)); S.tada_sfx(mix, T + 14.6, 0.24)
    mix.add(T + 15.2, B.word_wow(), 0.8, mouth="kid"); applause(mix, T + 15.0, 2.5, 0.35, 5)
    ST.bed(mix, T + 15.4, T + 36, "happy", 0.38, 120)
    for k in range(10): mix.tone(T + 19.6 + k * 0.1, 1200 + 80 * k, 0.08, 0.05, "glock")
    S.tada_sfx(mix, T + 21.2, 0.18); mix.add(T + 33.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 24, "calm", 0.35, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(5): mix.tone(T + 6.0 + k * 1.0, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.3, 0.12, "glock")
    wobble_sfx(mix, T + 9.6, 4, 0.12); mix.add(T + 12.8, S.whistle_slide(1200, 300, 0.6, 0.15)); mix.thud(T + 13.4, 0.7)
    mix.add(T + 14.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.tada_sfx(mix, T + 15.6, 0.16); applause(mix, T + 16.0, 2.0, 0.3, 6)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["lulu", "lulu", "all", "all"] * 2, chords=("F", "C", "G", "C"), style="soft")
    for L in L2:
        if L["li"] in (3, 7): S.tada_sfx(mix, L["t0"] + 0.1, 0.12)
    applause(mix, L2[-1]["t1"], 2.0, 0.3, 7)
@a
def A_build(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.38, 128); S.tada_sfx(mix, T + 1.6, 0.14)
    for k in range(8): mix.tone(T + 9.2 + k * 0.12, 1800 + 200 * (k % 2), 0.03, 0.06, "pluck")
    mix.add(T + 10.4, B.word_wow(), 0.8, mouth="kid"); drumroll(mix, T + 12.8, 2.4, 0.12)
@a
def A_twist(mix, T):
    mix.gong(T, 0.15); ST.bed(mix, T, T + 4.0, "happy", 0.35, 132); wheel_sfx(mix, T + 1.0, 3.0, 5)
    wheel_sfx(mix, T + 4.0, 3.0, 10); mix.riser(T + 4.0, 2.5, 0.12); mix.add(T + 6.0, whoa(9), 1.0, mouth="papa")
    mix.add(T + 7.2, S.whoosh(1.2, 0.5))
    for k in range(4): mix.thud(T + 7.6 + k * 0.22, 0.4)
    mix.boing(T + 8.6, 0.5); mix.add(T + 9.0, S.whistle_slide(1500, 600, 1.2, 0.14))
    ST.bed(mix, T + 10.0, T + 16, "chase", 0.38)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 46, "chase", 0.42); wheel_sfx(mix, T, 46, 9, 0.04)
    for k in range(5): quack(mix, T + 10.0 + k * 0.5, 0.25)
    mix.add(T + 12.0, S.splat(0.4)); mix.add(T + 14.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(14): mix.pop(T + 21.0 + k * 0.12, 0.25)
    mix.add(T + 29.6, S.whistle_slide(400, 1400, 1.2, 0.12)); mix.chime(T + 30.6, (1046.5, 1318.5), 0.08)
    mix.add(T + 34.6, S.whistle_slide(1400, 500, 0.8, 0.12)); mix.thud(T + 35.4, 0.4)
    mix.add(T + 37.0, S.whoosh(0.8, 0.3)); mix.chime(T + 37.4, (783.99, 1046.5, 1318.5), 0.08); mix.riser(T + 42.0, 3.5, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + 2.0, "chase", 0.4); wheel_sfx(mix, T, 2.4, 12, 0.05); mix.thud(T + 2.2, 0.4)
    mix.add(T + 2.3, S.whistle_slide(400, 1800, 1.4, 0.2)); mix.add(T + 2.5, whoa(10), 1.0, mouth="papa")
    mix.thud(T + LAND_T, 0.9); mix.kick(T + LAND_T, 0.6); mix.boing(T + LAND_T + 0.05, 0.6); S.tada_sfx(mix, T + LAND_T + 0.4, 0.26)
    applause(mix, T + LAND_T + 0.6, 4.0, 0.45, 8); mix.add(T + LAND_T + 1.2, B.word_yay(), 1.0, mouth="kid")
    ST.bed(mix, T + 8.0, T + 26, "happy", 0.38, 126); mix.add(T + 11.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.riser(T + 17.6, 1.6, 0.12); mix.chime(T + 19.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); applause(mix, T + 21.0, 3.0, 0.35, 9)
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.tada_sfx(mix, e + 3.0, 0.16); applause(mix, e + 4.0, 3.0, 0.3, 10)
    mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.tada_sfx(mix, T + 9.0, 0.16)

MOUTH = {}

# ---------------- props ----------------
def bubble(img, x, y, r, t):
    """giant soap bubble (see-through: tinted, rainbow rim, shine)."""
    if r < 6: return
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
    o.ellipse([x - r, y - r, x + r, y + r], fill=(190, 230, 255, 55))
    for k, col in enumerate([(255, 120, 200, 170), (120, 200, 255, 170), (255, 230, 120, 170)]):
        a0 = (t * 60 + k * 120) % 360; o.arc([x - r + 4, y - r + 4, x + r - 4, y + r - 4], a0, a0 + 100, fill=col, width=max(3, int(r * 0.05)))
    o.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255, 230), width=max(3, int(r * 0.03)))
    o.ellipse([x - r * 0.62, y - r * 0.66, x - r * 0.3, y - r * 0.4], fill=(255, 255, 255, 200))
    img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"))

def wand(d, x, y, ang=0.0, s=1.0):
    c, sn = math.cos(ang), math.sin(ang); ex, ey = x + c * 140 * s, y + sn * 140 * s
    d.line([(x, y), (ex, ey)], fill=OUTL, width=int(18 * s)); d.line([(x, y), (ex, ey)], fill=(255, 120, 200), width=int(10 * s))
    r = 46 * s; d.ellipse([ex + c * r - r, ey + sn * r - r, ex + c * r + r, ey + sn * r + r], outline=OUTL, width=int(16 * s))
    d.ellipse([ex + c * r - r, ey + sn * r - r, ex + c * r + r, ey + sn * r + r], outline=(255, 120, 200), width=int(8 * s))
    return ex + c * r, ey + sn * r

def plate(d, x, y, s=1.0, tilt=0.0, col=(255, 255, 255), rim=(45, 110, 230)):
    if s <= 0.05: return
    w, h = 110 * s, max(6, (26 + 20 * abs(math.sin(tilt))) * s)
    d.ellipse([x - w, y - h, x + w, y + h], fill=rim, outline=OUTL, width=max(2, int(5 * s)))
    d.ellipse([x - w * 0.7, y - h * 0.7, x + w * 0.7, y + h * 0.7], fill=col)

def stick(d, x0, y0, x1, y1):
    d.line([(x0, y0), (x1, y1)], fill=OUTL, width=14); d.line([(x0, y0), (x1, y1)], fill=(210, 170, 110), width=7)

def table(d, x, y, w=220):
    d.rectangle([x - w / 2, y - 140, x + w / 2, y - 112], fill=(232, 52, 52), outline=OUTL, width=5)
    for sx in (-1, 1): d.rectangle([x + sx * (w / 2 - 30) - 9, y - 112, x + sx * (w / 2 - 30) + 9, y], fill=(150, 100, 60), outline=OUTL, width=4)
    for k in range(5): d.polygon([(x - w / 2 + k * w / 5, y - 112), (x - w / 2 + (k + 1) * w / 5, y - 112), (x - w / 2 + (k + 0.5) * w / 5, y - 80)], fill=GOLD, outline=OUTL)

def stilts(d, x, feet, ground, tilt=0.0):
    for sx in (-1, 1):
        tx = x + sx * 40; bx = tx + math.tan(math.radians(tilt)) * (ground - feet) * -1
        d.line([(tx, feet - 60), (bx, ground)], fill=OUTL, width=26); d.line([(tx, feet - 60), (bx, ground)], fill=(255, 140, 40), width=16)
        for j in range(3):
            q = 0.2 + 0.3 * j; px, py = tx + (bx - tx) * q, feet - 60 + (ground - feet + 60) * q
            d.line([(px - 8, py), (px + 8, py)], fill=(255, 255, 255), width=8)
        d.rectangle([tx - 26, feet - 6, tx + 26, feet + 10], fill=(150, 100, 60), outline=OUTL, width=4)

def hoop(d, x, y, rx, ry, col, front, ph=0.0):
    a0, a1 = (0, 180) if front else (180, 360)
    yy = y + 10 * math.sin(ph)
    d.arc([x - rx, yy - ry, x + rx, yy + ry], a0, a1, fill=OUTL, width=22); d.arc([x - rx, yy - ry, x + rx, yy + ry], a0, a1, fill=col, width=12)

def drum(d, x, y, s=1.0, hit=0.0):
    w, h = 120 * s, 110 * s
    d.rectangle([x - w, y - h, x + w, y], fill=(232, 52, 52), outline=OUTL, width=6)
    for k in range(6): xx = x - w + k * 2 * w / 5; d.line([(xx, y - h), (x - w + (k + 0.5) * 2 * w / 5, y)], fill=GOLD, width=6)
    d.ellipse([x - w, y - h - 30 * s + 6 * hit, x + w, y - h + 30 * s - 6 * hit], fill=(250, 245, 230), outline=OUTL, width=6)
    d.ellipse([x - w, y - 30 * s, x + w, y + 30 * s], outline=OUTL, width=6)

def unicycle(d, x, ground, t, speed=1.0, s=1.0, seat=None):
    r = 72 * s; cy = ground - r; seat = seat if seat is not None else ground - 250 * s
    d.line([(x, cy), (x, seat)], fill=OUTL, width=int(22 * s)); d.line([(x, cy), (x, seat)], fill=(200, 200, 215), width=int(12 * s))
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=(60, 60, 80), outline=OUTL, width=6)
    d.ellipse([x - r * 0.78, cy - r * 0.78, x + r * 0.78, cy + r * 0.78], fill=(230, 230, 240), outline=OUTL, width=4)
    ang = t * 9 * speed
    for k in range(6):
        a_ = ang + k * math.pi / 3; d.line([(x, cy), (x + r * 0.76 * math.cos(a_), cy + r * 0.76 * math.sin(a_))], fill=(120, 120, 140), width=4)
    d.ellipse([x - 12, cy - 12, x + 12, cy + 12], fill=GOLD, outline=OUTL, width=3)
    for sx in (-1, 1):
        px, py = x + sx * 30 * math.cos(ang), cy + 30 * math.sin(ang) * sx
        d.line([(x, cy), (px, py)], fill=OUTL, width=8); d.rectangle([px - 18, py - 6, px + 18, py + 6], fill=(232, 52, 52), outline=OUTL, width=3)
    d.rounded_rectangle([x - 50 * s, seat - 22 * s, x + 50 * s, seat + 6 * s], radius=int(12 * s), fill=(232, 52, 52), outline=OUTL, width=5)

def trophy(d, x, base, s=1.0, shine=0.0, t=0.0):
    d.rectangle([x - 60 * s, base - 70 * s, x + 60 * s, base], fill=(150, 100, 60), outline=OUTL, width=5)
    d.rectangle([x - 12 * s, base - 150 * s, x + 12 * s, base - 70 * s], fill=GOLD, outline=OUTL, width=4)
    d.chord([x - 70 * s, base - 260 * s, x + 70 * s, base - 120 * s], 0, 180, fill=GOLD, outline=OUTL, width=5)
    d.rectangle([x - 70 * s, base - 192 * s, x + 70 * s, base - 190 * s], fill=GOLD)
    for sx in (-1, 1): d.arc([x + sx * 70 * s - 30 * s, base - 200 * s, x + sx * 70 * s + 30 * s, base - 140 * s], 90 if sx > 0 else 270, 270 if sx > 0 else 90, fill=OUTL, width=int(10 * s))
    B.star(d, x, base - 270 * s, 60 * s * (1 + 0.08 * math.sin(t * 5)), GOLD)
    if shine > 0:
        for k in range(8):
            a_ = k * math.pi / 4 + t; d.line([(x + 90 * s * math.cos(a_), base - 270 * s + 90 * s * math.sin(a_)), (x + (90 + 50 * shine) * s * math.cos(a_), base - 270 * s + (90 + 50 * shine) * s * math.sin(a_))], fill=(255, 245, 170), width=8)

def spotlight(img, x, k=1.0, col=(255, 245, 190), top=(960, -40), w=230):
    if k <= 0.02: return img
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
    o.polygon([(top[0] - 30, top[1]), (top[0] + 30, top[1]), (x + w, FL + 20), (x - w, FL + 20)], fill=col + (int(70 * k),))
    o.ellipse([x - w, FL - 30, x + w, FL + 50], fill=col + (int(110 * k),))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

def audience(d, t, cheer=0.0, seed=4):
    """balloon friends in front of the stage (bottom edge), bobbing; cheer = jump + arms."""
    rnd = random.Random(seed)
    for k in range(16):
        x = 60 + k * 120 + rnd.uniform(-20, 20); col = BCOLS[k % 6]
        jump = cheer * abs(math.sin(t * 7 + k)) * 40; y = 1060 - 6 * math.sin(t * 2 + k) - jump; r = 52 + rnd.uniform(-4, 6)
        d.line([(x, y + r), (x + 6 * math.sin(t * 3 + k), H + 20)], fill=OUTL, width=3)
        d.ellipse([x - r, y - r * 1.1, x + r, y + r], fill=col, outline=OUTL, width=5)
        d.ellipse([x - r * 0.55, y - r * 0.8, x - r * 0.2, y - r * 0.45], fill=(255, 255, 255))
        for sx in (-1, 1): d.ellipse([x + sx * 16 - 6, y - 18, x + sx * 16 + 6, y - 2], fill=OUTL)
        if cheer > 0.3: d.chord([x - 18, y - 4, x + 18, y + 26], 0, 180, fill=OUTL)
        else: d.arc([x - 16, y - 2, x + 16, y + 18], 20, 160, fill=OUTL, width=4)

def curtain_center(d, k):
    """back curtain closed (k=0) / opened (k=1) in the middle of the stage."""
    if k >= 0.99: return
    half = 560 * (1 - k)
    for sx in (-1, 1):
        xa, xb = (960 - 560, 960 - 560 + half) if sx < 0 else (960 + 560 - half, 960 + 560)
        if xb - xa < 4: continue
        d.rectangle([xa, 250, xb, FL - 6], fill=(200, 40, 60))
        for j in range(int((xb - xa) / 46) + 1):
            xx = xa + j * 46; d.line([(xx, 250), (xx, FL - 6)], fill=(160, 25, 45), width=10)
        d.line([(xa, 250), (xa, FL - 6)], fill=OUTL, width=5); d.line([(xb, 250), (xb, FL - 6)], fill=OUTL, width=5)

# ---------------- backgrounds ----------------
def make_stage():
    img = B.gradient(W, H, (120, 200, 255), (225, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    for (cx, r, col) in [(300, 260, (95, 175, 80)), (1650, 300, (85, 165, 75))]:   # park trees behind
        d.ellipse([cx - r, 150 - r * 0.2, cx + r, 150 + r * 1.2], fill=col, outline=OUTL, width=5)
    K.cloud(d, 520, 90, 0.6); K.cloud(d, 1400, 70, 0.5)
    # stage back wall (purple drape with stars)
    d.rectangle([150, 220, 1770, FL - 4], fill=(110, 60, 170), outline=OUTL, width=6)
    for j in range(16): d.line([(170 + j * 102, 230), (170 + j * 102, FL - 6)], fill=(95, 50, 150), width=12)
    rnd = random.Random(2)
    for k in range(18): B.star(d, rnd.uniform(220, 1700), rnd.uniform(300, 720), rnd.uniform(10, 18), (255, 225, 110))
    # floor boards
    d.rectangle([0, FL - 4, W, 1000], fill=(205, 150, 95)); d.line([(0, FL - 4), (W, FL - 4)], fill=OUTL, width=5)
    for x in range(-200, W + 200, 120): d.line([(x, FL - 2), (x + (x - 960) * 0.12, 1000)], fill=(175, 120, 70), width=4)
    d.rectangle([0, 1000, W, 1040], fill=(150, 90, 50)); d.line([(0, 1000), (W, 1000)], fill=OUTL, width=6)
    for x in range(40, W, 160): d.ellipse([x - 10, 1010, x + 10, 1030], fill=(255, 230, 120), outline=OUTL, width=3)
    d.rectangle([0, 1040, W, H], fill=(70, 150, 70))
    # side curtains
    for sx in (0, 1):
        x0, x1 = (0, 230) if sx == 0 else (W - 230, W)
        d.rectangle([x0, 0, x1, FL], fill=(205, 40, 60))
        for j in range(6): xx = x0 + 20 + j * 40; d.line([(xx, 0), (xx, FL)], fill=(160, 25, 45), width=12)
        tie_x = x1 - 30 if sx == 0 else x0 + 30
        d.ellipse([tie_x - 26, 560, tie_x + 26, 600], fill=GOLD, outline=OUTL, width=4)
        d.line([(x1 if sx == 0 else x0, 0), (x1 if sx == 0 else x0, FL)], fill=OUTL, width=6)
    # top valance
    d.rectangle([0, 0, W, 70], fill=(205, 40, 60))
    for k in range(13): x = k * 160; d.chord([x - 10, 20, x + 170, 130], 0, 180, fill=(205, 40, 60), outline=OUTL, width=5)
    d.line([(0, 70), (W, 70)], fill=GOLD, width=8)
    # sign with bulbs
    d.rounded_rectangle([660, 120, 1260, 222], radius=24, fill=(255, 215, 60), outline=OUTL, width=7)
    for k in range(14): bx = 690 + k * 41; d.ellipse([bx - 8, 128, bx + 8, 144], fill=(255, 255, 255), outline=OUTL, width=2); d.ellipse([bx - 8, 198, bx + 8, 214], fill=(255, 255, 255), outline=OUTL, width=2)
    B.big_text(d, (960, 172), "TALENT SHOW", 54, (232, 52, 52))
    # lamps at the stage front
    for x in (300, 1620): d.polygon([(x - 40, 1000), (x + 40, 1000), (x + 26, 970), (x - 26, 970)], fill=(60, 60, 80), outline=OUTL)
    return img
STAGE = make_stage()

def stage_bg(t, dim=0.0):
    img = STAGE.copy()
    if dim > 0.01:
        img = Image.blend(img, Image.new("RGB", img.size, (20, 15, 45)), 0.7 * dim)
    d = ImageDraw.Draw(img)
    for k in range(14):   # twinkling sign bulbs
        if (int(t * 6) + k) % 3 == 0:
            bx = 690 + k * 41; d.ellipse([bx - 8, 128, bx + 8, 144], fill=(255, 245, 140)); d.ellipse([bx - 8, 198, bx + 8, 214], fill=(255, 245, 140))
    return img

def make_park():
    """3840-px park/fair strip for the chase (tiles horizontally)."""
    img = Image.new("RGB", (3840, H)); g = B.gradient(3840, H, (120, 200, 255), (225, 245, 255)).convert("RGB"); img.paste(g, (0, 0)); d = ImageDraw.Draw(img)
    d.rectangle([0, 690, 3840, H], fill=(115, 195, 95))
    for k, x in enumerate(range(200, 3840, 640)):      # trees
        d.polygon([(x - 30, 700), (x - 22, 430), (x + 22, 430), (x + 30, 700)], fill=(150, 100, 60), outline=OUTL)
        for (dx, dy, r), col in zip([(-90, -30, 110), (80, -50, 120), (0, -140, 130)], [(80, 170, 70), (70, 160, 65), (95, 185, 80)]):
            d.ellipse([x + dx - r, 400 + dy - r, x + dx + r, 400 + dy + r], fill=col, outline=OUTL, width=5)
    for k, x in enumerate(range(520, 3840, 640)):      # striped fair tents
        cols = [(232, 52, 52), (45, 110, 230), (150, 75, 200), (255, 140, 40), (60, 185, 80), (232, 52, 52)]
        d.rectangle([x - 130, 520, x + 130, 700], fill=(255, 255, 255), outline=OUTL, width=5)
        for j in range(4): d.rectangle([x - 130 + j * 65, 520, x - 130 + j * 65 + 32, 700], fill=cols[k % 6])
        d.polygon([(x - 160, 520), (x, 400), (x + 160, 520)], fill=cols[k % 6], outline=OUTL)
        d.line([(x, 400), (x, 360)], fill=OUTL, width=5); d.polygon([(x, 360), (x + 40, 372), (x, 384)], fill=GOLD, outline=OUTL)
        d.rectangle([x - 40, 600, x + 40, 700], fill=(80, 50, 40), outline=OUTL, width=4)
    for x in range(100, 3840, 320):                    # lamp posts
        d.rectangle([x - 6, 560, x + 6, 870], fill=(60, 60, 80)); d.ellipse([x - 22, 530, x + 22, 574], fill=(255, 240, 160), outline=OUTL, width=4)
    d.line([(0, 690), (3840, 690)], fill=OUTL, width=5)
    d.rectangle([0, 880, 3840, 1010], fill=(235, 215, 170)); d.line([(0, 880), (3840, 880)], fill=OUTL, width=5); d.line([(0, 1010), (3840, 1010)], fill=OUTL, width=5)
    for x in range(0, 3840, 90): d.ellipse([x, 930 + (x * 7) % 40, x + 14, 940 + (x * 7) % 40], fill=(210, 190, 140))
    K.flowers(d, 3840, 720, 860, seed=8, n=40)
    return img
PARK = make_park()

def park_bg(t, scroll):
    off = int(scroll) % 3840
    img = Image.new("RGB", (W, H)); img.paste(PARK.crop((off, 0, min(3840, off + W), H)), (0, 0))
    if off + W > 3840: img.paste(PARK.crop((0, 0, off + W - 3840, H)), (3840 - off, 0))
    d = ImageDraw.Draw(img)
    for k, (x0, y, s) in enumerate([(300, 110, 0.6), (1300, 160, 0.5)]): K.cloud(d, (x0 - scroll * 0.1) % 2300 - 200, y, s)
    return img

def duck(d, x, y, s=1.0, ph=0.0):
    y += 6 * math.sin(ph)
    d.ellipse([x - 50 * s, y - 30 * s, x + 50 * s, y + 30 * s], fill=(255, 215, 60), outline=OUTL, width=4)
    d.ellipse([x + 20 * s, y - 70 * s, x + 70 * s, y - 20 * s], fill=(255, 215, 60), outline=OUTL, width=4)
    d.polygon([(x + 66 * s, y - 48 * s), (x + 96 * s, y - 42 * s), (x + 66 * s, y - 34 * s)], fill=(250, 140, 40), outline=OUTL)
    d.ellipse([x + 46 * s, y - 56 * s, x + 56 * s, y - 46 * s], fill=OUTL)

def popcorn_cart(d, x, y):
    d.rectangle([x - 110, y - 260, x + 110, y - 60], fill=(255, 255, 255), outline=OUTL, width=6)
    for j in range(4): d.rectangle([x - 110 + j * 55, y - 260, x - 110 + j * 55 + 27, y - 60], fill=(232, 52, 52))
    d.rectangle([x - 90, y - 240, x + 90, y - 120], fill=(200, 235, 255), outline=OUTL, width=4)
    for k in range(14): d.ellipse([x - 80 + (k * 37) % 160, y - 160 - (k * 23) % 50, x - 62 + (k * 37) % 160, y - 142 - (k * 23) % 50], fill=(255, 250, 220), outline=(220, 190, 120))
    d.polygon([(x - 130, y - 260), (x, y - 330), (x + 130, y - 260)], fill=(232, 52, 52), outline=OUTL)
    for sx in (-1, 1): d.ellipse([x + sx * 70 - 34, y - 70, x + sx * 70 + 34, y - 2], fill=(60, 60, 80), outline=OUTL, width=4)

def popcorn(d, x, y, tt, n=24, seed=3):
    rnd = random.Random(seed)
    for i in range(n):
        vx = rnd.uniform(-500, 500); vy = rnd.uniform(-900, -400); q = tt - rnd.uniform(0, 0.4)
        if q < 0: continue
        px, py = x + vx * q, y + vy * q + 1300 * q * q
        if py > FL + 40: continue
        r = 12; d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 250, 220), outline=(210, 180, 110), width=3)

def balloon(d, x, y, col, r=46, sx=0.0):
    d.line([(x, y + r), (x + sx, y + r + 160)], fill=OUTL, width=3)
    d.ellipse([x - r, y - r * 1.15, x + r, y + r], fill=col, outline=OUTL, width=5)
    d.ellipse([x - r * 0.55, y - r * 0.8, x - r * 0.2, y - r * 0.45], fill=(255, 255, 255))

def flower_arch(d, x, y):
    d.arc([x - 220, y - 440, x + 220, y + 40], 180, 360, fill=OUTL, width=40); d.arc([x - 220, y - 440, x + 220, y + 40], 180, 360, fill=(60, 160, 70), width=28)
    for k in range(13):
        a_ = math.pi + k * math.pi / 12; fx, fy = x + 220 * math.cos(a_), y - 200 + 240 * math.sin(a_)
        d.ellipse([fx - 20, fy - 20, fx + 20, fy + 20], fill=BCOLS[k % 6], outline=OUTL, width=3)
    for sx in (-1, 1): d.rectangle([x + sx * 220 - 14, y - 200, x + sx * 220 + 14, y], fill=(60, 160, 70), outline=OUTL, width=4)

def ramp(d, x, y, flip=False):
    s = -1 if flip else 1
    d.polygon([(x - 160 * s, y), (x + 60 * s, y - 130), (x + 60 * s, y)], fill=(255, 175, 60), outline=OUTL)
    d.line([(x - 160 * s, y), (x + 60 * s, y - 130), (x + 60 * s, y), (x - 160 * s, y)], fill=OUTL, width=6)
    for k in range(3): d.line([(x + (-110 + k * 50) * s, y - 28 - k * 30), (x + (-110 + k * 50) * s, y)], fill=(220, 130, 40), width=5)

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, lulu=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(-10, 4))
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1100 + 30 * math.sin(t * 0.9), 330 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if lulu: sc.actor("lulu", "lulu", LX, FL, LS, z=2, arm=30 + 10 * br, arm_l=-30, mirror=True, look=(-10, 4))

def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]

def cheer(sc, k=1.0): sc.cheer = max(sc.cheer, k)

V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=(255, 140, 40), ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 270, ok)
        if u < 3.2: B.big_text(d, (W / 2, 330), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc); sc.trophy_shine = 1.0 if 6.0 < u < 9.4 else 0.0
    if 2.4 < u < 5.6: sc.A["kid"].update(arm=160, arm_l=-40, look=(0, -20), feet=FL - abs(math.sin(u * 7)) * 30)
    if 6.2 < u < 9.4:
        sc.over.append(lambda img, d: S.arrow(d, TRX - 330, 560, TRX - 90, 660, GOLD, 26))
        sc.word("GOLD STAR!", TRX - 260, 470, 90, GOLD, u - 6.2)
    if u > 9.4: sc.A["papa"].update(arm=150, arm_l=-40, laugh=u > 11.4, look=(0, -6))
    if u > 11.6: cheer(sc, 1.0)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 330, "Papa's Wobbly Talent Show", 100, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.0) / 0.4))) if u < 2.4 else None)

@v
def V_sub(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]
        if li in (2, 6): A_.update(arm=110 + 40 * abs(math.sin(ph * math.pi)), arm_l=-110 - 40 * abs(math.sin(ph * math.pi)), feet=FL - abs(math.sin(ph * math.pi)) * 20)   # clap + stomp
        elif li == 5: A_.update(mirror=(int(ph * 2) % 2 == 0) != (nm == "kid"), arm=150, arm_l=-150)            # spin around
        elif li in (3, 7): A_.update(arm=60, arm_l=-60, tilt=14 * clamp((t - L["t0"]) / 0.8) * (1 if nm == "kid" else -1))   # bow
        else: A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, tilt=6 * sw * (1 if nm == "kid" else -1), feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    cheer(sc, 0.5 + 0.5 * abs(sw))
    if L is not None:
        sc.karaoke = L
        if li == 6 and t > L["starts"][4]: sc.word("HIP HIP HOORAY!", W / 2, 330, 120, (232, 52, 52), t - L["starts"][4])
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, (232, 52, 52), y=330))

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; sc.spot = (PX, clamp((u - 2.0) / 0.5))
    P.update(arm=150 if u < 2.4 else 40, look=(0, -4))
    if 2.4 < u < 4.2: sc.ui.append(lambda img, d: ST.caption(d, W, "Drum roll, please...", u - 2.4, 95, size=60))
    if u > 4.2: cheer(sc, 1.0 - clamp((u - 6.0) / 1.0)); P.update(arm=150, arm_l=-150, laugh=True)
    if u > 4.6: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40, laugh=True)

@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 1, "ACT #1: THE GIANT BUBBLE!", (45, 110, 230)); P = sc.A["papa"]
    hy = B.head_y(PS, FL)
    if u < 6.8:
        P.update(arm=110, look=(20, -10)); hx, hy_ = hand(P); ex, ey = hx + 150, hy_ - 40
        sc.over.append(lambda img, d: wand(d, hx, hy_, -0.25))
        r = 30 + 230 * ease(clamp((u - 2.6) / 4.0))
        if u > 2.6: sc.over.append(lambda img, d: bubble(img, ex + r * 0.9, ey - r * 0.2, r, t))
        P.update(puff=2.6 < u < 6.6 and (int(u * 2) % 2 == 0))
        if u > 4.0: sc.word("BIGGER!", W / 2, 330, 100, (45, 110, 230), u - 4.0) if u < 6.4 else None
    elif u < 15.0:
        q = u - 6.8; k = ease(clamp(q / 1.0)); bx = PX + (PX + 380 - PX) * (1 - k); r = 330
        lift = 0 if q < 1.4 else 300 * ease(clamp((q - 1.4) / 4.0))
        by = FL - 300 - lift
        P.update(feet=FL - lift, x=bx, look=(0, -10), brows=1 if q > 2 else 0, mouth=0.6 if 2 < q < 4 else None, arm=150 if q > 2 else 40, arm_l=-150 if q > 2 else -30)
        if P["mouth"] is None: del P["mouth"]
        sc.over.append(lambda img, d: bubble(img, bx, by, r, t))
        if q < 0.6: sc.word("GULP!", bx, 330, 120, (45, 110, 230), q)
        if q > 3.0: sc.A["kid"].update(arm=160, arm_l=-160, look=(10, -26), feet=FL - abs(math.sin(u * 8)) * 30)
        if 5.0 < q < 8.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Papa is floating! Wave hello!", q - 5.0, 95, size=58))
    else:
        q = u - 15.0
        if q < 0.9:
            y = FL - 420 * (1 - q / 0.9) ** 2; P.update(feet=y, arm=170, arm_l=-170, mouth=0.9, brows=1)
            sc.over.append(lambda img, d: S.drops(d, PX, FL - 720, q, 22, 4, 1.6, (200, 235, 255)))
            sc.word("POP!", PX, 330, 150, (232, 52, 52), q)
        else:
            P.update(rot=-80 * ease(clamp((q - 0.9) / 0.3)) * (1 - clamp((q - 4.5) / 0.8)), cy=FL - 330 + 220 * ease(clamp((q - 0.9) / 0.3)) * (1 - clamp((q - 4.5) / 0.8)), brows=1)
            if q > 5.4: P.pop("rot", None); P.pop("cy", None); P.update(arm=150, arm_l=-40)
            if q < 3.0: sc.shake = 20 * clamp(1 - (q - 0.9) / 0.4); sc.word("BUMP!", PX, 330, 140, (255, 140, 40), q - 0.9); sc.over.append(lambda img, d: ST.dizzy(d, PX - 60, FL - 320, t))
            sc.A["kid"].update(laugh=True, arm=150, arm_l=-150)

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 2, "ACT #2: SPINNING PLATES!", (232, 52, 52)); P = sc.A["papa"]
    TX = 1160; sc.A["frog"].update(x=1560); hy = B.head_y(PS, FL)
    P.update(x=PX - 60)
    sc.under.append(lambda img, d: table(d, TX, FL))
    tops = [(TX - 90, FL - 470), (TX, FL - 520), (TX + 90, FL - 470)]
    n = sum(1 for k in range(3) if u > 2.4 + k * 1.2)
    wob = 0.0 if u < 9.4 else min(1.0, (u - 9.4) / 2.4)
    for k in range(3):
        bx_, by_ = TX - 40 + k * 40, FL - 140
        if u < 12.0 + k * 0.6:
            tx_ = tops[k][0] + 40 * wob * math.sin(t * 9 + k); ty_ = tops[k][1]
            sc.under.append(lambda img, d, bx_=bx_, by_=by_, tx_=tx_, ty_=ty_: stick(d, bx_, by_, tx_, ty_))
            if k < n: sc.under.append(lambda img, d, tx_=tx_, ty_=ty_, k=k: plate(d, tx_, ty_, 1.0, t * 8 + k + wob * 2, rim=BCOLS[k + 1]))
        else:
            q = u - 12.0 - k * 0.6
            if k < 2 or q < 3.4:
                if k < 2:
                    px_ = tops[k][0] + (900 if k == 0 else -1300) * q; py_ = tops[k][1] - 400 * q + 200 * q * q
                else:
                    kk = clamp(q / 3.4); px_ = tops[k][0] + (P["x"] - tops[k][0]) * kk; py_ = tops[k][1] - 300 * math.sin(math.pi * kk) + (hy - 190 - tops[k][1]) * kk
                sc.over.append(lambda img, d, px_=px_, py_=py_, k=k: (plate(d, px_, py_, 1.0, t * 12, rim=BCOLS[k + 1]), ST.whoosh_lines(d, px_, py_, -1, 3, 100)))
            sc.under.append(lambda img, d, bx_=bx_, by_=by_, k=k: stick(d, bx_, by_, tops[k][0], tops[k][1]))
    if u > 15.4: sc.over.append(lambda img, d: plate(d, P["x"], hy - 190, 1.0, 0.0, rim=BCOLS[3]))
    if u < 9.4: P.update(arm=120 + 20 * math.sin(t * 6), look=(20, -16))
    elif u < 12.0: P.update(arm=150, arm_l=-150, brows=1, look=(20, -20), feet=FL - abs(math.sin(u * 9)) * 20)
    elif u < 15.4: P.update(arm=170, arm_l=-170, mouth=0.8, brows=1, look=(0, -26))
    else: P.update(arm=150, arm_l=-40, look=(0, -6), laugh=u > 18.5)
    if 2.4 < u < 6.0: sc.word(str(n), TX, 300, 110, BCOLS[n], (u - 2.4) % 1.2)
    if 12.0 < u < 14.4: sc.word("FRISBEES!", W / 2, 330, 120, (232, 52, 52), u - 12.0)
    if 15.4 < u < 17.4: sc.word("CLINK!", PX, 300, 110, (45, 110, 230), u - 15.4)
    if u > 16.0: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); cheer(sc, 0.6)

@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 3, "ACT #3: STILTS!", (255, 140, 40)); P = sc.A["papa"]
    sc.A["frog"].update(x=1560)
    if u < 13.2:
        up = 300 * ease(clamp((u - 2.0) / 2.0)); wob = 0.0 if u < 7.6 else min(1.0, (u - 7.6) / 3.0)
        tilt = (14 + 10 * wob) * math.sin(t * 4.5) * wob if u < 12.0 else -40 * ease(clamp((u - 12.0) / 1.2))
        x = PX + 60 * wob * math.sin(t * 2.2) - (PX - 120) * ease(clamp((u - 12.0) / 1.2))
        feet = FL - up
        P.update(x=x, feet=feet, tilt=tilt, arm=120 + 40 * math.sin(t * 6) * wob, arm_l=-120 - 40 * math.cos(t * 6) * wob, brows=1 if wob > 0.4 else 0, mouth=0.6 if wob > 0.6 else None)
        if P["mouth"] is None: del P["mouth"]
        sc.under.append(lambda img, d: stilts(d, x, feet, FL, tilt))
        if 4.4 < u < 7.2: sc.word("SO TALL!", W / 2, 330, 110, (255, 140, 40), u - 4.4)
        if 8.0 < u < 12: sc.word("WOBBLE! WOBBLE!", W / 2, 330, 110, (150, 75, 200), u - 8.0)
    else:
        q = u - 13.2; P["hide"] = True
        if q < 1.0: sc.shake = 22 * clamp(1 - q / 0.5); sc.word("WHOOSH!", 420, 330, 120, (232, 52, 52), q)
        bxp = 330 + 18 * math.sin(t * 5) * clamp(1 - q / 3.0)
        sc.actor("phead", "papa", bxp, FL - 200, PS * 0.85, z=5, arm=-20, arm_l=20, brows=1, look=(20, 0), noshadow=True,
                 mouth=0.7 if q < 2.0 else None, laugh=q > 4.6)
        if sc.A["phead"]["mouth"] is None: del sc.A["phead"]["mouth"]
        sc.over.append(lambda img, d: d.rounded_rectangle([bxp - 150, FL - 450, bxp + 150, FL], radius=60, fill=(200, 40, 60), outline=OUTL, width=6))
        sc.over.append(lambda img, d: [d.arc([bxp - 150, FL - 410 + j * 85, bxp + 150, FL - 330 + j * 85], 200, 340, fill=(160, 25, 45), width=10) for j in range(5)])
        if 1.0 < q < 4.0: sc.word("PAPA BURRITO!", W / 2, 330, 110, (232, 52, 52), q - 1.0)
        sc.A["kid"].update(x=760, laugh=q > 2, arm=150, arm_l=-150, mirror=True); cheer(sc, 0.7 if q > 2 else 0.0)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["kid"].update(arm=160, arm_l=-40)
    for k, st in enumerate((3.4, 6.0, 11.0)):
        nxt = (3.4, 6.0, 11.0, 99)[k + 1]
        if st < u < nxt:
            q = u - st; sc.word("WOBBLE WOBBLE!" if k < 2 else "WOBBLE WOBBLE!!!", W / 2, 330, 100 + 30 * k, BCOLS[k + 3], q)
            if q < 2.0:
                for nm, sg in (("kid", 1), ("papa", -1)): sc.A[nm].update(tilt=16 * math.sin(q * 14) * sg, arm=120, arm_l=-120)
                sc.A["frog"].update(rot=20 * math.sin(q * 14)); cheer(sc, 1.0)
    if 2.6 < u < 3.6 or 5.4 < u < 6.4 or 10.2 < u < 11.4: sc.ui.append(lambda img, d: ST.caption(d, W, "Your turn! Wobble and say it!", 0.5, 95, size=58))

@v
def V_bonk(sc):
    cast(sc); sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, PX + 10, B.head_y(PS, FL) - 250))

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; P = sc.A["papa"]
    DX = 1180
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.0, (60, 185, 80), y=330))
    hit = 0.0
    if u < 3.2: F.update(x=DX, feet=FL - 150)
    elif u < 6.6:
        q = (u - 3.2) % 0.55; F.update(x=DX, feet=FL - 150 - 160 * math.sin(math.pi * q / 0.55)); hit = clamp(1 - q / 0.15)
        if q < 0.3: sc.word("BOOM!", DX + 200 * (1 if int((u - 3.2) / 0.55) % 2 else -1), 560, 90, (232, 52, 52), q)
        cheer(sc, 0.6)
    elif u < 16.2:
        q = u - 6.6
        if q < 0.9: F.update(x=DX, feet=FL - 150 - 1200 * q)
        else: F["hide"] = True
        if q < 1.0: sc.word("SUPER JUMP!", W / 2, 330, 110, (60, 185, 80), q)
        if 1.8 < q < 9.0:
            for j, (x0, y0) in enumerate([(DX, FL - 380), (330, 800), (1620, 820)]):
                sc.over.append(lambda img, d, x0=x0, y0=y0, j=j: B.big_text(d, (x0, y0), "?", 90, (232, 52, 52), pop(q - 2.0 - j * 0.3, 0.3)))
            sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy? Can YOU see him?", q - 1.8, 95, size=58))
            sc.over.append(lambda img, d: K.frog(img, 1240, 128, 0.32, 0.0))      # sitting on the sign (sharp-eyed kids!)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(0, -24), brows=1)
    else:
        q = u - 16.2; F.pop("hide", None); hy = B.head_y(PS, FL)
        if q < 0.5: F.update(x=1240 + (PX - 1240) * q / 0.5, feet=128 + (hy - 120 - 128) * (q / 0.5) ** 2)
        else: F.update(x=PX, feet=hy - 120, z=5)
        if q > 0.5:
            P.update(brows=1, look=(0, -20), laugh=q > 1.6)
            if q < 1.6: sc.shake = 14 * clamp(1 - (q - 0.5) / 0.4); sc.word("PLOP!", PX, 300, 120, (60, 185, 80), q - 0.5)
        if q > 0.8: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); cheer(sc, 1.0)
    sc.under.append(lambda img, d: drum(d, DX, FL + 10, 1.0, hit))

@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 4, "ACT #4: HULA HOOPS!", (150, 75, 200)); P = sc.A["papa"]
    n = sum(1 for k in range(5) if u > 3.0 + k * 1.6)
    hip = FL - 280; sc.A["frog"].update(x=1760)
    if u < 11.4:
        P.update(arm=150 if u > 2.6 else 40, arm_l=-150 if u > 2.6 else -30, look=(0, 10))
        for k in range(n):
            q = u - 3.0 - k * 1.6
            sc.under.append(lambda img, d, k=k: hoop(d, PX, hip - 30 + k * 18, 190, 40, BCOLS[k], False, t * 9 + k))
            sc.over.append(lambda img, d, k=k: hoop(d, PX, hip - 30 + k * 18, 190, 40, BCOLS[k], True, t * 9 + k))
            if q < 1.4: sc.word(str(k + 1), PX + 300, 400, 120, BCOLS[k], q)
        if 3.0 < u < 11.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Count the hoops! 1, 2, 3, 4, 5!", u - 3.0, 95, size=58))
        P.update(tilt=5 * math.sin(t * 9) if n else 0)
    elif u < 15.4:
        P.update(arm=150, arm_l=-150, tilt=8 * math.sin(t * 14), laugh=u > 12, mouth=None); P.pop("mouth", None)
        for k in range(5):
            sc.under.append(lambda img, d, k=k: hoop(d, PX, hip - 30 + k * 18, 190, 40, BCOLS[k], False, t * 14 + k))
            sc.over.append(lambda img, d, k=k: hoop(d, PX, hip - 30 + k * 18, 190, 40, BCOLS[k], True, t * 14 + k))
        sc.word("LOOK AT ME GO!", W / 2, 330, 100, (150, 75, 200), u - 11.6)
        cheer(sc, 0.6)
    else:
        q = u - 15.4; drop = ease(clamp(q / 0.8))
        hx_ = PX + 450 * clamp((q - 1.6) / 2.8)
        for k in range(5):
            yy = hip - 30 + k * 18 + (FL - 20 - (hip - 30 + k * 18)) * drop
            sc.under.append(lambda img, d, k=k, yy=yy: hoop(d, hx_, yy, 190, 40, BCOLS[k], False))
            sc.over.append(lambda img, d, k=k, yy=yy: hoop(d, hx_, yy, 190, 40, BCOLS[k], True))
        if q < 1.6: P.update(arm=170, arm_l=-170, mouth=0.8, brows=1)
        elif q < 4.4:
            P.update(x=hx_, feet=FL - abs(math.sin(q * 7.5)) * 70, arm=150, arm_l=-150, brows=1, mouth=0.6, mirror=False)
            sc.word("HOP! HOP! HOP!", W / 2, 330, 110, (232, 52, 52), q - 1.6)
        else:
            P.update(x=hx_, rot=80 * ease(clamp((q - 4.4) / 0.3)), cy=FL - 330 + 220 * ease(clamp((q - 4.4) / 0.3)), brows=1)
            if q < 5.4: sc.shake = 20 * clamp(1 - (q - 4.4) / 0.4); sc.word("BUMP!", hx_, 330, 130, (255, 140, 40), q - 4.4)
            sc.over.append(lambda img, d: ST.dizzy(d, hx_ - 60, FL - 320, t))
        if q > 4.6: sc.A["kid"].update(laugh=True, arm=150, arm_l=-150); cheer(sc, 0.7)
        P.update(x=hx_)

@v
def V_try5(sc):
    u, t = sc.u, sc.t; cast(sc); badge_ui(sc, 5, "ACT #5: TAP DANCE!", (45, 110, 230)); P = sc.A["papa"]
    DX = 1500; sc.A["frog"].update(x=1700)
    if u < 2.4: P.update(arm=150, arm_l=-40)
    elif u < 10.4:
        q = u - 2.4; rate = 1.2 + q * 0.9; ph = q * rate * math.pi
        P.update(feet=FL - abs(math.sin(ph)) * 28, tilt=7 * math.sin(ph), arm=120 + 30 * math.sin(ph), arm_l=-120 + 30 * math.sin(ph), laugh=q < 4, brows=1 if q > 5 else 0)
        sc.over.append(lambda img, d: [d.line([(PX + sx * 70, FL), (PX + sx * 130, FL - 40 - 20 * abs(math.sin(ph * 2)))], fill=GOLD, width=8) for sx in (-1, 1)])
        if q > 0.4: sc.word("TAP! TAP! TAP!" if q < 4.6 else "FASTER!", W / 2, 330, 110, (45, 110, 230) if q < 4.6 else (232, 52, 52), q - (0.4 if q < 4.6 else 4.6))
        if q > 4.6: cheer(sc, 0.7)
    elif u < 13.0:
        q = u - 10.4; x = PX + (DX - PX) * ease(clamp(q / 2.6))
        P.update(x=x, mirror=int(q * 12) % 2 == 0, arm=170, arm_l=-170, mouth=0.8, brows=1, feet=FL - 20 * abs(math.sin(q * 20)))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 200, FL - 300, 1, 4, 160))
        sc.word("SPIN! SPIN! SPIN!", W / 2, 330, 110, (150, 75, 200), q)
    else:
        q = u - 13.0; P.update(x=DX, feet=FL - 120, z=0.5, brows=1, look=(0, -10), laugh=q > 3.2)
        if q < 0.6: sc.shake = 22 * clamp(1 - q / 0.5)
        if q < 2.6: sc.word("BOOM!", DX, 330, 140, (232, 52, 52), q)
        sc.over.append(lambda img, d: (d.rectangle([DX - 170, FL - 150, DX + 170, FL + 10], fill=(232, 52, 52), outline=OUTL, width=6),
                                       [d.line([(DX - 170 + k * 68, FL - 150), (DX - 136 + k * 68, FL + 10)], fill=GOLD, width=6) for k in range(5)]))
        sc.over.append(lambda img, d: ST.dizzy(d, DX, FL - 640, t))
        sc.A["kid"].update(laugh=q > 0.8, arm=150, arm_l=-150); cheer(sc, 0.7 if q > 0.8 else 0.0)
    if u > 10.4: sc.under.append(lambda img, d: drum(d, DX, FL + 10, 1.4, 0.0) if u < 13.0 else (d.ellipse([DX - 170, FL - 190, DX + 170, FL - 110], fill=(80, 50, 40), outline=OUTL, width=6)))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); sc.trophy_shine = 0.0
    sc.A["kid"].update(arm=10, arm_l=-10, look=(20, 16)); sc.A["papa"].update(arm=10, arm_l=-10, look=(20, 16))
    sc.A["frog"].update(rot=80, feet=FL + 5); sc.A["star"].update(feet=420, rot=0.3)
    sc.over.append(lambda img, d: B.big_text(d, (TRX, 560), "...", 80, (120, 140, 170), pop(u - 1.6, 0.4)))

def silhouette(img, x, base, t, k=1.0):
    L = S.lulu_layer(LS * 1.2, t, arm=110, arm_l=-110, oneleg=True); a_ = np.array(L)
    a_[:, :, 0], a_[:, :, 1], a_[:, :, 2] = (60, 15, 40); a_[:, :, 3] = (a_[:, :, 3] * k).astype(np.uint8)
    L = Image.fromarray(a_); img.paste(L, (int(x - L.width / 2), int(base - L.height)), L)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(0, -4))
    sc.A["kid"].update(x=300); sc.A["papa"].update(x=680, mirror=True, look=(10, 0)); sc.A["frog"].update(x=1790)
    if u < 14.2:
        sc.dim = ease(clamp(u / 0.6)); sc.curtain = 0.0
        if u < 2.0: sc.A["papa"].update(brows=1, arm=150, arm_l=-150)
        if u > 3.0:
            sc.spot = (MX, clamp((u - 3.0) / 0.4))
            sc.back.append(lambda img, d: silhouette(img, MX + 6 * math.sin(t * 2), FL - 30, t, clamp((u - 3.4) / 0.6)))
            if u < 12.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Who's that? Can YOU guess?", u - 3.6, 95, size=60))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(28, -6), brows=1)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 30)
        if 6.8 < u < 9.0: sc.over.append(lambda img, d: lamp_icon(d, MX - 300, 470))
        if 9.2 < u < 11.6: sc.over.append(lambda img, d: broom_icon(d, MX + 300, 470))
        if u > 12.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Drum roll...", u - 12.6, 95, size=60))
    else:
        q = u - 14.2; sc.dim = 1.0 - ease(clamp((q - 2.0) / 1.0)); sc.curtain = ease(clamp(q / 0.8)); sc.spot = (MX + (LX - MX) * ease(clamp((q - 8.0) / 1.0)), 1.0 - clamp((q - 3.0) / 1.5) * 0.4)
        lx = MX if q < 8.0 else MX + (LX - MX) * ease(clamp((q - 8.0) / 1.0))
        sc.actor("lulu", "lulu", lx, FL, LS, z=2, mirror=True, arm=110, arm_l=-110, oneleg=q < 5.0, look=(-10, 0))
        if q < 1.0: sc.word("TA-DAA!", MX, 300, 150, S.LULU_PK, q - 0.2)
        if 1.6 < q < 5.0: sc.ui.append(lambda img, d: ST.name_card(d, 960, 330, "LULU", "the dancing flamingo!", q - 1.6, S.LULU_DK))
        if 5.0 < q < 7.6:
            sc.A["lulu"].update(spin=1.0, arm=160, arm_l=-160)
            sc.word("TWIRL! TWIRL!", MX, 300, 110, S.LULU_PK, q - 5.0)
        if q > 9.0: sc.A["lulu"].update(arm=150 if 9.0 < q < 13 else 40, arm_l=-40, laugh=13 < q < 15)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(28, 0), laugh=1 < q < 5, brows=0)
        if q > 1.0 and q < 5: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40); cheer(sc, 1.0)
        if q > 13.4: sc.A["kid"].update(arm=150, arm_l=-40, look=(28, -10))
        if q > 18.6: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 8)) * 40); sc.A["papa"].update(arm=160, arm_l=-160)

def lamp_icon(d, x, y):
    d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=(255, 255, 255), outline=OUTL, width=5)
    d.polygon([(x - 40, y - 10), (x + 40, y - 10), (x + 24, y - 50), (x - 24, y - 50)], fill=GOLD, outline=OUTL); d.line([(x, y - 10), (x, y + 40)], fill=OUTL, width=8); d.line([(x - 26, y + 44), (x + 26, y + 44)], fill=OUTL, width=8)

def broom_icon(d, x, y):
    d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=(255, 255, 255), outline=OUTL, width=5)
    d.line([(x + 30, y - 50), (x - 10, y + 10)], fill=(150, 100, 60), width=10); d.polygon([(x - 10, y), (x - 50, y + 50), (x + 10, y + 50), (x + 10, y + 10)], fill=GOLD, outline=OUTL)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True); Lu = sc.A["lulu"]; Lu.update(x=LX); sc.A["kid"].update(x=400); sc.A["frog"].update(x=1290 if u < 16 else FX)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "BALANCE LESSON!", u + 0.2, S.LULU_DK, y=330))
    Lu.update(oneleg=u > 0.8, arm=110 if u > 4.2 else 40, arm_l=-110 if u > 4.2 else -30)
    if 6.4 < u < 11.4:
        sc.ui.append(lambda img, d: ST.caption(d, W, "Try it! Stand on one leg and count: 1, 2, 3, 4, 5!", u - 6.4, 95, size=52))
        c = min(5, int(u - 6.4) + 1)
        sc.word(str(c), 680, 300, 140, BCOLS[c - 1], (u - 6.4) % 1)
    K_ = sc.A["kid"]; P = sc.A["papa"]
    if u > 4.2:
        K_.update(arm=100, arm_l=-100, tilt=8 * math.sin(t * 3.4), feet=FL - 6)
        if u < 12.8: P.update(arm=100 + 40 * math.sin(t * 7), arm_l=-100 - 40 * math.cos(t * 7), tilt=14 * math.sin(t * 4.6) * clamp((u - 8.0) / 2.0), brows=1 if u > 9 else 0)
        elif u < 18.0:
            P.update(rot=80 * ease(clamp((u - 12.8) / 0.5)), cy=FL - 330 + 220 * ease(clamp((u - 12.8) / 0.5)), brows=1)
            if u < 14.4: sc.word("BUMP!", PX, 330, 120, (255, 140, 40), u - 13.3)
        else: P.update(arm=150, arm_l=-40, laugh=True)
    if 8.6 < u < 17:
        sc.A["frog"].update(feet=FL - 60, rot=0)
        fx_ = sc.A["frog"]["x"]; sc.under.append(lambda img, d: (d.line([(fx_ - 10, FL - 56), (fx_ - 10, FL + 6)], fill=OUTL, width=14), d.line([(fx_ - 10, FL - 56), (fx_ - 10, FL + 6)], fill=(60, 185, 80), width=8)))
        if u > 15.0: sc.word("FROGGY WINS!", 1290, 560, 90, (60, 185, 80), u - 15.0)
    if u > 15.6: Lu.update(spin=1.0 if u < 17.2 else 0.0, arm=160, arm_l=-160); cheer(sc, 0.8)
    if u > 20.0: Lu.update(arm=150, arm_l=-40, laugh=True); K_.update(laugh=True, arm=150, arm_l=-150, tilt=0)

@v
def V_song2(sc):
    t = sc.t; cast(sc, lulu=True); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t); li = L["li"] if L is not None else -1
    Lu = sc.A["lulu"]; Lu.update(x=LX, arm=120 + 30 * sw, arm_l=-120 - 30 * sw, oneleg=li in (0, 1, 4, 5))
    for nm in ("kid", "papa"):
        a_ = sc.A[nm]
        if li in (0, 4): a_.update(arm=100, arm_l=-100, tilt=6 * math.sin(t * 3 + (nm == "papa")), feet=FL - (abs(math.sin(ph * math.pi)) * 30 if li == 4 else 0))
        elif li in (1, 5): a_.update(arm=110 + 40 * sw, arm_l=-110 - 40 * sw, tilt=12 * sw)
        elif li in (3, 7): a_.update(arm=165, arm_l=-165, laugh=True)
        else: a_.update(arm=150 + 20 * sw, arm_l=-40, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    if L is not None:
        sc.karaoke = L
        if li in (3, 7) and t > L["t0"]: sc.word("TA-DAA!", W / 2, 330, 130, S.LULU_PK, t - L["t0"]); Lu.update(spin=1.0); cheer(sc, 1.0)
        if li in (2, 6) and t > L["t0"]:
            c = min(3, int((t - L["starts"][3]) / (b * 1.0)) + 1) if t > L["starts"][3] else 0
            if c: sc.word(str(c), 680, 300, 140, BCOLS[c], (t - L["starts"][3]) % b)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 70)
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "DANCE WITH LULU!", sc.u + 0.5, S.LULU_DK, y=330))

@v
def V_build(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True); Lu = sc.A["lulu"]; P = sc.A["papa"]
    if u < 4.0: Lu.update(arm=150, arm_l=-150, spin=1.0 if 1.4 < u < 3.0 else 0.0)
    if 4.4 < u < 8.0: sc.A["kid"].update(arm=110, arm_l=-110, tilt=6 * math.sin(t * 3))
    if u > 8.8:
        k = clamp((u - 9.0) / 1.4); ux = -200 + (760 + 200) * ease(k)
        sc.under.append(lambda img, d: unicycle(d, ux, FL, t, 1.0 - k))
        if u > 10.4: sc.word("A UNICYCLE!", W / 2, 330, 110, (232, 52, 52), u - 10.4)
        P.update(x=1000, arm=150, arm_l=-40, look=(-20, 10), laugh=u > 11)
    if u > 12.8: sc.ui.append(lambda img, d: ST.caption(d, W, "Do you think Papa can do it?", u - 12.8, 95, size=58))
    cheer(sc, 0.4 if u > 10.4 else 0.0)

@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True); P = sc.A["papa"]; sc.spot = (PX, 0.8) if u < 4 else None
    seat = SEAT
    if u < 4.0:
        x = PX + 120 * math.sin(u * 1.4); P.update(x=x, feet=seat, arm=150, arm_l=-150, laugh=u > 1.6)
        sc.under.append(lambda img, d: unicycle(d, x, FL, t, 1.0, seat=seat + 30))
        cheer(sc, 0.8)
    elif u < 7.2:
        q = u - 4.0; x = PX + 500 * math.sin(q * (1.4 + q * 1.4)); P.update(x=x, feet=seat, arm=170, arm_l=-170, mouth=0.8, brows=1, tilt=10 * math.sin(q * 9))
        sc.under.append(lambda img, d: unicycle(d, x, FL, t, 3.0, seat=seat + 30))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x, FL - 200, 1 if math.cos(q * 3) < 0 else -1, 4, 200))
        if q > 1.6: sc.word("FASTER! FASTER!", W / 2, 330, 110, (232, 52, 52), q - 1.6)
        for nm in ("kid", "lulu"): sc.A[nm].update(brows=1, look=(int(20 * math.cos(q * 3)), 0))
    elif u < 10.0:
        q = u - 7.2; x = PX - 1500 * q; y = seat - 260 * math.sin(math.pi * clamp(q / 1.0))
        P.update(x=x, feet=y, arm=170, arm_l=-170, mouth=0.9, brows=1, mirror=True)
        sc.under.append(lambda img, d: unicycle(d, x, y + 230, t, 3.0, seat=y + 30))
        if q < 1.6: sc.word("OFF THE STAGE!", W / 2, 540, 120, (232, 52, 52), q)
    else:
        P["hide"] = True; q = u - 10.0
        for nm in ("kid", "lulu"): sc.A[nm].update(look=(-30, -10), brows=1, arm=160, arm_l=-160)
        if q > 2.0:
            k2 = clamp((q - 2.0) / 3.0)
            sc.A["kid"].update(x=BX - 900 * k2 * k2, feet=FL - abs(math.sin(u * 10)) * 30)
            sc.A["lulu"].update(x=LX - 1700 * k2 * k2, run=1.0, mirror=True); sc.A["frog"].update(x=FX - 1500 * k2, feet=FL + 5 - abs(math.sin(u * 8)) * 60)
            sc.A["star"].update(x=1100 - 1400 * k2)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "park"; sc.scroll = u * 650
    pxx = 1300 + 60 * math.sin(u * 1.3); seat = SEAT
    sc.actor("papa", "papa", pxx, seat - 8 * abs(math.sin(u * 6)), PS, z=3, mirror=True, mouth=0.4, brows=1, arm=170, arm_l=-170, tilt=8 * math.sin(u * 5))
    sc.under.append(lambda img, d: unicycle(d, pxx, FL, t, 3.0, seat=seat + 30))
    sc.actor("kid", "kid", 380 + 40 * math.sin(u * 2), FL - abs(math.sin(u * 10)) * 35, KS, z=2, mirror=True, arm=120, arm_l=-120)
    sc.actor("lulu", "lulu", 720 + 50 * math.sin(u * 1.7), FL, LS, z=2, run=1.0, mirror=True, arm=120, arm_l=-120)
    sc.actor("frog", "frog", 160, FL + 5 - abs(math.sin(u * 7)) * 120, FS, z=4)
    sc.actor("star", "star", 1000 + 200 * math.sin(u), 280, 50, z=5, rot=u)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, pxx - 200, FL - 200, 1, 4, 220))
    if 8.0 < u < 16.0:     # duck pond: ducks follow Papa in a line
        q = u - 8.0; px0 = pxx + 900 - q * 650
        if q < 1.6: sc.under.append(lambda img, d: d.ellipse([px0 - 300, FL - 40, px0 + 300, FL + 60], fill=(110, 180, 240), outline=OUTL, width=5))
        for k in range(5):
            dx = pxx + 220 + k * 110 if q > 1.6 else px0 - 150 + k * 80
            sc.over.append(lambda img, d, dx=dx, k=k: duck(d, dx, FL - 30, 0.8, t * 8 + k))
        if q > 1.6: sc.word("QUACK! QUACK!", W / 2, 300, 100, GOLD, q - 1.6)
    if 18.0 < u < 27.0:     # popcorn cart
        q = u - 18.0; cx = pxx + 900 - q * 650
        if q < 4.0: sc.under.append(lambda img, d: popcorn_cart(d, cx, FL))
        if q > 3.0: sc.over.append(lambda img, d: popcorn(d, pxx, FL - 600, (q - 3.0) % 2.0, 30, int((q - 3.0) / 2)))
        if q > 3.0: sc.word("POPCORN RAIN!", W / 2, 300, 100, (255, 140, 40), q - 3.0)
    if 28.0 < u < 37.0:     # balloon seller: balloons tie on, Papa floats up a bit, they fly away
        q = u - 28.0
        lift = 70 * math.sin(math.pi * clamp((q - 2.0) / 5.0))
        sc.A["papa"]["feet"] -= lift
        if q < 2.0:
            bx = pxx + 900 - q * 450
            for k in range(5): sc.over.append(lambda img, d, k=k, bx=bx: balloon(d, bx - 80 + k * 40, 130 + (k % 2) * 40, BCOLS[k]))
        elif q < 7.0:
            sc.A["papa"].update(arm=170, arm_l=-170); fy = sc.A["papa"]["feet"]
            for k in range(5):
                bx_ = pxx + (-330 + k * 45 if k < 3 else 230 + (k - 3) * 70); by_ = fy - 560 - (k % 2) * 50
                sc.under.append(lambda img, d, bx_=bx_, by_=by_, k=k: balloon(d, bx_, by_, BCOLS[k], 46, (pxx - bx_) * 0.5))
            sc.under.append(lambda img, d: None)
            sc.word("UP, UP, UP!", W / 2, 300, 110, BCOLS[1], q - 2.0) if q < 5 else None
        else:
            for k in range(5): sc.over.append(lambda img, d, k=k: balloon(d, pxx - 330 + k * 140, 200 - (q - 7.0) * 400 - (k % 2) * 40, BCOLS[k]))
    if 37.0 < u < 41.0:     # flower arch
        q = u - 37.0; ax = pxx + 900 - q * 650
        sc.under.append(lambda img, d: flower_arch(d, ax, FL + 10))
        if q > 1.2: sc.word("FLOWERS!", W / 2, 300, 100, (232, 80, 150), q - 1.2)
    if u > 41.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Around the park... and back to the stage!", u - 41.0, 95, size=58))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "park"; sc.scroll = (TL.dur["chase"] + u) * 650
    seat = SEAT
    sc.actor("papa", "papa", 1300, seat, PS, z=3, mirror=True, mouth=0.4, brows=1, arm=170, arm_l=-170)
    sc.under.append(lambda img, d: unicycle(d, 1300, FL, t, 3.0, seat=seat + 30))
    sc.veil = 0.55
    def icon(d, i, cx, cy, s):
        if i == 0:
            d.ellipse([cx - 110 * s, cy - 30 * s, cx + 110 * s, cy + 40 * s], fill=(110, 180, 240), outline=OUTL, width=4); duck(d, cx, cy - 10 * s, 0.6 * s)
        elif i == 1:
            d.rectangle([cx - 110 * s, cy - 80 * s, cx + 110 * s, cy + 40 * s], fill=(110, 60, 170), outline=OUTL, width=4)
            d.rectangle([cx - 110 * s, cy - 80 * s, cx - 70 * s, cy + 40 * s], fill=(205, 40, 60)); d.rectangle([cx + 70 * s, cy - 80 * s, cx + 110 * s, cy + 40 * s], fill=(205, 40, 60))
            B.star(d, cx, cy - 20 * s, 30 * s, GOLD)
        else:
            d.polygon([(cx - 30 * s, cy + 40 * s), (cx - 20 * s, cy - 40 * s), (cx + 20 * s, cy - 40 * s), (cx + 30 * s, cy + 40 * s)], fill=(150, 100, 60), outline=OUTL)
            d.ellipse([cx - 90 * s, cy - 120 * s, cx + 90 * s, cy + 10 * s], fill=(80, 170, 70), outline=OUTL, width=4)
    sc.ui.append(lambda img, d: (B.big_text(d, (W / 2, 120), "Where will Papa land?", 110, (232, 52, 52), pop(u - 0.2, 0.3)),
                                 ST.quiz_cards(img, d, W, 470, [("A", "the duck pond"), ("B", "the stage"), ("C", "a tree")], u - 1.0, None, icon)))
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, (60, 185, 80), pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True); P = sc.A["papa"]; sc.ramp = True
    for nm in ("kid", "lulu", "frog"): sc.A[nm].update(look=(-30, -10))
    sc.A["kid"].update(x=1310, mirror=False); sc.A["lulu"].update(x=1560, mirror=True); sc.A["frog"].update(x=1780, feet=FL + 5)
    seat = SEAT
    if u < 2.2:
        x = -300 + (420 + 300) * (u / 2.2); P.update(x=x, feet=seat, mirror=False, mouth=0.6, brows=1, arm=170, arm_l=-170)
        sc.under.append(lambda img, d: unicycle(d, x, FL, t, 3.0, seat=seat + 30))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 200, FL - 200, -1, 4, 220))
        if u > 0.6: sc.A["kid"].update(arm=160, arm_l=-160, feet=FL - abs(math.sin(u * 9)) * 40)
    elif u < LAND_T:
        q = (u - 2.2) / (LAND_T - 2.2); x = 420 + (960 - 420) * q; y = seat - 300 * math.sin(math.pi * q)
        P.update(x=x, feet=y, tilt=-18 * math.sin(2 * math.pi * q), mirror=False, mouth=0.9, brows=1, arm=170, arm_l=-170)
        sc.under.append(lambda img, d: unicycle(d, x, y + 230, t, 3.0, seat=y + 30))
        if q < 0.6 and not sc.hook: sc.word("BOING!", 700, 360, 120, (255, 140, 40), u - 2.4)
    else:
        q = u - LAND_T; sc.spot = (960, 1.0)
        P.update(x=960, feet=seat, mirror=False, arm=165, arm_l=-165, mouth=0.9 if q < 1.4 else None, laugh=q > 1.4, brows=0)
        if P["mouth"] is None: del P["mouth"]
        sc.under.append(lambda img, d: unicycle(d, 960, FL, 0.0, 0.0, seat=seat + 30))
        if q < 0.5: sc.shake = 26 * clamp(1 - q / 0.5)
        if q < 3.2 and not sc.hook: sc.word("TA-DAA!", 960, 330, 170, S.LULU_PK, q)
        if q > 0.5: cheer(sc, 1.0 if q < 8 else 0.5)
        if q > 0.8: sc.over.append(lambda img, d: K.confetti(d, 960, 120, (q - 0.8) % 3.0, 60, seed=int((q - 0.8) / 3.0)))
        if q > 1.2:
            sc.A["kid"].update(laugh=True, arm=150, arm_l=-150, feet=FL - abs(math.sin(u * 8)) * 40)
            sc.A["lulu"].update(laugh=True, arm=160, arm_l=-160, oneleg=True, spin=1.0 if 2 < q < 4 else 0.0)
        if q > 14.6:      # Little Star brings the Gold Star trophy
            k = ease(clamp((q - 14.6) / 1.4)); sc.trophy_x = TRX + (1100 - TRX) * k
            sc.A["star"].update(x=TRX + (1100 - TRX) * k, feet=330 + 40 * math.sin(t * 3))
            sc.trophy_shine = 1.0

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, lulu=True); sc.trophy_x = 1100; sc.trophy_shine = 1.0
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", BX), ("papa", PX - 120), ("lulu", LX)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True)
        if nm != "lulu": a_.update(tilt=8 * sw)
    if li in (2, 6): sc.A["lulu"].update(oneleg=True, feet=FL)
    if li in (5,): sc.A["lulu"].update(spin=1.0)
    if li == 1:
        sc.A["papa"].update(feet=SEAT); px_ = PX - 120
        sc.under.append(lambda img, d: unicycle(d, px_, FL, t, 1.0, seat=SEAT + 30))
    sc.A["frog"].update(x=1650, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    cheer(sc, 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SHOW TIME PARTY!", sc.u + 0.4, (232, 52, 52), y=330))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, lulu=True); sc.trophy_x = 1100; sc.trophy_shine = 1.0
    for nm in ("papa", "kid", "lulu"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False; cheer(sc, 0.5)
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Lulu will be back! TA-DAA!", 80, S.LULU_DK, pop(u - 9.0, 0.3)))

# ---------------- frame ----------------
FLOOR_SH = (175, 120, 75)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.bg = "stage"; sc.scroll = 0.0; sc.hook = hook; sc.back = []
    sc.dim = 0.0; sc.curtain = 1.0; sc.spot = None; sc.cheer = 0.0; sc.trophy_x = TRX; sc.trophy_shine = 0.0; sc.ramp = False; sc.veil = 0.0
    V[beat](sc)
    if sc.bg == "stage":
        img = stage_bg(t, sc.dim); d = ImageDraw.Draw(img)
        curtain_center(d, sc.curtain)
        if sc.ramp: ramp(d, 330, FL + 10)
        if beat not in ("party", "outro") and not (beat == "land" and sc.trophy_x != TRX):
            trophy(d, TRX, FL, 0.75, sc.trophy_shine, t)
    else:
        img = park_bg(t, sc.scroll); d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d)
    if sc.spot is not None and sc.spot[1] > 0: img = spotlight(img, sc.spot[0], sc.spot[1]); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts: ST.shadow(d, a, FL + 4, FLOOR_SH if sc.bg == "stage" else (200, 180, 135))
    for a in acts: img = ST.draw_actor(img, a, t, MOUTH)
    d = ImageDraw.Draw(img)
    if sc.bg == "stage" and sc.trophy_x != TRX: trophy(d, sc.trophy_x, FL, 0.9, sc.trophy_shine, t)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.bg == "stage": audience(d, t, sc.cheer)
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
        img = S.hook_cam(img, t, 960, 470, 1.3, 1.4, 0.8, (LAND_T - HOOK_U,), 34)
        img = ST.hook_ui(img, t, "TA-DAA!", S.LULU_PK)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- thumbnails ----------------
def _rot_sticker(img, L, x, cy, rot, outline=16):
    from PIL import ImageFilter
    L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1)); Wt = Image.new("RGBA", L.size, (255, 255, 255, 0)); Wt.putalpha(m)
    pos = (int(x - L.width / 2), int(cy - L.height / 2)); img.paste(Wt, pos, Wt); img.paste(L, pos, L)

def thumb_a(path):
    """Papa flying through the air on the unicycle, huge shocked face; Lulu on one leg TA-DAA; stage + spotlight."""
    img = S.burst(W, H, (255, 215, 90), (150, 75, 200), 1150, 420).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 960, W, H], fill=(205, 150, 95)); d.line([(0, 960), (W, 960)], fill=OUTL, width=8)
    for sx in (0, 1):
        x0, x1 = (0, 170) if sx == 0 else (W - 170, W); d.rectangle([x0, 0, x1, 960], fill=(205, 40, 60))
        for j in range(4): d.line([(x0 + 20 + j * 40, 0), (x0 + 20 + j * 40, 960)], fill=(160, 25, 45), width=12)
    L = B.char_layer("papa", 1.0, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, -10))
    _rot_sticker(img, L, 1120, 430, -18); d = ImageDraw.Draw(img)
    unicycle(d, 1250, 1060, 0.4, 1.0, 1.3, seat=830)
    for k in range(5): d.line([(600 - 40 * k, 760 + 40 * k), (820 - 40 * k, 700 + 40 * k)], fill=(255, 255, 255), width=16)
    S.lulu_sticker(img, 0.82, 1700, 1060, 14, mirror=True, arm=160, arm_l=-160, oneleg=True, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WOBBLY", "PAPA!"], 380, 50, [130, 160], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1640, 120, "TA-DAA!", S.LULU_DK, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """NEW FRIEND: Lulu huge on one leg twirling with sparkles; tiny Papa falling off wobbly stilts."""
    img = S.burst(W, H, (255, 190, 220), (150, 75, 200), 1250, 560).convert("RGB"); d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for k in range(14): B.star(d, rnd.uniform(900, 1850), rnd.uniform(80, 900), rnd.uniform(18, 34), (255, 240, 120))
    L = B.char_layer("papa", 0.5, arm=170, arm_l=-170, mouth=1.0, brows=1)
    stilts(d, 420, 600, 1060, 22)
    _rot_sticker(img, L, 440, 420, 25, 10); d = ImageDraw.Draw(img)
    S.lulu_sticker(img, 1.25, 1250, 1100, 18, mirror=True, arm=160, arm_l=-160, oneleg=True, mouth=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["NEW", "FRIEND!"], 470, 60, [150, 160], [(255, 255, 255), S.LULU_PK])
    B.bubble(d, 1640, 120, "TA-DAA!", S.LULU_DK, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """Papa stuck inside a GIANT bubble floating over the stage; Barsy pointing, laughing; balloon audience."""
    img = S.burst(W, H, (150, 220, 255), (110, 60, 170), 960, 400).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 980, W, H], fill=(205, 150, 95)); d.line([(0, 980), (W, 980)], fill=OUTL, width=8)
    S.sticker(img, "papa", 0.82, 1080, 900, 14, arm=170, arm_l=-170, mouth=1.0, brows=1, look=(0, -10)); d = ImageDraw.Draw(img)
    bubble(img, 1080, 560, 420, 0.4); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.62, 340, 1120, 12, mirror=True, laugh=True, arm=165, arm_l=-60)
    d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BUBBLE", "TROUBLE!"], 400, 40, [130, 140], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1640, 980, "POP?!", (232, 52, 52), 1.2)
    return S.thumb_save(img, path)

def thumb_d(path):
    """Papa HUGE, tipping off the wobbly unicycle (wheel flying away), shocked face + sweat; Lulu on one leg TA-DAA."""
    img = S.burst(W, H, (255, 220, 70), (150, 75, 200), 900, 480).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 990, W, H], fill=(205, 150, 95)); d.line([(0, 990), (W, 990)], fill=OUTL, width=8)
    for k in range(3):
        r = 470 + 60 * k; d.arc([960 - r, 520 - r, 960 + r, 520 + r], 200 + 8 * k, 250 + 8 * k, fill=(255, 255, 255), width=14)
        d.arc([960 - r, 520 - r, 960 + r, 520 + r], 290 - 8 * k, 340 - 8 * k, fill=(255, 255, 255), width=14)
    unicycle(d, 520, 1060, 0.7, 1.0, 1.25, seat=860)
    for k in range(3): d.line([(330 - 30 * k, 760 + 50 * k), (420 - 30 * k, 760 + 50 * k)], fill=(255, 255, 255), width=12)
    L = B.char_layer("papa", 1.18, arm=178, arm_l=-178, mouth=1.0, brows=1, look=(0, -16))
    _rot_sticker(img, L, 980, 600, 24, 18); d = ImageDraw.Draw(img)
    ST.sweat(d, 1210, 230, 0.6); ST.sweat(d, 760, 260, 0.6)
    S.lulu_sticker(img, 0.78, 1720, 1060, 14, mirror=True, arm=160, arm_l=-160, oneleg=True, mouth=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["UH-OH", "PAPA!"], 300, 40, [140, 170], [(255, 255, 255), (255, 140, 40)])
    B.bubble(d, 1650, 130, "WOBBLE!", (150, 75, 200), 1.15)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_d(path)          # D kept (3 ideas compared full + 320x180): huge shocked Papa tipping off the unicycle + Lulu TA-DAA


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_wobbly_talent_show", (W, H))
