"""Papa's Ice Skating Mix-Up! (Ollie returns) - 16:9 story cartoon, ~8:05.

Sunny winter day at a town ICE RINK (blue sky, snowy hills + pines, wooden skate hut, white rink boards with a gate,
shiny ice).  Ollie perches on the rink boards.  Papa wants to skate with Barsy, Froggy, Little Star and Ollie.
Tries: 1) wobble wobble -> feet fly up -> slides on his back -> SNOW ANGEL PAPA   2) the little penguin skate-helper zooms
off with Papa stretched out behind it -> FLYING PAPA ("like me!" says Ollie) -> BONK at the boards
3) a big spin that will not stop -> SPINNING PAPA (HOOK) -> dizzy   4) a big jump -> lands on his bottom, slides into the
snowbank -> SNOWBALL PAPA.   Froggy hides in a spare skate boot ("I'm a skate-frog!").
Lesson (Ollie): LITTLE steps like a penguin / BEND your knees / arms out like WINGS / then GLIDE.  Song 2 "Ten Little Glides".
TWIST: Froggy sits in the boot and it slides out the rink gate onto the frozen pond -> CHASE (low branch DUCK, bumpy ice,
a duck family HOP, a bench BONK) -> QUIZ "What is ice made of?" -> Ollie grabs the laces and FLIES Froggy back ->
Little Star's gold medals -> skating train -> reprise party -> outro.
Hook (first 5 s): SPINNING PAPA! -> "How did THIS happen?!" -> "Earlier that day..."."""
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
FX, FS = 470, 0.5
OLX, OS = 1520, 0.41           # Ollie (perched on the boards)
BOARD_T, BOARD_B = 620, 720      # rink boards
PERCH = BOARD_T + 6
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
ICE = (205, 232, 250); ICE2 = (235, 248, 255); SNOW = (240, 245, 255); SNOW2 = (205, 215, 240); WOOD = (190, 130, 75); WOOD2 = (150, 98, 55)
CONE = [(255, 120, 40), (60, 140, 240), (255, 210, 40), (70, 200, 90), (190, 100, 230)]

