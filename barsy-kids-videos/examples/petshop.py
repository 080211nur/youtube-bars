"""Papa's Pet Shop Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-30, third long video of the day: POM THE PANDA helps
out IN TOWN at the pet shop).
Setting: a bright PET SHOP on Main Street (aqua wall with paw prints, a PET SHOP sign, a shelf of pet food and toys, a
fish tank, a hanging bird cage with a red parrot, a glass door to the street, a puppy pen); the Main Street strip
(bike.strip_bg shops) for the chase.
Story: pet shop day! PLAN feed / brush / bath / play = HAPPY PETS! -> a black-and-white ball rolls in and three puppies
chase it: Pom! -> SONG 1 "Pet Shop Day" -> Pom rolls past the pen and 5 puppies pop up, we count -> TRY 1 the treats: all
the puppies jump on Papa = PUPPY PAPA -> TRY 2 the bath: the puppy shakes = SOAKED PAPA (bubbles on his head) -> call &
response WOOF! MEOW! ROLL! -> which pet carrier is Froggy in? -> TRY 3 the giant hamster wheel: Pom gives it a push,
Papa loops the loop = HAMSTER PAPA (puffy cheeks full of seeds, the hook) -> sub BONK -> TRY 4 the kitten brush: the
fluff flies = FLUFFY PAPA -> sad -> Pom's tips: GENTLE hands / SOFT voice / SLOW moves / TOGETHER -> SONG 2 "Ten Little
Paws" -> TWIST the parrot flaps out of its cage and flies out of the door with Froggy hanging on -> CHASE down Main
Street (dog toys HOP, a long leash DUCK, puddle SLIDE, dog-wash suds = SUDSY PAPA) -> QUIZ "Which pet says TWEET?" -> the
parrot flies back in, Pom bounces up as a ball, the parrot lands on his pom-pom and Froggy lands on Papa's head -> do
it right together: happy pets -> roly-poly pet dance -> reprise party -> outro.
Hook (first 5 s): HAMSTER PAPA! -> "How did THIS happen?!" -> "Earlier that day..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import long_kit as LK
import garden as GD
import bike as BK
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
swish, roll, rumble, giggle, pboing = LK.swish, LK.roll, LK.rumble, LK.giggle, LK.pboing
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
PMC = LK.PMC
PUP = [(225, 175, 110), (250, 245, 240), (170, 120, 80), (240, 210, 160), (200, 200, 205)]
PUP_D = [(170, 120, 70), (200, 185, 170), (120, 80, 50), (200, 160, 100), (150, 150, 160)]
KIT = [(255, 170, 90), (215, 215, 225), (245, 235, 225)]
PARROT = (235, 65, 55)
WOOD = (200, 150, 100); WOOD2 = (160, 110, 70)
WATER = (120, 190, 240)

W, H = 1920, 1080
FL = 950
PX, PS = 860, 0.74
BX, KS = 300, 0.62
FX, FS = 470, 0.5
NX, NS = 1230, 0.42                 # Pom
SHADOW = (160, 200, 205)

mel = S.mel
SONG1 = [
    mel("Woof, woof, woof, the pup ~pies play,", "D5 D5 D5 F#5 A5 F#5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Meow, meow, meow, it's pet shop day!", "E5 E5 G5 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Fish go swim ~ming round and round,", "F#5 F#5 A5 D6 C#6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pom goes roll ~ing on the ground!", "B5 A5 G5 F#5 E5 F#5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Feed them, brush them, gen ~tle hands,", "D5 F#5 A5 D6 C#6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pets are hap ~py, clap your hands!", "G5 F#5 E5 D5 E5 F#5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pat, pat, pat, and tweet, tweet, tweet,", "A5 A5 B5 A5 F#5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pet shop day is ex ~tra sweet!", "D6 C#6 B5 A5 F#5 E5 D5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, lit ~tle paws go tap,", "D5 F#5 A5 A5 G5 F#5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, kit ~ty takes a nap!", "E5 G5 B5 B5 A5 G5 F#5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, pup ~pies want to run,", "F#5 A5 C#6 C#6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Pom rolls by, it's so much fun!", "G5 F#5 E5 D5 E5 F#5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the par ~rot sings,", "A5 A5 B5 C#6 B5 A5 F#5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, it flaps its wings!", "F#5 G5 A5 F#5 E5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Count the paws from one to ten,", "A4 D5 F#5 A5 G5 F#5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go count them all a ~gain!", "E5 F#5 G5 A5 B5 C#6 D6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Pet shop day, let's play a ~gain!", "D5 F#5 A5 D6 C#6 A5 D6", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 104, 124
CH = ("D", "G", "A", "D")
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("arrive", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 12.0), ("try1", 20.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 16.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 22.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
GO3, PUSH3, LOOP3, STOP3 = 0.6, 2.0, 2.6, 5.4          # try3 (the giant hamster wheel)
HOOK_BEAT, HOOK_U = "try3", 4.6
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "HAMSTER PAPA!", ORANGE, 1100, 520, "Earlier that day..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Pet shop day!"), ("open", 3.8, "papa", "We're helping today!"), ("open", 7.0, "kid", "Woof! Meow!"),
    ("plan", 0.6, "papa", "Feed them, brush them..."), ("plan", 4.4, "kid", "...a bath..."), ("plan", 8.4, "star", "And PLAY!"),
    ("arrive", 0.6, "kid", "What's that ball?"), ("arrive", 6.2, "pom", "Roly-poly... HI!"), ("arrive", 8.6, "pom", "The puppies chased me!"),
    ("arrive", 11.0, "kid", "Pom! You can help!"), ("arrive", 13.2, "papa", "Welcome, Pom!"),
    ("count", 0.4, "pom", "Peekaboo, puppies!"), ("count", 9.0, "kid", "FIVE puppies!"),
    ("try1", 0.2, "papa", "Treats for puppies!"), ("try1", 3.6, "kid", "Here they come!"), ("try1", 7.0, "pom", "A PUPPY PAPA!"),
    ("try1", 10.2, "papa", "Ha ha! It tickles!"), ("try1", 13.6, "frog", "Ribbit! Lick, lick!"), ("try1", 16.6, "kid", "Ha ha ha!"),
    ("try2", 0.2, "papa", "Bath time, puppy!"), ("try2", 3.0, "pom", "Uh-oh... shake!"), ("try2", 5.8, "kid", "Papa's all wet!"),
    ("try2", 8.6, "pom", "A SOAKED PAPA!"), ("try2", 11.8, "papa", "Bubbles on my head!"), ("try2", 15.2, "kid", "Ha ha! Splish, splash!"),
    ("try2", 17.8, "frog", "Ribbit! Bubbles!"),
    ("callresp", 0.6, "pom", "Say it with us!"), ("callresp", 4.6, "pom", "Now MEOW!"), ("callresp", 8.6, "kid", "And... ROLL!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "pom", "In a pet box!"), ("froggy", 7.0, "pom", "Which box?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "pom", "Hee-hee!"),
    ("try3", 0.2, "papa", "Watch me, hamster!"), ("try3", 7.0, "kid", "Papa looped!"),
    ("try3", 9.4, "pom", "A HAMSTER PAPA!"), ("try3", 12.4, "frog", "Ribbit! Round and round!"), ("try3", 15.0, "papa", "Mmm... seeds!"),
    ("try3", 18.2, "pom", "Ha ha! Puffy cheeks!"),
    ("try4", 0.4, "papa", "Brush the kitten!"), ("try4", 4.0, "kid", "So much fluff!"), ("try4", 7.6, "kid", "Papa's a cloud!"),
    ("try4", 10.0, "frog", "Ribbit! Fluffy!"), ("try4", 12.6, "pom", "A FLUFFY PAPA!"), ("try4", 15.6, "papa", "Ah... ah... CHOO!"),
    ("sad", 1.0, "papa", "Pets are too tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "pom", "Four easy tips!"), ("lesson", 3.6, "pom", "Gentle hands, soft voice..."), ("lesson", 7.2, "pom", "...slow moves, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Teamwork!"), ("lesson", 18.2, "pom", "Let's count paws!"),
    ("twist", 0.6, "kid", "Hello, parrot!"), ("twist", 2.6, "frog", "Ribbit! Hi, birdie!"), ("twist", 5.6, "kid", "The cage is open!"),
    ("twist", 8.6, "papa", "Froggy, hold on!"), ("twist", 11.4, "pom", "Follow that bird!"), ("twist", 13.4, "pom", "Hee-hee... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "pom", "Dog toys! HOP!"), ("chase", 12.4, "kid", "A long leash!"),
    ("chase", 16.6, "pom", "DUCK!"), ("chase", 22.0, "kid", "A puddle!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "pom", "Suds! Look out!"), ("chase", 36.6, "papa", "I'm all sudsy!"), ("chase", 40.4, "pom", "Roly-poly... ROLL!"),
    ("land", 0.8, "kid", "Here they come!"), ("land", 5.4, "pom", "Hee-hee! A nest?"), ("land", 8.0, "frog", "Wheee!"),
    ("land", 11.2, "kid", "Froggy's flying!"), ("land", 14.2, "papa", "Got you, Froggy!"),
    ("final", 0.6, "kid", "Gentle hands!"), ("final", 3.4, "papa", "Soft brushing..."), ("final", 6.4, "pom", "Slow and nice!"),
    ("final", 10.2, "star", "Happy pets!"), ("final", 16.4, "kid", "We did it TOGETHER!"),
    ("dance", 1.8, "pom", "Roly-poly dance!"), ("dance", 5.0, "kid", "Woof! Woof!"), ("dance", 9.2, "pom", "Hee-hee!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- drawing helpers ----------------
def xf(x, y, s, rot=0.0, mirror=False):
    sg = -1 if mirror else 1; ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda px, py: (x + (sg * px * ca - py * sa) * s, y + (sg * px * sa + py * ca) * s)
def ell(P, cx, cy, rx, ry, n=28): return [P(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]
def poly(d, pts, fill, w=5):
    d.polygon(pts, fill=fill); d.line(pts + pts[:1], fill=OUTL, width=w, joint="curve")
def dark(c, k=0.8): return tuple(int(v * k) for v in c)

# ---------------- the pets ----------------
def puppy(d, x, base, s=1.0, k=0, t=0.0, mirror=False, happy=True, rot=0.0, lick=False):
    """a cute puppy facing right (mirror = left) standing on base; k picks the colour."""
    P = xf(x, base, s, rot, mirror); c, cd = PUP[k % 5], PUP_D[k % 5]; lw = max(2, int(5 * s))
    wag = 25 * math.sin(t * 14 + k)
    d.line([P(-62, -80), P(-96, -122 + wag * 0.4), P(-104, -150 + wag)], fill=OUTL, width=int(22 * s), joint="curve")
    d.line([P(-62, -80), P(-96, -122 + wag * 0.4), P(-104, -150 + wag)], fill=c, width=int(12 * s), joint="curve")
    for lx in (-42, -18, 22, 46): poly(d, [P(lx - 11, -40), P(lx + 11, -40), P(lx + 11, 0), P(lx - 11, 0)], c, lw)
    poly(d, ell(P, 0, -72, 72, 46), c, lw)
    if k % 2 == 0: poly(d, ell(P, -22, -86, 26, 20, 16), cd, max(2, int(3 * s)))
    poly(d, ell(P, 58, -140, 56, 52), c, lw)
    poly(d, ell(P, 86, -118, 32, 22, 18), (255, 245, 235), max(2, int(4 * s)))
    nx, ny = P(112, -126); d.ellipse([nx - 11 * s, ny - 9 * s, nx + 11 * s, ny + 9 * s], fill=OUTL)
    for ex in (42, 76):
        ex_, ey_ = P(ex, -150); d.ellipse([ex_ - 8 * s, ey_ - 9 * s, ex_ + 8 * s, ey_ + 9 * s], fill=OUTL); d.ellipse([ex_ - 3 * s, ey_ - 6 * s, ex_ + 2 * s, ey_ - 1 * s], fill=(255, 255, 255))
    if happy or lick:
        tx, ty = P(92, -100); d.ellipse([tx - 10 * s, ty - 4 * s, tx + 10 * s, ty + (22 if lick else 14) * s], fill=(255, 120, 150), outline=OUTL, width=2)
    for ex, sw in ((18, -1), (98, 1)):
        fl = 6 * math.sin(t * 10 + ex)
        poly(d, [P(ex - 14, -178), P(ex + 14, -180), P(ex + 16 + sw * 6, -120 + fl), P(ex - 8 + sw * 6, -118 + fl)], cd, max(2, int(4 * s)))
def kitten(d, x, base, s=1.0, k=0, t=0.0, mirror=False, rot=0.0):
    P = xf(x, base, s, rot, mirror); c = KIT[k % 3]; lw = max(2, int(5 * s))
    sw = 20 * math.sin(t * 4 + k)
    d.line([P(-50, -40), P(-90, -80), P(-80 + sw, -140)], fill=OUTL, width=int(20 * s), joint="curve"); d.line([P(-50, -40), P(-90, -80), P(-80 + sw, -140)], fill=c, width=int(11 * s), joint="curve")
    poly(d, ell(P, 0, -50, 60, 44), c, lw)
    for lx in (-30, 30): poly(d, ell(P, lx, -8, 18, 10, 12), c, max(2, int(3 * s)))
    poly(d, ell(P, 34, -118, 50, 44), c, lw)
    for ex in (8, 60): poly(d, [P(ex - 20, -146), P(ex + 18, -150), P(ex - 2, -192)], c, lw); poly(d, [P(ex - 10, -150), P(ex + 8, -152), P(ex - 2, -176)], (255, 180, 190), 1)
    if k % 3 == 0:
        for j in range(3): d.line([P(-20 + 16 * j, -92), P(-14 + 16 * j, -60)], fill=dark(c, 0.8), width=max(2, int(5 * s)))
    for ex in (20, 50):
        ex_, ey_ = P(ex, -124); d.ellipse([ex_ - 7 * s, ey_ - 8 * s, ex_ + 7 * s, ey_ + 8 * s], fill=OUTL)
    nx, ny = P(40, -106); d.polygon([(nx - 7 * s, ny - 4 * s), (nx + 7 * s, ny - 4 * s), (nx, ny + 4 * s)], fill=(255, 130, 160))
    for j in (-1, 1):
        d.line([P(40, -102), P(90, -108 + 10 * j)], fill=OUTL, width=2); d.line([P(40, -102), P(-6, -108 + 10 * j)], fill=OUTL, width=2)
def hamster(d, x, base, s=1.0, t=0.0, mirror=False, cheeks=False):
    P = xf(x, base, s, 0, mirror); c = (235, 170, 95); lw = max(2, int(4 * s))
    for ex in (-30, 30): poly(d, ell(P, ex, -112, 18, 18, 12), (255, 190, 190), lw)
    poly(d, ell(P, 0, -60, 66, 60), c, lw)
    poly(d, ell(P, 0, -40, 44, 38, 18), (255, 240, 220), max(2, int(3 * s)))
    if cheeks:
        for sx in (-1, 1): poly(d, ell(P, sx * 50, -64, 28, 24, 14), (255, 230, 200), max(2, int(3 * s)))
    for ex in (-20, 20):
        ex_, ey_ = P(ex, -80); d.ellipse([ex_ - 6 * s, ey_ - 7 * s, ex_ + 6 * s, ey_ + 7 * s], fill=OUTL)
    nx, ny = P(0, -66); d.ellipse([nx - 6 * s, ny - 4 * s, nx + 6 * s, ny + 4 * s], fill=(255, 130, 160))
def parrot(d, x, y, s=1.0, flap=0.0, mirror=False):
    GD.bird(d, x, y, 1.6 * s, flap, PARROT, mirror)
    sx = -1 if mirror else 1
    for j, c in enumerate(((60, 170, 240), (255, 210, 60))):
        d.polygon([(x - sx * 40 * s * 1.6, y), (x - sx * (95 + 12 * j) * s * 1.6, y + (18 - 22 * j) * s), (x - sx * 80 * s * 1.6, y + (30 - 10 * j) * s)], fill=c, outline=OUTL)
def fish(d, x, y, s=1.0, col=ORANGE, right=True, t=0.0):
    sx = 1 if right else -1; w = 40 * s; h = 26 * s; wag = 6 * s * math.sin(t * 10)
    d.polygon([(x - sx * w * 0.8, y), (x - sx * w * 1.5, y - h * 0.8 + wag), (x - sx * w * 1.5, y + h * 0.8 + wag)], fill=dark(col, 0.85), outline=OUTL)
    d.ellipse([x - w, y - h, x + w, y + h], fill=col, outline=OUTL, width=max(2, int(3 * s)))
    ex = x + sx * w * 0.45; d.ellipse([ex - 6 * s, y - 9 * s, ex + 6 * s, y + 3 * s], fill=(255, 255, 255), outline=OUTL, width=2)
def seeds(d, x, y, n=7, s=1.0, seed=3):
    rnd = random.Random(seed)
    for j in range(n):
        sx_, sy_ = x + rnd.uniform(-60, 60) * s, y + rnd.uniform(-30, 30) * s; a = rnd.uniform(0, 6.3)
        P = xf(sx_, sy_, s, math.degrees(a)); poly(d, ell(P, 0, 0, 14, 8, 10), (90, 80, 70), 2); d.line([P(-8, 0), P(8, 0)], fill=(230, 225, 210), width=2)

# ---------------- props ----------------
def pen(d, x, base, w=420):
    """a low puppy pen (front fence only; draw it in front of the puppies)."""
    for k in range(9): xx = x - w / 2 + w * k / 8; d.rounded_rectangle([xx - 9, base - 150, xx + 9, base], radius=8, fill=(255, 255, 255), outline=OUTL, width=3)
    for yy in (base - 130, base - 50): d.rectangle([x - w / 2 - 10, yy, x + w / 2 + 10, yy + 18], fill=(130, 200, 240), outline=OUTL, width=4)
def treat_bag(d, x, base, s=1.0):
    poly(d, [(x - 80 * s, base), (x + 80 * s, base), (x + 70 * s, base - 200 * s), (x - 70 * s, base - 200 * s)], (255, 190, 80), max(3, int(5 * s)))
    d.rectangle([x - 70 * s, base - 215 * s, x + 70 * s, base - 195 * s], fill=(230, 150, 50), outline=OUTL, width=3)
    bone(d, x, base - 110 * s, s * 0.9)
def bone(d, x, y, s=1.0, rot=0.0, col=(250, 245, 235)):
    P = xf(x, y, s, rot)
    poly(d, [P(-40, -10), P(40, -10), P(40, 10), P(-40, 10)], col, max(2, int(3 * s)))
    for ex in (-42, 42):
        for ey in (-12, 12): poly(d, ell(P, ex, ey, 14, 14, 12), col, max(2, int(3 * s)))
def tub(d, x, base, s=1.0, foam=1.0):
    for sx in (-1, 1): d.ellipse([x + sx * 150 * s - 20 * s, base - 40 * s, x + sx * 150 * s + 20 * s, base], fill=GOLD, outline=OUTL, width=3)
    d.chord([x - 220 * s, base - 300 * s, x + 220 * s, base - 20 * s], 0, 180, fill=(255, 255, 255), outline=OUTL, width=6)
    d.rectangle([x - 225 * s, base - 175 * s, x + 225 * s, base - 150 * s], fill=(255, 255, 255), outline=OUTL, width=5)
    if foam > 0:
        for j in range(9):
            r = (34 + 10 * (j % 3)) * s * foam; bx = x - 190 * s + 47 * s * j; by = base - 180 * s - 10 * s * (j % 2)
            d.ellipse([bx - r, by - r, bx + r, by + r], fill=(235, 245, 255), outline=(150, 190, 230), width=3)
def carrier(d, x, base, s=1.0, col=BLUE, wig=0.0):
    x = x + wig
    d.rounded_rectangle([x - 150 * s, base - 200 * s, x + 150 * s, base], radius=int(30 * s), fill=col, outline=OUTL, width=6)
    d.rounded_rectangle([x - 90 * s, base - 160 * s, x + 90 * s, base - 30 * s], radius=int(20 * s), fill=(60, 60, 75), outline=OUTL, width=4)
    for k in range(5): xx = x - 70 * s + 35 * s * k; d.line([(xx, base - 160 * s), (xx, base - 30 * s)], fill=(220, 220, 230), width=max(2, int(6 * s)))
    d.rounded_rectangle([x - 60 * s, base - 240 * s, x + 60 * s, base - 200 * s], radius=int(16 * s), outline=OUTL, width=max(3, int(10 * s)))
    B.star(d, x + 115 * s, base - 170 * s, 16 * s, YEL)
def wheel(d, cx, cy, R=330, ang=0.0, front=False):
    """the giant hamster play wheel (back = rim + spokes, front = the near rim only)."""
    if not front:
        d.polygon([(cx - 60, cy), (cx + 60, cy), (cx + 220, FL + 10), (cx - 220, FL + 10)], fill=(150, 200, 240), outline=OUTL)
        d.line([(cx - 60, cy), (cx + 60, cy), (cx + 220, FL + 10), (cx - 220, FL + 10), (cx - 60, cy)], fill=OUTL, width=6)
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(235, 245, 255))
        for k in range(10):
            a = ang + k * math.pi / 5
            d.line([(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a))], fill=(200, 210, 230), width=8)
        for k in range(24):
            a = ang * 1.0 + k * math.pi / 12; r0, r1 = R - 30, R
            d.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))], fill=(170, 180, 205), width=6)
        d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(255, 200, 80), outline=OUTL, width=5)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=OUTL, width=30); d.ellipse([cx - R + 4, cy - R + 4, cx + R - 4, cy + R - 4], outline=(255, 120, 150), width=20)
def brush(d, x, y, s=1.0, rot=0.0):
    P = xf(x, y, s, rot)
    poly(d, [P(-14, 0), P(14, 0), P(10, 110), P(-10, 110)], (190, 140, 90), 3)
    poly(d, ell(P, 0, -30, 50, 36, 18), (255, 150, 180), 4)
    for j in range(7): d.line([P(-36 + 12 * j, -50), P(-36 + 12 * j, -76)], fill=OUTL, width=3)
def toys_pile(d, x):
    bone(d, x - 80, FL - 30, 1.4, 20); bone(d, x + 70, FL - 34, 1.3, -30, (255, 210, 120))
    for j, (dx, r, c) in enumerate(((0, 55, RED), (-150, 40, BLUE), (150, 44, GREEN))): d.ellipse([x + dx - r, FL - 2 * r - 10, x + dx + r, FL - 10], fill=c, outline=OUTL, width=5)
    d.ellipse([x - 20, FL - 100, x + 10, FL - 70], fill=(255, 255, 255))
def leash(d, x):
    """two dog walkers' long leash stretched across the street (the dogs at each end)."""
    for sx in (-1, 1):
        d.rectangle([x + sx * 320 - 10, FL - 440, x + sx * 320 + 10, FL], fill=(120, 120, 130), outline=OUTL, width=3)
    d.line([(x - 320, FL - 430), (x, FL - 400), (x + 320, FL - 430)], fill=RED, width=12); d.line([(x - 320, FL - 430), (x, FL - 400), (x + 320, FL - 430)], fill=OUTL, width=3)
    puppy(d, x - 420, FL, 0.8, 2, 0.0, False); puppy(d, x + 420, FL, 0.8, 4, 0.0, True)
