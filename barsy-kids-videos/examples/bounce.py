"""Papa's Bouncy Castle! (Meet Ellie the Elephant) — 16:9 STORY cartoon, ~8.1 min (2026-12-14, debut of ELLIE THE
ELEPHANT: sky-blue baby elephant, yellow polka-dot bow, huge flapping ears, a SUPER trunk, "TOOT-TOOT!").
Setting: sunny backyard (blue house, fence with bunting + balloons, big tree). A BOUNCY CASTLE arrives in a tiny box.
Castle = two pre-drawn RGBA layers (BACK: towers + wall + floor, FRONT: bumper + front towers) scaled by the inflation k
(k < 1: squashed flat, k > 1: over-inflated GIANT); characters bouncing inside are drawn between the two layers.
Story: BOUNCE DAY! -> SONG 1 "Bouncy Castle" -> the castle keeps coming out of the little box... it is FLAT -> plan
(pump / blow / fan) -> TRY 1 tiny pump (count to 10 ... PFFFT, flat again) -> TRY 2 Papa blows into it himself: the air goes
into PAPA, he becomes a BALLOON and floats, Froggy pokes him: PFFFT, he zooms around the yard -> call & response "PUFF your
cheeks ... BLOW!" -> FROGGY under the vinyl (a moving lump: where is Froggy?) -> TRY 3 the super fan turns around and
blows Papa into the house -> TRY 4 the stomp pump blows up the BEACH BALL by mistake: GIANT ball rolls Papa flat as a
pancake -> sub BONK -> sad -> TOOT-TOOT behind the fence: WHO'S THAT?! a trunk pokes over the fence, she jumps over: ELLIE!
-> quiz "What blows the MOST air?" + BIG BREATH: 1-2-3 BLOW, the castle stands up: TA-DAA! -> count 10 bounces, Ellie's
SUPER BOUNCE launches everyone -> SONG 2 "Toot Toot, Jump Jump" -> TWIST: "MORE air!" -> the castle gets GIANT, Papa's
mega BOING, he lands on a tower and the castle FLOATS AWAY -> CHASE (Barsy rides Ellie: birds on Papa, BUMP a tree, ACHOO
spin, hidden in a cloud, "BEHIND YOU!") -> QUIZ "How do we bring it down?" -> Ellie grabs the rope with her trunk, pulls it
down, lets the air out PFFFT: just right! -> "Bouncy Castle" party reprise -> subscribe outro.
Hook (first 5 s): Papa's mega BOING off the giant castle -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
PX, PS = 700, 0.74
BX, KS = 330, 0.62
FX, FS = 540, 0.5
ES = 0.6
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); ELC = (60, 140, 215)
CRED = (238, 70, 70); CYEL = (255, 208, 60); CBLU = (70, 140, 235); CLB = (150, 205, 255); CGRN = (70, 190, 95)
CSX = 1340                       # castle centre x
SC0 = 0.95                       # castle layer scale at k = 1
VALVE = (965, FL - 30)           # where the pumps plug in (castle flat)

# ---------------- songs (original melodies) ----------------
mel = S.mel
SONG1 = [
    mel("Bounce, bounce, boun ~cy cas ~tle, hoo ~ray!", "C5 C5 E5 E5 G5 G5 A5 G5", "1 1 .5 .5 .5 .5 2 2"),
    mel("Jump up high and touch the sky!", "A4 C5 D5 E5 F5 E5 D5", "1 .5 .5 1 1 1 3"),
    mel("Boing, boing, up we go,", "G5 E5 G5 E5 C5", "1 1 1 1 4"),
    mel("Bounce with me, hoo ~ray!", "D5 E5 F5 D5 C5", "1 .5 .5 2 4"),
    mel("Bounce, bounce, boun ~cy cas ~tle, hoo ~ray!", "C5 C5 E5 E5 G5 G5 A5 G5", "1 1 .5 .5 .5 .5 2 2"),
    mel("Red and yel ~low, blue and green!", "A4 C5 D5 E5 F5 E5 D5", "1 .5 .5 1 1 1 3"),
    mel("Boing, boing, up we go,", "G5 E5 G5 E5 C5", "1 1 1 1 4"),
    mel("Best cas ~tle ev ~er seen!", "D5 E5 F5 E5 D5 C5", "1 .5 .5 1 1 4"),
]
SONG2 = [
    mel("Toot, toot! Jump, jump!", "E5 E5 C5 C5", "1 1 1 1"),
    mel("El ~lie's trunk goes whoosh, whoosh, whoosh!", "C5 D5 E5 F5 G5 G5 G5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Big round bounce and up we go!", "A5 G5 F5 E5 F5 G5 C5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Toot ~toot, jump so high!", "G5 E5 D5 E5 C5", ".5 .5 1 1 3"),
    mel("Toot, toot! Jump, jump!", "E5 E5 C5 C5", "1 1 1 1"),
    mel("Flap your ears and wig ~gle, wig ~gle!", "C5 D5 E5 F5 G5 E5 G5 E5", ".5 .5 1 .5 .5 .5 .5 2"),
    mel("Hands up high and bounce, bounce, bounce!", "A5 G5 F5 E5 F5 G5 C5", ".5 .5 1 .5 .5 .5 2.5"),
    mel("Toot ~toot, jump so high!", "G5 E5 D5 E5 C5", ".5 .5 1 1 3"),
]
SONG3 = [   # reprise, tune of song 1
    mel("Bounce, bounce, boun ~cy cas ~tle, hoo ~ray!", "C5 C5 E5 E5 G5 G5 A5 G5", "1 1 .5 .5 .5 .5 2 2"),
    mel("El ~lie's trunk can touch the sky!", "A4 C5 D5 E5 F5 E5 D5", "1 .5 .5 1 1 1 3"),
    mel("Boing, boing, up we go,", "G5 E5 G5 E5 C5", "1 1 1 1 4"),
    mel("Bounce with me, hoo ~ray!", "D5 E5 F5 D5 C5", "1 .5 .5 2 4"),
    mel("Bounce, bounce, boun ~cy cas ~tle, hoo ~ray!", "C5 C5 E5 E5 G5 G5 A5 G5", "1 1 .5 .5 .5 .5 2 2"),
    mel("Pa ~pa's back down safe and sound!", "A4 C5 D5 E5 F5 E5 D5", "1 .5 .5 1 1 1 3"),
    mel("Boing, boing, up we go,", "G5 E5 G5 E5 C5", "1 1 1 1 4"),
    mel("Best cas ~tle ev ~er seen!", "D5 E5 F5 E5 D5 C5", "1 .5 .5 1 1 4"),
]
BPM1, BPM2, BPM3 = 120, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 16.0), ("sub", S.SUB_LEN), ("song1", slen(SONG1, BPM1) + 2.0), ("tour", 12.0),
         ("plan", 10.0), ("try1", 20.0), ("try2", 26.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 20.0),
         ("try4", 20.0), ("bonk", 3.4), ("sad", 10.0), ("meet", 34.0), ("lesson", 22.0), ("bounce", 20.0),
         ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 46.0), ("quiz", 15.0), ("land", 26.0),
         ("party", slen(SONG3, BPM3) + 10.0), ("outro", 18.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
TW_LAUNCH = 10.0                 # u in "twist" when Papa's mega BOING launches him
HOOK_BEAT, HOOK_U = "twist", TW_LAUNCH - 0.3
SPEED = 430.0                    # chase scroll px/s
KBIG = 1.6                       # giant castle

DLG = [
    ("open", 1.0, "kid", "Yay! It's BOUNCE DAY!"), ("open", 4.4, "papa", "Our bouncy castle is here!"),
    ("open", 8.6, "star", "Where is it?"), ("open", 11.2, "papa", "In this little box!"), ("open", 14.0, "frog", "Ribbit?"),
    ("tour", 0.6, "papa", "Let's open it!"), ("tour", 4.0, "kid", "It keeps coming out!"), ("tour", 8.4, "papa", "Hmm... it's FLAT!"),
    ("tour", 10.4, "kid", "It needs AIR!"),
    ("plan", 0.6, "papa", "We need lots of AIR!"), ("plan", 6.4, "kid", "Let's try them all!"),
    ("try1", 0.6, "papa", "A pump! Puff, puff, puff!"), ("try1", 3.4, "kid", "Count with us!"),
    ("try1", 14.6, "papa", "Oh no! Flat again!"), ("try1", 17.4, "kid", "Papa is so tired!"),
    ("try2", 0.6, "papa", "I'll blow it up myself!"), ("try2", 6.8, "papa", "Uh-oh..."), ("try2", 8.8, "kid", "Papa is a BALLOON!"),
    ("try2", 11.6, "papa", "Help! I'm floating!"), ("try2", 20.6, "papa", "Wheee... ouch!"), ("try2", 23.2, "kid", "Silly Papa!"),
    ("callresp", 0.6, "kid", "Can you PUFF your cheeks?"), ("callresp", 6.0, "kid", "Now BLOW! Fwoooo!"), ("callresp", 9.0, "papa", "One more time!"),
    ("froggy", 0.9, "frog", "Ribbit! My turn!"), ("froggy", 5.0, "papa", "A lump is MOVING!"), ("froggy", 8.6, "kid", "Where is Froggy?"),
    ("froggy", 14.4, "kid", "There he is!"),
    ("try3", 0.6, "papa", "A super fan! Whoosh!"), ("try3", 5.6, "kid", "It's working!"), ("try3", 7.8, "papa", "Uh-oh! It turned!"),
    ("try3", 14.4, "papa", "My fur is all messy!"), ("try3", 17.0, "kid", "Ha ha! Papa!"),
    ("try4", 0.6, "papa", "A stomp pump! Stomp, stomp!"), ("try4", 5.2, "kid", "Papa! Wrong hose!"), ("try4", 8.0, "papa", "A GIANT ball?!"),
    ("try4", 13.0, "papa", "I'm flat as a pancake!"), ("try4", 16.4, "kid", "Ha ha ha!"),
    ("sad", 1.0, "papa", "It's still flat..."), ("sad", 4.8, "kid", "No bouncing today..."),
    ("meet", 1.4, "papa", "What was that?"),
    ("meet", 11.0, "ellie", "Hello! I'm Ellie! TOOT-TOOT!"), ("meet", 16.8, "kid", "Hi, Ellie! Wow, big ears!"),
    ("meet", 20.0, "ellie", "And a SUPER trunk!"), ("meet", 24.0, "papa", "Our castle won't bounce..."),
    ("meet", 28.0, "ellie", "I can help! I'm a super blower!"),
    ("lesson", 0.6, "ellie", "Take a BIG breath..."), ("lesson", 3.2, "ellie", "What blows the MOST air?"), ("lesson", 9.8, "kid", "B! Ellie's trunk!"),
    ("lesson", 11.8, "ellie", "Yes! Ready? BLOW!"), ("lesson", 19.2, "papa", "Our castle! HOORAY!"),
    ("bounce", 0.6, "kid", "Bounce and count to TEN!"), ("bounce", 11.4, "ellie", "My turn! TOOT-TOOT!"), ("bounce", 16.4, "papa", "Whoa! SUPER bounce!"),
    ("twist", 0.6, "papa", "More air! MORE bounce!"), ("twist", 3.2, "ellie", "Hmm... are you sure?"), ("twist", 5.4, "papa", "Yes! Lots more!"),
    ("twist", 13.4, "kid", "The castle is FLYING!"), ("twist", 15.4, "ellie", "Hop on! Let's go!"),
    ("chase", 2.4, "papa", "Help! Come back, castle!"), ("chase", 8.4, "papa", "Shoo, birdies!"), ("chase", 12.4, "ellie", "TOOT-TOOT! Hold on, Papa!"),
    ("chase", 19.4, "papa", "Ah... ah..."), ("chase", 24.0, "kid", "Papa sneezed! Ha ha!"), ("chase", 31.0, "kid", "Where is Papa?"),
    ("chase", 34.6, "star", "BEHIND YOU!"), ("chase", 38.0, "papa", "Wheee! I'm a bird!"), ("chase", 41.2, "ellie", "Back to the yard!"),
    ("land", 2.4, "ellie", "I've got it! TOOT!"), ("land", 4.4, "kid", "Pull, Ellie, PULL!"), ("land", 11.2, "papa", "Just right!"),
    ("land", 13.4, "kid", "Ellie saved the day!"), ("land", 16.8, "ellie", "Let's BOUNCE!"), ("land", 20.6, "papa", "Thank you, Ellie!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def noise(dur, amp, seed=1, lp=0.9):
    rnd = np.random.default_rng(seed); x = rnd.standard_normal(int(dur * K.SR))
    y = np.zeros_like(x); acc = 0.0
    for i in range(0, len(x), 64):
        seg = x[i:i + 64]; acc = acc * lp + seg.mean() * (1 - lp); y[i:i + 64] = seg * 0.35 + acc * 3
    return y * amp / (np.abs(y).max() + 1e-9)
def pfft(dur=1.6, amp=0.35, seed=5):
    """balloon letting its air out: breathy noise + a wobbly falling whistle."""
    n = noise(dur, amp * 0.6, seed); tt = np.arange(len(n)) / K.SR
    f = 900 - 500 * tt / dur + 80 * np.sin(2 * np.pi * 9 * tt)
    w = amp * 0.5 * np.sin(2 * np.pi * np.cumsum(f) / K.SR)
    env = np.minimum(1, tt / 0.03) * np.minimum(1, (dur - tt) / 0.1)
    return (n + w) * env
def puff(amp=0.3, seed=2):
    n = noise(0.18, amp, seed); tt = np.arange(len(n)) / K.SR; return n * np.exp(-tt * 18)
def fwoosh(dur=1.2, amp=0.4, seed=7):
    n = noise(dur, amp, seed, 0.97); tt = np.arange(len(n)) / K.SR
    return n * np.minimum(1, tt / 0.15) * np.minimum(1, (dur - tt) / 0.3)
def tweet(mix, st, amp=0.08):
    for k in range(3): mix.add(st + k * 0.13, S.whistle_slide(2600, 3400, 0.09, amp))
def achoo(seed=6): return K.word([(0, "a"), (0.4, "a"), (0.6, "u"), (1, "u")], [(0, 260), (0.4, 380), (0.6, 240), (1, 200)], 0.7, 0.7, seed)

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
    ST.bed(mix, T, T + 16, "happy", 0.35, 120); mix.chime(T + 0.3, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.add(T + 2.2, B.word_yay(), 0.9, mouth="kid"); mix.boing(T + 2.6, 0.4); mix.boing(T + 3.4, 0.4)
    mix.chime(T + 6.0, (1046.5, 1318.5, 1568.0), 0.1); mix.add(T + 9.6, S.whistle_slide(500, 900, 0.4, 0.1))
    mix.pop(T + 12.2, 0.4); mix.boing(T + 14.6, 0.5); mix.thud(T + 15.0, 0.3)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 4 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (2, 6):
            for k in range(2): mix.boing(L["t0"] + k * 60 / BPM1, 0.35)
@a
def A_tour(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); mix.add(T + 1.0, S.whistle_slide(400, 700, 0.3, 0.08))
    for k in range(36): mix.tone(T + 2.0 + k * 0.13, 300 + (k % 6) * 60, 0.08, 0.05, "pluck")
    mix.add(T + 2.0, S.whistle_slide(300, 1500, 5.0, 0.06)); mix.poof(T + 7.0, 0.5); mix.add(T + 8.6, S.whistle_slide(900, 300, 0.6, 0.12))
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 10, "happy", 0.32, 120)
    for k in range(3): mix.pop(T + 2.4 + k * 0.5, 0.35); mix.tone(T + 2.4 + k * 0.5, NOTE[["C5", "E5", "G5"][k]], 0.2, 0.12, "glock")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 13.6, "happy", 0.32, 128); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(10):
        st = T + 4.0 + k * 0.8; mix.add(st, puff(0.3, k), 1.0); mix.tone(st, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.2, 0.1, "glock")
    mix.pop(T + 13.8, 0.6); mix.add(T + 13.9, pfft(1.6, 0.4, 8)); ST.bed(mix, T + 15.6, T + 20, "sad", 0.3)
    mix.add(T + 17.0, S.whistle_slide(700, 300, 0.8, 0.08))
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 6.4, "happy", 0.32, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.add(T + 2.4 + k * 0.9, fwoosh(0.7, 0.2, k))
    mix.gong(T + 6.4, 0.12); mix.add(T + 6.6, S.whistle_slide(300, 900, 3.0, 0.1)); ST.bed(mix, T + 6.6, T + 14, "sneaky", 0.4)
    mix.add(T + 9.6, B.word_wow(), 0.8, mouth="kid")
    mix.boing(T + 14.0, 0.6); mix.pop(T + 14.2, 0.6); mix.add(T + 14.3, pfft(4.6, 0.45, 9)); ST.bed(mix, T + 14.3, T + 19, "chase", 0.35)
    mix.thud(T + 19.0, 0.5); mix.boing(T + 19.1, 0.5); ST.bed(mix, T + 19.4, T + 26, "happy", 0.3)
    mix.add(T + 21.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.34, 120)
    for st in (3.4, 9.6): mix.add(T + st, K.word([(0, "u"), (1, "u")], [(0, 300), (1, 340)], 0.4, 0.4, 3), 0.8, mouth="papa"); mix.pop(T + st + 0.3, 0.3)
    for st in (6.4, 12.0): mix.add(T + st, fwoosh(1.2, 0.35, int(st))); mix.add(T + st, S.whistle_slide(600, 300, 1.0, 0.06))
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 3.0, "happy", 0.3); S.banner_sfx(mix, T + 0.2, 0.5); mix.boing(T + 2.4, 0.5)
    ST.bed(mix, T + 3.0, T + 13.0, "sneaky", 0.45, 112)
    for k in range(14): mix.tone(T + 3.4 + k * 0.7, 260 + 40 * (k % 3), 0.12, 0.07, "pluck")
    mix.boing(T + 13.2, 0.7); mix.add(T + 13.2, S.whistle_slide(400, 1800, 0.5, 0.15)); mix.chime(T + 13.6, (1046.5, 1318.5, 1568.0), 0.1)
    ST.bed(mix, T + 13.6, T + 18, "happy", 0.3); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + 7.6, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.tone(T + 3.8, 1200, 0.1, 0.15, "toy"); mix.add(T + 4.0, fwoosh(4.0, 0.3, 11))
    for k in range(6): mix.tone(T + 4.2 + k * 0.5, 120, 0.4, 0.05, "bass")
    mix.add(T + 7.6, S.whistle_slide(800, 400, 0.4, 0.1)); mix.add(T + 8.4, fwoosh(2.6, 0.45, 12)); mix.add(T + 8.5, whoa(5), 0.9, mouth="papa")
    mix.add(T + 8.8, pfft(1.4, 0.3, 13)); mix.thud(T + 11.0, 0.6); mix.boing(T + 11.1, 0.5)
    ST.bed(mix, T + 11.4, T + 20, "happy", 0.3); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 10, "happy", 0.34, 126); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(10): mix.thud(T + 2.0 + k * 0.6, 0.2); mix.add(T + 2.1 + k * 0.6, puff(0.25, 20 + k))
    mix.add(T + 4.0, S.whistle_slide(200, 700, 6.0, 0.08)); mix.gong(T + 8.0, 0.12)
    mix.add(T + 10.0, S.whistle_slide(900, 300, 1.2, 0.12)); mix.thud(T + 11.4, 0.6); mix.add(T + 11.5, S.splat(0.3, seed=4))
    ST.bed(mix, T + 11.6, T + 20, "happy", 0.3); mix.boing(T + 14.6, 0.7); mix.add(T + 14.6, S.whistle_slide(300, 1200, 0.4, 0.12))
    mix.add(T + 16.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 10, "sad", 0.4)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 3.0 + k * 0.6, NOTE[n], 0.6, 0.1, "flute")
@a
def A_meet(mix, T):
    S.toot_sfx(mix, T + 0.4, 0.4); ST.bed(mix, T + 1.2, T + 8.4, "sneaky", 0.45)
    S.toot_sfx(mix, T + 4.4, 0.4); mix.gong(T + 7.0, 0.12)
    mix.add(T + 8.4, S.whistle_slide(400, 1500, 0.8, 0.14)); mix.add(T + 9.2, S.whistle_slide(1500, 500, 0.7, 0.12))
    mix.thud(T + 10.0, 0.8); mix.kick(T + 10.0, 0.6); mix.chime(T + 10.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 10.6, T + 34, "happy", 0.36, 120); S.toot_sfx(mix, T + 12.6, 0.35)
    mix.add(T + 15.4, B.word_wow(), 0.8, mouth="kid"); mix.add(T + 20.6, fwoosh(1.4, 0.3, 30)); mix.add(T + 20.8, B.word_wee(), 0.7, mouth="kid")
    S.toot_sfx(mix, T + 31.0, 0.3, 4)
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 11.6, "happy", 0.34, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(3): mix.pop(T + 4.4 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 6.6 + k, 880, 0.25, 0.15, "toy")
    mix.chime(T + 9.8, (1046.5, 1318.5, 1568.0), 0.12)
    for k in range(3):
        st = T + 12.6 + k * 1.7; mix.add(st - 0.6, S.whistle_slide(300, 500, 0.5, 0.06)); mix.add(st, fwoosh(1.0, 0.45, 40 + k))
        mix.tone(st + 0.2, NOTE[["C5", "E5", "G5"][k]], 0.4, 0.15, "glock")
    mix.chime(T + 17.8, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + 18.0, B.word_yay(), 1.0, mouth="kid")
    ST.bed(mix, T + 17.8, T + 22, "party", 0.35)
@a
def A_bounce(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.36, 120)
    for k in range(10): mix.boing(T + 2.0 + k * 0.8, 0.3); mix.tone(T + 2.0 + k * 0.8, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.2, 0.1, "glock")
    S.toot_sfx(mix, T + 12.2, 0.35); mix.thud(T + 13.6, 0.7); mix.boing(T + 13.65, 0.8); mix.add(T + 13.7, S.whistle_slide(400, 1800, 0.8, 0.14))
    mix.add(T + 14.6, B.word_wee(), 0.8, mouth="kid"); mix.add(T + 18.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["ellie", "ellie", "all", "all"] * 2, chords=("F", "C", "G", "C"), style="bouncy")
    for L in L2:
        if L["li"] in (0, 4): S.toot_sfx(mix, L["t0"] + 0.02, 0.22)
        if L["li"] in (2, 6):
            for k in range(3): mix.boing(L["t0"] + k * 2 * 60 / BPM2, 0.25)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 6.6, "happy", 0.34, 124)
    for k in range(6): mix.boing(T + 0.4 + k * 1.0, 0.2)
    mix.add(T + 6.6, fwoosh(2.6, 0.5, 50)); mix.add(T + 6.6, S.whistle_slide(200, 600, 2.6, 0.1)); mix.riser(T + 7.4, 2.4, 0.12)
    mix.boing(T + 8.6, 0.4); mix.boing(T + 9.3, 0.5)
    mix.thud(T + TW_LAUNCH, 0.7); mix.boing(T + TW_LAUNCH + 0.02, 1.0); mix.add(T + TW_LAUNCH + 0.05, S.whistle_slide(400, 2200, 1.0, 0.2))
    mix.add(T + TW_LAUNCH + 0.1, whoa(8), 1.0, mouth="papa")
    mix.add(T + 11.3, S.whistle_slide(2000, 600, 0.9, 0.14)); mix.thud(T + 12.3, 0.5); mix.boing(T + 12.35, 0.4)
    mix.gong(T + 12.8, 0.15); ST.bed(mix, T + 12.8, T + 18, "chase", 0.4); mix.add(T + 13.0, S.whistle_slide(500, 900, 2.0, 0.06))
    S.toot_sfx(mix, T + 16.6, 0.3)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 46, "chase", 0.42)
    for k in range(int(46 / 0.6)): mix.thud(T + k * 0.3, 0.05)
    for st in (6.4, 7.4, 9.6, 10.8): tweet(mix, T + st)
    mix.thud(T + 17.0, 0.5); mix.boing(T + 17.05, 0.7); mix.add(T + 17.1, S.whoosh(0.6, 0.3, seed=60))
    mix.add(T + 21.0, achoo(7), 1.0, mouth="papa"); mix.add(T + 21.2, S.whistle_slide(500, 1500, 1.2, 0.12))
    mix.add(T + 25.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + 29.0, S.whoosh(0.8, 0.3, seed=61)); mix.gong(T + 34.4, 0.12); mix.add(T + 35.8, B.word_wow(), 0.8, mouth="kid")
    mix.add(T + 38.0, B.word_wee(), 0.6, mouth="papa"); S.toot_sfx(mix, T + 40.6, 0.3); mix.riser(T + 42.0, 3.5, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + 7.0, "chase", 0.38); mix.add(T + 0.3, S.whistle_slide(500, 800, 2.0, 0.06))
    S.toot_sfx(mix, T + 3.2, 0.35); mix.pop(T + 3.7, 0.5)
    for k in range(4): mix.thud(T + 4.2 + k * 0.7, 0.3); mix.add(T + 4.2 + k * 0.7, S.whistle_slide(600, 400, 0.3, 0.06))
    mix.thud(T + 7.0, 0.8); mix.kick(T + 7.0, 0.5)
    mix.pop(T + 7.8, 0.4); mix.add(T + 7.9, pfft(2.2, 0.4, 70))
    mix.boing(T + 10.4, 0.5); mix.boing(T + 10.9, 0.35); mix.chime(T + 11.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); ST.bed(mix, T + 11.0, T + 26, "happy", 0.36, 126)
    S.toot_sfx(mix, T + 17.6, 0.3); mix.pop(T + 19.4, 0.5); mix.chime(T + 19.6, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    for L in L3:
        if L["li"] in (2, 6):
            for k in range(2): mix.boing(L["t0"] + k * 60 / BPM3, 0.35)
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.toot_sfx(mix, e + 3.0, 0.3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.toot_sfx(mix, T + 9.0, 0.3)

MOUTH = {}

# ---------------- the bouncy castle ----------------
CW, CH = 900, 660
def _castle_layers():
    Kx = 2
    back = Image.new("RGBA", (CW * Kx, CH * Kx), (0, 0, 0, 0)); front = Image.new("RGBA", (CW * Kx, CH * Kx), (0, 0, 0, 0))
    def RR(d, b, r, **kw):
        if "width" in kw: kw["width"] *= Kx
        d.rounded_rectangle([v * Kx for v in b], radius=r * Kx, **kw)
    def E(d, b, **kw):
        if "width" in kw: kw["width"] *= Kx
        d.ellipse([v * Kx for v in b], **kw)
    d = ImageDraw.Draw(back)
    for x in (170, 730):        # back towers
        RR(d, (x - 55, 110, x + 55, 540), 40, fill=CBLU, outline=OUTL, width=6)
        for y in (220, 330, 440): RR(d, (x - 52, y, x + 52, y + 24), 10, fill=CYEL)
        d.line([(x * Kx, 55 * Kx), (x * Kx, 14 * Kx)], fill=OUTL, width=5 * Kx)
        d.polygon([(x * Kx, 14 * Kx), (x * Kx + 46 * Kx, 24 * Kx), (x * Kx, 36 * Kx)], fill=CGRN, outline=OUTL)
        E(d, (x - 55, 55, x + 55, 165), fill=CRED, outline=OUTL, width=6); E(d, (x - 30, 75, x - 6, 105), fill=(255, 190, 190))
    RR(d, (205, 170, 695, 545), 30, fill=CRED, outline=OUTL, width=6)
    for k, x in enumerate(range(205, 695, 49)):
        if k % 2: d.rectangle([(x + 3) * Kx, 176 * Kx, (x + 49) * Kx, 540 * Kx], fill=CYEL)
    RR(d, (205, 170, 695, 545), 30, outline=OUTL, width=6)
    for k, x in enumerate(range(230, 690, 52)):
        E(d, (x - 30, 140, x + 30, 200), fill=[CBLU, CGRN][k % 2], outline=OUTL, width=5)
    RR(d, (320, 235, 580, 325), 30, fill=(255, 255, 255), outline=OUTL, width=6)
    f = B.font(64 * Kx); d.text((450 * Kx, 282 * Kx), "BOUNCE!", font=f, fill=CRED, anchor="mm", stroke_width=3 * Kx, stroke_fill=OUTL)
    RR(d, (50, 515, 850, 660), 50, fill=CBLU, outline=OUTL, width=6)
    RR(d, (75, 522, 825, 575), 26, fill=CLB)
    d = ImageDraw.Draw(front)
    RR(d, (40, 590, 860, 660), 34, fill=CGRN, outline=OUTL, width=6)
    d.line([(90 * Kx, 606 * Kx), (810 * Kx, 606 * Kx)], fill=(170, 240, 180), width=7 * Kx)
    for x in (95, 805):         # front towers
        RR(d, (x - 62, 235, x + 62, 660), 44, fill=CYEL, outline=OUTL, width=6)
        for y in (330, 450, 560): RR(d, (x - 59, y, x + 59, y + 28), 12, fill=CRED)
        d.line([((x - 30) * Kx, 260 * Kx), ((x - 30) * Kx, 620 * Kx)], fill=(255, 240, 180), width=8 * Kx)
        E(d, (x - 66, 160, x + 66, 292), fill=CBLU, outline=OUTL, width=6); E(d, (x - 36, 182, x - 8, 216), fill=(200, 230, 255))
    return back.resize((CW, CH), Image.LANCZOS), front.resize((CW, CH), Image.LANCZOS)
CBACK, CFRONT = _castle_layers()

def c_scale(k, sq=0.0):
    if k >= 1: sx = sy = k
    else: sy = max(0.075, k); sx = 0.92 + 0.08 * k
    return sx * (1 + 0.5 * sq) * SC0, sy * (1 - sq) * SC0

def c_pt(c, lx, ly):
    """castle layer point -> screen."""
    sx, sy = c_scale(c["k"], c.get("sq", 0.0))
    return c["x"] + (lx - CW / 2) * sx, c["base"] - c.get("lift", 0.0) - (CH - ly) * sy

def floor_y(c): return c_pt(c, 450, 548)[1]

def draw_castle(img, c, part):
    sx, sy = c_scale(c["k"], c.get("sq", 0.0)); w, h = max(2, int(CW * sx)), max(2, int(CH * sy))
    L = (CBACK if part == "back" else CFRONT).resize((w, h), Image.BILINEAR)
    rot = c.get("rot", 0.0); cx, cy = c["x"], c["base"] - c.get("lift", 0.0) - h / 2
    if abs(rot) > 0.5: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)
    if part == "back" and c["k"] < 0.4:      # crumpled vinyl bumps
        d = ImageDraw.Draw(img); f = 1 - c["k"] / 0.4; rnd = random.Random(4)
        for j in range(9):
            bx = c["x"] + (j - 4) * w / 10 + rnd.uniform(-20, 20); bh = (22 + rnd.uniform(0, 26)) * f + 6; bw = 70 + rnd.uniform(0, 40)
            by = c["base"] - c.get("lift", 0.0) - h * 0.6 + c.get("lump", {}).get(j, 0.0)
            d.ellipse([bx - bw / 2, by - bh, bx + bw / 2, by + bh * 0.4], fill=[CRED, CYEL, CBLU, CGRN][j % 4], outline=OUTL, width=4)
        lx = c.get("lumpx")
        if lx is not None:   # something moving UNDER the vinyl
            ly = c["base"] - h - 10; d.ellipse([lx - 70, ly - 80, lx + 70, ly + 30], fill=CYEL, outline=OUTL, width=5)
            d.arc([lx - 40, ly - 60, lx + 20, ly - 10], 200, 300, fill=(255, 245, 200), width=6)
    if part == "back" and c["k"] < 1.05 and c.get("valve", True) and not c.get("lift"):
        d = ImageDraw.Draw(img); vx, vy = c["x"] - w / 2 + 22, c["base"] - min(h * 0.45, 60)
        d.rounded_rectangle([vx - 34, vy - 16, vx + 6, vy + 16], radius=8, fill=CRED, outline=OUTL, width=4)

def rope(d, c, t, L=300):
    x0, y0 = c_pt(c, 450, 655); pts = []
    for k in range(12):
        q = k / 11; pts.append((x0 + 26 * math.sin(t * 3 + q * 4) * q, y0 + L * q))
    d.line(pts, fill=OUTL, width=12, joint="curve"); d.line(pts, fill=(235, 200, 140), width=6, joint="curve")
    return pts[-1]

# ---------------- props ----------------
def box(d, x, base, s=1.0, lid=0.0):
    w, h = 300 * s, 210 * s
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=(215, 165, 105), outline=OUTL, width=6)
    d.line([(x, base - h), (x, base - h + 50 * s)], fill=(180, 130, 80), width=10)
    for sx in (-1, 1):
        a = math.radians(30 + 110 * lid) * sx
        fx = x + sx * w / 2 * 0.0 + sx * (w / 2) * math.cos(a) * 0.0
        tip = (x + sx * w / 2 * math.cos(math.radians(110 * lid)), base - h - w / 2 * math.sin(math.radians(110 * lid)) * 0.7)
        d.polygon([(x, base - h), (x + sx * w / 2, base - h), tip if lid > 0.02 else (x + sx * w / 2, base - h)], fill=(225, 178, 120), outline=OUTL)
    d.rounded_rectangle([x - 110 * s, base - 150 * s, x + 110 * s, base - 30 * s], radius=int(14 * s), fill=(255, 255, 255), outline=OUTL, width=4)
    for k, col in enumerate((CRED, CYEL, CBLU)): d.rectangle([x - 70 * s + k * 50 * s, base - 130 * s, x - 34 * s + k * 50 * s, base - 80 * s], fill=col, outline=OUTL, width=3)
    d.text((x, base - 55 * s), "BOUNCY CASTLE", font=B.font(26 * s), fill=OUTL, anchor="mm")

def pump(d, x, base, press=0.0, s=1.0, col=RED):
    d.rectangle([x - 60 * s, base - 14 * s, x + 60 * s, base], fill=(120, 120, 130), outline=OUTL, width=4)
    d.rounded_rectangle([x - 22 * s, base - 170 * s, x + 22 * s, base - 12 * s], radius=int(10 * s), fill=col, outline=OUTL, width=5)
    hy = base - 170 * s - 70 * s * (1 - press)
    d.line([(x, hy), (x, base - 170 * s)], fill=(150, 150, 160), width=int(10 * s))
    d.rounded_rectangle([x - 70 * s, hy - 14 * s, x + 70 * s, hy + 10 * s], radius=int(10 * s), fill=OUTL)

def hose(d, p0, p1, sag=60, col=(60, 60, 70)):
    pts = [(p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q + sag * math.sin(q * math.pi)) for q in [k / 12 for k in range(13)]]
    d.line(pts, fill=OUTL, width=14, joint="curve"); d.line(pts, fill=col, width=8, joint="curve")

def fan(d, x, base, t, on=1.0, s=1.0, face=1):
    d.rectangle([x - 70 * s, base - 16 * s, x + 70 * s, base], fill=(90, 100, 120), outline=OUTL, width=4)
    d.rectangle([x - 10 * s, base - 160 * s, x + 10 * s, base - 14 * s], fill=(120, 130, 150), outline=OUTL, width=4)
    cy = base - 240 * s; r = 115 * s; sx = 0.55 + 0.45 * abs(face)
    d.ellipse([x - r * sx, cy - r, x + r * sx, cy + r], fill=(220, 235, 250), outline=OUTL, width=7)
    for k in range(3):
        a = t * 30 * on + k * 2.094
        tip = (x + 0.85 * r * sx * math.cos(a), cy + 0.85 * r * math.sin(a)); a2 = a + 0.6
        tip2 = (x + 0.85 * r * sx * math.cos(a2), cy + 0.85 * r * math.sin(a2))
        d.polygon([(x, cy), tip, tip2], fill=(80, 160, 240), outline=OUTL)
    d.ellipse([x - 20 * s, cy - 20 * s, x + 20 * s, cy + 20 * s], fill=RED, outline=OUTL, width=4)
    for k in range(6): d.line([(x - r * sx, cy - r + k * r / 3), (x + r * sx, cy - r + k * r / 3)], fill=(150, 160, 180), width=2)

def beach_ball(d, x, y, r, rot=0.0):
    cols = [CRED, (255, 255, 255), CBLU, (255, 255, 255), CYEL, (255, 255, 255)]
    d.ellipse([x - r - 4, y - r - 4, x + r + 4, y + r + 4], fill=OUTL)
    for k in range(6):
        a0 = math.degrees(rot) + k * 60; d.pieslice([x - r, y - r, x + r, y + r], a0, a0 + 60, fill=cols[k])
    d.ellipse([x - r * 0.18, y - r * 0.18, x + r * 0.18, y + r * 0.18], fill=(255, 255, 255), outline=OUTL, width=3)
    d.ellipse([x - r * 0.6, y - r * 0.75, x - r * 0.2, y - r * 0.45], fill=(255, 255, 255))

def bird(d, x, y, s=1.0, t=0.0, col=(90, 170, 240)):
    fl = math.sin(t * 18)
    d.ellipse([x - 30 * s, y - 22 * s, x + 30 * s, y + 22 * s], fill=col, outline=OUTL, width=4)
    d.ellipse([x + 14 * s, y - 40 * s, x + 50 * s, y - 4 * s], fill=col, outline=OUTL, width=4)
    d.ellipse([x + 30 * s, y - 30 * s, x + 40 * s, y - 20 * s], fill=OUTL)
    d.polygon([(x + 48 * s, y - 24 * s), (x + 66 * s, y - 18 * s), (x + 48 * s, y - 12 * s)], fill=ORANGE, outline=OUTL)
    d.polygon([(x - 14 * s, y - 6 * s), (x + 10 * s, y - 6 * s), (x - 6 * s, y - 6 * s - 34 * s * fl)], fill=(150, 210, 255), outline=OUTL)

def balloon(d, x, y, r, col, t=0.0, string=90):
    d.line([(x, y + r), (x + 10 * math.sin(t * 2), y + r + string)], fill=OUTL, width=3)
    d.ellipse([x - r * 0.85, y - r, x + r * 0.85, y + r], fill=col, outline=OUTL, width=5)
    d.ellipse([x - r * 0.45, y - r * 0.7, x - r * 0.15, y - r * 0.3], fill=(255, 255, 255))

def puffy_papa(img, x, y, k, t=0.0, rot=0.0, **kw):
    """Papa blown up like a BALLOON (k 0..1): wider and rounder, centre at (x, y)."""
    L = B.char_layer("papa", PS, puff=True, **kw)
    L = L.resize((int(L.width * (1 + 0.75 * k)), int(L.height * (1 + 0.12 * k))), Image.BILINEAR)
    if abs(rot) > 0.5: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)

def flat_papa(img, x, feet, k, **kw):
    """Papa squashed flat like a pancake (k 0..1)."""
    L = B.char_layer("papa", PS, **kw)
    L = L.resize((int(L.width * (1 + 0.5 * k)), max(4, int(L.height * (1 - 0.82 * k)))), Image.BILINEAR)
    img.paste(L, (int(x - L.width / 2), int(feet - L.height)), L)

def wind(d, x, y, dirx, t, n=5, L=240, spread=60):
    for k in range(n):
        ph = (t * 2.4 + k / n) % 1; xx = x + dirx * L * ph; yy = y + (k - n / 2) * spread / n * 2 + 10 * math.sin(t * 6 + k)
        a = 1 - ph; w = 70 * a + 20
        d.arc([xx - w, yy - 18, xx + w, yy + 18], 200 if dirx > 0 else -20, 340 if dirx > 0 else 160, fill=(255, 255, 255), width=8)

# ---------------- backgrounds ----------------
FENCE_TOP = 560
def fence(d, x0, x1):
    for x in range(250, W, 70):
        if x + 60 < x0 or x > x1: continue
        d.polygon([(x, FENCE_TOP), (x + 30, FENCE_TOP - 25), (x + 60, FENCE_TOP), (x + 60, 690), (x, 690)], fill=(250, 248, 240), outline=OUTL)
    lo, hi = max(250, x0 - 10), min(W, x1 + 10)
    if hi > lo:
        d.rectangle([lo, 590, hi, 604], fill=(225, 220, 210), outline=OUTL, width=3); d.rectangle([lo, 650, hi, 664], fill=(225, 220, 210), outline=OUTL, width=3)

def make_yard():
    img = B.gradient(W, H, (110, 190, 255), (215, 238, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    for (cx, r, col) in [(800, 520, (150, 205, 120)), (1550, 460, (140, 200, 115))]:
        d.ellipse([cx - r * 1.6, 600 - r * 0.42, cx + r * 1.6, 600 + r * 0.42], fill=col, outline=OUTL, width=5)
    # big tree (right, behind the castle)
    x = 1790
    d.polygon([(x - 45, 700), (x - 32, 400), (x + 32, 400), (x + 50, 700)], fill=(150, 100, 60), outline=OUTL)
    parts = [(-130, -30, 150), (100, -60, 170), (0, -170, 180), (-40, 40, 140)]
    for (dx, dy, r) in parts: d.ellipse([x + dx - r - 6, 330 + dy - r - 6, x + dx + r + 6, 330 + dy + r + 6], fill=OUTL)
    for (dx, dy, r), col in zip(parts, [(80, 170, 70), (70, 160, 65), (95, 185, 80), (85, 175, 75)]):
        d.ellipse([x + dx - r, 330 + dy - r, x + dx + r, 330 + dy + r], fill=col)
    fence(d, 0, W)
    # bunting across the fence
    pts = [(250 + k * 60, 540 + 18 * math.sin(k * 0.52)) for k in range(29)]
    d.line(pts, fill=OUTL, width=4)
    for k in range(28):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        d.polygon([(x0 + 4, y0), (x1 - 4, y1), ((x0 + x1) / 2, (y0 + y1) / 2 + 46)], fill=[CRED, CYEL, CBLU, CGRN, PURP][k % 5], outline=OUTL)
    d.rectangle([0, 690, W, H], fill=(115, 195, 95)); d.line([(0, 690), (W, 690)], fill=OUTL, width=5)
    # house wall (left): blue siding, white trim, red door, window
    d.rectangle([-10, 260, 250, FL + 10], fill=(170, 205, 235), outline=OUTL, width=6)
    for y in range(280, FL, 34): d.line([(0, y), (250, y)], fill=(145, 182, 215), width=3)
    d.polygon([(-10, 260), (290, 260), (250, 210), (-10, 210)], fill=(110, 110, 130), outline=OUTL)
    d.rounded_rectangle([40, 560, 200, FL + 5], radius=10, fill=(215, 60, 60), outline=OUTL, width=6)
    d.ellipse([170, 740, 186, 756], fill=(255, 215, 60), outline=OUTL, width=3)
    d.rectangle([60, 320, 190, 450], fill=(190, 230, 255), outline=OUTL, width=6); d.line([(125, 320), (125, 450)], fill=(255, 255, 255), width=6); d.line([(60, 385), (190, 385)], fill=(255, 255, 255), width=6)
    K.flowers(d, W, 720, 1060, seed=14, n=20)
    K.grass(d, W, 1060, 0.0, (95, 175, 75), n=90)
    return img
YARD = make_yard()

def yard_bg(t):
    img = YARD.copy(); d = ImageDraw.Draw(img)
    K.sun(d, 1580, 120, 70, t)
    for k, (x0, y, s) in enumerate([(700, 120, 0.7), (1200, 210, 0.55), (300, 90, 0.5)]):
        x = (x0 + t * (8 + 5 * k)) % 2400 - 250; K.cloud(d, x, y, s)
    for k, (bx, col) in enumerate([(300, CRED), (360, CYEL), (330, CBLU)]):     # balloons tied to the fence
        balloon(d, bx + 8 * math.sin(t * 1.3 + k), 440 + 10 * math.sin(t * 1.7 + k), 36, col, t + k, 100)
    return img

def house(d, x, base, w, h, wall, roof, seed=0):
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=wall, outline=OUTL, width=6)
    d.polygon([(x - w / 2 - 30, base - h), (x + w / 2 + 30, base - h), (x, base - h - h * 0.55)], fill=roof, outline=OUTL)
    d.rounded_rectangle([x - 40, base - 150, x + 40, base], radius=8, fill=(150, 90, 60), outline=OUTL, width=5)
    for sx in (-1, 1):
        wx = x + sx * w * 0.3; d.rectangle([wx - 45, base - h + 50, wx + 45, base - h + 140], fill=(190, 230, 255), outline=OUTL, width=5)
        d.line([(wx, base - h + 50), (wx, base - h + 140)], fill=(255, 255, 255), width=5)

def make_tile(i):
    img = B.gradient(W, H, (100, 180, 255), (210, 236, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    rnd = random.Random(i * 7 + 1)
    d.rectangle([0, 760, W, H], fill=(115, 195, 95)); d.line([(0, 760), (W, 760)], fill=OUTL, width=5)
    walls = [(255, 230, 190), (200, 230, 255), (255, 210, 220), (220, 245, 210), (250, 250, 235)]
    roofs = [(200, 80, 70), (90, 100, 140), (120, 160, 90), (160, 90, 160), (220, 140, 60)]
    for j in range(2):
        x = 480 + j * 960 + rnd.uniform(-80, 80)
        if (i + j) % 3 == 2:     # a big tree instead of a house
            d.polygon([(x - 40, 770), (x - 28, 430), (x + 28, 430), (x + 44, 770)], fill=(150, 100, 60), outline=OUTL)
            for (dx, dy, r) in [(-110, -10, 130), (90, -40, 150), (0, -150, 160)]:
                d.ellipse([x + dx - r - 6, 400 + dy - r - 6, x + dx + r + 6, 400 + dy + r + 6], fill=OUTL)
            for (dx, dy, r), col in zip([(-110, -10, 130), (90, -40, 150), (0, -150, 160)], [(80, 170, 70), (70, 160, 65), (95, 185, 80)]):
                d.ellipse([x + dx - r, 400 + dy - r, x + dx + r, 400 + dy + r], fill=col)
        else:
            house(d, x, 770, rnd.uniform(380, 460), rnd.uniform(260, 320), walls[(i + j) % 5], roofs[(i * 2 + j) % 5])
    for x in range(0, W, 60):        # low picket fence
        d.polygon([(x + 6, 800), (x + 26, 782), (x + 46, 800), (x + 46, 870), (x + 6, 870)], fill=(250, 248, 240), outline=OUTL)
    d.rectangle([0, 890, W, H], fill=(215, 210, 200)); d.line([(0, 890), (W, 890)], fill=OUTL, width=5)
    for x in range(0, W, 240): d.line([(x, 890), (x - 40, H)], fill=(185, 180, 170), width=4)
    x = 960 + 300 * ((i % 2) * 2 - 1)    # street lamp
    d.rectangle([x - 8, 520, x + 8, 892], fill=(80, 90, 110), outline=OUTL, width=3); d.ellipse([x - 30, 480, x + 30, 540], fill=(255, 240, 170), outline=OUTL, width=5)
    return img
_TILES = {}
def tile(i):
    i = i % 6
    if i not in _TILES: _TILES[i] = make_tile(i)
    return _TILES[i]
def strip_bg(scroll, t):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    d = ImageDraw.Draw(img)
    for k, (x0, y, s) in enumerate([(300, 120, 0.8), (1100, 200, 0.6), (1700, 90, 0.7)]):
        x = (x0 - scroll * 0.3) % 2400 - 250; K.cloud(d, x, y, s)
    return img

# ---------------- scene defaults ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, ellie=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(-10, 4))
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 900 + 30 * math.sin(t * 0.9), 270 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if ellie: sc.actor("ellie", "ellie", 1000, FL, ES, z=2, mirror=True, arm=30 + 10 * br, arm_l=-30, look=(-10, 4))

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def flat_castle(sc, **kw): sc.castle = dict(k=0.075, x=CSX, base=FL); sc.castle.update(kw)
def bouncer(sc, name, x, ph, amp, c, z=0, **kw):
    """put actor `name` inside the castle bouncing (ph = bounce phase in radians)."""
    a_ = sc.A[name]; fy = floor_y(c); a_.update(x=x, feet=fy - abs(math.sin(ph)) * amp, inside=True, noshadow=True, z=z, **kw)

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
    lid = 0.0 if u < 14.6 else ease(clamp((u - 14.6) / 0.3))
    sc.back.append(lambda img, d: box(d, 1300, FL, 1.0, lid))
    if 0.8 < u < 4.4: sc.A["kid"].update(arm=160, arm_l=-160, look=(0, -24), feet=hop(u, 7, 50), laugh=u > 2.4)
    if 4.4 < u < 8.4:
        sc.A["papa"].update(arm=130, look=(30, 0)); sc.over.append(lambda img, d: S.arrow(d, 960, 640, 1120, 760, RED, 26))
    if 8.6 < u < 11.0: sc.A["star"].update(x=900 + 200 * math.sin(u * 2), rot=u)
    if 11.2 < u < 14.0:
        sc.A["papa"].update(x=PX + 380 * ease(clamp((u - 11.2) / 1.0)), mirror=True, arm=100, look=(30, 10))
        if u > 12.2: sc.word("TINY?!", 1300, 560, 110, RED, u - 12.2)
    if u >= 14.0:
        sc.A["papa"].update(x=1080, mirror=True, arm=150, arm_l=-150, brows=1, look=(30, -10))
        q = u - 14.0; z = clamp(q / 0.6)
        sc.A["frog"].update(x=540 + (1300 - 540) * z, feet=FL + 5 + (-210) * z - 260 * math.sin(z * math.pi))
        if q > 0.6: sc.A["frog"].update(x=1300, feet=FL - 205 - abs(math.sin(q * 6)) * 60 * (q < 1.6))
        if q > 0.7: sc.word("BOING!", 1300, 520, 90, GREEN, q - 0.7)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 330, "Papa's Bouncy Castle!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc); sc.back.append(lambda img, d: box(d, 1300, FL, 1.0, 1.0)); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    sc.back.append(lambda img, d: box(d, 1300, FL, 1.0, 1.0))
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]
        if li in (2, 6): A_.update(arm=165, arm_l=-165, feet=FL - abs(math.sin(ph * math.pi / 2)) * 110, laugh=True)
        elif li in (1, 5): A_.update(arm=170, arm_l=-60, feet=FL - abs(math.sin(ph * math.pi + base)) * 30, look=(10, -30))
        else: A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, tilt=6 * sw * (1 if nm == "kid" else -1), feet=FL - abs(math.sin(ph * math.pi + base)) * 26)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * (160 if li in (2, 6) else 80))
    sc.A["star"].update(rot=ph * 0.8)
    if li in (2, 6) and L is not None: sc.word("BOING!", 1050 + 200 * (int(ph) % 2), 300, 120, GREEN, (t - L["t0"]) % (2 * b))
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=330))

@v
def V_tour(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]
    P.update(x=PX + 380 * ease(clamp((u - 0.4) / 1.2)), mirror=True, arm=60, look=(30, 10))
    if u < 7.0: sc.back.append(lambda img, d: box(d, 1300, FL, 1.0, 1.0))
    if 2.0 < u < 7.4:      # the striped vinyl keeps coming out of the tiny box
        def ribbon(img, d):
            n = int((min(u, 7.0) - 2.0) / 0.13)
            for j in range(n):
                te = 2.0 + j * 0.13; q = clamp((u - te) / 0.55); lx = 1000 + (j * 23) % 780
                x = 1300 + (lx - 1300) * q; y = FL - 210 - 280 * math.sin(q * math.pi) + (q >= 1) * 0 + (190 * q)
                y = min(y, FL - 20 - 14 * (j % 3)) if q >= 1 else y
                d.rounded_rectangle([x - 48, y - 18, x + 48, y + 18], radius=16, fill=[CRED, CYEL, CBLU, CGRN][j % 4], outline=OUTL, width=4)
        sc.over.append(ribbon)
        P.update(arm=150, arm_l=-150, mouth=0.8, brows=1)
        sc.A["kid"].update(arm=160, arm_l=-160, feet=hop(u, 7, 40), laugh=True)
    if u >= 7.0:
        flat_castle(sc)
        if u < 7.8: sc.over.append(lambda img, d: [d.ellipse([1300 + 220 * math.cos(j) - 90, FL - 120 + 60 * math.sin(j) - 70, 1300 + 220 * math.cos(j) + 90, FL - 120 + 60 * math.sin(j) + 70], fill=(255, 255, 255)) for j in range(6)])
    if 8.4 < u < 10.4: sc.word("FLAT!", 1340, 700, 130, RED, u - 8.6); P.update(brows=1, look=(20, 20), arm=20)
    if u > 10.4: sc.A["kid"].update(arm=165, arm_l=-60)

PLAN = [("1", "pump"), ("2", "blow"), ("3", "fan")]
def plan_icon(d, i, cx, cy, s):
    if i == 0: pump(d, cx, cy + 90 * s, 0.4, 0.75 * s)
    elif i == 1:
        r = 70 * s; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 250, 252), outline=OUTL, width=4)
        for sx in (-1, 1): d.ellipse([cx + sx * 45 * s - 28 * s, cy + 10 * s - 24 * s, cx + sx * 45 * s + 28 * s, cy + 10 * s + 24 * s], fill=(255, 190, 200), outline=OUTL, width=3)
        d.ellipse([cx - 12 * s, cy + 22 * s, cx + 12 * s, cy + 42 * s], fill=(150, 40, 70)); wind(d, cx + 70 * s, cy + 30 * s, 1, 0.3, 3, 80 * s, 40 * s)
    else: fan(d, cx, cy + 120 * s, 0.4, 1.0, 0.5 * s)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc); flat_castle(sc)
    sc.A["papa"].update(x=1000, mirror=False, arm=150, arm_l=-30, look=(-20, -10))
    if 2.0 < u < 9.6: sc.ui.append(lambda img, d: ST.quiz_cards(img, d, W, 300, PLAN, u - 2.0, None, plan_icon, cw=300, ch=280))
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "We need AIR!", u + 0.4, BLUE, y=300))
    if u > 6.4: sc.A["kid"].update(arm=165, arm_l=-165, feet=hop(u), laugh=True)

@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; badge_ui(sc, 1, "TINY PUMP!")
    k = 0.075
    if 4.0 < u < 13.8: k = 0.075 + 0.2 * clamp((u - 4.0) / 8.0)
    elif 13.8 <= u < 15.4: k = 0.275 - 0.2 * ease(clamp((u - 13.8) / 1.4))
    flat_castle(sc, k=k, sq=0.03 * math.sin(u * 9) if 13.8 < u < 15.4 else 0.0)
    px = 860; press = 0.0
    if 4.0 < u < 12.0: press = abs(math.sin((u - 4.0) / 0.8 * math.pi))
    P.update(x=px - 40, mirror=True, arm=170 if press > 0.5 else 140, arm_l=-170 if press > 0.5 else -140, feet=FL - 30 * (1 - press) * (4 < u < 12), look=(20, 20))
    sc.over.append(lambda img, d: (hose(d, (px + 10, FL - 8), VALVE, 20), pump(d, px + 10, FL, press, 1.0)))
    if 1.6 < u < 4.0: P.update(arm=100, look=(30, 10))
    for j in range(10):
        st = 4.0 + j * 0.8
        if st < u < st + 0.8: sc.ui.append(lambda img, d, j=j, st=st: B.big_text(d, (1400, 300), str(j + 1), 170, [RED, BLUE, GREEN, ORANGE, PURP][j % 5], pop(u - st, 0.25)))
    if 3.4 < u < 12.0: sc.A["kid"].update(arm=165, arm_l=-165, feet=hop(u, 4, 30), mouth=0.7 if int((u - 4) / 0.8 * 2) % 2 == 0 else 0.1)
    if 13.8 < u < 15.6: sc.word("PFFFFT!", 1400, 600, 120, RED, u - 13.8)
    if u > 14.6:
        P.update(arm=10, arm_l=-10, look=(0, 20), tilt=-6, feet=FL)
        sc.over.append(lambda img, d: ST.sweat(d, P["x"] + 60, B.head_y(PS, FL) - 140, u))

@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; badge_ui(sc, 2, "BIG BLOW!"); flat_castle(sc)
    if u < 6.6:
        P.update(x=860, mirror=True, look=(30, 20))
        if u > 2.0:
            bl = math.sin(((u - 2.0) % 0.9) / 0.9 * math.pi)
            P.update(puff=bl > 0.3, mouth=0.0 if bl > 0.3 else 0.3, arm=60, arm_l=-60)
            if bl > 0.3: sc.over.append(lambda img, d: wind(d, 930, FL - 380, 1, t, 3, 140, 40))
        return
    # the air goes into PAPA!
    P["hide"] = True
    if u < 14.0:
        k = ease(clamp((u - 6.6) / 3.0)); fy = FL - 420 - 420 * ease(clamp((u - 9.0) / 4.0))
        x = 860 + 80 * math.sin(u * 1.4) * clamp(u - 9.0); rot = 8 * math.sin(u * 2)
        sc.under.append(lambda img, d: puffy_papa(img, x, fy, k, t, rot, mirror=True, arm=150, arm_l=-150, brows=1, look=(0, -10)))
        if u > 9.0: sc.over.append(lambda img, d: ST.whoosh_lines(d, x, fy + 300, 0, 0, 0))
        if 8.8 < u < 13.8:
            sc.A["kid"].update(arm=170, arm_l=-170, look=(30, -30), feet=hop(u, 6, 60), laugh=u > 10)
            sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 90)
        if u > 12.8:    # Froggy super-jumps and pokes the balloon
            q = clamp((u - 12.8) / 1.2); sc.A["frog"].update(x=540 + (x - 120 - 540) * q, feet=FL + 5 - (FL - fy - 60) * math.sin(q * math.pi / 2))
    elif u < 19.0:
        q = (u - 14.0) / 5.0; k = 1 - q * 0.9
        x = 960 + 720 * math.sin(2 * math.pi * q * 1.5); y = 420 + 230 * math.sin(2 * math.pi * q * 3)
        if q > 0.8: z = (q - 0.8) / 0.2; x = x + (1300 - x) * z; y = y + (FL - 200 - y) * z
        dx = math.cos(2 * math.pi * q * 1.5)
        sc.under.append(lambda img, d: puffy_papa(img, x, y, k, t, 30 * math.sin(u * 9), mirror=dx < 0, arm=170, arm_l=-170, mouth=0.9, brows=1))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 200 * (1 if dx > 0 else -1), y, 1 if dx > 0 else -1, 4, 160))
        if u < 15.6: sc.word("PFFFFT!", 1400, 250, 130, RED, u - 14.0)
        sc.A["frog"].update(x=540, feet=FL + 5)
        for nm in ("kid",): sc.A[nm].update(look=(int(30 * dx), -20), arm=165, arm_l=-165, laugh=True)
    else:
        q = u - 19.0
        sc.under.append(lambda img, d: S.lie(img, "papa", PS * 0.95, 1180, FL - 90, mirror=False, laugh=False, mouth=0.4 if q < 2 else 0.0, blink=q > 2.2, arm=170, arm_l=-170))
        sc.over.append(lambda img, d: ST.dizzy(d, 1180, FL - 230, t))
        if q < 1.2: sc.word("FLOP!", 1250, 600, 120, ORANGE, q)
        sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); flat_castle(sc)
    P, Kd = sc.A["papa"], sc.A["kid"]
    for st in (3.4, 9.6):
        if st < u < st + 2.4:
            P.update(puff=True, mouth=0.0, arm=60, arm_l=-60, brows=1); Kd.update(puff=True, mouth=0.0, arm=60, arm_l=-60)
            sc.word("PUFF!", W / 2, 300, 150, PURP, u - st)
    for st in (6.4, 12.0):
        if st < u < st + 1.6:
            sc.word("BLOW!", W / 2, 300, 150, BLUE, u - st)
            sc.over.append(lambda img, d: (wind(d, P["x"] + 120, B.head_y(PS, FL) + 40, 1, t), wind(d, Kd["x"] + 100, B.head_y(KS, FL) + 40, 1, t + 0.3)))
            P.update(mouth=0.4); Kd.update(mouth=0.4)
            sc.A["star"].update(x=1200 + 200 * (u - st), rot=u * 3)
    if u < 3.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Puff your cheeks with Papa!", u, 95))
    if 6.0 < u < 6.4 or 11.6 < u < 12.0: pass

def lump_x(u): return 1000 + 330 * (1 - math.cos((u - 3.0) * 0.9)) if u < 12.6 else None
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]
    if u < 2.4:
        q = clamp((u - 0.8) / 1.0); F.update(x=540 + (1150 - 540) * q, feet=FL + 5 - 240 * math.sin(q * math.pi))
        flat_castle(sc)
    elif u < 13.2:
        F["hide"] = True; flat_castle(sc, lumpx=lump_x(u))
        if 3.0 < u < 12.6: sc.over.append(lambda img, d: [B.big_text(d, (lump_x(u) + 40, FL - 170), "?", 70, GREEN, 1.0 + 0.1 * math.sin(u * 8))])
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, 14), brows=1)
        if 6.0 < u < 12.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Froggy? Can YOU find him?", u - 6.0, 95, size=56))
    else:
        flat_castle(sc); q = u - 13.2
        F.update(x=VALVE[0] - 40 + 0 * q, feet=FL - 30 - 220 * math.sin(clamp(q / 0.7) * math.pi) if q < 0.7 else FL + 5 - abs(math.sin(q * 6)) * 60, rot=-20 * (q < 0.7))
        if q < 1.4: sc.word("RIBBIT!", 1000, 520, 110, GREEN, q)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        sc.A["kid"].update(feet=hop(u))
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "FROGGY'S TURN!", u + 0.3, GREEN, y=330))

@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; badge_ui(sc, 3, "SUPER FAN!")
    on = clamp((u - 4.0) / 0.4) * (1 - clamp((u - 11.0) / 1.0))
    face = 1.0 if u < 7.8 else (1 - 2 * ease(clamp((u - 7.8) / 0.6)))
    fx = 820 if u > 3.0 else 820 - 300 * (1 - ease(clamp((u - 1.0) / 2.0)))
    k = 0.075
    if 4.2 < u < 8.4: k = 0.075 + 0.33 * clamp((u - 4.2) / 3.0) + 0.04 * math.sin(u * 14)
    elif u >= 8.4: k = max(0.075, 0.405 - 0.33 * clamp((u - 8.4) / 1.4))
    flat_castle(sc, k=k)
    sc.under.append(lambda img, d: fan(d, fx, FL, t, on, 0.9, face))
    if 4.2 < u < 8.0: sc.over.append(lambda img, d: wind(d, fx + 100, FL - 220, 1, t, 5, 260, 160))
    if u < 8.4:
        P.update(x=fx - 170 if u > 3.0 else fx - 170, mirror=True, arm=120 if u < 4.2 else 160, arm_l=-60, look=(30, 0), laugh=5.6 < u < 7.6)
    elif u < 11.0:   # blown away into the house
        q = (u - 8.4) / 2.6; x = 650 - 460 * ease(q); fy = FL - 260 * math.sin(q * math.pi) * 0.8
        P.update(x=x, feet=fy, rot=25 + 45 * q, cy=fy - 330, mouth=0.9, brows=1, arm=170, arm_l=-170, mirror=True)
        sc.over.append(lambda img, d: wind(d, fx - 100, FL - 220, -1, t, 5, 300, 160))
    else:
        q = u - 11.0; P.update(x=300, feet=FL, tilt=0, mirror=False, brows=1, arm=20, arm_l=-20, look=(0, -20))
        if q < 1.2: sc.word("BONK!", 260, 300, 120, ORANGE, q); sc.shake = 14 * (1 - q / 1.2)
        if q < 3.0: sc.over.append(lambda img, d: ST.dizzy(d, 300, B.head_y(PS, FL) - 140, t))
        sc.A["kid"].update(x=560, laugh=u > 16, arm=160 if u > 16 else 40, arm_l=-160 if u > 16 else -30, feet=hop(u) if u > 16 else FL)
        sc.A["frog"].update(x=760)
        def messy(img, d):      # spiky messy fur
            hx, hy = 300, B.head_y(PS, FL) - 170
            for j in range(7): a = -2.6 + j * 0.37; d.line([(hx + 90 * math.cos(a), hy + 60 + 90 * math.sin(a)), (hx + 140 * math.cos(a), hy + 60 + 140 * math.sin(a))], fill=OUTL, width=8)
        if q > 1.0: sc.over.append(messy)
    if 8.4 < u < 9.8: sc.word("WHOOSH!", 800, 280, 120, BLUE, u - 8.4)
    if u < 8.4: sc.A["kid"].update(x=BX, arm=165 if u > 5.6 else 40, arm_l=-165 if u > 5.6 else -30)

@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; badge_ui(sc, 4, "STOMP PUMP!"); flat_castle(sc)
    px = 780; press = 0.0
    if 2.0 < u < 8.0: press = abs(math.sin((u - 2.0) / 0.6 * math.pi))
    br = 30 + 280 * ease(clamp((u - 3.0) / 6.0))        # the beach ball grows
    bx = 1180; by = FL - br
    if u < 10.0:
        P.update(x=px, mirror=True, feet=FL - 40 - 60 * (1 - press) * (2 < u < 8), arm=150, arm_l=-150, look=(20, 20))
        sc.under.append(lambda img, d: (hose(d, (px + 70, FL - 10), (bx - br + 10, by + br * 0.6), 30), d.rectangle([px - 70, FL - 40, px + 70, FL], fill=RED, outline=OUTL, width=5)))
        sc.over.append(lambda img, d: beach_ball(d, bx, by, br, 0.0))
        if 8.0 < u < 10.0: P.update(brows=1, mouth=0.9, look=(30, -20), arm=170, arm_l=-170)
        if 5.2 < u < 8.0: sc.A["kid"].update(arm=170, arm_l=-60, brows=1)
    elif u < 12.0:      # the ball rolls over Papa
        q = (u - 10.0) / 2.0; bx2 = 1180 - 1000 * ease(q)
        if bx2 > 850: P.update(x=px, mirror=True, brows=1, mouth=1.0, arm=170, arm_l=-170)
        else: P["hide"] = True; sc.under.append(lambda img, d: flat_papa(img, px, FL, 1.0, mirror=True, mouth=0.6, brows=1))
        sc.over.append(lambda img, d: beach_ball(d, bx2, FL - 310, 310, -q * 6))
        if u > 11.4: sc.word("SQUISH!", 760, 400, 120, ORANGE, u - 11.4)
    else:
        q = u - 12.0
        if q < 2.6: P["hide"] = True; sc.under.append(lambda img, d: flat_papa(img, px, FL, 1.0, mirror=True, mouth=0.6 if 1.0 < q < 2.0 else 0.0, blink=q > 2.0))
        else:
            P.update(x=px, feet=FL - 200 * math.sin(clamp((q - 2.6) / 0.6) * math.pi), arm=165, arm_l=-165, laugh=q > 3.4, mirror=True)
            if q < 3.6: sc.word("BOING!", px, 300, 120, GREEN, q - 2.6)
        if q > 4.0: sc.A["kid"].update(arm=160, arm_l=-160, laugh=True, feet=hop(u))

@v
def V_bonk(sc):
    cast(sc); flat_castle(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u, P["x"], B.head_y(PS, FL) - 170))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); flat_castle(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(0, 14), arm=12, arm_l=-12, tilt=4 if nm == "kid" else -4)
    sc.A["frog"].update(feet=FL + 5); sc.A["star"].update(feet=380 + 10 * math.sin(t))

def ellie_meet(u):
    """(x, feet, behind_fence) during the meet."""
    if u < 3.8: return None
    if u < 8.4:
        k = ease(clamp((u - 3.8) / 0.6)); return (1150, 760 + 200 * (1 - k), True)
    if u < 10.0:
        q = (u - 8.4) / 1.6; return (1150 - 100 * q, 760 + (FL - 760) * q - 520 * math.sin(q * math.pi), q < 0.45)
    return (1050, FL, False)
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc); flat_castle(sc); P = sc.A["papa"]; Kd = sc.A["kid"]
    P.update(x=640); Kd.update(x=280); sc.A["frog"].update(x=470)
    em = ellie_meet(u)
    if em is not None and em[2]:
        ex, ef, _ = em; tr = 1.0 if 4.2 < u < 7.4 else 0.0
        sc.back.append(lambda img, d: (S.ellie(img, ex, ef, ES, t, mirror=True, trunk=tr, flap=0.6 if u > 8.4 else 0.0, arm=150 if u > 8.4 else 30, arm_l=-150 if u > 8.4 else -30), fence(ImageDraw.Draw(img), ex - 260, ex + 260)))
    elif em is not None:
        ex, ef, _ = em; sc.actor("ellie", "ellie", ex, ef, ES, z=2, mirror=True, arm=150, arm_l=-150, look=(-20, 0), flap=1.0 if u < 10.4 else 0.0)
    if u < 10.0:
        for nm in ("kid", "papa"): sc.A[nm].update(brows=1, look=(30, -6))
        if 0.4 < u < 2.4: sc.word("TOOT-TOOT!", 1300, 380, 100, ELC, u - 0.4)
        if 4.4 < u < 6.4: sc.word("TOOT-TOOT!", 1350, 230, 110, ELC, u - 4.4)
        if 2.6 < u < 7.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Who says TOOT-TOOT? Can YOU guess?", u - 2.6, 95, size=54))
        if 7.0 < u < 10.0: sc.word("WHO'S THAT?!", W / 2, 300, 130, RED, u - 7.0)
    else:
        q = u - 10.0; E_ = sc.A["ellie"]
        if q < 0.6: sc.shake = 16 * (1 - q / 0.6); sc.word("THUD!", 1050, 980, 90, ORANGE, q) if q < 0.6 else None
        if 0.8 < q < 4.0: E_.update(trunk=1.0, flap=1.0, arm=150, arm_l=-150)
        if 1.2 < q < 6.2: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "ELLIE", "the elephant with a SUPER trunk!", q - 1.2, ELC))
        if 6.6 < q < 9.6: Kd.update(arm=160, arm_l=-160, feet=hop(u), laugh=True); E_.update(flap=1.0)
        if 10.0 < q < 13.0:     # super trunk demo: blows Little Star into a spin
            E_.update(point=1.0, puff=0.8); sc.A["star"].update(x=900 - 300 * clamp(q - 10.6), feet=270 - 60 * math.sin(q * 3), rot=q * 8)
            sc.over.append(lambda img, d: wind(d, 900, 520, -1, t, 4, 220, 80))
        if 14.0 < q < 17.6:
            P.update(look=(0, 14), arm=12, arm_l=-12); E_.update(look=(-30, 6))
            sc.over.append(lambda img, d: S.arrow(d, 1250, 700, 1340, 880, RED, 22))
        if q > 18.0:
            E_.update(trunk=1.0 if q < 22 else 0.0, arm=150, arm_l=-40, laugh=q > 20)
            for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=q > 20)
        for nm in ("kid", "papa"): sc.A[nm].update(look=(30, 0))

LB = (12.6, 14.3, 16.0)     # u of the three big blows
def lesson_k(u):
    k = 0.075
    for j, st in enumerate(LB):
        if u > st: k = 0.075 + (1 - 0.075) * ((j + ease(clamp((u - st) / 0.7))) / 3)
    return k
EVX = 820
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc, ellie=True); P = sc.A["papa"]; E_ = sc.A["ellie"]
    P.update(x=520); sc.A["kid"].update(x=230); sc.A["frog"].update(x=390)
    E_.update(x=EVX, mirror=False, look=(20, 4))
    k = lesson_k(u); sq = 0.0
    for st in LB:
        if st + 0.7 < u < st + 1.5: sq = 0.06 * math.sin((u - st - 0.7) * 14) * (1 - (u - st - 0.7) / 0.8)
    sc.castle = dict(k=k, x=CSX, base=FL, sq=sq)
    if u < 3.2: sc.ui.append(lambda img, d: S.banner(d, W, "BIG BREATH!", u + 0.3, ELC, y=330))
    def icon(d, i, cx, cy, s):
        if i == 0: pump(d, cx, cy + 90 * s, 0.3, 0.7 * s)
        elif i == 1:
            L = S.ellie_layer(0.3 * s, t, trunk=1.0); sc_img[0].paste(L, (int(cx - L.width / 2), int(cy + 100 * s - L.height)), L)
        else:
            d.line([(cx - 60 * s, cy + 50 * s), (cx + 60 * s, cy - 50 * s)], fill=OUTL, width=6)
            for j in range(8): q = j / 7; d.ellipse([cx - 60 * s + 120 * s * q - 22 * s, cy + 50 * s - 100 * s * q - 12 * s - 10 * s, cx - 60 * s + 120 * s * q + 4 * s, cy + 50 * s - 100 * s * q + 8 * s - 10 * s], fill=(240, 240, 255), outline=OUTL, width=2)
    sc_img = []
    def quiz(img, d):
        sc_img.clear(); sc_img.append(img)
        pick = 1 if u > 9.8 else None
        B.big_text(d, (W / 2, 110), "What blows the MOST air?", 84, RED, pop(u - 3.2, 0.3))
        ST.quiz_cards(img, d, W, 300, [("A", "tiny pump"), ("B", "Ellie's trunk"), ("C", "a feather")], u - 4.0, pick, icon, cw=330, ch=260)
        if 6.6 < u < 9.6: B.big_text(d, (W / 2, 500), str(3 - min(2, int(u - 6.6))), 100, GREEN, pop((u - 6.6) % 1, 0.25))
    if 3.2 < u < 11.6: sc.ui.append(quiz)
    for j, st in enumerate(LB):
        if st - 0.6 < u < st: E_.update(puff=1.0, trunk=0.0, point=1.0, flap=0.3)
        if st < u < st + 0.9:
            E_.update(point=1.0, puff=0.0, mouth=0.0, flap=1.0)
            tx, ty = S.ellie_tip(EVX, FL, ES, 0.0, False, t, point=1.0)
            sc.over.append(lambda img, d, tx=tx, ty=ty: wind(d, tx + 20, ty, 1, t, 5, 200, 80))
            sc.ui.append(lambda img, d, j=j, st=st: B.big_text(d, (1340, 180), str(j + 1), 150, [RED, BLUE, GREEN][j], pop(u - st, 0.25)))
            sc.word("FWOOSH!", 1340, 420, 90, ELC, u - st)
    if 11.6 < u < 12.6: E_.update(point=1.0)
    if u > 17.8:
        if u < 20.0: sc.word("TA-DAA!", CSX, 220, 150, RED, u - 17.8)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, feet=hop(u), laugh=True)
        E_.update(trunk=1.0, flap=1.0, arm=150, arm_l=-150, point=0.0)
        sc.over.append(lambda img, d: K.confetti(d, CSX, 300, u - 17.8, 40, seed=3))

def big_castle(sc, k=1.0, **kw): sc.castle = dict(k=k, x=CSX, base=FL); sc.castle.update(kw)
@v
def V_bounce(sc):
    u, t = sc.u, sc.t; cast(sc, ellie=True); big_castle(sc)
    c = sc.castle; E_ = sc.A["ellie"]
    E_.update(x=560, mirror=False, look=(30, -10), flap=0.5)
    ph = (u - 2.0) / 0.8 * math.pi if u > 2.0 else 0.0
    amp = 160 if 2.0 < u < 10.2 else 30
    if u < 13.6:
        bouncer(sc, "kid", 1140, ph, amp, c, 1, arm=165, arm_l=-165, laugh=True)
        bouncer(sc, "papa", 1420, ph + 0.4, amp * 0.8, c, 0, arm=160, arm_l=-160, laugh=u > 3, mirror=True)
        bouncer(sc, "frog", 1290, ph + 0.8, amp * 1.2, c, 2)
        sc.A["papa"]["feet"] += 0
    for j in range(10):
        st = 2.0 + j * 0.8
        if st < u < st + 0.8: sc.ui.append(lambda img, d, j=j, st=st: B.big_text(d, (W / 2, 160), str(j + 1), 170, [RED, BLUE, GREEN, ORANGE, PURP][j % 5], pop(u - st, 0.25)))
    if 10.2 < u < 12.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 160), "TEN! HOORAY!", 130, RED, pop(u - 10.2, 0.3)))
    if 11.4 < u < 13.6:   # Ellie toots and jumps in
        q = clamp((u - 12.6) / 1.0); E_.update(trunk=1.0 if u < 12.6 else 0.0, x=560 + (1280 - 560) * q, feet=FL + (floor_y(c) - FL) * q - 380 * math.sin(q * math.pi), arm=150, arm_l=-150)
        if q >= 1: E_.update(inside=True, noshadow=True, feet=floor_y(c))
    if u >= 13.6:
        q = u - 13.6; sq = 0.12 * math.exp(-q * 3) * math.cos(q * 12) if q < 2 else 0.0
        c["sq"] = sq; fy = floor_y(c)
        E_.update(x=1280, feet=fy, inside=True, noshadow=True, laugh=True, arm=150, arm_l=-150, flap=1.0)
        up = 520 * math.sin(clamp(q / 1.6) * math.pi)
        for nm, x, z, ex in (("kid", 1060, 1, 1.0), ("papa", 1500, 0, 0.8), ("frog", 1180, 2, 1.2)):
            a_ = sc.A[nm]; a_.update(x=x, feet=fy - up * ex, inside=q > 1.5, noshadow=True, z=z if q > 1.5 else 5)
            if nm != "frog": a_.update(arm=170, arm_l=-170, laugh=True, mouth=0.9 if q < 1.6 else None)
            if a_.get("mouth", 0) is None: a_.pop("mouth", None)
        if q < 1.2: sc.word("SUPER BOING!", W / 2, 200, 130, ELC, q); sc.shake = 12 * (1 - q / 1.2)
    if u < 2.6: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT THE BOUNCES!", u + 0.3, RED, y=330))

@v
def V_song2(sc):
    t = sc.t; cast(sc, ellie=True); big_castle(sc); c = sc.castle
    b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t); li = L["li"] if L is not None else -1
    c["sq"] = 0.03 * abs(math.sin(ph * math.pi / 2))
    bouncer(sc, "kid", 1080, ph * math.pi / 2, 90, c, 1, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True)
    bouncer(sc, "papa", 1560, ph * math.pi / 2 + 0.5, 70, c, 0, arm=150 - 25 * sw, arm_l=-150 - 25 * sw, laugh=True, mirror=True)
    bouncer(sc, "frog", 1200, ph * math.pi / 2 + 1.0, 130, c, 2)
    E_ = sc.A["ellie"]; bouncer(sc, "ellie", 1340, ph * math.pi / 2 + 0.25, 60, c, 1, arm=150 + 20 * sw, arm_l=-150 + 20 * sw, flap=1.0 if li in (5,) else 0.4, mirror=False)
    if li in (0, 4): E_.update(trunk=1.0)
    if li in (1, 5) and L is not None: E_.update(point=0.6 + 0.4 * math.sin(ph * math.pi), puff=0.3)
    if li in (6,): E_.update(arm=170, arm_l=-170)
    if li in (0, 4) and L is not None and t - L["t0"] < 1.6: sc.word("TOOT-TOOT!", 620, 300, 110, ELC, t - L["t0"])
    sc.A["star"].update(x=600 + 80 * math.sin(t), feet=300, rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING WITH ELLIE!", sc.u + 0.5, ELC, y=330))

def twist_k(u): return 1.0 + (KBIG - 1.0) * ease(clamp((u - 6.6) / 2.6)) + 0.03 * math.sin(u * 13) * (6.6 < u < 9.4)
def twist_lift(u): return 0.0 if u < 12.6 else 900 * ease(clamp((u - 12.6) / 5.0)) ** 1.3
def twist_x(u): return CSX + 500 * ease(clamp((u - 13.0) / 5.0))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc, ellie=True); k = twist_k(u)
    sc.castle = dict(k=k, x=twist_x(u), base=FL, lift=twist_lift(u), valve=False); c = sc.castle
    E_ = sc.A["ellie"]; P = sc.A["papa"]
    E_.update(x=EVX - 40, mirror=False, look=(20, -10))
    sc.A["kid"].update(x=260); sc.A["frog"].update(x=440)
    if u < 6.6:
        ph = u * math.pi / 1.0
        bouncer(sc, "papa", 1420, ph, 120, c, 0, arm=160, arm_l=-160, laugh=True, mirror=True)
        bouncer(sc, "frog", 1180, ph + 0.8, 140, c, 2)
        if 3.2 < u < 5.4: E_.update(brows=1, look=(30, -20))
    if 6.0 < u < 9.4:
        E_.update(point=1.0, puff=0.0 if u > 6.6 else 1.0, flap=1.0)
        if u > 6.6:
            tx, ty = S.ellie_tip(E_["x"], FL, ES, 0.0, False, t, point=1.0); sc.over.append(lambda img, d: wind(d, tx + 20, ty, 1, t, 6, 220, 100))
            sc.word("FWOOOOSH!", 1000, 250, 110, ELC, u - 6.6)
    if 6.6 <= u < TW_LAUNCH:
        q = u - 6.6; ph = q * math.pi / 0.7
        bouncer(sc, "papa", 1440, ph, 90 + 60 * q, c, 0, arm=165, arm_l=-165, mouth=0.9, brows=1, mirror=True)
        bouncer(sc, "frog", 1200, ph + 1.0, 100, c, 2)
        for nm in ("kid",): sc.A[nm].update(brows=1, arm=160, arm_l=60, look=(30, -20))
    if u >= TW_LAUNCH:
        q = u - TW_LAUNCH; fy0 = floor_y(c)
        bouncer(sc, "frog", 1200 + (c["x"] - CSX), u * 4, 40, c, 2)
        if q < 0.25: c["sq"] = 0.14 * math.sin(q / 0.25 * math.pi)
        if q < 2.3:     # mega launch: up and out of the picture, then back down INTO the castle
            if q < 1.1: y = fy0 - 1500 * (1 - (1 - q / 1.1) ** 2)
            else: z = (q - 1.1) / 1.2; y = -700 + (fy0 + 700) * z * z
            P.update(x=1440, feet=y, mouth=1.0, brows=1, arm=175, arm_l=-175, mirror=True, inside=q > 2.0, noshadow=True, z=0 if q > 2.0 else 5)
            if q < 1.3 and not sc.hook: sc.word("BOING!", 1440, 300, 150, GREEN, q)
            if q < 0.6: sc.shake = 20 * (1 - q / 0.6)
        else:
            bouncer(sc, "papa", 1440 + (c["x"] - CSX), (q - 2.3) * 6, 40 * math.exp(-(q - 2.3)), c, 0, mirror=True, arm=165, arm_l=-165, mouth=0.9, brows=1)
        if q > 2.8: E_.update(mouth=None); sc.A["kid"].update(look=(30, -30), arm=170, arm_l=-170, brows=1)
        if u > 12.6 and u < 15.4: sc.word("UP, UP, AWAY!", 900, 200, 120, RED, u - 12.6)
        if u > 15.4:     # Barsy hops onto Ellie's back
            z = clamp((u - 15.4) / 0.8); sc.A["kid"].update(x=260 + (E_["x"] - 20 - 260) * ease(z), feet=FL - (170 * z) - 260 * math.sin(z * math.pi), s=0.62 - 0.07 * z, z=3 if z < 0.6 else 1, arm=160, arm_l=-160, laugh=True)
            E_.update(arm=150, arm_l=-150, trunk=1.0)
        if E_.get("mouth") is None: E_.pop("mouth", None)

# --- chase ---
CH_X = 1250            # castle x in the chase
def cloud_x(u): return 2300 - (u - 27.0) * 300
def chase_castle(u):
    x = CH_X + 40 * math.sin(u * 0.8); lift = 330 + 30 * math.sin(u * 1.3); rot = 5 * math.sin(u * 1.1)
    if 17.0 < u < 18.4: lift += 120 * math.sin((u - 17.0) / 1.4 * math.pi)
    if 21.0 < u < 22.6: rot = 360 * ease((u - 21.0) / 1.6)
    if 27.0 < u < 28.6: x += (cloud_x(u) + 180 - x) * ease((u - 27.0) / 1.6)
    if 28.6 <= u < 34.0: x = cloud_x(u) + 180
    if u >= 34.0: x = -400 + (CH_X + 40 * math.sin(u * 0.8) + 400) * ease(clamp((u - 34.0) / 5.0))
    return dict(k=0.8, x=x, base=FL, lift=lift, rot=rot, valve=False)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    c = chase_castle(u); sc.castle = c
    ex = 640; sc.actor("ellie", "ellie", ex, FL, ES, z=2, mirror=False, run=1.0, arm=60, arm_l=-60, flap=0.6, look=(20, -20), trunk=1.0 if 12.2 < u < 14.0 or 40.4 < u < 42.0 else 0.0)
    sc.actor("kid", "kid", ex - 20, FL - 170 - abs(math.sin(u * 8)) * 10, 0.55, z=1, mirror=True, arm=150, arm_l=-150, look=(30, -30), noshadow=True)
    sc.actor("star", "star", ex - 260 + 30 * math.sin(u * 2), 380 + 30 * math.sin(u * 3), 50, z=4, rot=u * 2)
    hidden = 28.6 < u < 34.4
    if not hidden:
        fy = floor_y(c)
        sc.actor("papa", "papa", c["x"] + 60, fy - abs(math.sin(u * 3)) * 12, 0.5, z=1, inside=True, noshadow=True, arm=165, arm_l=-165,
                 mouth=0.9 if u < 4 else None, brows=1, mirror=True, look=(-20, 10))
        sc.actor("frog", "frog", c["x"] - 130, fy - abs(math.sin(u * 4)) * 40, 0.4, z=2, inside=True, noshadow=True)
        if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
    px, py = c["x"] + 60, floor_y(c) - 330
    if 6.0 < u < 13.0:     # birds land on Papa
        for j in range(3):
            q = clamp((u - 6.0 - j * 0.5) / 1.2); bx_ = 2000 + (px - 60 + j * 60 - 2000) * ease(q); by_ = 150 + (py - 20 - j * 20 - 150) * ease(q)
            if u > 11.0: bx_ += (u - 11.0) * 600; by_ -= (u - 11.0) * 300
            sc.over.append(lambda img, d, bx_=bx_, by_=by_, j=j: bird(d, bx_, by_, 0.8, t + j))
        if 6.4 < u < 8.0: sc.word("TWEET!", 1500, 200, 90, BLUE, u - 6.4)
    if 15.0 < u < 19.0:    # a tall tree top
        tx = 2200 - (u - 15.0) * 600
        def treetop(img, d, tx=tx):
            for (dx, dy, r) in [(-120, 0, 160), (100, -30, 180), (0, -150, 170)]:
                d.ellipse([tx + dx - r - 6, 380 + dy - r - 6, tx + dx + r + 6, 380 + dy + r + 6], fill=OUTL)
            for (dx, dy, r), col in zip([(-120, 0, 160), (100, -30, 180), (0, -150, 170)], [(80, 170, 70), (70, 160, 65), (95, 185, 80)]):
                d.ellipse([tx + dx - r, 380 + dy - r, tx + dx + r, 380 + dy + r], fill=col)
            d.rectangle([tx - 40, 500, tx + 40, 900], fill=(150, 100, 60), outline=OUTL, width=5)
        sc.back.append(treetop)
        if 17.0 < u < 18.4: sc.word("BUMP!", 1500, 160, 110, ORANGE, u - 17.0); sc.shake = 8
        if u > 17.0:
            for j in range(8):
                q = u - 17.0; lx = px + 120 * math.cos(j) * q * 2; ly = py - 100 + 100 * math.sin(j * 2) + 120 * q
                sc.over.append(lambda img, d, lx=lx, ly=ly: d.ellipse([lx - 14, ly - 8, lx + 14, ly + 8], fill=(90, 180, 70), outline=OUTL, width=2))
    if 21.0 < u < 22.6: sc.word("ACHOO!", 1300, 150, 130, RED, u - 21.0)
    if 27.0 < u < 36.0:    # a big fluffy cloud
        cx_ = cloud_x(u)
        sc.over_castle2 = lambda img, d: (K.cloud(d, cx_, 330, 2.6), K.cloud(d, cx_ + 360, 380, 2.2))
        if 30.0 < u < 33.6: sc.ui.append(lambda img, d: ST.caption(d, W, "Where is Papa? Can YOU see him?", u - 30.0, 95, size=56))
    if 34.6 < u < 37.0: sc.A["kid"].update(mirror=False, look=(-30, -20), brows=1)
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CASTLE!", u + 0.3, RED, y=330))
    if u > 41.0: sc.ui.append(lambda img, d: ST.caption(d, W, "Back to the backyard!", u - 41.0, 95, size=60))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    c = chase_castle(40.0 + 0.0 * u); c["x"] = CH_X; sc.castle = c
    sc.actor("papa", "papa", c["x"] + 60, floor_y(c), 0.5, z=1, inside=True, noshadow=True, arm=165, arm_l=-165, mirror=True)
    sc.actor("frog", "frog", c["x"] - 130, floor_y(c), 0.4, z=2, inside=True, noshadow=True)
    sc.veil = 0.55
    def icon(d, i, cx, cy, s):
        if i == 0:
            B.put(sc_img[0], "papa", 0.22 * s, cx, cy + 90 * s, arm=165, arm_l=-165)
            d.line([(cx - 40 * s, cy + 100 * s), (cx + 40 * s, cy + 100 * s)], fill=OUTL, width=4)
        elif i == 1:
            L = S.ellie_layer(0.3 * s, t, trunk=1.0); sc_img[0].paste(L, (int(cx - L.width / 2), int(cy + 100 * s - L.height)), L)
        else: fan(d, cx, cy + 120 * s, t, 1.0, 0.5 * s)
    sc_img = []
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "How do we bring it DOWN?", 96, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa jumps"), ("B", "Ellie's trunk"), ("C", "more air")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

KLAND = 1.25
def land_castle(u):
    if u < 3.0: x = 2500 - (2500 - CSX) * ease(u / 3.0); lift = 150 + 20 * math.sin(u * 2)
    elif u < 4.0: x = CSX; lift = 150 + 20 * math.sin(u * 2)
    elif u < 7.0: x = CSX; lift = (150 + 20 * math.sin(4.0 * 2)) * (1 - ease((u - 4.0) / 3.0)); lift += 18 * math.sin(u * 12) * (u < 6.8)
    else: x = CSX; lift = 0.0
    k = KLAND if u < 7.8 else KLAND - (KLAND - 1.0) * ease(clamp((u - 7.8) / 2.4))
    return dict(k=k, x=x, base=FL, lift=lift, valve=u > 7.0)
LEX = 760
@v
def V_land(sc):
    u, t = sc.u, sc.t; cast(sc, ellie=True); c = land_castle(u); sc.castle = c
    E_ = sc.A["ellie"]; Kd = sc.A["kid"]
    ex = LEX if u < 4.0 else LEX - 80 * ease(clamp((u - 4.0) / 3.0))
    E_.update(x=ex, mirror=False, look=(20, -10))
    Kd.update(x=250); sc.A["frog"].update(x=120, hide=True)
    fy = floor_y(c)
    if u < 10.4:
        bouncer(sc, "papa", c["x"] + 160, u * 5, 30, c, 0, arm=165, arm_l=-165, mouth=0.9 if u < 4 else None, brows=u < 10, mirror=True, look=(-20, 10))
        bouncer(sc, "frog", c["x"] - 160, u * 6, 40, c, 2)
        sc.A["frog"]["hide"] = False
    else:
        bouncer(sc, "papa", c["x"] + 160, (u - 10.4) * 5, 60 * math.exp(-(u - 10.4)) + 10, c, 0, arm=160, arm_l=-160, laugh=True, mirror=True)
        bouncer(sc, "frog", c["x"] - 160, u * 6, 60, c, 2); sc.A["frog"]["hide"] = False
    if sc.A["papa"].get("mouth") is None: sc.A["papa"].pop("mouth", None)
    corner = lambda: c_pt(c, 60, 652)
    if u < 3.4:
        sc.over_castle = lambda img, d: rope(d, c if False else dict(c, x=c["x"] - 390 * SC0 * c["k"]), t, 140)
        if u > 2.4: E_.update(trunk=1.0, flap=0.8, arm=150, arm_l=-150)
    elif u < 7.4:
        E_.update(trunk=0.0, arm=150, arm_l=-150, flap=0.6, tilt=-6 if u > 4 else 0, brows=1)
        def r(img, d):
            x0, y0 = corner(); x1, y1 = S.ellie_tip(ex, FL, ES, 0.0, False, t)
            pts = [(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + 30 * math.sin(q * math.pi)) for q in [k / 10 for k in range(11)]]
            d.line(pts, fill=OUTL, width=12, joint="curve"); d.line(pts, fill=(235, 200, 140), width=6, joint="curve")
        sc.over.append(r)
    if 4.4 < u < 7.0:
        for j, st in enumerate((4.4, 5.6)):
            if st < u < st + 1.2: sc.word("PULL!", 560 + 260 * j, 300, 110, RED, u - st)
    if 7.0 < u < 7.6: sc.shake = 12; sc.word("THUD!", CSX, 980, 90, ORANGE, u - 7.0)
    if 7.6 < u < 10.4:
        E_.update(point=1.0, trunk=0.0, tilt=0)
        sc.word("PFFFFT!", 1000, 300, 120, ELC, u - 7.8)
    if 11.0 < u < 13.0: sc.word("JUST RIGHT!", CSX, 220, 130, GREEN, u - 11.0)
    if 12.0 < u < 16.4: sc.ui.append(lambda img, d: ST.caption(d, W, "It's B: Ellie's trunk! Did YOU get it right?", u - 12.0, 95, size=58))
    if u > 11.0:
        Kd.update(arm=160, arm_l=-160, laugh=True, feet=hop(u)); E_.update(laugh=u < 16, arm=150, arm_l=-150, trunk=1.0 if 17.4 < u < 19 else 0.0, flap=1.0, point=0.0)
    if u > 19.0:      # Little Star brings party balloons
        def bal(img, d):
            for j, col in enumerate((CRED, CYEL, CBLU, CGRN, PURP)):
                q = clamp((u - 19.0 - j * 0.2) / 1.2); x = 300 + j * 340; y = -120 + (380 + 40 * math.sin(t * 2 + j) + 120) * ease(q)
                balloon(d, x, y, 50, col, t + j, 120)
        sc.over.append(bal)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, ellie=True); big_castle(sc); c = sc.castle
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    c["sq"] = 0.03 * abs(math.sin(ph * math.pi / 2))
    amp = 150 if li in (2, 6) else 70
    bouncer(sc, "kid", 1080, ph * math.pi / 2, amp, c, 1, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True)
    bouncer(sc, "papa", 1580, ph * math.pi / 2 + 0.5, amp * 0.8, c, 0, arm=150 - 25 * sw, arm_l=-150 - 25 * sw, laugh=True, mirror=True)
    bouncer(sc, "frog", 1200, ph * math.pi / 2 + 1.0, amp * 1.3, c, 2)
    bouncer(sc, "ellie", 1340, ph * math.pi / 2 + 0.25, amp * 0.6, c, 1, arm=150 + 20 * sw, arm_l=-150 + 20 * sw, flap=0.8, trunk=1.0 if li in (1, 5) else 0.0)
    sc.A["star"].update(x=600 + 300 * math.sin(t * 0.8), feet=240, rot=ph)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    def bal(img, d):
        for j, col in enumerate((CRED, CYEL, CBLU, CGRN, PURP)): balloon(d, 300 + j * 340 + 20 * math.sin(t + j), 380 + 40 * math.sin(t * 2 + j), 50, col, t + j, 120)
    sc.back.append(lambda img, d: [balloon(d, 380 + j * 120, 420 + 30 * math.sin(t * 2 + j), 46, col, t + j, 110) for j, col in enumerate((CRED, CYEL, CBLU))])
    if li in (2, 6) and L is not None: sc.word("BOING!", 600, 320, 120, GREEN, (t - L["t0"]) % (2 * b))
    if L is not None: sc.karaoke = L
    if sc.u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BOUNCY PARTY!", sc.u + 0.4, RED, y=330))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, ellie=True); big_castle(sc); c = sc.castle
    sc.A["papa"].update(x=560); sc.A["ellie"].update(x=860, mirror=True, flap=0.6)
    bouncer(sc, "frog", 1300, t * 5, 90, c, 2)
    for nm in ("papa", "kid", "ellie"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ellie will be back! TOOT-TOOT!", 80, ELC, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["ellie"].update(trunk=1.0)

# ---------------- frame ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.bg = "yard"; sc.scroll = 0.0; sc.hook = hook; sc.back = []
    sc.veil = 0.0; sc.castle = None; sc.over_castle = None; sc.over_castle2 = None
    V[beat](sc)
    img = yard_bg(t) if sc.bg == "yard" else strip_bg(sc.scroll, t)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    if sc.castle is not None:
        c = sc.castle
        if sc.bg == "yard":
            sx, sy = c_scale(c["k"]); sh = clamp(1 - c.get("lift", 0.0) / 600, 0.35, 1)
            d.ellipse([c["x"] - CW * sx * 0.5 * sh, FL - 20 * sh, c["x"] + CW * sx * 0.5 * sh, FL + 26 * sh], fill=(80, 150, 70))
        rot = c.get("rot", 0.0)
        tgt = Image.new("RGBA", (W, H), (0, 0, 0, 0)) if abs(rot) > 0.5 else img
        c0 = dict(c, rot=0.0)
        draw_castle(tgt, c0, "back")
        for a in acts:
            if a.get("inside"): tgt = ST.draw_actor(tgt, a, t, MOUTH)
        draw_castle(tgt, c0, "front")
        if sc.over_castle: sc.over_castle(tgt, ImageDraw.Draw(tgt))
        if tgt is not img:
            sx, sy = c_scale(c["k"]); cy = c["base"] - c.get("lift", 0.0) - CH * sy / 2
            R = tgt.rotate(rot, center=(c["x"], cy), resample=Image.BICUBIC); img.paste(R, (0, 0), R)
        d = ImageDraw.Draw(img)
    for a in acts:
        if not a.get("inside") and a["feet"] > FL - 300: ST.shadow(d, a, FL + 4, (90, 160, 75) if sc.bg == "yard" else (170, 165, 155))
    for a in acts:
        if not a.get("inside"): img = ST.draw_actor(img, a, t, MOUTH)
    d = ImageDraw.Draw(img)
    if sc.over_castle2: sc.over_castle2(img, d); d = ImageDraw.Draw(img)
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
        img = S.hook_cam(img, t, 1300, 420, 1.35, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "BOING!", GREEN)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- thumbnails ----------------
def thumb_castle(img, k, x, base, lift=0.0, rot=0.0):
    c = dict(k=k, x=x, base=base, lift=lift, rot=rot, valve=False); draw_castle(img, c, "back"); draw_castle(img, c, "front"); return c

def thumb_a(path):
    """Papa flying HIGH above the giant bouncy castle (BOING!), Ellie trumpeting; 'PAPA FLIES?!'."""
    img = S.burst(W, H, (180, 230, 255), (255, 210, 80), 1250, 380).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 990, W, H], fill=(115, 195, 95)); d.line([(0, 990), (W, 990)], fill=OUTL, width=8)
    thumb_castle(img, 1.15, 1300, 1120)
    d = ImageDraw.Draw(img)
    for k in range(4): d.line([(1250 + 50 * k - 60, 560 + 60 * k), (1250 + 50 * k - 60, 760 + 60 * k)], fill=(255, 255, 255), width=14)
    S.sticker(img, "papa", 0.85, 1260, 640, 14, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(0, -10)); d = ImageDraw.Draw(img)
    S.ellie_sticker(img, 0.62, 330, 1060, 14, trunk=1.0, flap=1.0, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PAPA", "FLIES?!"], 380, 40, [160, 170], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1700, 120, "BOING!", GREEN, 1.2)
    return S.thumb_save(img, path)

def thumb_b(path):
    """Papa blown up like a BALLOON floating, Ellie (new friend) laughing with her trunk up; 'BALLOON PAPA?!'."""
    img = S.burst(W, H, (255, 220, 120), (232, 90, 140), 1150, 480).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 990, W, H], fill=(115, 195, 95)); d.line([(0, 990), (W, 990)], fill=OUTL, width=8)
    from PIL import ImageFilter
    L = B.char_layer("papa", 1.0, puff=True, arm=150, arm_l=-150, brows=1, look=(0, -10))
    L = L.resize((int(L.width * 1.75), int(L.height * 1.12)), Image.LANCZOS)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(29)); W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(1250 - L.width / 2), int(520 - L.height / 2)); img.paste(W2, pos, W2); img.paste(L, pos, L); d = ImageDraw.Draw(img)
    S.ellie_sticker(img, 0.8, 340, 1110, 14, trunk=1.0, flap=1.0, laugh=True, arm=150, arm_l=-150); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BALLOON", "PAPA?!"], 400, 40, [150, 170], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1720, 120, "HELP!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """the bouncy castle FLYING in the sky with Papa on top, Ellie + Barsy chasing; 'FLYING CASTLE!'."""
    img = S.burst(W, H, (170, 225, 255), (90, 160, 240), 1200, 360).convert("RGB"); d = ImageDraw.Draw(img)
    for (x, y, s) in [(300, 700, 1.4), (1700, 820, 1.2)]: K.cloud(d, x, y, s)
    c = thumb_castle(img, 1.0, 1250, 880, 0, -6)
    S.sticker(img, "papa", 0.6, 1250, 300, 12, mouth=1.0, brows=1, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.ellie_sticker(img, 0.6, 330, 1080, 14, trunk=1.0, flap=1.0, arm=150, arm_l=-150, mouth=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLYING", "CASTLE!"], 380, 40, [150, 160], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1700, 120, "WHOA!", RED, 1.2)
    return S.thumb_save(img, path)

# ---- cover D (used) ----
from PIL import ImageFilter
def _stick(img, L, x, feet, outline=14, rot=0.0):
    if abs(rot) > 0.1: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)

def _tsky(c0=(120, 200, 255), c1=(210, 240, 255)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 250, 210), (255, 225, 120), 24, 1250, 300).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([1250 - 1100, 300 - 900, 1250 + 1100, 300 + 900], fill=120)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(160))); return img

def _tground(d, y=980):
    d.rectangle([0, y, W, H], fill=(110, 200, 90)); d.line([(0, y), (W, y)], fill=OUTL, width=8)
    K.flowers(d, W, y + 20, H - 10, seed=5, n=26)

def _tmotion(d, x, y, n=4, L=160, dy=60):
    for k in range(n): d.line([(x - 60 + 34 * k, y + 50 + dy * k), (x - 60 + 34 * k, y + 50 + dy * k + L)], fill=(255, 255, 255), width=14)

def thumb_d(path):
    """(used, 2026-12-14 redo after the user asked for a more fun cover) SUPER BOUNCE: big castle, Papa flying high (tilted), Barsy + Froggy bouncing, Ellie blowing, balloons, confetti."""
    img = _tsky(); d = ImageDraw.Draw(img)
    for (x, y, s) in [(170, 230, 1.1), (900, 140, 0.8), (1780, 520, 0.9)]: K.cloud(d, x, y, s)
    _tground(d)
    thumb_castle(img, 0.98, 1280, 1110); d = ImageDraw.Draw(img)
    for k, (x, y, c) in enumerate([(1790, 330, (232, 52, 52)), (1690, 250, (255, 205, 60)), (1860, 200, (60, 140, 230)), (120, 640, (150, 75, 200))]):
        balloon(d, x, y, 58, c, 0.0, 120)
    K.confetti(d, 1250, 330, 0.9, 70, seed=3, spread=1.6)
    for k in range(3): d.arc([1170 - 30 * k, 590 + 16 * k, 1370 + 30 * k, 640 + 16 * k], 20, 160, fill=(255, 255, 255), width=10)
    _stick(img, B.char_layer("papa", 0.68, mouth=1.0, brows=1, arm=178, arm_l=-178, look=(0, -12)), 1270, 600, 14, rot=-14); d = ImageDraw.Draw(img)
    for (x, y) in ((1060, 230), (1500, 300), (1080, 520)): B.star(d, x, y, 30, (255, 230, 60))
    _stick(img, B.char_layer("kid", 0.55, laugh=True, arm=170, arm_l=-170), 900, 700, 12, rot=12); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 1660, 620, 0.5, 20); d = ImageDraw.Draw(img)
    S.ellie_sticker(img, 0.9, 330, 1150, 16, trunk=1.0, flap=1.0, laugh=True, arm=150, arm_l=-150); d = ImageDraw.Draw(img)
    tx, ty = S.ellie_tip(330, 1150, 0.9, 1.0, False, 0.0)
    for j, n in enumerate("♪♫"): B.big_text(d, (tx + 110 + 120 * j, ty - 30 + 60 * j), n, 100, [(60, 140, 230), (232, 52, 52)][j])
    S.thumb_words(d, ["SUPER", "BOUNCE!"], 400, 30, [150, 175], [(255, 255, 255), (255, 205, 40)])
    B.bubble(d, 1650, 90, "BOING!", (60, 185, 80), 1.25)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_d(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_bouncy_castle", (W, H))