mel = S.mel
SONG1 = [
    mel("Lace your skates and out we go,", "C5 C5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Glid ~ing on the ice and snow!", "F5 F5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Arms out wide and bend your knees,", "A4 C5 E5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Hoo, hoo, Ol ~lie, skate with me!", "G5 G5 F5 E5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Swish, swish, swish, a ~round we glide,", "C5 C5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Friends to ~geth ~er, side by side!", "F5 F5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Twirl a ~round and spin, spin, spin,", "E5 G5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Skat ~ing day, let's all join in!", "F5 E5 D5 G5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, glid ~ing, nice and slow,", "F5 G5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three and four, a ~way we go!", "D5 E5 F5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, arms out like a bird,", "F5 G5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Glide like Ol ~lie, have you heard?", "D5 E5 F5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, we're do ~ing great,", "A5 A5 G5 F5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, now cel ~e ~brate!", "G5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Lit ~tle steps and bend your knees,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN lit ~tle glides! Wheee, yes please!", "C6 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Skat ~ing with our friend Ol ~lie!", "F5 E5 D5 G5 D5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 120, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("visit", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 22.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 23.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 20.0), ("medals", 16.0), ("train", 15.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
SPIN0, SPIN1, DIZZY_U = 3.6, 9.6, 9.6          # try3: the spin
HOOK_BEAT, HOOK_U = "try3", SPIN0 + 2.2
SPEED = 450.0

DLG = [
    ("open", 1.0, "kid", "Papa, look! Ice skating!"), ("open", 4.6, "papa", "Let's skate like the pros!"), ("open", 8.4, "kid", "Swish, swish!"),
    ("plan", 0.6, "papa", "First, skates on..."), ("plan", 4.4, "kid", "...then we glide!"), ("plan", 8.4, "star", "And SPIN!"),
    ("visit", 0.6, "kid", "Hoo? Who said that?"), ("visit", 3.4, "kid", "It's OLLIE!"), ("visit", 7.0, "ollie", "Hoo-hoo! Can I skate too?"),
    ("visit", 11.0, "papa", "Of course, Ollie!"),
    ("count", 0.6, "ollie", "Count the cones with me!"), ("count", 9.0, "kid", "FIVE cones!"),
    ("try1", 0.6, "papa", "Easy! Watch me!"), ("try1", 3.2, "papa", "Whoa... wobble... WOBBLE!"), ("try1", 8.6, "kid", "Papa fell down!"),
    ("try1", 12.0, "ollie", "A SNOW ANGEL PAPA!"), ("try1", 15.6, "papa", "I meant to do that!"), ("try1", 18.6, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "I'll use the skate helper!"), ("try2", 3.6, "kid", "Papa, it's too small!"), ("try2", 7.4, "papa", "Whoa! It's FAST!"),
    ("try2", 10.6, "ollie", "Papa is flying like ME!"), ("try2", 13.6, "kid", "Papa, look out!"), ("try2", 17.0, "papa", "The boards... ow."),
    ("callresp", 0.6, "ollie", "Can you GLIDE like me?"), ("callresp", 4.6, "ollie", "Now WOBBLE!"), ("callresp", 8.6, "kid", "And FREEZE!"),
    ("froggy", 1.4, "kid", "Where is Froggy?"), ("froggy", 4.8, "papa", "Froggy? Froggy!"), ("froggy", 8.4, "ollie", "That skate is hopping!"),
    ("froggy", 12.0, "frog", "Ribbit! I'm a skate-frog!"), ("froggy", 15.0, "kid", "Froggy was in the boot!"),
    ("try3", 0.6, "papa", "Now a BIG spin!"), ("try3", 2.4, "kid", "Spin, Papa, spin!"), ("try3", 6.4, "kid", "Papa, STOP spinning!"),
    ("try3", 11.0, "papa", "The rink is... spinning..."), ("try3", 14.4, "ollie", "I can spin my head! Not my body!"), ("try3", 18.4, "kid", "Dizzy Papa!"),
    ("try4", 0.6, "papa", "Now a BIG jump!"), ("try4", 4.4, "kid", "Papa, be careful!"), ("try4", 9.8, "kid", "Papa is a SNOWBALL!"),
    ("try4", 12.6, "ollie", "Hoo-hoo! A Papa snowball!"), ("try4", 15.6, "papa", "Brrr! Cold, cold!"),
    ("sad", 1.0, "papa", "Skating is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "ollie", "Skate like a bird!"), ("lesson", 3.6, "ollie", "Little steps, bend your knees..."), ("lesson", 7.4, "ollie", "...arms out like WINGS!"),
    ("lesson", 11.4, "kid", "And hold hands!"), ("lesson", 15.0, "papa", "Little steps!"), ("lesson", 18.6, "ollie", "Let's glide! Hoo-hoo!"),
    ("twist", 0.6, "kid", "Yay! We can glide!"), ("twist", 3.0, "frog", "Ribbit! Boot ride!"), ("twist", 6.0, "kid", "Froggy! The boot!"),
    ("twist", 9.0, "papa", "It's sliding out the gate!"), ("twist", 12.0, "ollie", "To the frozen pond!"), ("twist", 14.4, "ollie", "Follow me! Hoo-hoo!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "ollie", "A low branch! DUCK!"), ("chase", 12.6, "kid", "Papa has a leaf hat!"),
    ("chase", 16.6, "ollie", "Bumpy ice!"), ("chase", 22.6, "papa", "Bumpy... bumpy... BUMPY!"), ("chase", 26.0, "kid", "Ducks! HOP!"),
    ("chase", 32.4, "ollie", "A bench! Look out!"), ("chase", 37.6, "papa", "Ow! Keep going!"), ("chase", 40.4, "ollie", "Almost... too fast!"),
    ("chase", 44.4, "kid", "It's getting away!"),
    ("land", 0.8, "kid", "Go, Ollie, go!"), ("land", 2.4, "ollie", "Got the laces!"), ("land", 6.0, "frog", "Ribbit! I'm FLYING!"),
    ("land", 11.4, "papa", "Hooray for Ollie!"), ("land", 15.6, "kid", "Thank you, Ollie!"),
    ("medals", 0.6, "star", "Gold stars for everyone!"), ("medals", 4.0, "kid", "For me?"), ("medals", 8.4, "star", "You are ALL stars!"),
    ("medals", 12.0, "ollie", "Hoo-hoo-HOORAY!"),
    ("train", 0.6, "papa", "Skating train! Hold hands!"), ("train", 4.6, "kid", "Choo-choo! Swish!"), ("train", 9.4, "ollie", "I'm the caboose!"),
]
DLGT = ST.dialogue_times(TL, DLG)
def _clip(D):   # a bubble ends when another speaker's bubble starts (no overlaps)
    D = [list(x) for x in D]
    for i, a in enumerate(D):
        for b in D[i + 1:]:
            if b[0] < a[1] and a[4] == b[4] and a[2] != b[2]: a[1] = b[0] - 0.05
    return [tuple(x) for x in D]
DLGT = _clip(DLGT)

# ---------------- props ----------------
def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r, x, y], fill=col, outline=OUTL, width=3); d.ellipse([x, y - r, x + r, y], fill=col, outline=OUTL, width=3)
    d.polygon([(x - r + 2, y - r * 0.35), (x + r - 2, y - r * 0.35), (x, y + r * 0.9)], fill=col)

def flake(d, x, y, r, col=(255, 255, 255), w=4):
    for k in range(3):
        a = k * math.pi / 3; d.line([(x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], fill=col, width=w)

def cone(d, x, base, col, s=1.0):
    d.polygon([(x - 40 * s, base), (x + 40 * s, base), (x + 12 * s, base - 90 * s), (x - 12 * s, base - 90 * s)], fill=col, outline=OUTL)
    d.polygon([(x - 28 * s, base - 34 * s), (x + 28 * s, base - 34 * s), (x + 22 * s, base - 54 * s), (x - 22 * s, base - 54 * s)], fill=(255, 255, 255))
    d.rounded_rectangle([x - 52 * s, base - 8 * s, x + 52 * s, base + 6 * s], radius=int(4 * s), fill=col, outline=OUTL, width=3)

def boot(d, x, base, s=1.0, rot=0.0, col=(255, 255, 255), wob=0.0, t=0.0, open_=False):
    """a white figure skate seen from the side, toe pointing right."""
    x = x + 6 * wob * math.sin(t * 30)
    ca, sa = math.cos(rot), math.sin(rot)
    T = lambda px, py: (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    d.line([T(-70, -6), T(86, -6)], fill=(170, 180, 200), width=max(3, int(7 * s)))
    d.line([T(-70, -6), T(-70, -20)], fill=(170, 180, 200), width=max(3, int(6 * s))); d.line([T(70, -6), T(70, -20)], fill=(170, 180, 200), width=max(3, int(6 * s)))
    d.arc([T(70, -30)[0] - 18 * s, T(70, -30)[1] - 10 * s, T(70, -30)[0] + 26 * s, T(70, -30)[1] + 26 * s], 270, 90, fill=(170, 180, 200), width=max(3, int(6 * s)))
    d.polygon([T(-74, -20), T(80, -20), T(80, -50), T(20, -70), T(10, -150), T(-60, -150), T(-74, -60)], fill=col, outline=OUTL)
    for k in range(4): d.line([T(-10 + 4 * k, -140 + 22 * k), T(20 + 4 * k, -126 + 22 * k)], fill=RED, width=max(2, int(4 * s)))
    if open_: d.ellipse([T(-64, -160)[0], T(-64, -160)[1] - 10 * s, T(16, -160)[0], T(16, -160)[1] + 14 * s], fill=(60, 60, 70), outline=OUTL, width=3)

def skates(d, a, col=(120, 185, 245)):
    """little blades under Papa's / Barsy's feet."""
    s = a["s"]; x, f = a["x"], a["feet"]
    for sx in (-1, 1):
        fx = x + sx * 85 * s
        d.rounded_rectangle([fx - 52 * s, f - 30 * s, fx + 52 * s, f + 4 * s], radius=int(10 * s), fill=col, outline=OUTL, width=3)
        d.line([(fx - 60 * s, f + 14 * s), (fx + 64 * s, f + 14 * s)], fill=(150, 160, 185), width=max(3, int(8 * s)))
        d.line([(fx - 40 * s, f + 4 * s), (fx - 40 * s, f + 14 * s)], fill=(150, 160, 185), width=4); d.line([(fx + 40 * s, f + 4 * s), (fx + 40 * s, f + 14 * s)], fill=(150, 160, 185), width=4)

def helper(d, x, base, s=1.0, rot=0.0):
    """a little penguin skate-helper (push frame)."""
    d.line([(x - 70 * s, base), (x - 90 * s, base - 230 * s)], fill=(255, 140, 40), width=int(14 * s)); d.line([(x - 70 * s, base), (x - 90 * s, base - 230 * s)], fill=OUTL, width=2)
    d.rounded_rectangle([x - 130 * s, base - 250 * s, x - 50 * s, base - 222 * s], radius=int(10 * s), fill=(255, 140, 40), outline=OUTL, width=3)
    d.ellipse([x - 70 * s, base - 200 * s, x + 70 * s, base], fill=(40, 45, 70), outline=OUTL, width=4)
    d.ellipse([x - 44 * s, base - 160 * s, x + 44 * s, base - 10 * s], fill=(255, 255, 255))
    d.ellipse([x - 50 * s, base - 270 * s, x + 50 * s, base - 170 * s], fill=(40, 45, 70), outline=OUTL, width=4)
    for sx in (-1, 1): d.ellipse([x + sx * 20 * s - 9 * s, base - 236 * s, x + sx * 20 * s + 9 * s, base - 218 * s], fill=(255, 255, 255)); d.ellipse([x + sx * 20 * s - 4 * s, base - 230 * s, x + sx * 20 * s + 4 * s, base - 222 * s], fill=OUTL)
    d.polygon([(x - 12 * s, base - 210 * s), (x + 12 * s, base - 210 * s), (x, base - 190 * s)], fill=(255, 170, 40), outline=OUTL)
    d.line([(x - 80 * s, base + 6), (x + 80 * s, base + 6)], fill=(150, 160, 185), width=int(8 * s))

def snowbank(d, x, base, w=420, h=230):
    d.chord([x - w / 2, base - h, x + w / 2, base + h * 0.7], 180, 360, fill=SNOW, outline=OUTL, width=6)
    d.chord([x - w * 0.3, base - h * 0.8, x + w * 0.05, base - h * 0.25], 180, 360, fill=(252, 253, 255))

def snowball_papa(d, a, t):
    x, f, s = a["x"], a["feet"], a["s"]; r = 205 * s / 0.74
    cy = f - r * 0.92
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=SNOW, outline=OUTL, width=6)
    d.chord([x - r * 0.7, cy - r * 0.8, x + r * 0.1, cy - r * 0.1], 180, 360, fill=(252, 253, 255))
    for k in range(5): a_ = k * 1.2; d.ellipse([x + r * 0.6 * math.cos(a_) - 8, cy + r * 0.5 * math.sin(a_) - 8, x + r * 0.6 * math.cos(a_) + 8, cy + r * 0.5 * math.sin(a_) + 8], fill=SNOW2)
    boot(d, x - r * 0.55, cy + r * 0.85, 0.55, -0.4); boot(d, x + r * 0.55, cy + r * 0.85, 0.55, 0.4)

def medal(d, x, y, s=1.0, t=0.0):
    d.polygon([(x - 26 * s, y - 70 * s), (x - 6 * s, y - 70 * s), (x + 4 * s, y - 10 * s), (x - 14 * s, y - 10 * s)], fill=RED, outline=OUTL)
    d.polygon([(x + 26 * s, y - 70 * s), (x + 6 * s, y - 70 * s), (x - 4 * s, y - 10 * s), (x + 14 * s, y - 10 * s)], fill=BLUE, outline=OUTL)
    d.ellipse([x - 32 * s, y - 20 * s, x + 32 * s, y + 44 * s], fill=GOLD, outline=OUTL, width=4)
    B.star(d, x, y + 12 * s, 20 * s, (255, 240, 150))

def puffs(d, x, y, q, n=9, R=200, col=(255, 255, 255)):
    for k in range(n):
        a = k * 2 * math.pi / n + 0.3; rr = R * (0.3 + q); px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.6; r = 50 * (1 - 0.5 * q) + 16
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=(215, 220, 235), width=3)

def ice_spray(d, x, y, dirx, tt, n=8):
    if tt < 0 or tt > 0.8: return
    for k in range(n):
        a = math.pi * (0.1 + 0.5 * k / n); r = 40 + 200 * tt
        px, py = x + dirx * r * math.cos(a), y - r * math.sin(a) * 0.6 + 100 * tt * tt; rr = 10 * (1 - tt)
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(255, 255, 255), outline=(190, 210, 240), width=2)

# ---------------- the rink ----------------
GATE0, GATE1 = 1640, 1800
HUT = (60, 300, 420, 640)
def pine(d, x, base, s=1.0):
    d.rectangle([x - 12 * s, base - 40 * s, x + 12 * s, base], fill=WOOD2)
    for j, (w, y) in enumerate(((110, 40), (86, 110), (60, 170))):
        d.polygon([(x - w * s, base - y * s), (x + w * s, base - y * s), (x, base - (y + 110) * s)], fill=(50, 140, 90), outline=OUTL)
        d.polygon([(x - w * 0.6 * s, base - (y + 44) * s), (x + w * 0.6 * s, base - (y + 44) * s), (x, base - (y + 110) * s)], fill=(250, 252, 255))
def make_rink(gate_open=False):
    img = B.gradient(W, H, (120, 185, 250), (215, 238, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([1600, 70, 1740, 210], fill=(255, 240, 150)); d.ellipse([1615, 85, 1725, 195], fill=(255, 250, 200))
    for (cx, cy, s) in ((300, 120, 0.8), (900, 90, 0.6), (1300, 170, 0.7)): K.cloud(d, cx, cy, s)
    d.ellipse([-300, 430, 900, 900], fill=(235, 242, 255), outline=SNOW2, width=4); d.ellipse([700, 460, 2300, 960], fill=(228, 236, 252), outline=SNOW2, width=4)
    for k, x in enumerate((520, 640, 760, 1120, 1260, 1400, 1840)): pine(d, x, 600 + 10 * (k % 2), 0.8 + 0.15 * (k % 3))
    # sign arch
    for x in (880, 1240): d.rectangle([x - 12, 220, x + 12, 620], fill=WOOD2, outline=OUTL, width=4)
    d.rounded_rectangle([830, 170, 1290, 270], radius=30, fill=(255, 250, 240), outline=OUTL, width=6)
    B.big_text(d, (1060, 220), "ICE RINK", 70, BLUE, 1.0)
    for x in (860, 1260): flake(d, x, 220, 24, (120, 190, 255), 6)
    # skate hut
    x0, y0, x1, y1 = HUT
    d.rectangle([x0, y0, x1, y1], fill=(200, 120, 80), outline=OUTL, width=6)
    for k in range(6): d.line([(x0, y0 + 50 * k + 40), (x1, y0 + 50 * k + 40)], fill=(170, 100, 65), width=3)
    d.polygon([(x0 - 40, y0), (x1 + 40, y0), ((x0 + x1) / 2, y0 - 120)], fill=(240, 245, 255), outline=OUTL)
    d.rounded_rectangle([x0 + 70, y0 + 40, x1 - 70, y0 + 100], radius=12, fill=(255, 250, 240), outline=OUTL, width=4)
    B.big_text(d, ((x0 + x1) / 2, y0 + 70), "SKATES", 44, RED, 1.0)
    d.rectangle([x0 + 60, y0 + 130, x1 - 60, y0 + 280], fill=(250, 240, 200), outline=OUTL, width=5)
    for k in range(3): boot(d, x0 + 120 + 70 * k, y0 + 270, 0.45)
    # ice
    ice = B.gradient(W, H - BOARD_B, ICE, ICE2).convert("RGB"); img.paste(ice, (0, BOARD_B)); d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for k in range(14):
        x, y = rnd.uniform(0, W), rnd.uniform(BOARD_B + 40, H - 20); L = rnd.uniform(80, 260)
        d.line([(x, y), (x + L, y - L * 0.12)], fill=(255, 255, 255), width=rnd.choice((3, 5)))
    for k in range(5):
        y = 830 + 50 * k; d.arc([200 + 60 * k, y - 60, 1700 - 40 * k, y + 60], 200, 340, fill=(185, 215, 240), width=2)
    # boards
    d.rectangle([0, BOARD_T, W, BOARD_B], fill=(255, 255, 255), outline=OUTL, width=5)
    d.rectangle([0, BOARD_T - 14, W, BOARD_T + 6], fill=(70, 140, 230), outline=OUTL, width=4)
    for x in range(160, W, 260): d.line([(x, BOARD_T + 10), (x, BOARD_B - 6)], fill=(210, 220, 235), width=4)
    for k, col in enumerate((RED, YEL, GREEN)): flake(d, 360 + 560 * k, (BOARD_T + BOARD_B) / 2, 26, col, 6)
    if gate_open:
        d.rectangle([GATE0, BOARD_T - 14, GATE1, BOARD_B + 2], fill=(228, 236, 252)); d.rectangle([GATE0, BOARD_B - 30, GATE1, BOARD_B + 2], fill=ICE2)
        d.line([(GATE0, BOARD_T - 14), (GATE0, BOARD_B)], fill=OUTL, width=5); d.line([(GATE1, BOARD_T - 14), (GATE1, BOARD_B)], fill=OUTL, width=5)
    else:
        d.line([(GATE0, BOARD_T + 6), (GATE0, BOARD_B)], fill=OUTL, width=4); d.line([(GATE1, BOARD_T + 6), (GATE1, BOARD_B)], fill=OUTL, width=4)
        d.ellipse([GATE1 - 30, 660, GATE1 - 14, 676], fill=YEL, outline=OUTL, width=2)
    d.line([(0, BOARD_B), (W, BOARD_B)], fill=OUTL, width=5)
    return img
RINK = make_rink(); RINK_OPEN = make_rink(True)

# ---------------- frozen pond strip for the chase ----------------
def make_tile(i):
    img = B.gradient(W, H, (130, 190, 250), (220, 240, 255)).convert("RGB"); d = ImageDraw.Draw(img); rnd = random.Random(i * 7 + 3)
    d.ellipse([-200, 520, 1100, 900], fill=(235, 242, 255), outline=SNOW2, width=4); d.ellipse([800, 500, 2200, 900], fill=(228, 236, 252), outline=SNOW2, width=4)
    for k in range(7): pine(d, 150 + 270 * k + rnd.uniform(-40, 40), 700 + rnd.uniform(-20, 20), rnd.uniform(0.9, 1.3))
    d.rectangle([0, 760, W, H], fill=SNOW); d.line([(0, 760), (W, 760)], fill=OUTL, width=4)
    ice = B.gradient(W, H - 800, (190, 225, 250), (230, 245, 255)).convert("RGB"); img.paste(ice, (0, 800)); d = ImageDraw.Draw(img)
    d.line([(0, 800), (W, 800)], fill=SNOW2, width=6)
    for k in range(8):
        x, y = rnd.uniform(0, W), rnd.uniform(830, H - 20); L = rnd.uniform(100, 260); d.line([(x, y), (x + L, y - L * 0.1)], fill=(255, 255, 255), width=4)
    for k in range(3): K.cloud(d, 300 + 600 * k + rnd.uniform(-80, 80), 120 + rnd.uniform(-30, 40), 0.6)
    return img
_TILES = {}
def tile(i):
    key = i % 3
    if key not in _TILES: _TILES[key] = make_tile(key)
    return _TILES[key]
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    return img
POND = make_tile(1)

def branch(d, x, base):
    d.rectangle([x - 30, 200, x + 30, base], fill=WOOD2, outline=OUTL, width=5)
    d.line([(x, 420), (x - 360, 470)], fill=OUTL, width=30); d.line([(x, 420), (x - 360, 470)], fill=WOOD2, width=22)
    for k in range(4): d.ellipse([x - 340 + 80 * k - 30, 450 - 20, x - 340 + 80 * k + 30, 450 + 26], fill=(60, 150, 90), outline=OUTL, width=3)
def bumps(d, x, base, w=520):
    for k in range(5): d.chord([x - w / 2 + k * w / 5, base - 34, x - w / 2 + (k + 1) * w / 5, base + 34], 180, 360, fill=(215, 235, 252), outline=(150, 180, 220), width=3)
def duck(d, x, base, s=1.0, t=0.0, col=(255, 215, 60)):
    y = base - 3 * abs(math.sin(t * 8 + x))
    d.ellipse([x - 50 * s, y - 60 * s, x + 50 * s, y], fill=col, outline=OUTL, width=4)
    d.ellipse([x + 10 * s, y - 100 * s, x + 66 * s, y - 44 * s], fill=col, outline=OUTL, width=4)
    d.ellipse([x + 38 * s, y - 84 * s, x + 48 * s, y - 74 * s], fill=OUTL)
    d.polygon([(x + 62 * s, y - 76 * s), (x + 92 * s, y - 70 * s), (x + 62 * s, y - 62 * s)], fill=ORANGE, outline=OUTL)
def ducks(d, x, base, t):
    duck(d, x, base, 1.7, t, (245, 245, 250))
    for k in range(3): duck(d, x - 150 - 100 * k, base, 0.9, t + k, (255, 215, 60))
def bench(d, x, base):
    for sx in (-1, 1): d.rectangle([x + sx * 150 - 10, base - 110, x + sx * 150 + 10, base], fill=(90, 90, 100), outline=OUTL, width=3)
    d.rounded_rectangle([x - 200, base - 130, x + 200, base - 100], radius=6, fill=WOOD, outline=OUTL, width=4)
    d.rounded_rectangle([x - 200, base - 220, x + 200, base - 190], radius=6, fill=WOOD, outline=OUTL, width=4)
    d.rectangle([x - 200, base - 185, x + 200, base - 175], fill=(255, 255, 255))

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def hoot(mix, st, amp=0.22, n=2): S.ollie_hoot_sfx(mix, st, amp, n)
def flap(mix, st, n=3, amp=0.18): S.ollie_flap_sfx(mix, st, n, amp)
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def swish(mix, st, amp=0.12, up=True): mix.add(st, S.whoosh(0.35, amp, False, seed=int(st * 13) % 97)); mix.add(st, S.whistle_slide(900 if up else 1300, 1300 if up else 900, 0.3, amp * 0.3))
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def quack(mix, st, amp=0.1):
    for k in range(2): mix.add(st + k * 0.2, S.whistle_slide(700, 500, 0.12, amp))
def spin_sfx(mix, st, dur, amp=0.08):
    n = int(dur / 0.12)
    for k in range(n): mix.add(st + k * dur / n, S.whoosh(0.12, amp * (0.5 + 0.5 * math.sin(math.pi * k / n)), False, seed=k))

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
    ST.bed(mix, T, T + 12, "happy", 0.34, 120)
    for k in range(4): swish(mix, T + 1.4 + k * 0.6, 0.1, k % 2 == 0)
    chimes(mix, T + 8.4, 0.14); mix.add(T + 9.2, B.word_yay(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_visit(mix, T):
    ST.bed(mix, T, T + 3.4, "sneaky", 0.36); hoot(mix, T + 0.2, 0.22); hoot(mix, T + 2.0, 0.22)
    ST.bed(mix, T + 3.4, T + 15, "happy", 0.34, 118); mix.add(T + 3.8, B.word_yay(), 0.9, mouth="kid")
    flap(mix, T + 4.2, 4, 0.2); mix.add(T + 5.4, S.whistle_slide(1200, 500, 0.6, 0.08)); mix.thud(T + 6.0, 0.25)
    for k in range(6): mix.tone(T + 8.6 + k * 0.15, 500 + 70 * k, 0.07, 0.06, "toy")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["ollie"] * 2 + ["all"] * 4, chords=("C", "Am", "F", "G"))
    for L in L1:
        if L["li"] == 3: hoot(mix, L["t0"] + 3.4, 0.14)
        if L["li"] == 4:
            for k in range(3): swish(mix, L["t0"] + k * 0.25, 0.06)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
CNT_X = [900, 1060, 1220, 1380, 1540]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): flap(mix, T + st - 0.6, 2, 0.08); plop(mix, T + st, 0.25); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
WOB_U, FALL_U, SLIDE1_U, ANGEL_U = 3.0, 6.4, 6.6, 10.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WOB_U, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(8): mix.tone(T + WOB_U + k * 0.4, 300 + 80 * (k % 2), 0.12, 0.1, "wood")
    mix.add(T + 3.4, whoa(), 0.8, mouth="papa"); mix.add(T + FALL_U - 0.2, S.whistle_slide(1200, 300, 0.4, 0.12)); mix.thud(T + FALL_U, 0.7); S.hit(mix, T + FALL_U, 0.5)
    mix.add(T + SLIDE1_U, S.whistle_slide(800, 500, ANGEL_U - SLIDE1_U - 0.4, 0.06)); mix.thud(T + ANGEL_U - 0.4, 0.4)
    ST.bed(mix, T + ANGEL_U, T + 22, "happy", 0.3, 120)
    for k in range(6): swish(mix, T + ANGEL_U + 0.4 + k * 0.5, 0.06, k % 2 == 0)
    chimes(mix, T + 12.2, 0.12); hoot(mix, T + 13.6, 0.18); mix.add(T + 14.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
ZOOM_U, BONK2_U = 5.6, 14.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + ZOOM_U, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.tone(T + 2.0 + k * 0.4, 600 + 40 * k, 0.06, 0.08, "toy")
    mix.add(T + ZOOM_U, S.whistle_slide(400, 1400, 0.8, 0.12)); ST.bed(mix, T + ZOOM_U + 0.3, T + BONK2_U, "chase", 0.36)
    for k in range(int((BONK2_U - ZOOM_U) / 0.6)): swish(mix, T + ZOOM_U + 0.6 * k, 0.08)
    hoot(mix, T + 11.4, 0.2); bonk(mix, T + BONK2_U, 0.8); mix.add(T + BONK2_U + 0.3, S.whistle_slide(1400, 500, 0.6, 0.08))
    ST.bed(mix, T + BONK2_U + 1.0, T + 21, "happy", 0.3, 118); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 18.8 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): swish(mix, T + 1.6 + k * 0.7, 0.08, k % 2 == 0)
    for k in range(8): mix.tone(T + 5.6 + k * 0.3, 300 + 80 * (k % 2), 0.1, 0.08, "wood")
    mix.tone(T + 9.6, 880, 0.12, 0.15, "toy"); mix.gong(T + 9.6, 0.15); mix.add(T + 12.8, B.word_yay(), 1.0, mouth="kid")
BOOTX = 1260
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104); mix.boing(T + 0.8, 0.4); plop(mix, T + 1.6, 0.3)
    for k in range(4): mix.tone(T + 3.0 + k * 0.4, 500 + 80 * k, 0.08, 0.06, "wood")
    for k in range(6): mix.tone(T + 8.6 + k * 0.4, 300 + 30 * k, 0.08, 0.12, "wood"); mix.thud(T + 8.6 + k * 0.4, 0.12)
    mix.pop(T + 11.6, 0.6); chimes(mix, T + 11.8, 0.12); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + SPIN0, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.riser(T + SPIN0 - 1.0, 1.0, 0.1); spin_sfx(mix, T + SPIN0, SPIN1 - SPIN0, 0.12)
    mix.add(T + SPIN0, S.whistle_slide(400, 1600, SPIN1 - SPIN0, 0.06)); ST.bed(mix, T + SPIN0, T + SPIN1, "chase", 0.34)
    mix.add(T + SPIN1, S.whistle_slide(1600, 300, 1.0, 0.1)); mix.thud(T + SPIN1 + 0.6, 0.3)
    ST.bed(mix, T + SPIN1 + 0.6, T + 22, "sneaky", 0.3, 96)
    for k in range(8): mix.tone(T + DIZZY_U + 0.8 + k * 0.5, 1800 + 200 * (k % 3), 0.1, 0.04, "glock")
    for k in range(6): mix.tone(T + 14.6 + k * 0.2, 400 + 60 * k, 0.08, 0.08, "wood")
    mix.add(T + 18.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
JUMP_U, LAND4_U, BALL_U = 6.0, 7.2, 8.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + JUMP_U - 1.0, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): swish(mix, T + 2.2 + k * 0.6, 0.08)
    mix.riser(T + JUMP_U - 1.0, 1.0, 0.1); mix.boing(T + JUMP_U, 0.6); mix.add(T + JUMP_U + 0.1, S.whistle_slide(500, 1500, 0.6, 0.1))
    mix.thud(T + LAND4_U, 0.7); S.hit(mix, T + LAND4_U, 0.5); mix.add(T + LAND4_U + 0.1, S.whistle_slide(1000, 600, BALL_U - LAND4_U, 0.08))
    mix.add(T + BALL_U, S.whoosh(0.8, 0.5, False, seed=17)); mix.thud(T + BALL_U, 0.6)
    ST.bed(mix, T + BALL_U + 0.6, T + 19, "happy", 0.3, 118); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); hoot(mix, T + 13.4, 0.18)
    for k in range(4): mix.tone(T + 15.8 + k * 0.12, 1200 - 100 * k, 0.08, 0.06, "glock")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("LITTLE steps", 1.0, 3.0), ("BEND your knees", 3.6, 5.0), ("Arms out like WINGS", 5.4, 7.0), ("Then GLIDE!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    swish(mix, T + 7.8, 0.08); swish(mix, T + 8.6, 0.08, False)
    for k in range(3): mix.pop(T + 11.6 + k * 0.5, 0.2)
    hoot(mix, T + 19.6, 0.18)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["ollie"] * 2 + ["all"] * 6, chords=("F", "C", "G", "C"))
    for k, ht in enumerate(GL_T): swish(mix, ht, 0.05, k % 2 == 0); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOP_U, SLIDE_U = 3.0, 4.4
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + SLIDE_U, "happy", 0.32, 120)
    mix.boing(T + HOP_U, 0.5); plop(mix, T + HOP_U + 0.7, 0.3)
    mix.add(T + SLIDE_U, S.whistle_slide(1200, 400, 2.4, 0.12)); mix.add(T + SLIDE_U, S.whoosh(2.0, 0.3, True, seed=12))
    mix.tone(T + 8.0, 700, 0.1, 0.1, "wood"); mix.thud(T + 8.0, 0.2)
    ST.bed(mix, T + SLIDE_U + 0.4, T + 18, "chase", 0.36); hoot(mix, T + 12.6, 0.2); flap(mix, T + 15.0, 4, 0.2)