def puddle(d, x): BK.puddle(d, x, FL + 10, 460)
def suds(d, x):
    rnd = random.Random(4)
    d.rounded_rectangle([x - 120, FL - 260, x + 120, FL], radius=20, fill=(150, 210, 240), outline=OUTL, width=5)
    B.big_text(d, (x, FL - 200), "DOG WASH", 34, BLUE, 1.0)
    for j in range(22):
        bx, by, r = x + rnd.uniform(-220, 220), FL - rnd.uniform(20, 380), rnd.uniform(26, 52)
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(240, 248, 255), outline=(150, 190, 230), width=3)

# ---------------- Papa gags ----------------
PUP_SPOTS = [(10, -170, 0, 0.9, False, 0), (-235, 70, 1, 0.8, True, 15), (235, 70, 2, 0.8, False, -15), (-100, 330, 3, 0.8, True, 0), (110, 330, 4, 0.8, False, 0)]
def puppies_on(d, a, t):
    """PUPPY PAPA: puppies on his head, his shoulders and hugging his tummy (all licking)."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (dx, dy, k, ps, mir, rot) in enumerate(PUP_SPOTS):
        puppy(d, x + dx * sc_, hy + dy * sc_ + 6 * math.sin(t * 6 + j), ps * sc_, k, t, mir, True, rot, lick=(j % 2 == 0))
def soaked_on(d, a, t):
    """SOAKED PAPA: water drips all over his fur, a big bubble hat and bubbles floating up."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j in range(9):
        dx = (-190 + 47 * j) * sc_; y0 = hy + (60 + 25 * (j % 3)) * sc_ if abs(dx) > 120 * sc_ else hy + 180 * sc_
        ln = (50 + 40 * ((j * 7) % 3)) * sc_ * (1 + 0.15 * math.sin(t * 3 + j))
        d.rounded_rectangle([x + dx - 10, y0, x + dx + 10, y0 + ln], radius=9, fill=WATER); d.ellipse([x + dx - 14, y0 + ln - 14, x + dx + 14, y0 + ln + 10], fill=WATER)
    for j in range(9):
        a_ = math.pi * (1.1 + 0.8 * j / 8); r = (34 + 8 * (j % 3)) * sc_
        bx, by = x + 150 * sc_ * math.cos(a_), hy - 120 * sc_ + 80 * sc_ * math.sin(a_)
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(240, 248, 255), outline=(150, 190, 230), width=3)
    for j in range(4):
        q = (t * 0.6 + j / 4) % 1.0; bx, by, r = x + (-120 + 80 * j) * sc_ + 20 * math.sin(t * 3 + j), hy - 250 * sc_ - 200 * q * sc_, 16 * sc_
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(150, 190, 230), width=3); d.ellipse([bx - r * 0.5, by - r * 0.6, bx - r * 0.1, by - r * 0.2], fill=(255, 255, 255))
def cheeks_on(d, a, t):
    """HAMSTER PAPA: puffy round cheeks full of seeds and little hamster ears."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    puff = 1 + 0.06 * math.sin(t * 6)
    for sx in (-1, 1):
        cx_, cy_, r = x + sx * 112 * sc_, hy + 58 * sc_, 62 * sc_ * puff
        d.ellipse([cx_ - r, cy_ - r * 0.85, cx_ + r, cy_ + r * 0.85], fill=(255, 226, 196), outline=OUTL, width=5)
        d.ellipse([cx_ - r * 0.55, cy_ - r * 0.25, cx_ + r * 0.15, cy_ + r * 0.3], fill=(255, 170, 185))
    seeds(d, x, hy - 200 * sc_, 7, sc_, 5)
def fluffy_on(d, a, t):
    """FLUFFY PAPA: a big cloud of kitten fluff all round him (face still showing)."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    cols = [(255, 215, 170), (230, 230, 238), (255, 244, 232), (250, 200, 150)]
    for ring, (rx, ry, n, rr) in enumerate(((255, 300, 26, 80), (175, 215, 18, 66))):
        for j in range(n):
            a_ = 2 * math.pi * (j + 0.5 * ring) / n; bx = x + rx * sc_ * math.cos(a_) + 6 * math.sin(t * 3 + j); by = hy + 120 * sc_ + ry * sc_ * math.sin(a_)
            r = (rr + 12 * ((j * 7) % 3)) * sc_
            if by + r > f + 10: by = f + 10 - r
            if abs(bx - x) < 175 * sc_ and hy - 165 * sc_ < by < hy + 150 * sc_: continue
            d.ellipse([bx - r - 4, by - r - 4, bx + r + 4, by + r + 4], fill=(200, 185, 175))
            d.ellipse([bx - r, by - r, bx + r, by + r], fill=cols[(j + ring) % 4])
            d.arc([bx - r * 0.6, by - r * 0.6, bx + r * 0.6, by + r * 0.6], 200, 300, fill=(255, 255, 255), width=max(2, int(5 * sc_)))
    for j in range(5):
        q = (t * 0.5 + j / 5) % 1.0; bx, by, r = x + (-200 + 100 * j) * sc_, hy - 300 * sc_ - 120 * q * sc_, 20 * sc_ * (1 - q)
        if r > 2: d.ellipse([bx - r, by - r, bx + r, by + r], fill=(255, 235, 220))
def suds_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74; rnd = random.Random(6)
    for j in range(16):
        bx, by, r = x + rnd.uniform(-220, 220) * sc_, hy + rnd.uniform(-260, 420) * sc_, rnd.uniform(28, 50) * sc_
        if abs(bx - x) < 110 * sc_ and abs(by - hy - 20 * sc_) < 120 * sc_: continue
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(240, 248, 255), outline=(150, 190, 230), width=3)
def dizzy_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]
    for j in range(3): B.star(d, x + 110 * math.cos(t * 5 + j * 2.1), B.head_y(s, f) - 220 * s / 0.74 + 30 * math.sin(t * 5 + j * 2.1), 18, YEL)

# ---------------- backgrounds ----------------
DOOR = (1660, 330, 1880, 830)
CAGEX, CAGEY = 1450, 160
TANK = (60, 330, 520, 640)
def paw(d, x, y, s=1.0, col=(185, 225, 225)):
    d.ellipse([x - 20 * s, y - 14 * s, x + 20 * s, y + 18 * s], fill=col)
    for j, (dx, dy) in enumerate(((-20, -26), (-7, -34), (7, -34), (20, -26))): d.ellipse([x + dx * s - 7 * s, y + dy * s - 8 * s, x + dx * s + 7 * s, y + dy * s + 8 * s], fill=col)
def cage(d, x, y, door=0.0, back=True):
    """a hanging bird cage: dome top at y, bottom at y + 300."""
    if back:
        d.line([(x, 0), (x, y - 40)], fill=OUTL, width=5)
        d.chord([x - 130, y - 40, x + 130, y + 120], 180, 360, fill=(255, 250, 225))
        d.rectangle([x - 130, y + 40, x + 130, y + 280], fill=(255, 250, 225))
        d.line([(x - 100, y + 200), (x + 100, y + 200)], fill=WOOD2, width=10)
        return
    d.arc([x - 130, y - 40, x + 130, y + 120], 180, 360, fill=GOLD, width=8)
    for k in range(9):
        xx = x - 120 + 30 * k
        if door > 0.5 and 3 <= k <= 5: continue
        top = y + 40 - 70 * math.sqrt(max(0, 1 - ((xx - x) / 130) ** 2)); d.line([(xx, top), (xx, y + 280)], fill=GOLD, width=5)
    d.rectangle([x - 140, y + 270, x + 140, y + 300], fill=GOLD, outline=OUTL, width=4)
    d.ellipse([x - 16, y - 70, x + 16, y - 38], outline=GOLD, width=6)
    if door > 0.5: d.rectangle([x + 60, y + 120, x + 140, y + 250], outline=GOLD, width=5)