BRANCH_U, BUMP_U, DUCK_U, BENCH_U = 8.0, 18.0, 27.0, 33.0
WX = 1360; PXC, KXC = 860, 520
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.6)): swish(mix, T + k * 0.6, 0.03, k % 2 == 0)
    for k in range(int(48 / 2.4)): flap(mix, T + k * 2.4, 2, 0.05)
    bu = BRANCH_U + PAPA_LAG; mix.add(T + bu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + bu + 0.1, 700, 0.1, 0.1, "wood")
    mu = BUMP_U + PAPA_LAG
    for k in range(6): mix.thud(T + mu + k * 0.35, 0.2); mix.tone(T + mu + k * 0.35, 300 + 50 * (k % 2), 0.08, 0.08, "wood")
    du = DUCK_U + PAPA_LAG; quack(mix, T + du - 1.0, 0.1); mix.boing(T + du + 0.2, 0.6); quack(mix, T + du + 0.8, 0.12)
    nu = BENCH_U + PAPA_LAG; bonk(mix, T + nu, 0.7)
    flap(mix, T + 40.4, 4, 0.2); mix.add(T + 41.6, S.whistle_slide(1400, 400, 0.9, 0.12)); mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
SWOOP_U, GRAB_U, SET_U = 1.0, 2.2, 9.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    flap(mix, T + SWOOP_U - 0.3, 4, 0.25); mix.add(T + SWOOP_U, S.whistle_slide(400, 1700, 0.9, 0.14))
    mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    ST.bed(mix, T + GRAB_U + 0.4, T + 20, "calm", 0.34, 100)
    for k in range(int((SET_U - GRAB_U) / 0.6)): flap(mix, T + GRAB_U + 0.4 + k * 0.6, 2, 0.1)
    mix.riser(T + 4.0, 2.0, 0.08); mix.add(T + SET_U - 0.6, S.whistle_slide(1200, 600, 0.6, 0.06)); mix.pop(T + SET_U, 0.5)
    mix.chime(T + SET_U + 0.2, (1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 10.0, T + 20, "happy", 0.3, 120); mix.add(T + 12.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 17.0, (1318.5, 1568.0, 2093.0), 0.1)
MED_T = [(2.0, "kid"), (3.6, "papa"), (5.2, "frog"), (6.8, "ollie")]
@a
def A_medals(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.32, 112)
    for k, (st, _) in enumerate(MED_T): mix.add(T + st, S.whistle_slide(600, 1200, 0.3, 0.06)); chimes(mix, T + st + 0.3, 0.1)
    mix.riser(T + 7.6, 0.8, 0.08); mix.gong(T + 8.4, 0.12); mix.add(T + 9.0, B.word_yay(), 1.0, mouth="kid"); hoot(mix, T + 12.6, 0.2, 3)
@a
def A_train(mix, T):
    ST.bed(mix, T, T + 15, "party", 0.36, 124)
    for k in range(int(15 / 0.5)): swish(mix, T + k * 0.5, 0.04, k % 2 == 0)
    for k in range(3): mix.tone(T + 4.8 + k * 0.4, 600, 0.2, 0.08, "toy"); mix.tone(T + 4.8 + k * 0.4, 750, 0.2, 0.06, "toy")
    mix.add(T + 11.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "Am", "F", "G"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); hoot(mix, e + 3.0, 0.2, 3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    hoot(mix, T + 9.0, 0.2, 3)

MOUTH = {}

# ---------------- scene helpers ----------------
def glide(t, amp=60, f=0.9, ph=0.0): return amp * math.sin(t * f + ph)
def cast(sc, papa=True, kid=True, frog=True, star=True, owl=None):
    t = sc.t; br = math.sin(t * 2.2)
    if owl is None: owl = sc.te >= TL["visit"] + 6.0
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True, skate=True)
    if kid: sc.actor("kid", "kid", BX + glide(t, 30, 0.7), FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4), skate=True)
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 560 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if owl: sc.actor("ollie", "ollie", OLX, PERCH, OS, z=0, arm=30 + 8 * br, arm_l=-30, look=(-14, 4), mirror=True, noshadow=True)

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]
def papa_top(a): return a["x"], B.head_y(a["s"], a["feet"]) - 230 * a["s"]
def arc(p0, p1, q, h=200):
    q = clamp(q); return p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q - h * math.sin(math.pi * q)