def make_shop():
    img = Image.new("RGB", (W, H), (205, 240, 238)); d = ImageDraw.Draw(img)
    for yy in range(60, 820, 120):
        for xx in range(60 + 60 * ((yy // 120) % 2), W, 120): paw(d, xx, yy, 0.8)
    d.rounded_rectangle([700, 30, 1220, 140], radius=30, fill=(255, 255, 255), outline=OUTL, width=6)
    B.rainbow_text(d, 960, 85, "PET SHOP", 80, 1.0)
    # shelf of pet food + toys
    d.rectangle([640, 200, 1280, 460], fill=WOOD2, outline=OUTL, width=6)
    for k in range(2): d.rectangle([656, 320 + 124 * k, 1264, 336 + 124 * k], fill=WOOD, outline=OUTL, width=3)
    for k in range(5):
        c = [(255, 190, 80), (140, 200, 255), (255, 160, 190), (170, 230, 140), (255, 210, 120)][k]
        bx = 700 + 120 * k; poly(d, [(bx - 45, 320), (bx + 45, 320), (bx + 38, 222), (bx - 38, 222)], c, 4); bone(d, bx, 272, 0.6)
    for k in range(6): d.ellipse([690 + 100 * k, 382, 750 + 100 * k, 442], fill=RC[k], outline=OUTL, width=4)
    # fish tank on a stand
    x0, y0, x1, y1 = TANK
    d.rectangle([x0 + 20, y1, x1 - 20, 830], fill=WOOD2, outline=OUTL, width=6)
    d.rectangle([x0, y0, x1, y1], fill=(150, 215, 245), outline=OUTL, width=8)
    d.rectangle([x0 + 8, y0 + 8, x1 - 8, y0 + 40], fill=(210, 240, 255))
    d.rectangle([x0 + 8, y1 - 50, x1 - 8, y1 - 8], fill=(240, 210, 150))
    for k in range(5): d.line([(x0 + 60 + 90 * k, y1 - 50), (x0 + 50 + 90 * k + 20 * math.sin(k), y1 - 170 + 20 * (k % 2))], fill=(80, 170, 90), width=10)
    # the door to Main Street
    x0, y0, x1, y1 = DOOR
    d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1], fill=(255, 255, 255), outline=OUTL, width=5)
    sky_ = B.gradient(x1 - x0, y1 - y0, (120, 190, 250), (220, 240, 255)).convert("RGB"); img.paste(sky_, (x0, y0)); d = ImageDraw.Draw(img)
    d.rectangle([x0, y0 + 160, x1, y1 - 120], fill=(255, 215, 140), outline=OUTL, width=3)
    d.rectangle([x0, y1 - 120, x1, y1], fill=(200, 200, 210)); d.line([(x0, y1 - 120), (x1, y1 - 120)], fill=OUTL, width=3)
    d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1], outline=OUTL, width=5); d.ellipse([x0 + 16, (y0 + y1) / 2, x0 + 40, (y0 + y1) / 2 + 24], fill=GOLD, outline=OUTL, width=3)
    d.rounded_rectangle([x0 + 40, y0 + 40, x1 - 40, y0 + 110], radius=14, fill=(255, 255, 255), outline=OUTL, width=4); B.big_text(d, ((x0 + x1) / 2, y0 + 75), "OPEN", 46, GREEN, 1.0)
    # floor
    d.rectangle([0, 808, W, 834], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, 834, W, H], fill=(235, 245, 245)); d.line([(0, 834), (W, 834)], fill=OUTL, width=4)
    for xx in range(0, W, 120):
        for row, yy in enumerate((834, 916, 998)):
            if ((xx // 120) + row) % 2 == 0: d.rectangle([xx, yy, xx + 120, yy + 82], fill=(180, 230, 225))
    return img
SHOP = make_shop()
def strip_bg(scroll): return BK.strip_bg(scroll)

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def woof(mix, st, amp=0.12, f=520.0):
    mix.add(st, K.word([(0, "u"), (0.5, "a"), (1, "u")], [(0, f), (0.4, f * 1.25), (1, f * 0.8)], 0.16, 0.6, int(st * 13) % 40 + 2), amp * 3)
def meow(mix, st, amp=0.1, f=820.0):
    mix.add(st, K.word([(0, "i"), (0.4, "a"), (1, "u")], [(0, f), (0.4, f * 1.3), (1, f * 0.9)], 0.45, 0.6, int(st * 11) % 40 + 2), amp * 3)
def tweet(mix, st, amp=0.08, n=2):
    for k in range(n): mix.add(st + 0.16 * k, S.whistle_slide(2200, 3200, 0.1, amp))
def lick(mix, st, amp=0.08): mix.pop(st, amp); mix.add(st + 0.03, S.whoosh(0.08, amp * 0.8, True, seed=int(st * 9) % 40 + 2))
def squeak(mix, st, amp=0.06, n=3):
    for k in range(n): mix.add(st + 0.12 * k, S.whistle_slide(1700, 2100, 0.07, amp))
def flaps(mix, st, n=3, amp=0.1):
    for k in range(n): mix.add(st + 0.14 * k, S.whoosh(0.1, amp, False, seed=int(st * 7 + k) % 40 + 2))
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.3); mix.chime(T + 1.0, (1174.7, 1480.0, 1760.0), 0.08)
    woof(mix, T + 2.0); meow(mix, T + 2.8); tweet(mix, T + 4.0); woof(mix, T + 7.2); meow(mix, T + 7.9)
    mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["D5", "F#5", "A5", "D6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
IN_A, OPEN_A = 1.2, 5.8
@a
def A_arrive(mix, T):
    ST.bed(mix, T, T + IN_A, "calm", 0.3, 100); mix.chime(T + 0.2, (1568.0, 1318.5), 0.1)
    ST.bed(mix, T + IN_A, T + OPEN_A, "chase", 0.3); rumble(mix, T + IN_A, OPEN_A - IN_A, 0.1)
    for k in range(7): woof(mix, T + IN_A + 0.6 + 0.6 * k, 0.1, [560, 640, 500][k % 3])
    giggle(mix, T + IN_A + 1.0, 0.08, 2); pboing(mix, T + OPEN_A - 0.2, 0.3); roll(mix, T + OPEN_A, 0.14)
    ST.bed(mix, T + OPEN_A, T + 15, "happy", 0.34, 116); chimes(mix, T + 10.6, 0.12); mix.add(T + 11.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["pom"] * 2 + ["all"] * 2, chords=CH)
    b = 60 / BPM1
    for L in L1:
        if L["li"] == 0:
            for k in range(3): woof(mix, L["t0"] + k * 0.5 * b, 0.06)
        if L["li"] == 1:
            for k in range(2): meow(mix, L["t0"] + k * 0.5 * b, 0.05)
        if L["li"] == 3: rumble(mix, L["t0"], 1.6, 0.08)
        if L["li"] == 6: tweet(mix, L["t0"] + 3 * 0.5 * b, 0.05, 3)
COUNT_C = [1.6, 2.8, 4.0, 5.2, 6.4]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104); rumble(mix, T + 1.0, 6.0, 0.06)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("D5", "E5", "F#5", "A5", "D6")); mix.pop(T + st, 0.3); woof(mix, T + st + 0.1, 0.08, 560 + 40 * k)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
JUMP1, PILE1, FROG1 = 1.4, 3.2, 12.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + PILE1, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.tone(T + 0.6, 300, 0.1, 0.1, "wood")
    for k in range(5): woof(mix, T + JUMP1 + 0.3 * k, 0.12, [560, 640, 500, 700, 600][k]); mix.boing(T + JUMP1 + 0.3 * k + 0.1, 0.15)
    mix.thud(T + PILE1, 0.4); mix.add(T + PILE1 + 0.2, whoa(3), 0.8, mouth="papa")
    ST.bed(mix, T + PILE1 + 0.4, T + 20, "happy", 0.3, 116)
    for k in range(16): lick(mix, T + PILE1 + 0.6 + 0.35 * k, 0.08)
    mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 0.8, mouth="papa")
    mix.boing(T + FROG1 + 0.8, 0.3); mix.add(T + 16.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["A6", "F#6", "D6"]): mix.tone(T + 18.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
IN2, SHAKE2 = 1.4, 3.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SHAKE2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + IN2, S.splash(0.6, 0.2, seed=3)); woof(mix, T + IN2 + 0.6, 0.08)
    for k in range(6): mix.add(T + IN2 + 0.8 + 0.25 * k, S.whoosh(0.1, 0.05, True, seed=k + 3))
    mix.add(T + SHAKE2, S.splash(1.4, 0.45, seed=8)); mix.add(T + SHAKE2, S.whistle_slide(900, 1500, 0.6, 0.06))
    for k in range(10): mix.add(T + SHAKE2 + 0.06 * k, S.whoosh(0.06, 0.08, k % 2 == 0, seed=k + 20))
    mix.add(T + SHAKE2 + 0.6, whoa(4), 0.7, mouth="papa"); woof(mix, T + SHAKE2 + 1.2, 0.12)
    ST.bed(mix, T + SHAKE2 + 1.2, T + 21, "happy", 0.3, 112)
    for k in range(8): mix.pop(T + 6.0 + 1.4 * k, 0.12)
    giggle(mix, T + 9.0, 0.1, 3); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): woof(mix, T + 1.6 + 0.9 * k, 0.14, 560 + 60 * k)
    for k in range(3): meow(mix, T + 5.6 + 0.8 * k, 0.12, 820 + 60 * k)
    rumble(mix, T + 9.6, 3.0, 0.1)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
BOXES = [700, 980, 1260]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.tone(T + 2.0, 300, 0.1, 0.1, "wood")
    roll(mix, T + 3.6, 0.12); rumble(mix, T + 4.0, 3.0, 0.08)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.1)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); giggle(mix, T + 14.4, 0.1, 3)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + PUSH3, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5); squeak(mix, T + 0.4, 0.06)
    for k in range(int((PUSH3 - GO3) / 0.25)): mix.tone(T + GO3 + 0.25 * k, 260 + 40 * (k % 2), 0.05, 0.05, "wood")
    roll(mix, T + PUSH3 - 0.4, 0.14); pboing(mix, T + PUSH3, 0.3)
    ST.bed(mix, T + PUSH3, T + STOP3, "chase", 0.34); mix.add(T + LOOP3, S.whistle_slide(500, 1600, STOP3 - LOOP3, 0.08)); rumble(mix, T + LOOP3, STOP3 - LOOP3, 0.14)
    mix.add(T + LOOP3 + 0.4, whoa(6), 0.8, mouth="papa")
    mix.add(T + STOP3 - 0.3, S.whistle_slide(1400, 400, 0.5, 0.08)); mix.thud(T + STOP3, 0.4); S.hit(mix, T + STOP3, 0.4); mix.boing(T + STOP3 + 0.2, 0.3)
    mix.chime(T + STOP3 + 0.6, (1174.7, 1480.0, 1760.0, 2349.3), 0.1); squeak(mix, T + STOP3 + 1.0, 0.07)
    ST.bed(mix, T + STOP3 + 0.6, T + 22, "happy", 0.3, 112); mix.add(T + 7.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.add(T + 9.0 + 2.4 * k, S.whistle_slide(400, 700, 0.3, 0.05))
    giggle(mix, T + 18.6, 0.1, 3); chimes(mix, T + 19.2, 0.12)
    for k in range(4): mix.clap(T + 19.8 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
GO4, POOF4 = 1.6, 5.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + POOF4, "happy", 0.28, 116); S.banner_sfx(mix, T + 0.1, 0.5); meow(mix, T + 0.8, 0.08)
    st = GO4; k = 0
    while st < POOF4: mix.add(T + st, S.whoosh(0.12, 0.06, k % 2 == 0, seed=k % 30 + 2)); st += max(0.1, 0.4 - 0.08 * (st - GO4)); k += 1
    mix.poof(T + POOF4, 0.7); S.hit(mix, T + POOF4, 0.3); meow(mix, T + POOF4 + 0.3, 0.12, 900)
    ST.bed(mix, T + POOF4 + 0.8, T + 19, "happy", 0.3, 112)
    mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + 15.6, B.word([(0, "a"), (0.6, "a"), (0.75, "u"), (1, "u")], [(0, 300), (0.6, 420), (0.75, 520), (1, 300)], 0.7, 0.8, 11) if hasattr(B, "word") else whoa(9), 0.8, mouth="papa")
    mix.poof(T + 16.4, 0.5)
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["F#5", "E5", "D5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("GENTLE hands", 1.0, 3.0), ("SOFT voice", 3.6, 5.0), ("SLOW moves", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); giggle(mix, T + 1.2, 0.08, 3); meow(mix, T + 2.0, 0.05); roll(mix, T + 18.4, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["pom"] * 2 + ["all"] * 6, chords=CH)
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.15); mix.tone(ht, NOTE[["D5", "E5", "F#5", "G5", "A5", "B5", "C#6", "D6", "E6", "F#6"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, OUT_U, AWAY_U = 2.0, 4.6, 8.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + OUT_U, "happy", 0.32, 112); tweet(mix, T + 0.8, 0.08, 3); mix.boing(T + HOPIN_U, 0.5)
    mix.tone(T + OUT_U - 0.6, 900, 0.1, 0.1, "wood"); flaps(mix, T + OUT_U, 6, 0.12); tweet(mix, T + OUT_U + 0.4, 0.1, 4)
    ST.bed(mix, T + OUT_U, T + AWAY_U, "sneaky", 0.3, 104); flaps(mix, T + 6.0, 6, 0.08)
    ST.bed(mix, T + AWAY_U, T + 16, "chase", 0.34); giggle(mix, T + 13.4, 0.12, 3)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1640; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    for k in range(9): flaps(mix, T + 1.0 + 5.0 * k, 3, 0.06); tweet(mix, T + 3.0 + 5.0 * k, 0.05, 2)
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12)); squeak(mix, T + bu - 0.2, 0.06)
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); woof(mix, T + gu, 0.1)
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.splash(1.0, 0.3, seed=5)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.poof(T + su + 0.05, 0.4)
    for k in range(6): mix.pop(T + su + 0.2 + 0.1 * k, 0.15)
    roll(mix, T + 40.4, 0.18); rumble(mix, T + 41.6, 5.0, 0.1); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T); tweet(mix, T + 11.2, 0.1, 3)
BOUNCE_U, PERCH_U, LANDP_U, HEAD_U = 2.6, 3.8, 4.6, 9.0
CX_, CY_ = 1150, 480
@a
def A_land(mix, T):
    ST.bed(mix, T, T + BOUNCE_U, "chase", 0.3); rumble(mix, T, BOUNCE_U - 0.4, 0.12); flaps(mix, T + 0.4, 6, 0.08)
    pboing(mix, T + BOUNCE_U, 0.4); mix.add(T + BOUNCE_U, S.whistle_slide(600, 1600, 1.0, 0.1))
    tweet(mix, T + PERCH_U, 0.1, 3); mix.chime(T + PERCH_U, (1480.0, 1760.0, 2349.3), 0.1); mix.thud(T + LANDP_U, 0.3)
    ST.bed(mix, T + LANDP_U, T + HEAD_U, "calm", 0.3, 100)
    for k in range(6): mix.tone(T + PERCH_U + 0.6 + 0.7 * k, NOTE[["D6", "C#6", "B5", "A5", "G5", "F#5"][k]], 0.25, 0.06, "glock")
    mix.boing(T + HEAD_U, 0.4); chimes(mix, T + HEAD_U + 0.2, 0.14)
    ST.bed(mix, T + HEAD_U, T + 18, "happy", 0.3, 116); mix.add(T + HEAD_U + 1.0, B.word_yay(), 1.0, mouth="kid")
ALL_F, WIN_F = 9.6, 14.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + ALL_F, "calm", 0.28, 104)
    for k in range(4): mix.tone(T + 0.8 + 0.5 * k, 260, 0.06, 0.05, "wood"); woof(mix, T + 2.0, 0.08)
    for k in range(4): mix.add(T + 3.4 + 0.5 * k, S.whoosh(0.2, 0.05, k % 2 == 0, seed=k + 5))
    meow(mix, T + 5.2, 0.08, 760); squeak(mix, T + 6.6, 0.06); rumble(mix, T + 7.0, 2.0, 0.06)
    ST.bed(mix, T + ALL_F, T + 22, "party", 0.34, 124)
    for k in range(6): woof(mix, T + ALL_F + 0.5 + 0.7 * k, 0.07, 560 + 50 * (k % 3))
    mix.chime(T + WIN_F, (1174.7, 1480.0, 1760.0, 2349.3), 0.12); tweet(mix, T + WIN_F + 0.3, 0.08, 4)
    mix.add(T + 16.8, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 18.0 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(4): rumble(mix, T + 1.0 + 3.0 * k, 1.0, 0.06); woof(mix, T + 2.6 + 3.0 * k, 0.07)
    roll(mix, T + 2.0, 0.12); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"], chords=CH)
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def pm_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("pom", "pom", x, feet, s, **k)
def pm_ball(sc, x, base, ang, s=NS, **kw):
    k = dict(z=5, roll=1.0, laugh=True, noshadow=False); k.update(kw)
    return sc.actor("pom", "pom", x, base, s, rot=ang, cy=S.pom_ball_cy(base, s), **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, pom=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if pom: pm_at(sc, NX, FL, z=3, arm=30 + 8 * br)
def shop_life(sc, t, parrot_in=True, fish_on=True):
    """the tank fish swimming, the parrot in its cage."""
    if fish_on:
        x0, y0, x1, y1 = TANK
        def f(img, d):
            for j in range(4):
                q = (t * (0.08 + 0.02 * j) + j * 0.3) % 2.0; rt = q < 1.0; qq = q if rt else 2 - q
                fish(d, x0 + 60 + (x1 - x0 - 120) * qq, y0 + 90 + 50 * j + 10 * math.sin(t * 2 + j), 0.8, [ORANGE, YEL, PINK, BLUE][j], rt, t)
        sc.back.append(f)
    sc.back.append(lambda img, d: cage(d, CAGEX, CAGEY, 0.0, True))
    if parrot_in: sc.back.append(lambda img, d: parrot(d, CAGEX, CAGEY + 160 + 4 * math.sin(t * 3), 0.9, 0.0, False))
    sc.back.append(lambda img, d: cage(d, CAGEX, CAGEY, 0.0, False))
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.pups = False; sc.wet = False; sc.cheeks = False; sc.fluff = False; sc.suds = False; sc.dizzy = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return SHOP.copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5 or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.fluff: fluffy_on(d, a, t)
    if sc.wet: soaked_on(d, a, t)
    if sc.cheeks: cheeks_on(d, a, t)
    if sc.pups: puppies_on(d, a, t)
    if sc.suds: suds_on(d, a, t)
    if sc.dizzy: dizzy_on(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.pups or sc.wet or sc.fluff or sc.cheeks): hy -= 130
    if who == "pom" and a.get("roll", 0) > 0.5: hy = min(hy, a["feet"] - 330)
    return hx, max(150, hy)

# ---------------- beats ----------------
PENX = 1420
def pen_pups(sc, t, n=3, x=PENX, jump=0.0):
    def f(img, d):
        for j in range(n): puppy(d, x - 160 + 160 * j, FL - 10 - 30 * abs(math.sin(t * 4 + j)) * jump, 0.95, j, t, j % 2 == 1)
    sc.under.append(f); sc.under.append(lambda img, d: pen(d, x, FL + 10, 520))
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False); Kd = sc.A["kid"]; P = sc.A["papa"]; shop_life(sc, t)
    pen_pups(sc, t, 3, PENX, 1.0 if u > 2.0 else 0.0)
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("PET SHOP DAY!", 1000, 300, 110, TEAL, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    if u > 7.0: sc.word("WOOF! MEOW!", 1300, 480, 100, ORANGE, u - 7.0)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Pet Shop!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); shop_life(sc, sc.t); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: bone(d, cx, cy + 10, 1.1)
    elif k == 1: brush(d, cx, cy + 10, 0.9, 30)
    elif k == 2: tub(d, cx, cy + 70, 0.32)
    elif k == 3: d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=RED, outline=OUTL, width=5); d.ellipse([cx - 22, cy - 26, cx - 4, cy - 8], fill=(255, 255, 255))
    else: heart(d, cx - 20, cy + 10, 40, PINK); paw(d, cx + 40, cy + 30, 0.8, ORANGE)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False); shop_life(sc, t)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["FEED", "BRUSH", "BATH", "PLAY", "HAPPY PETS!"], plan_icon, TEAL))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= HAPPY PETS!", 80, TEAL, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

def arrive_xy(u):
    """the ball (Pom) zig-zags round the shop with the puppies after it."""
    q = (u - IN_A) / (OPEN_A - IN_A)
    return 1900 - 900 * q + 180 * math.sin(q * 9)
@v
def V_arrive(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False); P = sc.A["papa"]; Kd = sc.A["kid"]; shop_life(sc, t)
    Kd.update(x=330, look=(40, 0)); P.update(x=700, look=(40, 10), mirror=False); sc.A["frog"].update(x=470)
    if u < IN_A:
        pen_pups(sc, t, 3)
        if u > 0.2: sc.word("DING-DONG!", 1770, 260, 80, ORANGE, u - 0.2)
    elif u < OPEN_A:
        bx = arrive_xy(u); pm_ball(sc, bx, FL, (u - IN_A) * 400, z=6)
        def pups(img, d):
            for j in range(3):
                px_ = arrive_xy(max(IN_A, u - 0.5 - 0.35 * j)) + 120
                puppy(d, px_, FL + 5 - 40 * abs(math.sin(t * 9 + j)), 0.95, j, t, True)
        sc.over.append(pups); sc.under.append(lambda img, d: pen(d, PENX, FL + 10))
        P.update(arm=170, arm_l=-170, mouth=0.9, brows=1, laugh=u > IN_A + 1.5); Kd.update(arm=170, arm_l=-170, laugh=u > IN_A + 1.2)
        if u < IN_A + 2.0: sc.word("WOOF! WOOF!", 1300, 300, 100, ORANGE, u - IN_A)
        else: sc.word("CHASE THE BALL!", 1100, 300, 90, RED, u - IN_A - 2.0)
    else:
        q = u - OPEN_A
        pen_pups(sc, t, 3, PENX, 1.0)
        pm_at(sc, 1020, FL - 50 * abs(math.sin(min(q, 1.6) * 6)) * max(0, 1 - q / 1.6), z=6, mirror=True, laugh=q < 3.0 or u > 11.0, arm=170 if q < 2.4 or u > 13.2 else 95, arm_l=-170 if q < 2.4 or u > 13.2 else -30, look=(-30, 0))
        if q < 2.4: sc.word("POM IS HERE!", 1000, 260, 110, PMC, q)
        P.update(laugh=q > 1.0, arm=150 if u > 13.2 else 95, arm_l=-150 if u > 13.2 else -40)
        if q > 0.6: Kd.update(laugh=True, arm=150, arm_l=-150, feet=hop(u, 6, 30) if 11.0 < u < 12.8 else FL)

@v
def V_song1(sc):
    t = sc.t; cast(sc); shop_life(sc, t); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    pen_pups(sc, t, 3, 1560, 1.0)
    sc.under.append(lambda img, d: kitten(d, 1290, FL + 5, 0.95, 0, t))
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Pm = sc.A["pom"]; Pm.update(x=1080 + 30 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (3, 4):
        q = ((t - L1[3]["t0"]) / (8 * b * 2)) % 1.0; bx = 1100 + 160 * math.sin(q * 2 * math.pi)
        del sc.A["pom"]; pm_ball(sc, bx, FL, -260 * math.sin(q * 2 * math.pi) / (2 * math.pi * NS * S.PM_BALL_R / 360) * 0.6)
    if li in (6, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi)) * 60, arm=170, arm_l=-170)
    sc.over.append(lambda img, d: [paw(d, 150 + 420 * j + 50 * math.sin(t + j), (t * 90 + 230 * j) % 600 + 60, 1.0, RC[j % 6]) for j in range(4)])