V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)

def owl_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-14, 4), mirror=True); k.update(kw)
    return sc.actor("ollie", "ollie", x, feet, OS, **k)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    P.update(x=820, look=(-20, 10))
    Kd.update(x=BX + 260 * math.sin(u * 0.9), arm=140, arm_l=-140, look=(20, -10), tilt=8 * math.sin(u * 1.8))
    if u > 8.4: Kd.update(laugh=True)
    if u > 4.6: P.update(arm=150, arm_l=-150 if u > 8.4 else -30, laugh=u > 8.6)
    for st in (1.4, 2.6, 3.8, 5.0, 6.2):
        if st < u < st + 0.6: sc.over.append(lambda img, d, st=st: ice_spray(d, Kd["x"] - 60, FL, -1, u - st, 6))
    if 8.4 < u < 10.4: sc.word("SWISH! SWISH!", 1250, 420, 100, BLUE, u - 8.4)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 330, "Skating Day!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, owl=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: boot(d, cx - 4, cy + 44, 0.5)
        elif k == 1: [d.line([(cx - 40, cy + 20 - 22 * j), (cx + 40, cy + 6 - 22 * j)], fill=BLUE, width=6) for j in range(3)]
        elif k == 2: d.arc([cx - 40, cy - 40, cx + 40, cy + 40], 0, 300, fill=PURP, width=8); d.polygon([(cx + 40, cy - 4), (cx + 26, cy + 20), (cx + 54, cy + 16)], fill=PURP)
        elif k == 3: B.star(d, cx, cy, 36, GOLD)
        else: heart(d, cx, cy + 6, 34, PINK)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["SKATES", "GLIDE", "SPIN", "SHINE", "FUN!"][k]
        B.big_text(d, (cx, cy + 100), lab, 44, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 360, 1000, 340, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1360, 640), "= FUN!", 110, ORANGE, pop(u - 10.0, 0.3)))
        sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)