CPX = [640, 840, 1040, 1240, 1440]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False); shop_life(sc, t)
    sc.A["kid"].update(look=(30, -10), x=120); sc.A["papa"].update(look=(30, -10), x=430, mirror=True); sc.A["frog"].update(x=270)
    n = sum(1 for st in COUNT_C if u >= st)
    def pups(img, d):
        for k, x in enumerate(CPX):
            if u >= COUNT_C[k]:
                q = clamp((u - COUNT_C[k]) / 0.3); puppy(d, x, FL + 5 - 160 * math.sin(math.pi * q) * (1 if q < 1 else 0) - 20 * abs(math.sin(t * 4 + k)) * (q >= 1), 0.95, k, t, k % 2 == 1)
    sc.under.append(pups)
    if u < 1.0: pm_at(sc, 560, FL, mirror=False, arm=150, arm_l=-150, laugh=True, z=7)
    elif u < 7.6:
        bx = 560 + (u - 1.0) / 6.6 * 1160; pm_ball(sc, bx, FL, -(u - 1.0) * 300, z=7)
    else:
        q = u - 7.6; pm_at(sc, 1720, FL - 40 * abs(math.sin(q * 5)) * max(0, 1 - q), mirror=True, laugh=True, arm=170, arm_l=-170, z=7)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.2: sc.word(str(k + 1), CPX[k], 520, 120, RC[k], u - st)
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: paw(d, x, cy + 10, 0.9, ORANGE)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 300), "5 puppies!", 110, ORANGE, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: treats -> all the puppies jump on Papa = PUPPY PAPA ----------------
CX1 = 900
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=240); F.update(x=370); Pm.update(x=1790, mirror=True)
    badge_ui(sc, 1, "THE TREATS!", ORANGE, None if u < 18.0 else False)
    hy = B.head_y(PS, FL)
    if u < PILE1:
        P.update(x=CX1, mirror=False, arm=150, arm_l=-40, laugh=u < JUMP1, look=(30, -20), mouth=0.9 if u > JUMP1 else None, brows=1 if u > JUMP1 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.over.append(lambda img, d: treat_bag(d, CX1 + 150, hy + 60, 0.5))
        def jumpers(img, d):
            for j, (dx, dy, k, ps, mir, rot) in enumerate(PUP_SPOTS):
                st = JUMP1 + 0.3 * j
                if u < st: puppy(d, 1100 + 140 * j, FL + 5 - 20 * abs(math.sin(t * 6 + j)), 0.95, k, t, True)
                else:
                    q = clamp((u - st) / (PILE1 - st)); x0_, y0_ = 1100 + 140 * j, FL + 5
                    x1_, y1_ = CX1 + dx, hy + dy; xx, yy = arc((x0_, y0_), (x1_, y1_), q, 260)
                    puppy(d, xx, yy, 0.95 + (ps - 0.95) * q, k, t, True, True, rot * q)
        sc.over.append(jumpers)
        if u > JUMP1: sc.word("HERE THEY COME!", 1300, 300, 90, ORANGE, u - JUMP1)
    else:
        r = u - PILE1; sc.pups = True
        x_ = CX1 + (180 * math.sin((r - 4.0) * 0.6) if r > 4.0 else 0)
        P.update(x=x_, feet=FL - 12 * abs(math.sin(r * 5)), mirror=False, arm=150 + 15 * math.sin(r * 6), arm_l=-150 - 15 * math.sin(r * 6), laugh=r > 1.0,
                 mouth=0.9 if r < 1.0 else None, tilt=6 * math.sin(r * 3), blink=r < 0.4)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.5: sc.shake = 5
        if r < 1.4: sc.word("POUNCE!", 1450, 330, 130, ORANGE, r)
        if 1.4 < r < 5.4 and not sc.hook: sc.word("PUPPY PAPA!", 960, 230, 130, ORANGE, r - 1.4)
        if 2.0 < r < 14 and int(r * 3) % 3 == 0: sc.word("LICK!", x_ + 300, 520, 70, PINK, (r * 3) % 1.0 / 3)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: Pm.update(laugh=True, arm=170, arm_l=-170)
        if u > FROG1:
            q = u - FROG1; top = B.head_y(PS, FL) - 330
            fx, fy = arc((370, FL + 5), (x_ + 120, top), clamp(q / 0.8), 300)
            F.update(x=fx if q < 0.8 else x_ + 120, feet=fy if q < 0.8 else top - 8 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.8, arm=150, arm_l=-150)

# ---------------- TRY 2: the puppy bath -> shake! = SOAKED PAPA ----------------
TUBX = 1080
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); Pm.update(x=1720, mirror=True)
    badge_ui(sc, 2, "THE BATH!", BLUE, None if u < 19.0 else False)
    hy = B.head_y(PS, FL)
    sc.mid.append(lambda img, d: tub(d, TUBX, FL + 10, 0.9))
    if u < IN2:
        q = clamp(u / IN2); pxx, pyy = arc((1400, FL + 5), (TUBX, FL - 120), q, 220)
        sc.under.append(lambda img, d: puppy(d, pxx, pyy, 0.95, 1, t, True))
    elif u < SHAKE2:
        sc.under.append(lambda img, d: puppy(d, TUBX, FL - 120, 0.95, 1, t, True, False))
        sc.over.append(lambda img, d: brush(d, TUBX - 120 + 40 * math.sin(u * 9), FL - 260, 0.7, 20))
        if u > SHAKE2 - 0.8: sc.word("SHAKE...", 1450, 360, 90, BLUE, u - SHAKE2 + 0.8)
    else:
        r = u - SHAKE2; jx = 20 * math.sin(u * 50) * max(0, 1 - r / 1.0)
        sc.under.append(lambda img, d: puppy(d, TUBX + jx, FL - 120 + (0 if r < 1.4 else 80 * clamp((r - 1.4) / 0.6)), 0.95, 1, t, True, True))
        if r < 1.0:
            sc.over.append(lambda img, d: [d.ellipse([TUBX - 300 * r * 2 * math.cos(j * 0.7) - 14, FL - 260 - 280 * r * math.sin(j * 0.9 + 0.4) - 14, TUBX - 300 * r * 2 * math.cos(j * 0.7) + 14, FL - 260 - 280 * r * math.sin(j * 0.9 + 0.4) + 14], fill=WATER, outline=OUTL, width=2) for j in range(12)])
            sc.shake = 5
        if r < 1.4: sc.word("SPLASH!", 1450, 330, 130, BLUE, r)
        sc.wet = r > 0.3
        if 1.4 < r < 5.4 and not sc.hook: sc.word("SOAKED PAPA!", 960, 230, 130, BLUE, r - 1.4)
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: Pm.update(laugh=True, arm=170, arm_l=-170)
        if r > 12.8:
            q = r - 12.8; F.update(feet=FL + 5 - abs(math.sin(q * 4)) * 70, laugh=True, arm=150, arm_l=-150)
    P.update(x=800, mirror=False, arm=95 if u < SHAKE2 else 150 + 15 * math.sin(u * 3), arm_l=-60 if u < SHAKE2 else -150, laugh=u < SHAKE2 or u > SHAKE2 + 5.0,
             mouth=0.9 if SHAKE2 < u < SHAKE2 + 2.0 else None, brows=1 if SHAKE2 < u < SHAKE2 + 2.0 else 0, blink=SHAKE2 < u < SHAKE2 + 0.5, look=(30, 10))
    if P.get("mouth") is None: P.pop("mouth", None)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t)
    pen_pups(sc, t, 3, 1600, 1.0 if 1.4 < u < 4.4 else 0.0)
    sc.under.append(lambda img, d: kitten(d, 1340, FL + 5, 0.95, 0, t))
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "WOOF! WOOF!", 160, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "MEOW!", 170, PINK, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "ROLL!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PMC, y=300))
    for nm in ("kid", "papa", "pom"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 8); a_.update(arm=95 + 30 * sw, arm_l=-95 - 30 * sw, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=150, arm_l=-150, tilt=10 * math.sin(u * 4), laugh=True)
        if 9.4 < u < 13.4 and nm != "pom": a_.update(arm=170, arm_l=-170, tilt=20 * math.sin(u * 4), laugh=True)
    if 9.4 < u < 13.4:
        del sc.A["pom"]; pm_ball(sc, 1170 + 120 * math.sin((u - 9.4) * 2), FL, -120 * math.sin((u - 9.4) * 2) / (math.pi * NS * S.PM_BALL_R / 90))

def boxes_x(u):
    if 4.0 < u < 7.0:
        q = u - 4.0; return [x + 130 * math.sin(q * 3.3 + i * 2.1) for i, x in enumerate(BOXES)]
    return list(BOXES)
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t); F = sc.A["frog"]; Pm = sc.A["pom"]
    sc.A["papa"].update(x=450, look=(40, -20)); Pm.update(x=1650, look=(-30, 10), mirror=True); sc.A["kid"].update(x=120, look=(40, -20)); sc.A["frog"].update(x=270)
    wig = 10.4 < u < 11.0; bx_ = boxes_x(u)
    def bxs(img, d):
        for i, x in enumerate(bx_): carrier(d, x, FL + 10, 0.85, [BLUE, PINK, GREEN][i], (10 * math.sin(t * 25)) if (wig and i == 2) else 0.0)
    sc.over.append(bxs)
    top = FL + 10 - 170
    if 3.6 < u < 7.0:
        del sc.A["pom"]; q = u - 3.6; pm_ball(sc, 1650 - 1000 * (0.5 - 0.5 * math.cos(q * 1.85)), FL, q * 380, z=8)
    if u < 1.2: F.update(x=270)
    elif u < 2.0: fx, fy = arc((270, FL + 5), (BOXES[1], top), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=bx_[1], feet=top - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)) - 30, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", BOXES[1], 380, 110, GREEN, u - 11.6)
    if 4.0 < u < 7.0: sc.word("MIX, MIX!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which box is Froggy in?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, BOXES[i], 600, 90, [RED, ORANGE, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", BOXES[2], 560, 90, PINK, u - 10.4)
    if u > 13.6 and "pom" in sc.A: sc.A["pom"].update(laugh=True)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the giant hamster wheel -> loop the loop = HAMSTER PAPA (hook) ----------------
WX, WY, WR = 1060, 570, 330
def papa_phi(u):
    """Papa's angle round the wheel (0 = at the bottom), in radians."""
    if u < PUSH3: return 0.12 * math.sin(u * 8) if u > GO3 else 0.0
    if u < LOOP3: return 0.3 * clamp((u - PUSH3) / (LOOP3 - PUSH3))
    if u < STOP3:
        q = (u - LOOP3) / (STOP3 - LOOP3); return 0.3 + (4 * math.pi - 0.3) * (q ** 1.2)
    return 0.0
def wheel_ang(u):
    if u < GO3: return 0.0
    if u < PUSH3: return -(u - GO3) * 1.2
    if u < STOP3: return -(PUSH3 - GO3) * 1.2 - (u - PUSH3) ** 2 * 2.2
    return -(PUSH3 - GO3) * 1.2 - (STOP3 - PUSH3) ** 2 * 2.2 - (1 - math.exp(-(u - STOP3) * 2)) * 2
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); Pm.update(x=1600, mirror=True)
    badge_ui(sc, 3, "THE BIG WHEEL!", ORANGE, None if u < 20.0 else False)
    wa = wheel_ang(u)
    sc.back.append(lambda img, d: wheel(d, WX, WY, WR, wa))
    sc.over.append(lambda img, d: wheel(d, WX, WY, WR, wa, True))
    sc.under.append(lambda img, d: hamster(d, 1800, FL + 5, 1.0, t, True, u > STOP3))
    hy0 = B.head_y(PS, FL)
    if u < STOP3:
        phi = papa_phi(u); mid = WR - 22 - 280
        mx, my = WX - mid * math.sin(phi), WY + mid * math.cos(phi)
        fast = LOOP3 < u
        P.update(x=mx, feet=my + 280, cy=my, rot=-math.degrees(phi), mirror=False, run=1.0, arm=95 + 30 * math.sin(u * 14), arm_l=-95 - 30 * math.sin(u * 14),
                 mouth=0.9 if fast else None, brows=1 if fast else 0, laugh=u < LOOP3 and u > GO3, noshadow=True)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u < GO3: P.update(rot=0.0, run=0.0, arm=150, arm_l=-150)
        if GO3 < u < PUSH3: sc.word("RUN, RUN!", 1550, 380, 90, ORANGE, u - GO3)
        if u < PUSH3 - 0.6: Pm.update(x=1600)
        elif u < PUSH3:
            del sc.A["pom"]; q = (u - PUSH3 + 0.6) / 0.6; pm_ball(sc, 1600 - (1600 - WX - WR - 120) * q, FL, q * 300, z=6)
        else:
            q = clamp((u - PUSH3) / 0.6); del sc.A["pom"]; pm_ball(sc, WX + WR + 120 + 260 * ease(q), FL, -q * 200, z=6)
            if u > PUSH3 + 0.6: del sc.A["pom"]; pm_at(sc, WX + WR + 380, FL, z=6, mirror=True, arm=170, arm_l=-170, shock=u < LOOP3 + 1.0, laugh=u > LOOP3 + 1.0)
            if u < PUSH3 + 1.2: sc.word("PUSH!", WX + WR + 200, 420, 110, PMC, u - PUSH3)
        if fast:
            sc.word("WHEEEE!", 520, 220, 130, BLUE, u - LOOP3)
            sc.over.append(lambda img, d: [d.arc([WX - WR - 40 - 30 * k, WY - WR - 40 - 30 * k, WX + WR + 40 + 30 * k, WY + WR + 40 + 30 * k], (-math.degrees(t * 8) + 120 * k) % 360, (-math.degrees(t * 8) + 120 * k + 60) % 360, fill=(255, 255, 255), width=10) for k in range(2)])
            Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1, look=(40, -30))
    else:
        r = u - STOP3; sc.cheeks = r > 0.4; sc.dizzy = r < 8.0
        P.update(x=WX, feet=WY + WR - 22, mirror=False, arm=150 + 15 * math.sin(r * 4), arm_l=-150 - 15 * math.sin(r * 4), blink=r < 0.6,
                 laugh=r > 6.0, tilt=8 * math.sin(r * 3) * max(0, 1 - r / 8), noshadow=True, run=1.0 if r > 9.0 else 0.0)
        if r < 0.5: sc.shake = 6
        if r < 1.0: sc.over.append(lambda img, d: seeds(d, WX, WY - 200 + 300 * r, 12, 1.2, 9))
        if 0.4 < r < 4.4 and not sc.hook: sc.word("HAMSTER PAPA!", 960, 150, 120, ORANGE, r - 0.4)
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if "pom" in sc.A: sc.A["pom"].update(x=WX + WR + 380, laugh=r > 1.4, arm=170, arm_l=-170)
        if 9.0 < u < 11.0: sc.word("NIBBLE, NIBBLE!", 520, 260, 80, ORANGE, u - 9.0)
        if 12.0 < u:
            q = u - 12.0; hy2 = B.head_y(PS, WY + WR - 22)
            fx, fy = arc((330, FL + 5), (WX, hy2 - 170), clamp(q / 0.8), 300)
            F.update(x=fx if q < 0.8 else WX, feet=fy if q < 0.8 else hy2 - 170 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.8)

@v
def V_bonk(sc):
    cast(sc); shop_life(sc, sc.t); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: brushing the kittens -> the fluff flies = FLUFFY PAPA ----------------