@v
def V_visit(sc):
    u, t = sc.u, sc.t; cast(sc, owl=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(30, -40))
    if u < 4.2:
        for st in (0.2, 2.0):
            if st < u < st + 1.2: sc.word("HOO? HOO?", 1060, 330, 90, BROWN, u - st)
        sc.over.insert(0, lambda img, d: S.ollie(img, 1060 + 16 * math.sin(t * 3), 210, 0.22, t, arm=30, arm_l=-30, look=(-10, 10), laugh=u > 3.2))
        Kd.update(arm=150 if u > 0.6 else 30, arm_l=-40)
        if u > 3.4: Kd.update(laugh=True, feet=hop(u, 7, 30), arm=170, arm_l=-170)
    else:
        q = u - 4.2
        if q < 1.8:
            x, f = arc((1060, 210), (OLX, PERCH), q / 1.8, 160); O = owl_at(sc, x, f, fly=1.0, arm=150, arm_l=-150, z=6, noshadow=True)
            sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 160, f - 200, 1, 3, 110))
            if q < 1.2: sc.word("FLAP FLAP!", 1250, 300, 90, BROWN, q)
        else:
            kw = dict(laugh=6.2 < u < 6.8 or u > 10.0, arm=160 if 6.0 < u < 9.0 else 30, arm_l=-160 if 6.0 < u < 9.0 else -30, look=(-20, 0), z=0, noshadow=True)
            O = owl_at(sc, OLX, PERCH - (abs(math.sin((u - 6.0) * 7)) * 30 if 6.0 < u < 7.0 else 0), **kw)
            if 7.6 < u < 9.6:
                def tiny_skates(img, d):
                    for sx in (-1, 1): boot(d, OLX + sx * 34, PERCH + 4, 0.22)
                sc.over.append(tiny_skates)
        if 4.4 < u < 8.0: Kd.update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 4.6)
        if u > 11.0: P.update(arm=150, arm_l=-150, laugh=True)
    if 6.2 < u < 9.6: sc.ui.append(lambda img, d: ST.name_card(d, 1100, 190, "OLLIE", "is back!", u - 6.2, BROWN))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base, x0 in (("kid", 0, BX), ("papa", 1, PX)):
        A_ = sc.A[nm]; A_.update(x=x0 + 60 * math.sin(ph * math.pi / 4 + base), arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 20, tilt=8 * sw * (1 if nm == "kid" else -1))
    O = sc.A["ollie"]; O.update(laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=PERCH - abs(math.sin(ph * math.pi)) * 30)
    if li == 3:
        q = t - L["t0"]; O.update(x=W / 2 + 560 * math.cos(q * 2.0), feet=640 + 160 * math.sin(q * 2.0), fly=1.0, laugh=False, z=5)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, O["x"], O["feet"] - 200, 1 if math.sin(q * 2.0) > 0 else -1, 3, 100))
    def deco(img, d):
        if li in (0, 1, 7):
            for k in range(8): flake(d, 240 + 210 * k, 160 + 30 * math.sin(t * 3 + k), 30, (255, 255, 255), 7)
        if li in (2, 3, 6):
            for k in range(6): S.ring(d, 300 + 260 * k, 180 + 20 * math.sin(t * 4 + k), 30 + 8 * math.sin(t * 6 + k), (150, 200, 255), 6)
        if li in (4, 5):
            for nm in ("kid", "papa"): ST.whoosh_lines(d, sc.A[nm]["x"] - 260, FL - 160, -1, 3, 120)
        if li == 7:
            for k in range(5): heart(d, 500 + 230 * k, 300 - 30 * math.sin(t * 3 + k), 28)
    sc.over.append(deco)
    if li == 6:
        q = t - L["t0"]; sc.A["kid"].update(mirror=(int(q * 6) % 2 == 0), arm=170, arm_l=-170)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]
    sc.A["papa"].update(x=560, look=(30, -10)); sc.A["kid"].update(x=240, look=(30, -10))
    ts = [0.0, 1.0]; xs = [OLX, CNT_X[0]]
    for k, st in enumerate(COUNT_C): ts += [st - 0.7, st - 0.3]; xs += [CNT_X[k], CNT_X[k]]
    ts += [8.0, 9.0]; xs += [OLX, OLX]
    ox = float(np.interp(u, ts, xs))
    if u < 9.0: O.update(x=ox, feet=FL - 360 + 14 * math.sin(t * 4), fly=1.0, look=(0, 20), arm=150, arm_l=-150, z=5)
    else: O.update(x=OLX, feet=PERCH)
    def cones(img, d):
        for k, st in enumerate(COUNT_C):
            if u >= st: cone(d, CNT_X[k], FL - 70, CONE[k], 1.0)
            elif st - 0.4 < u: q = (u - st + 0.4) / 0.4; cone(d, CNT_X[k], FL - 360 - 70 + 290 * q * q + 70 * 0, CONE[k], 0.8)
    sc.under.append(cones)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CNT_X[k], 520, 90, CONE[k], u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            if k < n: d.ellipse([x - 40, 60, x + 40, 140], fill=CONE[k], outline=OUTL, width=5); B.big_text(d, (x, 100), str(k + 1), 44, (255, 255, 255), 1.0)
            else: d.ellipse([x - 40, 60, x + 40, 140], fill=(225, 225, 225), outline=OUTL, width=5)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 cones!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        O.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 1: wobble -> fall -> SNOW ANGEL PAPA ----------------
P1X = 760
def angel_x(u): return P1X + 400 * ease(clamp((u - SLIDE1_U) / (ANGEL_U - SLIDE1_U - 0.4)))
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    badge_ui(sc, 1, "THE WOBBLE!", ORANGE, None if u < 19.0 else False)
    Kd.update(x=260)
    if u < WOB_U:
        P.update(x=P1X - 120 + 120 * clamp(u / 2.0), arm=150, arm_l=-150, look=(20, -10), laugh=1.0 < u < 2.4)
    elif u < FALL_U:
        w = (u - WOB_U); amp = 6 + 10 * w
        P.update(x=P1X + 14 * math.sin(w * 9), tilt=amp * math.sin(w * 9), arm=150 + 25 * math.sin(w * 11), arm_l=-150 + 25 * math.cos(w * 11), brows=1, mouth=0.6)
        if w < 2.6: sc.word("WOBBLE...", P1X + 320, 360, 90, PURP, w)
        if w > 1.6: sc.word("WOBBLE!", P1X - 330, 440, 100, ORANGE, w - 1.6)
    else:
        q = u - FALL_U; x = angel_x(u)
        rot = 90 * ease(clamp(q / 0.25))
        P.update(x=x, rot=rot, cy=FL - 130, noshadow=True, arm=170, arm_l=-170, brows=1 if q < 3.0 else 0, mouth=0.8 if q < 1.0 else None, laugh=q > 9.0)
        if P.get("mouth") is None: P.pop("mouth")
        if q < 1.0: sc.word("PLOP!", P1X, 520, 130, BLUE, q); sc.shake = 8 * (1 - q)
        if u < ANGEL_U - 0.4: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 380, FL - 140, 1, 3, 150)); sc.word("WHEEE!", x, 560, 90, BLUE, q - 0.3)
        if u > ANGEL_U:
            a = u - ANGEL_U; wave = math.sin(a * 5)
            P.update(arm=150 + 25 * wave, arm_l=-150 - 25 * wave)
            def angel(img, d):
                cx = angel_x(u); k = clamp(a / 2.0)
                for j in range(3):
                    r = 220 + 40 * j
                    for c_, w_ in (((150, 195, 240), 16), ((255, 255, 255), 8)):
                        d.arc([cx - 120 - r * 0.2, FL - 130 - r * 0.55, cx + 120 + r * 0.2, FL - 130 + r * 0.55], 200, 340, fill=c_, width=w_)
                        d.arc([cx - 120 - r * 0.2, FL - 130 - r * 0.55, cx + 120 + r * 0.2, FL - 130 + r * 0.55], 20, 160, fill=c_, width=w_)
            sc.under.append(angel)
            if 2.0 < a < 5.0: sc.word("SNOW ANGEL PAPA!", 760, 420, 100, (120, 170, 255), a - 2.0)
            if a > 2.4: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if a < 4.0 else FL)
            if a > 3.4: O.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 2: the penguin skate helper -> FLYING PAPA ----------------
HX0 = 980
def helper_pos(u):
    if u < ZOOM_U: return HX0, 0.0
    q = (u - ZOOM_U) / (BONK2_U - ZOOM_U)
    x = 980 + 700 * math.sin(q * math.pi * 1.5)                  # zooms right, loops back left, then right into the boards
    return x, math.cos(q * math.pi * 1.5)
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    badge_ui(sc, 2, "THE SKATE HELPER!", TEAL, None if u < 19.0 else False)
    hx, dirv = helper_pos(u)
    if u < ZOOM_U:
        sc.under.append(lambda img, d: helper(d, hx, FL, 0.9))
        P.update(x=hx - 170, arm=100, arm_l=-100, look=(30, 20), feet=FL + 40 * clamp((u - 2.0) / 1.0), tilt=-10 * clamp((u - 2.0) / 1.0))
        if 3.6 < u < ZOOM_U: sc.word("TOO SMALL!", hx + 200, 420, 80, PINK, u - 3.6)
    elif u < BONK2_U:
        mir = dirv >= 0
        sc.under.append(lambda img, d: helper(d, hx, FL, 0.9))
        px = hx - 300 if mir else hx + 300
        P.update(x=px, rot=-75 if mir else 75, cy=FL - 200 + 12 * math.sin(u * 14), mirror=True, arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, px - (300 if mir else -300), FL - 200, 1 if mir else -1, 3, 160))
        if ZOOM_U < u < ZOOM_U + 1.2: sc.word("ZOOM!", hx, 420, 130, ORANGE, u - ZOOM_U)
        if 8.6 < u < 11.4: sc.word("FLYING PAPA!", 960, 200, 120, TEAL, u - 8.6)
        if u > 9.0: O.update(laugh=u > 11.6, arm=170, arm_l=-170)
        if 13.0 < u: Kd.update(arm=170, arm_l=-170, brows=1, mouth=0.9)
        for nm in ("kid",): sc.A[nm].update(look=(40 if hx > sc.A[nm]["x"] else -40, -10))
    else:
        q = u - BONK2_U; bx = 980 + 700 * math.sin(math.pi * 1.5)    # = 280 ... the far left boards
        bx = helper_pos(BONK2_U - 0.01)[0]
        sc.under.append(lambda img, d: helper(d, bx + 140, FL, 0.9))
        P.update(x=bx, feet=FL, tilt=-8, arm=60, arm_l=-60, brows=1, look=(0, 0))
        if q < 1.2: sc.word("BONK!", bx, 380, 140, RED, q); sc.shake = 10 * (1 - q / 1.2)
        if q < 3.0: sc.over.append(lambda img, d: ST.dizzy(d, bx, B.head_y(PS, FL) - 170, t, 110, 5))
        Kd.update(x=760, laugh=q > 1.2, arm=170, arm_l=-170, feet=hop(u, 6, 30) if 1.2 < q < 3.0 else FL)
        if q > 2.0: P.update(laugh=q > 3.4, brows=0, arm=150, arm_l=-150)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]; O.update(x=1300, feet=FL, z=3, noshadow=False)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "GLIDE!", 140, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 150), "WOBBLE!", 150, PURP, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 150, "FREEZE!", 150, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 4.4:
        q = u - 1.4
        for k, (nm, x0) in enumerate((("kid", BX), ("papa", PX), ("ollie", 1300))):
            sc.A[nm].update(x=x0 + 80 * math.sin(q * 2.0 + k), arm=95, arm_l=-95, tilt=6 * math.sin(q * 2.0 + k))
        sc.over.append(lambda img, d: [ST.whoosh_lines(d, sc.A[nm]["x"] - 260, FL - 160, -1, 2, 100) for nm in ("kid", "papa")])
    if 5.4 < u < 8.4:
        ph = (u - 5.4) * 10
        for nm in ("kid", "papa", "ollie"): sc.A[nm].update(tilt=12 * math.sin(ph), arm=150 + 25 * math.sin(ph * 1.3), arm_l=-150 + 25 * math.cos(ph * 1.3), laugh=True)
        sc.A["frog"].update(rot=20 * math.sin(ph))
    if 9.6 < u < 13.4:
        for nm in ("kid", "papa", "ollie"): sc.A[nm].update(arm=150, arm_l=-60, blink=False, mouth=0.0, look=(0, 0))
        sc.over.append(lambda img, d: [flake(d, 300 + 330 * k, 380 + 20 * math.sin(u * 3 + k), 24, (150, 200, 255), 6) for k in range(5)])

# ---------------- Froggy hides in a skate boot ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; O = sc.A["ollie"]
    wob = 1.0 if 8.4 < u < 11.6 else 0.0
    sc.under.append(lambda img, d: boot(d, BOOTX, FL - 10, 1.0, 0.0, (255, 255, 255), wob, t, True))
    if u < 0.8: pass
    elif u < 1.6: fx, fy = arc((FX, FL + 5), (BOOTX - 20, FL - 170), (u - 0.8) / 0.8, 420); F.update(x=fx, feet=fy, z=5, noshadow=True)
    else: F.update(nodraw=True)
    if 1.6 < u < 2.2: sc.word("PLOP!", BOOTX, 560, 80, GREEN, u - 1.6)
    if 3.0 < u < 5.0: O.update(turn=ease((u - 3.0) / 2.0), look=(0, 0))
    if 4.0 < u < 8.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 60 * math.sin((u - 4.0) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 5.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 5.0, 0.3)))
    if 7.4 < u < 8.2: x, f = arc((OLX, PERCH), (BOOTX + 240, FL), (u - 7.4) / 0.8, 120); O.update(x=x, feet=f, fly=1.0, z=4)
    elif u >= 8.2: O.update(x=BOOTX + 240, feet=FL, z=4, noshadow=False, look=(-40, 20), brows=1 if u < 11.6 else 0, laugh=u > 12.4, arm=150 if u > 12.4 else 30, arm_l=-150 if u > 12.4 else -30)
    if 8.4 < u < 11.6: sc.over.append(lambda img, d: S.ring(d, BOOTX, FL - 90, 140 + 8 * math.sin(u * 8), YEL, 10))
    if u > 11.6:
        q = u - 11.6; F.update(nodraw=False, x=BOOTX - 20, feet=FL - 130 - 50 * ease(clamp(q / 0.3)), z=0, noshadow=True, s=0.42)
        sc.mid.append(lambda img, d: boot(d, BOOTX, FL - 10, 1.0))
        if q < 1.2: sc.word("PEEK-A-BOO!", BOOTX - 420, 420, 90, GREEN, q)
        if u > 15.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)

# ---------------- TRY 3: the spin that won't stop -> SPINNING PAPA (hook) ----------------
P3X = 900
def spin_x(u):
    if u < SPIN0: return P3X
    q = clamp((u - SPIN0) / (SPIN1 - SPIN0)); return P3X + 380 * math.sin(q * math.pi * 2.2) * q
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    badge_ui(sc, 3, "THE BIG SPIN!", PURP, None if u < 19.6 else False)
    Kd.update(x=280)
    x = spin_x(u)
    if u < SPIN0:
        P.update(x=x, arm=170 if u > 1.6 else 120, arm_l=-170 if u > 1.6 else -40, look=(0, -20), laugh=u > 1.6, tilt=-8 * clamp((u - 2.4) / 1.0))
        if 2.4 < u: Kd.update(arm=170, arm_l=-170, laugh=True)
    elif u < SPIN1:
        q = u - SPIN0; rate = 4 + 14 * clamp(q / 2.0)
        ph = (t * rate) % 1.0
        P.update(x=x, mirror=ph < 0.5, arm=170, arm_l=-170, mouth=0.9 if q > 1.6 else 0.4, brows=1 if q > 1.6 else 0, tilt=6 * math.sin(t * 20))
        def swirl(img, d):
            cx, cy = x, FL - 330
            for k in range(4):
                a0 = (t * 600 + k * 90) % 360; r = 300 + 20 * k
                d.arc([cx - r, cy - r * 0.9, cx + r, cy + r * 0.9], a0, a0 + 60, fill=(150, 120, 240), width=20)
                d.arc([cx - r, cy - r * 0.9, cx + r, cy + r * 0.9], a0, a0 + 60, fill=(255, 255, 255), width=8)
            ice_spray(d, x - 140, FL, -1, (q * 1.6) % 0.8, 6); ice_spray(d, x + 140, FL, 1, (q * 1.6 + 0.4) % 0.8, 6)
        sc.over.append(swirl)
        if not sc.hook and 0.3 < q < 2.6: sc.word("SPIN!", x + 330, 330, 120, PURP, q - 0.3)
        if 2.0 < q < 5.0 and not sc.hook: sc.word("SPINNING PAPA!", 960, 190, 96, PURP, q - 2.0)
        Kd.update(brows=1, mouth=0.9, arm=170, arm_l=-170, look=(30 if x > 280 else -30, -10))
        O.update(arm=150, arm_l=-150, brows=1, look=(-30, 10))
        if q > 2.4: O.update(turn=(q * 0.8) % 1.0)
        if q < 0.4: sc.shake = 4
    else:
        q = u - SPIN1
        P.update(x=x + 40 * math.sin(q * 3), tilt=14 * math.sin(q * 2.6), arm=120 + 30 * math.sin(q * 3), arm_l=-120 + 30 * math.cos(q * 3), brows=1, look=(int(30 * math.cos(q * 5)), int(30 * math.sin(q * 5))))
        sc.over.append(lambda img, d: ST.dizzy(d, P["x"], B.head_y(PS, FL) - 190, t, 120, 6))
        if q < 1.0: sc.word("STOP!", x, 380, 120, RED, q)
        if 1.4 < q < 4.0: sc.word("DIZZY...", x + 330, 820, 100, PURP, q - 1.4)
        if 4.8 < q < 7.4:
            O.update(turn=ease(clamp((q - 4.8) / 1.0)) if q < 6.2 else 1.0 - ease(clamp((q - 6.2) / 1.0)), laugh=q > 6.2, arm=160, arm_l=-160)
        if q > 8.6: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30))

# ---------------- TRY 4: the big jump -> SNOWBALL PAPA ----------------
P4X, SBX = 560, 1640
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; O = sc.A["ollie"]
    badge_ui(sc, 4, "THE BIG JUMP!", BLUE, None if u < 17.0 else False)
    Kd.update(x=240); sc.snowbank = True; O.update(x=1250)
    if u < JUMP_U:
        q = clamp((u - 2.0) / (JUMP_U - 2.0))
        x = P4X + 420 * ease(q); P.update(x=x, arm=110, arm_l=-110, tilt=-8 * q, look=(30, 0), brows=1 if u > 4.4 else 0)
        if 2.0 < u: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 300, FL - 150, 1, 3, 120))
        if 4.0 < u < JUMP_U: P.update(feet=FL + 20 * math.sin((u - 4.0) * 3))
    elif u < LAND4_U:
        q = (u - JUMP_U) / (LAND4_U - JUMP_U); x, f = arc((980, FL), (1180, FL), q, 420)
        P.update(x=x, feet=f, rot=-200 * q if q < 0.9 else 0, cy=f - 300, arm=170, arm_l=-170, laugh=q < 0.6, mouth=0.9 if q > 0.6 else None, noshadow=True)
        if P.get("mouth") is None: P.pop("mouth")
        if q < 0.8: sc.word("TA-DA!", 1080, 200, 120, GOLD, q * 1.2)
    elif u < BALL_U:
        q = (u - LAND4_U) / (BALL_U - LAND4_U); x = 1180 + (SBX - 1180) * q
        P.update(x=x, rot=-10, cy=FL - 230, arm=170, arm_l=-170, mouth=0.9, brows=1, noshadow=True)
        if q < 0.5: sc.word("BUMP!", 1180, 480, 110, ORANGE, q * 2)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 340, FL - 120, 1, 3, 130))
    else:
        q = u - BALL_U
        P.update(x=SBX, feet=FL, arm=170, arm_l=-170, brows=1 if q < 3.0 else 0, laugh=q > 6.0, z=1)
        sc.snowball = True
        if q < 1.0: sc.over.append(lambda img, d: puffs(d, SBX, FL - 280, q, 10, 260)); sc.word("POOF!", SBX - 200, 300, 140, BLUE, q); sc.shake = 8 * (1 - q)
        if 1.0 < q < 4.0: sc.word("SNOWBALL PAPA!", 900, 200, 110, (120, 170, 255), q - 1.0)
        if q > 1.2: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if q < 3.0 else FL)
        if q > 4.0: O.update(laugh=True, arm=160, arm_l=-160)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["ollie"].update(look=(-10, 20), brows=2)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30)
    sc.A["frog"].update(x=230)
    sc.under.append(lambda img, d: d.ellipse([560, FL - 6, 960, FL + 30], fill=(255, 255, 255)))