KTX = 1150
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); Pm.update(x=1720, mirror=True)
    badge_ui(sc, 4, "THE BRUSH!", PINK, None if u < 17.0 else False)
    hy = B.head_y(PS, FL)
    def kits(img, d):
        for j in range(3): kitten(d, KTX + 130 * j, FL + 5, 0.95, j, t, True)
    sc.under.append(kits)
    if u < POOF4:
        sp = 1.0 + 3.0 * clamp((u - GO4) / (POOF4 - GO4)) if u > GO4 else 1.0
        bxx = KTX - 40 + 60 * math.sin(u * 5 * sp)
        P.update(x=880, mirror=False, arm=95 + 20 * math.sin(u * 5 * sp), arm_l=-40, laugh=u < 3.6, mouth=0.9 if u > 3.6 else None, look=(30, 20))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.over.append(lambda img, d: brush(d, bxx, FL - 120, 0.8, 70))
        nn = 0 if u < GO4 else min(30, int((u - GO4) * 8))
        sc.over.append(lambda img, d: [d.ellipse([KTX + 200 * math.sin(u * 2 + j) * (j / 30 + 0.3) - 18, FL - 120 - 40 * j * (0.6 + 0.4 * math.sin(u + j)) - 18, KTX + 200 * math.sin(u * 2 + j) * (j / 30 + 0.3) + 18, FL - 120 - 40 * j * (0.6 + 0.4 * math.sin(u + j)) + 18], fill=[(255, 220, 180), (235, 235, 240), (255, 245, 235)][j % 3], outline=(200, 190, 185), width=2) for j in range(nn)])
        if GO4 < u < 3.6: sc.word("BRUSH, BRUSH!", 1450, 330, 100, PINK, u - GO4)
        if u > 3.6: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1); sc.word("SO MUCH FLUFF!", 1300, 330, 100, ORANGE, u - 3.6)
    else:
        r = u - POOF4; sc.fluff = r > 0.2
        sneeze = 15.6 < u < 16.6
        P.update(x=880, mirror=False, arm=150 if r > 1.0 else 95, arm_l=-150 if r > 1.0 else -95, blink=r < 0.5 or sneeze, laugh=r > 2.0 and not (15.0 < u < 16.6), mouth=0.8 if r < 1.6 or 15.0 < u < 16.6 else None,
                 tilt=(-14 if 15.6 < u < 15.9 else 0), brows=1 if 15.0 < u < 15.6 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.6:
            sc.over.append(lambda img, d: [d.ellipse([880 + 360 * math.cos(j) * (1 - r / 0.6) - 30, hy + 170 + 300 * math.sin(j * 2) * (1 - r / 0.6) - 30, 880 + 360 * math.cos(j) * (1 - r / 0.6) + 30, hy + 170 + 300 * math.sin(j * 2) * (1 - r / 0.6) + 30], fill=(255, 235, 220), outline=(200, 190, 185), width=2) for j in range(12)])
            sc.shake = 5
        if r < 1.4: sc.word("POOF!", 1450, 300, 140, PINK, r)
        if 1.4 < r < 5.4 and not sc.hook: sc.word("FLUFFY PAPA!", 960, 210, 130, PINK, r - 1.4)
        if 15.6 < u < 17.4: sc.word("ACHOO!", 880, 200, 130, ORANGE, u - 15.6); sc.shake = 4 if u < 15.9 else 0
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        Pm.update(laugh=r > 1.0, arm=170, arm_l=-170)
        if r > 3.6:
            q = r - 3.6; top = hy - 330
            fx, fy = arc((330, FL + 5), (880 + 60, top), clamp(q / 0.8), 300)
            F.update(x=fx if q < 0.8 else 940, feet=fy if q < 0.8 else top - 8 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.8)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["pom"].update(x=1150, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)
    sc.under.append(lambda img, d: puppy(d, 1480, FL + 5, 0.95, 0, 0.0, True, False))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t); Pm = sc.A["pom"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    Pm.update(x=1100, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=820); Kd.update(x=520); sc.A["frog"].update(x=650)
    sc.ui.append(LK.steps_ui(u, STEPS))
    sc.under.append(lambda img, d: puppy(d, 1480, FL + 5, 0.95, 0, t, True, u > 1.0))
    if 1.0 < u < 3.6:
        sc.over.append(lambda img, d: heart(d, 1480, 700 - 40 * ((u * 1.2) % 1), 30, PINK)); sc.word("GENTLE...", 1480, 520, 80, PINK, u - 1.0)
        P.update(arm=150, arm_l=-150, laugh=True)
    elif 3.6 <= u < 5.4: sc.word("shh... soft", 1450, 520, 80, BLUE, u - 3.6); Pm.update(arm=170, arm_l=-60)
    elif 5.4 <= u < 7.4:
        del sc.A["pom"]; pm_ball(sc, 1100 + 60 * (u - 5.4), FL, -(u - 5.4) * 60); sc.word("SLOW...", 1450, 400, 90, GREEN, u - 5.4)
    elif 7.4 <= u < 10.6: Pm.update(laugh=True, arm=170, arm_l=-170); sc.word("TOGETHER!", 1100, 300, 90, PURP, u - 7.4)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2 and "pom" in sc.A: sc.A["pom"].update(laugh=True, arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 5)))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); shop_life(sc, t); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 30, 1560, 210], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 510 + 110 * k, 130
            if k < n: q = pop(t - CL_T[k], 0.3); paw(d, x, y, 1.3 * (0.6 + 0.4 * q), RC[k % 6])
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    pen_pups(sc, t, 3, 1600, 1.0 if jump else 0.3)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x, laugh=True, arm=95 + 60 * math.sin(ph * math.pi), arm_l=-95 + 60 * math.sin(ph * math.pi), tilt=8 * math.sin(ph * math.pi), feet=FL - (40 if jump else 0))
    if L is not None and L["li"] == 3:
        del sc.A["pom"]; q = (t - L["t0"]) / (8 * b); pm_ball(sc, 1300 - 500 * math.sin(math.pi * q), FL, 360 * q * 2)
    else: sc.A["pom"].update(x=1150, laugh=True, arm=150 + 20 * math.sin(ph * math.pi), arm_l=-150, feet=FL - (40 if jump else 0))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 510 + 110 * k, 320, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: the parrot flies out of the door with Froggy ----------------
PCY = CAGEY + 160
def bird_xy(u):
    if u < OUT_U: return CAGEX, PCY + 4 * math.sin(u * 3)
    q = u - OUT_U
    if q < 1.2: return arc((CAGEX + 40, PCY), (1150, 300), q / 1.2, 120)
    if q < 2.4: return 1150 + 250 * math.sin((q - 1.2) * 2.6), 300 + 60 * math.sin((q - 1.2) * 5)
    qq = clamp((q - 2.4) / 1.6); return arc((1150 + 250 * math.sin(1.2 * 2.6), 300), ((DOOR[0] + DOOR[2]) / 2, 560), qq, 120)
@v
def V_twist(sc):
    u, t = sc.u, sc.t
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Pm = sc.A["pom"]
    shop_life(sc, t, parrot_in=False)
    P.update(x=700); Kd.update(x=330); Pm.update(x=1090, mirror=False); F.update(x=500)
    bx, by = bird_xy(u); out = u > OUT_U; fl = abs(math.sin(t * 14)) if out else 0.0
    bs = 0.9 * (1 - 0.75 * clamp((u - OUT_U - 2.4) / 1.6)); gone = u > OUT_U + 4.0
    if not gone: sc.over.append(lambda img, d: parrot(d, bx, by, bs, fl, out and bx < 1150 + 250 * math.sin(1.2 * 2.6) and u < OUT_U + 2.4 and math.cos((u - OUT_U - 1.2) * 2.6) < 0))
    if u < HOPIN_U: Kd.update(arm=150, arm_l=-40, laugh=True, look=(60, -40))
    elif u < HOPIN_U + 0.8: fx, fy = arc((500, FL + 5), (CAGEX - 40, CAGEY + 270), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif u < OUT_U: F.update(x=CAGEX - 40, feet=CAGEY + 270, z=9, noshadow=True, laugh=True, arm=150, arm_l=-60)
    elif not gone: F.update(x=bx, feet=by + 150 * bs / 0.9, s=FS * bs / 0.9, z=9, noshadow=True, arm=170, arm_l=-170, mouth=0.9, tilt=10 * math.sin(u * 6))
    else: F.update(nodraw=True)
    if u > OUT_U - 0.6 and u < OUT_U + 1.2: sc.word("CLICK!", CAGEX + 200, CAGEY + 120, 70, GOLD, u - OUT_U + 0.6)
    if u > OUT_U:
        if u < OUT_U + 1.8: sc.word("FLAP! FLAP!", 700, 220, 120, RED, u - OUT_U)
        elif u < AWAY_U + 1.4: sc.word("BYE-BYE, FROGGY!", 1000, 175, 90, GREEN, u - OUT_U - 1.8)
        P.update(arm=170, arm_l=-60, look=(40, -40), brows=1, tilt=-6); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -40), laugh=False)
    if 11.0 < u < 13.4: Pm.update(laugh=True, arm=170, arm_l=-60)
    if u > 13.4:
        P.update(x=700 + 1500 * ease(clamp((u - 14.0) / 1.8)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=400 + 1800 * ease(clamp((u - 14.2) / 1.8)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 14.4) / 1.6)))
        Pm.update(x=1090 + 1300 * ease(clamp((u - 13.6) / 1.6)), run=1.0, mirror=False)