# ---------------- lesson ----------------
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); O = sc.A["ollie"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    O.update(x=1250, feet=FL, z=3, noshadow=False, arm=150, arm_l=-40, look=(-10, 30))
    P.update(x=800, look=(30, 10)); Kd.update(x=340)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 580 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (320, y), lab, 42, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(548, y), (565, y + 18 * c), (593, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6: O.update(x=1250 + 30 * math.sin(u * 8), feet=FL - abs(math.sin(u * 8)) * 16, tilt=6 * math.sin(u * 8))
    elif 3.6 <= u < 5.4: O.update(feet=FL + 30, arm=60, arm_l=-60)
    elif 5.4 <= u < 7.4: O.update(arm=95, arm_l=-95, laugh=True)
    elif 7.4 <= u < 10.6:
        O.update(x=1250 + 160 * math.sin((u - 7.4) * 1.6), arm=95, arm_l=-95, laugh=True, tilt=6)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, O["x"] - 220, FL - 120, -1, 3, 100))
    if u > 11.0:
        Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30) if u < 14.0 else FL)
        P.update(arm=150, arm_l=-150, laugh=u > 15.6, x=800)
    if u > 18.6: O.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30))

# ---------------- song 2: Ten Little Glides ----------------
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for x in GL_T if t >= x)
    for nm, base, x0 in (("kid", 0, 330), ("papa", 1, 760)):
        A_ = sc.A[nm]; A_.update(x=x0 + 140 * math.sin(ph * math.pi / 8 + base), arm=95 + 10 * sw, arm_l=-95 - 10 * sw, tilt=6 * math.cos(ph * math.pi / 8 + base), laugh=True)
    sc.A["ollie"].update(x=1420 + 120 * math.sin(ph * math.pi / 8 + 2), feet=FL, z=3, noshadow=False, arm=95, arm_l=-95, laugh=True)
    sc.over.append(lambda img, d: [ST.whoosh_lines(d, sc.A[nm]["x"] - 240 * (1 if math.cos(ph * math.pi / 8 + k) > 0 else -1), FL - 130, 1 if math.cos(ph * math.pi / 8 + k) > 0 else -1, 2, 90) for k, nm in enumerate(("kid", "papa"))])
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 1.2: sc.word(str(k + 1), 960, 360, 110, CONE[k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(120, 180, 255) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: flake(d, x, 94, 18, (255, 255, 255), 4)
    sc.ui.append(ui)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy slides away in the boot ----------------
def boot_x(u): return BOOTX + (0 if u < SLIDE_U else 70 * (u - SLIDE_U) ** 2 + 60 * (u - SLIDE_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; O = sc.A["ollie"]
    sc.gate = u > 7.6
    x = boot_x(u)
    if u < HOP_U: Kd.update(arm=170, arm_l=-170, laugh=u < 2.0, feet=hop(u, 6, 30) if u < 2.0 else FL)
    elif u < HOP_U + 0.9:
        fx, fy = arc((FX, FL + 5), (BOOTX - 20, FL - 130), (u - HOP_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 400:
        ang = -0.25 if 7.6 < u < 8.6 else 0.0
        bx_ = x; by_ = FL - 10 if u < 7.6 else FL - 10 - 40 * clamp((u - 7.6) / 0.6) + 20 * clamp((u - 8.6) / 0.6)
        sc.mid.append(lambda img, d: boot(d, bx_, by_, 1.0, ang))
        if u > HOP_U + 0.9: F.update(x=x - 20, feet=by_ - 120, z=6, noshadow=True, s=0.42, arm=150, arm_l=-150, laugh=True)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 230, FL - 60, 1, 2, 90) if u > SLIDE_U else None)
    else: F.update(nodraw=True)
    if SLIDE_U < u < SLIDE_U + 1.6: sc.word("WHEEE!", x - 100, 460, 110, GREEN, u - SLIDE_U)
    if 7.4 < u < 8.6: sc.word("CLICK!", GATE0 + 80, 560, 80, ORANGE, u - 7.4)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: O.update(arm=150, arm_l=-150, look=(30, 0), brows=1)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), arm=95, arm_l=-95, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), arm=95, arm_l=-95, tilt=8)
        sc.A["star"].update(x=560 + 1700 * ease(clamp((u - 15.4) / 2.0)))
        O.update(x=OLX + 700 * ease(clamp((u - 14.6) / 1.6)), fly=1.0, feet=PERCH - 200 * clamp((u - 14.0) / 0.6), z=5)

# ---------------- chase on the frozen pond ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_boot(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), skate=True); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, skate=True); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL, KS, **k)
def frog_boot(sc, x, t, z=0):
    sc.mid.append(lambda img, d: boot(d, x, FL - 10, 1.0, 0.0))
    sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 230, FL - 60, 1, 2, 90))
    return sc.actor("frog", "frog", x - 20, FL - 130 + 4 * math.sin(t * 10), FS * 0.84, z=6, noshadow=True, arm=150, arm_l=-150, laugh=True)
def leaf_hat(d, a):
    hx, hy = papa_top(a)
    for k in range(3): d.ellipse([hx - 70 + 50 * k - 30, hy - 10 - 10 * (k % 2) - 20, hx - 70 + 50 * k + 30, hy - 10 - 10 * (k % 2) + 22], fill=(60, 150, 90), outline=OUTL, width=3)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_boot(u); frog_boot(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(BRANCH_U); bu = BRANCH_U + PAPA_LAG
    if -600 < xb < W + 600: sc.mid.append(lambda img, d: branch(d, xb + 380, FL - 160))
    if bu - 0.5 < u < bu + 0.6:
        P.update(feet=FL + 40, tilt=30, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 300, 120, RED, u - bu + 0.5)
    if u > bu + 0.2: sc.leaf = True
    xm = at(BUMP_U); mu = BUMP_U + PAPA_LAG
    if -500 < xm < W + 500: sc.back.append(lambda img, d: bumps(d, xm + 200, FL + 10))
    if mu < u < mu + 2.2:
        q = u - mu; P.update(feet=FL - abs(math.sin(q * 9)) * 50, tilt=12 * math.sin(q * 9), brows=1, mouth=0.7)
        sc.word("BUMPY!", PXC + 200, 400, 110, BLUE, q)
    xd = at(DUCK_U); du = DUCK_U + PAPA_LAG
    if -500 < xd < W + 500: sc.mid.append(lambda img, d: ducks(d, xd + 180, FL + 10, t))
    if du < u < du + 1.2:
        q = (u - du) / 1.2; P.update(feet=FL - 340 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("HOP!", PXC, 200, 120, TEAL, u - du)
    kq = u - du - 0.25
    if 0 < kq < 1.2: Kd.update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xn = at(BENCH_U); nu = BENCH_U + PAPA_LAG
    if -500 < xn < W + 500: sc.back.append(lambda img, d: bench(d, xn + 220, FL + 10))
    if nu < u < nu + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - nu)
        sc.over.append(lambda img, d: ST.dizzy(d, PXC, 300, t, 110, 5))
    ox, oy = sx - 130 + 30 * math.sin(u * 2), FL - 530 + 30 * math.sin(u * 3)
    okw = dict(fly=1.0, arm=150, arm_l=-150, look=(30, 20))
    if 40.4 < u < 44.4:
        q = u - 40.4
        if q < 0.8: ox, oy = arc((sx - 130, FL - 530), (sx - 60, FL - 200), q / 0.8, 60)
        elif q < 2.4:
            qq = (q - 0.8) / 1.6; ox, oy = (sx - 60) + (300 - (sx - 60)) * ease(qq), FL - 200 - 200 * math.sin(math.pi * qq); okw.update(brows=1, mouth=0.8)
            if qq < 0.6: sc.word("TOO FAST!", 1450, 640, 110, RED, q - 0.8)
        else:
            qq = (q - 2.4) / 1.6; ox, oy = 300 + (sx - 130 - 300) * ease(qq), FL - 530
    owl_at(sc, ox, oy, z=3, **okw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT BOOT!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_boot(u + 2.0), WX + 300); frog_boot(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.leaf = True
    owl_at(sc, 600, 560 + 20 * math.sin(t * 3), fly=1.0, arm=150, arm_l=-150)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            d.polygon([(cx, cy - 90 * s), (cx + 60 * s, cy + 10 * s), (cx, cy + 80 * s), (cx - 60 * s, cy + 10 * s)], fill=(110, 180, 250), outline=OUTL)
            d.ellipse([cx - 60 * s, cy - 10 * s, cx + 60 * s, cy + 80 * s], fill=(110, 180, 250), outline=OUTL, width=5); d.ellipse([cx - 30 * s, cy + 10 * s, cx - 10 * s, cy + 40 * s], fill=(255, 255, 255))
        else:
            col = (255, 255, 255) if i == 1 else (255, 170, 40)
            d.polygon([(cx - 50 * s, cy - 80 * s), (cx + 50 * s, cy - 80 * s), (cx + 40 * s, cy + 90 * s), (cx - 40 * s, cy + 90 * s)], fill=(235, 245, 255), outline=OUTL)
            d.polygon([(cx - 46 * s, cy - 30 * s), (cx + 46 * s, cy - 30 * s), (cx + 38 * s, cy + 84 * s), (cx - 38 * s, cy + 84 * s)], fill=col)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What is ice made of?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Water"), ("B", "Milk"), ("C", "Juice")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "WATER! Frozen water!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Ollie carries Froggy back through the air ----------------
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "pond"
    if u < GRAB_U:
        bx = 1300 + 300 * u / GRAB_U; by = FL - 10
        O_x, O_y = arc((300, 300), (bx, FL - 200), clamp((u - SWOOP_U) / (GRAB_U - SWOOP_U)), -80) if u > SWOOP_U else (300, 300 + 20 * math.sin(t * 3))
        okw = dict(fly=1.0, arm=170, arm_l=-170, look=(30, 20))
    elif u < SET_U:
        q = (u - GRAB_U) / (SET_U - GRAB_U)
        bx = 1660 - 1000 * ease(q); by = FL - 10 - 420 * math.sin(math.pi * q) ** 0.6
        O_x, O_y = bx + 10, by - 150 + 10 * math.sin(t * 8); okw = dict(fly=1.0, arm=150, arm_l=-150, look=(-20, 30), laugh=q > 0.3)
        if q < 0.5: sc.word("UP, UP!", min(bx + 250, W - 330), by - 300, 100, BROWN, q * 3)
    else:
        bx, by = 660, FL - 10; O_x, O_y = 860, FL; okw = dict(fly=0.0, arm=160, arm_l=-160, laugh=True, look=(-20, 0))
    sc.mid.append(lambda img, d: boot(d, bx, by, 1.0))
    if GRAB_U <= u < SET_U:
        sc.mid.append(lambda img, d: [d.line([(bx - 30 + 30 * k, by - 150), (O_x - 20 + 20 * k, O_y - 40)], fill=RED, width=5) for k in range(2)])
    F = sc.actor("frog", "frog", bx - 20, by - 120 + 4 * math.sin(t * 6), FS * 0.84, z=6, noshadow=True, arm=170 if u > 4 else 150, arm_l=-170 if u > 4 else -150, laugh=True)
    owl_at(sc, O_x, O_y, z=7, noshadow=u < SET_U, **okw)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1500, 500, 100, GREEN, u - GRAB_U)
    if SET_U < u < SET_U + 2.0: sc.word("SOFT LANDING!", 900, 300, 100, GREEN, u - SET_U)
    px = -300 + 640 * clamp((u - 7.0) / 2.0); kx = -500 + 560 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), skate=True)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), skate=True)
    sc.leaf = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1100 + 90 * k, 220 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, OLLIE, GO!", u + 0.6, BROWN, y=300))

# ---------------- gold star medals ----------------
@v
def V_medals(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["ollie"].update(x=1240, feet=FL, z=3, noshadow=False)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=360); sc.A["frog"].update(x=560)
    St = sc.A["star"]
    who_x = {"kid": 360, "papa": 760, "frog": 560, "ollie": 1240}
    cur = None
    for st, who in MED_T:
        if st - 1.0 < u < st + 0.4: cur = who
    if cur: St.update(x=who_x[cur] + 120, feet=420, rot=0.3 * math.sin(t * 6))
    elif u > 7.6: St.update(x=960, feet=300 + 20 * math.sin(t * 3), rot=t * 2)
    def medals(img, d):
        for st, who in MED_T:
            if u < st: continue
            a = sc.A[who]
            if who in ("kid", "papa"): x, y = a["x"], B.head_y(a["s"], a["feet"]) + 300 * a["s"]
            elif who == "frog": x, y = a["x"], a["feet"] - 70
            else: hx, hy = S.ollie_head(a["x"], a["feet"], a["s"]); x, y = hx, hy + 150
            medal(d, x, y, 0.7 if who != "frog" else 0.5, t)
    sc.over.append(medals)
    for st, who in MED_T:
        if st < u < st + 1.2: sc.A[who].update(laugh=True, arm=170, arm_l=-170) if who != "frog" else sc.A[who].update(feet=hop(u - st, 6, 60))
    if u > 8.4:
        sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 200, "ALL STARS!", 140, pop(u - 8.4, 0.3)))
        for nm in ("kid", "papa", "ollie"): sc.A[nm].update(laugh=True, arm=170, arm_l=-170)
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (u - 8.4) % 2.5, 40, seed=3))

# ---------------- skating train ----------------
@v
def V_train(sc):
    u, t = sc.u, sc.t; cast(sc)
    base = 960 + 520 * math.sin(u * 0.55); dirn = math.cos(u * 0.55) >= 0
    order = [("kid", 0), ("papa", 1), ("ollie", 2)]
    for nm, k in order:
        off = (-k * 300 if dirn else k * 300) + (220 if dirn else -220)
        a = sc.A[nm]; a.update(x=base + off, feet=FL - abs(math.sin(u * 5 + k)) * 14, arm=95, arm_l=-95, tilt=8 if dirn else -8, mirror=dirn if nm != "ollie" else dirn, laugh=True)
        if nm == "ollie": a.update(z=3, noshadow=False)
    sc.A["frog"].update(x=sc.A["kid"]["x"] + (160 if dirn else -160), feet=FL + 5 - abs(math.sin(u * 6)) * 60)
    sc.over.append(lambda img, d: [ST.whoosh_lines(d, sc.A[nm]["x"] + (-240 if dirn else 240), FL - 140, 1 if dirn else -1, 2, 90) for nm in ("kid", "papa", "ollie")])
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SKATING TRAIN!", u + 0.4, PINK, y=300))
    if 4.6 < u < 6.6: sc.word("CHOO-CHOO!", 1300, 170, 100, BLUE, u - 4.6)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        a_ = sc.A[nm]; a_.update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["ollie"].update(x=1150 + 80 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, z=3, noshadow=False, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, turn=(ph / 8) % 1.0 if int(ph / 8) % 4 == 3 else 0.0)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.medals_on = True
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "SKATING PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["ollie"].update(x=1150, feet=FL, z=3, noshadow=False, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False; sc.medals_on = True
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ollie will be back! Hoo-hoo-HOORAY!", 76, BROWN, pop(u - 9.0, 0.3)))
    if 9.0 < u < 12.0: sc.A["ollie"].update(turn=ease(clamp((u - 9.4) / 1.6)), laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "rink"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.gate = False; sc.snowbank = False; sc.snowball = False; sc.leaf = False; sc.medals_on = False
    V[beat](sc)
    if sc.bg == "rink": img = (RINK_OPEN if sc.gate else RINK).copy()
    elif sc.bg == "pond": img = POND.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    if sc.snowbank and not sc.snowball: snowbank(d, SBX + 100, FL + 20)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (170, 195, 225))
    for a in acts:
        if a.get("nodraw"): continue
        if a["kind"] == "papa" and sc.snowball:
            snowbank(d, SBX + 160, FL + 20, 360, 180)
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a.get("skate") and abs(a.get("rot", 0.0)) < 0.5 and not (a["kind"] == "papa" and sc.snowball): skates(d, a)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.snowball: snowball_papa(d, a, t)
            if sc.leaf: leaf_hat(d, a)
        if sc.medals_on and a["kind"] in ("papa", "kid"): medal(d, a["x"], B.head_y(a["s"], a["feet"]) + 300 * a["s"], 0.7, t)
        if sc.medals_on and a["kind"] == "ollie": hx, hy = S.ollie_head(a["x"], a["feet"], a["s"]); medal(d, hx, hy + 150, 0.6, t)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.flash > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 230)), clamp(sc.flash)); d = ImageDraw.Draw(img)
    if sc.veil > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), clamp(sc.veil)); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in DLGT:
            if t0 <= t < t1 and b == beat:
                a_ = sc.A.get(who if who != "all" else "kid")
                if a_ is None or a_.get("hide"): continue
                if a_.get("nodraw") and who == "frog": hx, hy = BOOTX, FL - 260
                elif who == "papa" and abs(a_.get("rot", 0.0)) > 30: hx, hy = a_["x"], a_.get("cy", FL - 300) - 200
                else: hx, hy = ST.head_top(a_)
                hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook: hx = min(hx, W - 530)
                if who == "papa" and sc.leaf: hy -= 60
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1000, 600
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "SPINNING PAPA!", PURP, rw_txt="Earlier that day...")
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
def _rink_bg(cx, cy):
    img = RINK.copy().filter(ImageFilter.GaussianBlur(3))
    rays = B.rays(W, H, (255, 255, 255), (190, 225, 255), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=150)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def _swirl(d, cx, cy, R=420, n=5, a0=0):
    for k in range(n):
        a = a0 + k * 72; r = R + 30 * k
        d.arc([cx - r, cy - r * 0.85, cx + r, cy + r * 0.85], a, a + 55, fill=(255, 255, 255), width=16)
        d.arc([cx - r, cy - r * 0.85, cx + r, cy + r * 0.85], a, a + 55, fill=(140, 120, 230), width=6)

def thumb_a(path):
    """SPINNING PAPA?! - Papa spinning in a swirl of ice, dizzy stars, Barsy amazed, Ollie with his head turned."""
    img = _rink_bg(980, 560); d = ImageDraw.Draw(img)
    _swirl(d, 980, 600, 380, 5, 20)
    for k in range(8): a = k * 0.8; ice_spray(d, 980 + 330 * math.cos(a), 1000, 1 if math.cos(a) > 0 else -1, 0.35, 5)
    L = B.char_layer("papa", 1.02, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(20, -10))
    _stick(img, L, 980, 1180, 14, rot=-14); d = ImageDraw.Draw(img)
    ST.dizzy(d, 980, 220, 0.3, 200, 6)
    ST.whoosh_lines(d, 520, 560, -1, 3, 160); ST.whoosh_lines(d, 1440, 620, 1, 3, 160)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(30, -20)), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 470, 1070, 0.48, 10, 12); d = ImageDraw.Draw(img)
    S.ollie_sticker(img, 0.58, 1660, 1060, 14, t=0.2, arm=160, arm_l=-160, shock=True, mouth=0.9); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SPINNING", "PAPA?!"], 450, 30, [140, 175], [(255, 255, 255), (170, 130, 255)])
    B.bubble(d, 1690, 90, "WHEEE!", PURP, 1.15)
    return S.thumb_save(img, path)

def thumb_b(path):
    """SNOWBALL PAPA?! - Papa stuck in a giant snowball with skates poking out, puffs of snow."""
    img = _rink_bg(980, 520); d = ImageDraw.Draw(img)
    puffs(d, 980, 560, 0.7, 12, 470)
    a = dict(x=980, feet=1200, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(0, -10)), 980, 1100, 14); d = ImageDraw.Draw(img)
    snowball_papa(d, a, 0.0)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.ollie_sticker(img, 0.55, 1650, 1060, 14, t=0.2, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SNOWBALL", "PAPA?!"], 460, 30, [140, 175], [(255, 255, 255), (130, 190, 255)])
    B.bubble(d, 1700, 90, "POOF!", BLUE, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """FLYING PAPA?! - Papa stretched out flying behind the little penguin skate-helper, Ollie flying next to him."""
    img = _rink_bg(980, 560); d = ImageDraw.Draw(img)
    helper(d, 1420, 1000, 1.3)
    L = B.char_layer("papa", 0.95, mirror=True, mouth=1.0, arm=175, arm_l=-175, look=(30, 0)).rotate(-75, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox(); L = L.crop(bb)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(29)); W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(860 - L.width / 2), int(720 - L.height / 2)); img.paste(W2, pos, W2); img.paste(L, pos, L); d = ImageDraw.Draw(img)
    ST.whoosh_lines(d, 300, 640, -1, 4, 220)
    S.ollie_sticker(img, 0.5, 1580, 560, 14, t=0.2, fly=1.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 220, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLYING", "PAPA?!"], 400, 30, [160, 185], [(255, 255, 255), TEAL])
    B.bubble(d, 1700, 90, "ZOOM!", ORANGE, 1.2)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_ice_skating_mix_up", (W, H))