# ---------------- chase down Main Street ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def bird_ahead(sc, x, u, t, z=0):
    y = 300 + 50 * math.sin(u * 1.7)
    sc.back.append(lambda img, d: parrot(d, x, y, 0.8, abs(math.sin(t * 14))))
    sc.actor("frog", "frog", x, y + 130, 0.42, z=z, noshadow=True, arm=170, arm_l=-170, laugh=True, tilt=10 * math.sin(u * 2))
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    bird_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], toys_pile, "back", "HOP!", ORANGE), ("duck", EV[1][1], leash, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], puddle, "under", "SPLASH!", BLUE), ("bump", EV[3][1], suds, "mid", "SUDS!", TEAL)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.suds = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("SUDSY PAPA!", 1450, 430, 110, TEAL, u - su - 0.3)
    if u < 40.4: pm_at(sc, PXC + 440 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=False, run=1.0, arm=95, arm_l=-95, tilt=-8)
    else:
        q = u - 40.4; hx_ = PXC + 440 + 900 * ease(clamp((q - 0.6) / 4.0))
        if q < 0.6: pm_at(sc, PXC + 440, FL, z=5, mirror=False, arm=170, arm_l=-170, laugh=True)
        else: pm_ball(sc, hx_, FL, -(q - 0.6) * 700)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT BIRD!", u + 0.3, RED, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0: parrot(d, cx, cy + 10, 0.9 * s)
    elif i == 1: fish(d, cx, cy, 1.4 * s, ORANGE)
    else: kitten(d, cx - 10 * s, cy + 80 * s, 0.6 * s, 0, 0.0)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.suds = True
    bird_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Which pet says TWEET?", 90, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Bird"), ("B", "Fish"), ("C", "Kitten")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "THE BIRD! TWEET, TWEET!", 100, RED, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; shop_life(sc, t, parrot_in=False)
    LPX, LKX = 1730, 1450
    hy = B.head_y(PS, FL)
    # the parrot flies in from the door side (left of screen) with Froggy, Pom bounces up as a ball
    if u < PERCH_U:
        q = u / PERCH_U; bx = -200 + (CX_ + 200) * q; by = CY_ - 160 * math.sin(math.pi * q * 0.5) + 40 * math.sin(u * 3)
        sc.over.append(lambda img, d: parrot(d, bx, by, 0.8, abs(math.sin(t * 14))))
        sc.actor("frog", "frog", bx, by + 130, 0.42, z=7, noshadow=True, arm=170, arm_l=-170, mouth=0.8)
    if u < BOUNCE_U - 0.3:
        q = u / (BOUNCE_U - 0.3); pm_ball(sc, -400 + (CX_ + 400) * q, FL, -u * 600, z=6)
    elif u < BOUNCE_U:
        pm_ball(sc, CX_, FL + 30 * math.sin(math.pi * (u - BOUNCE_U + 0.3) / 0.3), -u * 600, z=6)
    elif u < LANDP_U:
        q = (u - BOUNCE_U) / (LANDP_U - BOUNCE_U); py = FL - 380 * math.sin(math.pi * q)
        if u < PERCH_U: pm_ball(sc, CX_, py, -u * 600, z=6)
        else: pm_at(sc, CX_, py, z=6, mirror=True, arm=170, arm_l=-170, laugh=True, noshadow=True)
        if q < 0.6: sc.word("BOING!", CX_ - 420, 420, 110, PMC, u - BOUNCE_U)
    else:
        r = u - LANDP_U; py = FL - 30 * abs(math.sin(min(r, 1.0) * 6)) * max(0, 1 - r)
        pm_at(sc, CX_, py, z=6, mirror=True, arm=150 if r > 2 else 170, arm_l=-150 if r > 2 else -170, laugh=True, look=(0, -30))
    if u >= PERCH_U:
        pmf = sc.A["pom"]["feet"] if "pom" in sc.A else FL
        sc.over.append(lambda img, d: parrot(d, CX_, S.pom_head_top(CX_, pmf, NS)[1] - 40 - 6 * abs(math.sin(t * 3)), 0.75, abs(math.sin(t * 10)) * (u < PERCH_U + 0.6)))
        if u < PERCH_U + 1.6: sc.word("TWEET!", CX_ + 260, 300, 100, RED, u - PERCH_U)
    if PERCH_U <= u < HEAD_U:
        q = (u - PERCH_U) / (HEAD_U - PERCH_U); fx = CX_ + (LPX - CX_) * q; fy = CY_ + 130 - 220 * math.sin(math.pi * q) + (hy - 240 - CY_ - 130) * q
        sc.actor("frog", "frog", fx, fy, 0.5, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150, rot=360 * q * 2)
        if 0.25 < q < 0.6: sc.word("WHEEE!", fx, max(200, fy - 160), 100, GREEN, u - PERCH_U - 0.25 * (HEAD_U - PERCH_U))
    elif u >= HEAD_U:
        r = u - HEAD_U; sc.actor("frog", "frog", LPX, hy - 240 - 20 * abs(math.sin(r * 5)) * max(0, 1 - r / 3), 0.5, z=8, noshadow=True, laugh=True)
    sc.actor("papa", "papa", LPX, hop(u, 6, 30) if HEAD_U + 0.8 < u < HEAD_U + 3 else FL, PS, z=4, mirror=True, arm=170 if u > PERCH_U else 30, arm_l=-170 if u > PERCH_U else -30,
             laugh=u > HEAD_U + 0.6, look=(-40, -40), brows=1 if u < HEAD_U else 0)
    sc.actor("kid", "kid", LKX, hop(u, 7, 40) if HEAD_U + 0.8 < u < HEAD_U + 4 else FL, KS, z=5, mirror=True, arm=150 if u > 1.0 else 40, arm_l=-150 if u > 1.0 else -30, laugh=u > HEAD_U + 0.6, look=(-30, -40))
    sc.actor("star", "star", 700 + 40 * math.sin(t), 220 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_U + 1.4: sc.over.append(lambda img, d: [heart(d, 1560 + 90 * k, 480 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: doing it right together -> HAPPY PETS ----------------
@v
def V_final(sc):
    u, t = sc.u, sc.t
    cast(sc); shop_life(sc, t); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=300, mirror=False); P.update(x=720, mirror=False); Pm.update(x=1130, mirror=True); F.update(x=470)
    allp = u > ALL_F
    def pets(img, d):
        puppy(d, 470 + 30 * math.sin(t), FL + 5, 0.95, 0, t, False, True)
        kitten(d, 920, FL + 5, 0.95, 0, t, True)
        if not allp: hamster(d, 1330, FL + 5, 1.0, t, True)
        for j in range(2): puppy(d, 1560 + 140 * j, FL + 5 - (30 * abs(math.sin(t * 5 + j)) if allp else 0), 0.95, j + 2, t, True)
    sc.under.append(pets)
    if u < 3.2:
        Kd.update(arm=95 + 15 * math.sin(u * 4), arm_l=-40, laugh=True, look=(30, 20))
        sc.over.append(lambda img, d: bone(d, 420, FL - 160, 0.8)); sc.word("GENTLE!", 560, 190, 90, PINK, u - 0.6) if u > 0.6 else None
    elif u < 6.2:
        P.update(arm=95 + 15 * math.sin(u * 3), arm_l=-40, laugh=True, look=(30, 30))
        sc.over.append(lambda img, d: brush(d, 900 + 30 * math.sin(u * 2.5), FL - 160, 0.7, 60)); sc.word("SOFT BRUSH...", 1060, 190, 80, PURP, u - 3.4)
        sc.over.append(lambda img, d: heart(d, 940, 700 - 40 * ((u * 1.2) % 1), 26, PINK))
    elif u < ALL_F:
        q = u - 6.2
        if q < 3.0: del sc.A["pom"]; pm_ball(sc, 1130 + 200 * math.sin(q * 1.0), FL, -200 * math.sin(q * 1.0) / (math.pi * NS * S.PM_BALL_R / 180))
        sc.word("SLOW AND NICE!", 1480, 470, 80, GREEN, q)
    if allp:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30))
        if "pom" in sc.A: sc.A["pom"].update(arm=170, arm_l=-170, laugh=True, feet=FL - 40 * abs(math.sin(u * 6)))
        F.update(feet=FL + 5 - abs(math.sin(u * 5)) * 90, laugh=True)
        sc.over.append(lambda img, d: [heart(d, 200 + 220 * j + 40 * math.sin(u + j), 560 - ((u * 120 + 90 * j) % 400), 24, [PINK, RED][j % 2]) for j in range(8)])
        if u < ALL_F + 2.4: sc.word("HAPPY PETS!", 1520, 470, 110, TEAL, u - ALL_F)
        if u > WIN_F - 0.3:
            q = u - WIN_F + 0.3; sc.over.append(lambda img, d: K.confetti(d, 960, 260, q % 2.5, 40, seed=3))
            if q < 4.4: sc.word("WE DID IT!", 960, 260, 130, GOLD, q)
    if u < 1.8: sc.ui.append(lambda img, d: S.banner(d, W, "LET'S DO IT RIGHT!", u + 0.4, TEAL, y=300))

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t)
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 780))):
        sw = math.sin(u * math.pi * 1.0 + i)
        sc.A[nm].update(x=x, arm=95 + 60 * sw, arm_l=-95 + 60 * sw, laugh=True, tilt=14 * sw, mirror=int(u * 2 + i) % 2 == 0)
        sc.A[nm].update(feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    ph = (u % 4.0) / 4.0
    if ph < 0.5:
        del sc.A["pom"]; q = ph / 0.5; pm_ball(sc, 1180 + 300 * math.sin(math.pi * 2 * q), FL, -300 * math.sin(math.pi * 2 * q) / (math.pi * NS * S.PM_BALL_R / 180))
    else: sc.A["pom"].update(x=1180, laugh=True, arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 6)))
    sc.under.append(lambda img, d: [puppy(d, 1580 + 150 * j, FL + 5 - 40 * abs(math.sin(u * 5 + j)), 0.95, j, t, j == 1) for j in range(2)])
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    sc.over.append(lambda img, d: [paw(d, 100 + 250 * j + 50 * math.sin(u + j), (u * 160 + 190 * j) % 800 + 40, 1.1, RC[j % 6]) for j in range(8)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "ROLY-POLY DANCE!", u + 0.4, PMC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["WOOF!", "ROLL!", "MEOW!"][j], 960, 200, 120, [ORANGE, GREEN, PINK][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); shop_life(sc, t)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    pen_pups(sc, t, 3, 1600, 1.0)
    for nm, x in (("kid", 420), ("papa", 780)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["pom"].update(x=1150 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, laugh=True, arm=150 + 20 * sw, arm_l=-150)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PET PARTY!", u + 0.4, TEAL, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); shop_life(sc, t)
    sc.A["papa"].update(x=780); sc.A["kid"].update(x=420); sc.A["frog"].update(x=600)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["pom"].update(x=1120, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Woof, woof... see you soon!", 64, PMC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _shop_bg(cx, cy, blur=3):
    img = make_shop().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 235), (200, 240, 235), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=120)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """HAMSTER PAPA?! - Papa upside down in the giant hamster wheel, puffy cheeks, the little hamster + Pom laughing."""
    img = _shop_bg(1000, 480); d = ImageDraw.Draw(img)
    wheel(d, 1000, 560, 420, 0.6)
    L = B.char_layer("papa", 0.7, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1).rotate(165, expand=True, resample=Image.BICUBIC)
    _stick(img, L, 1030, 950, 12); d = ImageDraw.Draw(img)
    wheel(d, 1000, 560, 420, 0.6, True)
    for k in range(3): d.arc([1000 - 470 - 40 * k, 560 - 470 - 40 * k, 1000 + 470 + 40 * k, 560 + 470 + 40 * k], 200 + 20 * k, 250 + 20 * k, fill=(255, 255, 255), width=12)
    hamster(d, 1560, 1050, 1.6, 0.2, True, True)
    S.pom_sticker(img, 0.42, 1760, 760, 10, t=0.05, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    seeds(d, 1440, 330, 10, 1.5, 4)
    S.thumb_words(d, ["HAMSTER", "PAPA?!"], 360, 30, [140, 180], [ORANGE, RED])
    B.bubble(d, 1640, 90, "WHEEE!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """PUPPY PAPA?! - Papa buried in licking puppies, Pom + Barsy laughing."""
    img = _shop_bg(1000, 480); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.84, mirror=False, laugh=True, arm=170, arm_l=-170), 960, 1150, 12); d = ImageDraw.Draw(img)
    puppies_on(d, dict(x=960, s=0.84, feet=1150), 0.3)
    for j in range(3): puppy(d, 560 + 800 * (j == 2) + 200 * (j == 1), 1090, 0.8, j + 1, 0.3, j == 2, True, 0, True)
    S.pom_sticker(img, 0.5, 1720, 1070, 12, t=0.2, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1100, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PUPPY", "PAPA?!"], 360, 30, [170, 180], [ORANGE, RED])
    B.bubble(d, 1640, 90, "LICK! LICK!", PINK, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """FLUFFY PAPA?! - Papa turned into a fluffy cloud, kittens around, fluff flying."""
    img = _shop_bg(1000, 480); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.84, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1), 960, 1130, 12); d = ImageDraw.Draw(img)
    fluffy_on(d, dict(x=960, s=0.84, feet=1130), 0.3)
    for j in range(3): kitten(d, 1380 + 150 * j, 1080, 0.8, j, 0.3, True)
    rnd = random.Random(5)
    for j in range(14):
        x, y, r = rnd.uniform(100, 1800), rnd.uniform(250, 800), rnd.uniform(18, 34); d.ellipse([x - r, y - r, x + r, y + r], fill=[(255, 220, 180), (235, 235, 240), (255, 245, 235)][j % 3], outline=(200, 190, 185), width=3)
    S.pom_sticker(img, 0.42, 1700, 760, 10, t=0.2, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1100, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLUFFY", "PAPA?!"], 360, 30, [160, 180], [PINK, RED])
    B.bubble(d, 1640, 90, "POOF!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_b(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_pet_shop_mix_up", (W, H))
