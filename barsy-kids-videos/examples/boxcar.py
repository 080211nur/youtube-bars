"""Papa's Box Car Race Mix-Up! (Meet Pom the Panda) - 16:9 story cartoon, ~8 min (2026-12-30, first long video of the
day: debut of POM THE PANDA, a chubby panda in a yellow pom-pom beanie who curls up into a ball and ROLLS - "Roly-poly...
ROLL!").
Setting: OUTDOORS a sunny PARK HILL (a big green hill on the left with a START arch and bunting at the top, a dirt race
track running down it, trees, cones), the neighbourhood sidewalk strip for the chase (garden.strip_bg).
Story: race day! PLAN box / wheels / paint / GO! = RACE DAY! -> Papa's wheel rolls away down the hill... a black-and-white
ball rolls UP the hill pushing it back: meet Pom -> SONG 1 "Roly-Poly Racing" -> Pom rolls through 5 cones, we count ->
TRY 1 the bottom of the box falls out, Papa runs round wearing it = BOX PAPA -> TRY 2 the four wheels pop off and the box
spins like a top = SPINNY PAPA -> call & response BEEP! ZOOM! ROLL! -> which box is Froggy in? -> TRY 3 the RAMP: Papa
flies high and lands in the flower bed = FLOWER PAPA (hook) -> sub BONK -> TRY 4 the steering goes zig-zag into the
lemonade stand = LEMONADE PAPA -> sad -> Pom's tips: strong BOX / tight WHEELS / go SLOW / TEAMWORK -> SONG 2 "Ten
Little Wheels" -> TWIST Froggy's mini box car rolls away by itself -> CHASE along the sidewalk (log HOP, bunting DUCK,
puddle SLIDE, bush = BUSH PAPA) -> QUIZ "What do pandas love to eat?" -> Pom rolls past, uncurls and stops the mini car
with a BOING, Froggy bounces onto Papa's head -> build together, the RACE, everyone wins -> roly-poly dance -> reprise
party -> outro.
Hook (first 5 s): FLOWER PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
GRASS = (125, 200, 90); TRACK = (215, 175, 120); CARD = (215, 170, 110); CARD_D = (175, 130, 75)
LEMON = (255, 225, 60); CONE = (255, 120, 30)

W, H = 1920, 1080
FL = 950
PX, PS = 860, 0.74
BX, KS = 300, 0.62
FX, FS = 470, 0.5
NX, NS = 1170, 0.42                 # Pom
SHADOW = (95, 160, 75)

mel = S.mel
SONG1 = [
    mel("Build a box and add some wheels,", "G5 G5 A5 B5 D6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Paint it red, see how it feels!", "A5 A5 B5 C6 E6 D6 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Push it up the big, big hill,", "G5 B5 D6 G6 F#6 E6 D6", ".5 .5 .5 .5 1 1 4"),
    mel("Read ~y, set, and hold on still!", "E6 D6 B5 A5 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Pom curls up in ~to a ball,", "D6 D6 B5 G5 A5 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ro ~ly po ~ly, there he rolls!", "C6 B5 A5 G5 E5 F#5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Zoom, zoom, zoom, and down we go,", "B5 B5 B5 D6 E6 F#6 G6", ".5 .5 .5 .5 1 1 4"),
    mel("Build a box and add some wheels!", "G6 F#6 E6 D6 B5 A5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, wheels go round and round,", "G5 B5 D6 D6 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, roll ~ing on the ground!", "A5 C6 E6 E6 D6 C6 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, zoom ~ing down so fast,", "B5 D6 F#6 F#6 E6 D6 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Pom rolls by and goes right past!", "C6 B5 A5 G5 A5 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the box car's great,", "D6 D6 E6 F#6 E6 D6 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, we can't be late!", "B5 C6 D6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the wheels from one to ten,", "D5 G5 B5 D6 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go race them all a ~gain!", "A5 B5 C6 D6 E6 F#6 G6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Build a box and race a ~gain!", "G5 B5 D6 G6 F#6 D6 G6", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 120, 108, 124
CH = ("G", "C", "D", "G")
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 17.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 21.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
GO3, RAMP3, LAND3, SIT3 = 0.6, 2.4, 4.2, 5.4          # try3 (the ramp -> the flower bed)
HOOK_BEAT, HOOK_U = "try3", 3.8
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "FLOWER PAPA!", PINK, 1250, 620, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "It's race day!"), ("open", 3.8, "papa", "Let's build a box car!"), ("open", 7.0, "kid", "Zoom, zoom, zoom!"),
    ("plan", 0.6, "papa", "A box, four wheels..."), ("plan", 4.4, "kid", "...red paint..."), ("plan", 8.4, "star", "And GO!"),
    ("meet", 0.4, "papa", "One wheel, two wheels..."), ("meet", 2.6, "papa", "Oh no! Come back!"), ("meet", 5.2, "kid", "What's that ball?!"),
    ("meet", 8.4, "pom", "Hee-hee! Hello!"), ("meet", 10.6, "pom", "I'm Pom! I love to roll!"), ("meet", 13.6, "papa", "My wheel! Thank you!"),
    ("count", 0.6, "pom", "Watch me roll!"), ("count", 9.0, "kid", "FIVE cones!"),
    ("try1", 0.2, "papa", "In I go!"), ("try1", 4.4, "kid", "The box broke!"), ("try1", 8.0, "kid", "Papa is a box!"),
    ("try1", 11.0, "pom", "A BOX PAPA!"), ("try1", 13.8, "frog", "Ribbit! Giddy-up!"), ("try1", 17.0, "papa", "Ha ha! Run, run!"),
    ("try2", 0.2, "papa", "Now the wheels!"), ("try2", 3.4, "kid", "The wheels are off!"), ("try2", 7.6, "papa", "Whoa! Round and round!"),
    ("try2", 11.0, "pom", "Stop spinning, Papa!"), ("try2", 14.2, "papa", "I'm so dizzy..."), ("try2", 17.2, "kid", "Ha ha ha!"),
    ("callresp", 0.6, "pom", "Say it with us!"), ("callresp", 4.6, "pom", "Now ZOOM!"), ("callresp", 8.6, "kid", "And... ROLL!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "pom", "In a box!"), ("froggy", 7.0, "pom", "Which box?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "pom", "Hee-hee!"),
    ("try3", 0.2, "papa", "Down the hill!"), ("try3", 6.8, "kid", "Papa flew!"),
    ("try3", 9.4, "pom", "A FLOWER PAPA!"), ("try3", 12.4, "frog", "Ribbit! So pretty!"), ("try3", 15.0, "papa", "I smell like roses!"),
    ("try3", 18.2, "pom", "Ha ha! Sniff, sniff!"),
    ("try4", 0.4, "papa", "I can steer!"), ("try4", 4.0, "kid", "Look out!"), ("try4", 7.6, "kid", "The lemonade!"),
    ("try4", 10.0, "frog", "Ribbit! Sour!"), ("try4", 12.6, "pom", "LEMONADE PAPA!"), ("try4", 15.6, "papa", "Yum... sticky!"),
    ("sad", 1.0, "papa", "Box cars are too tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "pom", "Four easy tips!"), ("lesson", 3.6, "pom", "A strong box, tight wheels..."), ("lesson", 7.2, "pom", "...go slow, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Teamwork!"), ("lesson", 18.2, "pom", "Let's count wheels!"),
    ("twist", 0.6, "kid", "My mini box car!"), ("twist", 2.6, "frog", "Ribbit! Vroom!"), ("twist", 5.6, "kid", "It's rolling away!"),
    ("twist", 8.6, "papa", "Froggy, come back!"), ("twist", 11.6, "pom", "Follow that car!"), ("twist", 13.8, "pom", "Hee-hee... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "pom", "A log! HOP!"), ("chase", 12.4, "kid", "Flags!"),
    ("chase", 16.6, "pom", "DUCK!"), ("chase", 22.0, "kid", "A puddle!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "pom", "A bush! Look out!"), ("chase", 36.6, "papa", "I'm a bush!"), ("chase", 40.4, "pom", "Roly-poly... ROLL!"),
    ("land", 0.8, "kid", "Pom is SO fast!"), ("land", 3.6, "pom", "Stop, little car!"), ("land", 7.4, "frog", "Boing! Wheee!"),
    ("land", 10.4, "kid", "Froggy's flying!"), ("land", 14.2, "papa", "Got you, Froggy!"),
    ("final", 0.6, "pom", "A strong box!"), ("final", 3.6, "kid", "Tight wheels!"), ("final", 7.0, "papa", "Let's race... TOGETHER!"),
    ("final", 10.8, "star", "Ready, set... GO!"), ("final", 17.0, "kid", "We ALL win!"),
    ("dance", 1.8, "pom", "Roly-poly dance!"), ("dance", 5.0, "kid", "Roll! Roll!"), ("dance", 9.2, "pom", "Hee-hee!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def wheel(d, x, y, R=55, ang=0.0, col=(50, 50, 62)):
    d.ellipse([x - R, y - R, x + R, y + R], fill=col, outline=OUTL, width=max(3, int(R / 9)))
    d.ellipse([x - R * 0.5, y - R * 0.5, x + R * 0.5, y + R * 0.5], fill=(220, 220, 230), outline=OUTL, width=max(2, int(R / 14)))
    for k in range(3):
        a = ang + k * math.pi / 3
        d.line([(x - R * 0.45 * math.cos(a), y - R * 0.45 * math.sin(a)), (x + R * 0.45 * math.cos(a), y + R * 0.45 * math.sin(a))], fill=(150, 150, 165), width=max(2, int(R / 10)))
    d.ellipse([x - R * 0.14, y - R * 0.14, x + R * 0.14, y + R * 0.14], fill=RED)
def boxcar(d, x, base, s=1.0, col=RED, wheels=(True, True), t=0.0, num="1", tilt=0.0, mirror=False, bottom=True, steer=True):
    """a cardboard box car facing right (mirror = left): body base-60s..base-250s, wheels under it, a steering wheel."""
    sg = -1 if mirror else 1; ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def P(px, py): return (x + (sg * px * ca - py * sa) * s, base + (sg * px * sa + py * ca) * s)
    body = [P(-270, -60), P(270, -60), P(250, -250), P(-250, -250)]
    for k, on in enumerate(wheels):
        if on:
            wx, wy = P(-165 + 330 * k, -50); wheel(d, wx, wy, 58 * s, t * 8)
    d.polygon(body, fill=col); d.line(body + body[:1], fill=OUTL, width=max(3, int(7 * s)))
    flap = [P(-250, -250), P(-310, -300), P(-150, -300), P(-110, -250)]; d.polygon(flap, fill=CARD, outline=OUTL); d.line(flap + flap[:1], fill=OUTL, width=max(2, int(5 * s)))
    flap = [P(250, -250), P(310, -300), P(150, -300), P(110, -250)]; d.polygon(flap, fill=CARD, outline=OUTL); d.line(flap + flap[:1], fill=OUTL, width=max(2, int(5 * s)))
    cx_, cy_ = P(0, -155); r = 62 * s
    d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=(255, 255, 255), outline=OUTL, width=max(2, int(5 * s)))
    B.big_text(d, (cx_, cy_), num, max(20, int(80 * s)), col, 1.0)
    for k in range(3):
        a_ = P(-235 + 40 * k, -230); b_ = P(-210 + 40 * k, -80)
        d.line([a_, b_], fill=tuple(min(255, int(v * 1.12)) for v in col), width=max(2, int(8 * s)))
    if steer:
        sx_, sy_ = P(190, -250); ex_, ey_ = P(150, -330)
        d.line([(sx_, sy_), (ex_, ey_)], fill=OUTL, width=max(3, int(10 * s)))
        d.ellipse([ex_ - 42 * s, ey_ - 18 * s, ex_ + 42 * s, ey_ + 18 * s], outline=OUTL, width=max(3, int(9 * s)))
def cone(d, x, base, s=1.0, fall=0.0, side=1):
    """an orange traffic cone; fall 0..1 tips it over to the side (+1 right)."""
    a = math.radians(90 * clamp(fall)) * side; ca, sa = math.cos(a), math.sin(a)
    def P(px, py): return (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    pts = [P(-55, 0), P(55, 0), P(16, -150), P(-16, -150)]
    d.polygon(pts, fill=CONE); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(5 * s)))
    band = [P(-40, -50), P(40, -50), P(28, -85), P(-28, -85)]; d.polygon(band, fill=(255, 255, 255))
    bs = [P(-75, 0), P(75, 0), P(75, -14), P(-75, -14)]; d.polygon(bs, fill=(240, 100, 20)); d.line(bs + bs[:1], fill=OUTL, width=max(2, int(4 * s)))
def lemonade_stand(d, x, base, k=1.0, spill=0.0):
    """a little LEMONADE stand: table, striped roof, sign, pitcher + cups (k < 1: knocked over)."""
    d.rectangle([x - 200, base - 260, x + 200, base - 230], fill=(250, 245, 230), outline=OUTL, width=5)
    for sx in (-1, 1): d.rectangle([x + sx * 185 - 10, base - 230, x + sx * 185 + 10, base], fill=(190, 140, 90), outline=OUTL, width=3)
    d.rectangle([x - 190, base - 230, x + 190, base - 120], fill=(255, 240, 150), outline=OUTL, width=5)
    B.big_text(d, (x, base - 176), "LEMONADE", 44, (230, 150, 20), 1.0)
    for sx in (-1, 1): d.rectangle([x + sx * 200 - 8, base - 470, x + sx * 200 + 8, base - 260], fill=(255, 255, 255), outline=OUTL, width=3)
    for j in range(6):
        c = LEMON if j % 2 == 0 else (255, 255, 255)
        d.polygon([(x - 240 + 80 * j, base - 470), (x - 160 + 80 * j, base - 470), (x - 160 + 80 * j, base - 420), (x - 240 + 80 * j, base - 420)], fill=c, outline=OUTL)
    if k > 0.5:
        d.polygon([(x - 120, base - 260), (x - 40, base - 260), (x - 50, base - 380), (x - 110, base - 380)], fill=(255, 245, 160), outline=OUTL)
        d.line([(x - 120, base - 260), (x - 40, base - 260), (x - 50, base - 380), (x - 110, base - 380), (x - 120, base - 260)], fill=OUTL, width=4)
        d.rectangle([x - 112, base - 340, x - 48, base - 262], fill=LEMON)
        for j in range(3): d.rectangle([x + 20 + 50 * j, base - 320, x + 60 + 50 * j, base - 262], fill=(255, 255, 255), outline=OUTL, width=3)
    for j in range(3): lemon(d, x + 130 + 30 * j, base - 280 - 20 * (j % 2), 1.0)
def lemon(d, x, y, s=1.0, rot=0.0):
    d.ellipse([x - 30 * s, y - 22 * s, x + 30 * s, y + 22 * s], fill=LEMON, outline=OUTL, width=max(2, int(4 * s)))
    d.ellipse([x + 22 * s, y - 6 * s, x + 36 * s, y + 6 * s], fill=LEMON, outline=OUTL, width=max(2, int(3 * s)))
def lemon_slice(d, x, y, r=30):
    d.ellipse([x - r, y - r, x + r, y + r], fill=LEMON, outline=OUTL, width=4)
    d.ellipse([x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8], fill=(255, 245, 160))
    for k in range(6):
        a = k * math.pi / 3; d.line([(x, y), (x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a))], fill=(240, 210, 60), width=3)
def flower_bed(d, x, base, w=420, seed=4, k=1.0):
    d.ellipse([x - w, base - 50, x + w, base + 40], fill=(140, 95, 60), outline=OUTL, width=5)
    rnd = random.Random(seed)
    for j in range(13):
        fx = x - w + 60 + (2 * w - 120) * j / 12; h = rnd.uniform(110, 190) * k
        GD.flower(d, fx, base - 10, h, [RED, PINK, YEL, PURP, ORANGE][j % 5], 1.0, 30)
def bamboo(d, x, y0, y1, w=26):
    d.rounded_rectangle([x - w / 2, y1, x + w / 2, y0], radius=int(w / 2), fill=(120, 200, 90), outline=OUTL, width=4)
    for k in range(1, 4):
        yy = y0 + (y1 - y0) * k / 4; d.line([(x - w / 2, yy), (x + w / 2, yy)], fill=OUTL, width=4)
    GD.leaf(d, x + w, y1 + 30, 1.0, 0.5); GD.leaf(d, x - w, y1 + 70, 1.0, -2.6)
def log(d, x):
    d.rounded_rectangle([x - 180, FL - 90, x + 180, FL], radius=40, fill=(160, 105, 60), outline=OUTL, width=6)
    d.ellipse([x + 130, FL - 90, x + 210, FL], fill=(230, 190, 130), outline=OUTL, width=5)
    for k in range(2): d.ellipse([x + 152 + 9 * k, FL - 72 + 14 * k, x + 188 - 9 * k, FL - 18 - 14 * k], outline=(180, 130, 80), width=3)
def flags(d, x):
    for sx in (-1, 1): d.rectangle([x + sx * 300 - 10, FL - 520, x + sx * 300 + 10, FL], fill=(255, 255, 255), outline=OUTL, width=4)
    d.line([(x - 300, FL - 500), (x, FL - 430), (x + 300, FL - 500)], fill=OUTL, width=4)
    for j in range(8):
        q = (j + 0.5) / 8; fx = x - 300 + 600 * q; fy = FL - 500 + 70 * (1 - abs(2 * q - 1))
        d.polygon([(fx - 30, fy), (fx + 30, fy), (fx, fy + 60)], fill=RC[j % 6], outline=OUTL)
def puddle(d, x):
    d.ellipse([x - 260, FL - 30, x + 260, FL + 40], fill=(120, 175, 235), outline=OUTL, width=5)
    d.ellipse([x - 160, FL - 14, x + 40, FL + 6], fill=(185, 220, 250))
def bush_at(d, x): BK.bush(d, x, FL + 10, 1.3)
def stars_round(d, x, y, t, n=3, col=YEL):
    for j in range(n): B.star(d, x + 110 * math.cos(t * 5 + j * 2.1), y + 30 * math.sin(t * 5 + j * 2.1), 18, col)

# ---------------- Papa gags ----------------
def box_on(d, a, t):
    """BOX PAPA: the bottomless box round his tummy (his legs run below it)."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    top, bot = hy + 170 * sc_, f - 120 * sc_; w = 230 * sc_
    body = [(x - w, bot), (x + w, bot), (x + w * 0.95, top), (x - w * 0.95, top)]
    d.polygon(body, fill=RED); d.line(body + body[:1], fill=OUTL, width=7)
    for sx in (-1, 1):
        fl_ = [(x + sx * w * 0.95, top), (x + sx * (w + 60 * sc_), top - 50 * sc_), (x + sx * (w - 90 * sc_), top - 50 * sc_), (x + sx * (w - 130 * sc_), top)]
        d.polygon(fl_, fill=CARD); d.line(fl_ + fl_[:1], fill=OUTL, width=5)
    r = 52 * sc_; cy_ = (top + bot) / 2
    d.ellipse([x - r, cy_ - r, x + r, cy_ + r], fill=(255, 255, 255), outline=OUTL, width=4); B.big_text(d, (x, cy_), "1", int(70 * sc_), RED, 1.0)
def flower_on(d, a, t):
    """FLOWER PAPA: flowers stuck all over his fur + a big sunflower crown; the face stays clear."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j in range(7):
        a_ = math.pi * (1.08 + 0.84 * j / 6); fx, fy = x + 175 * sc_ * math.cos(a_), hy - 60 * sc_ + 150 * sc_ * math.sin(a_)
        col = [RED, PINK, YEL, PURP, ORANGE][j % 5]
        for k in range(5):
            b_ = k * 2 * math.pi / 5 + t * 0.6; d.ellipse([fx + 20 * sc_ * math.cos(b_) - 16 * sc_, fy + 20 * sc_ * math.sin(b_) - 16 * sc_, fx + 20 * sc_ * math.cos(b_) + 16 * sc_, fy + 20 * sc_ * math.sin(b_) + 16 * sc_], fill=col, outline=OUTL, width=2)
        d.ellipse([fx - 12 * sc_, fy - 12 * sc_, fx + 12 * sc_, fy + 12 * sc_], fill=(255, 220, 60), outline=OUTL, width=2)
    GD.sun_head(d, x + 20 * sc_, hy - 215 * sc_, 62 * sc_, t * 0.4)
    rnd = random.Random(5)
    for j in range(9):
        fx, fy = x + rnd.uniform(-160, 160) * sc_, hy + rnd.uniform(230, 520) * sc_
        GD.leaf(d, fx, fy, 0.9 * sc_, rnd.uniform(0, 6.3))
        col = [RED, PINK, YEL, PURP][j % 4]; d.ellipse([fx - 18 * sc_, fy - 18 * sc_ - 20, fx + 18 * sc_, fy + 18 * sc_ - 20], fill=col, outline=OUTL, width=2)
def lemonade_on(d, a, t):
    """LEMONADE PAPA: yellow drips over his fur, a lemon slice on each ear and a cup on his head."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j in range(9):
        dx = (-190 + 47 * j) * sc_; y0 = hy + (60 + 25 * (j % 3)) * sc_ if abs(dx) > 120 * sc_ else hy + 180 * sc_
        ln = (60 + 40 * ((j * 7) % 3)) * sc_ * (1 + 0.1 * math.sin(t * 3 + j))
        d.rounded_rectangle([x + dx - 11, y0, x + dx + 11, y0 + ln], radius=10, fill=(255, 225, 70)); d.ellipse([x + dx - 15, y0 + ln - 16, x + dx + 15, y0 + ln + 10], fill=(255, 225, 70))
    for sx in (-1, 1): lemon_slice(d, x + sx * 165 * sc_, hy - 150 * sc_, 34 * sc_)
    cx_, cy_ = x - 10 * sc_, hy - 215 * sc_
    d.polygon([(cx_ - 45 * sc_, cy_ - 70 * sc_), (cx_ + 45 * sc_, cy_ - 70 * sc_), (cx_ + 35 * sc_, cy_ + 20 * sc_), (cx_ - 35 * sc_, cy_ + 20 * sc_)], fill=(255, 255, 255), outline=OUTL)
    d.line([(cx_ - 45 * sc_, cy_ - 70 * sc_), (cx_ + 45 * sc_, cy_ - 70 * sc_), (cx_ + 35 * sc_, cy_ + 20 * sc_), (cx_ - 35 * sc_, cy_ + 20 * sc_), (cx_ - 45 * sc_, cy_ - 70 * sc_)], fill=OUTL, width=4)
    d.rectangle([cx_ - 40 * sc_, cy_ - 40 * sc_, cx_ + 38 * sc_, cy_ - 20 * sc_], fill=LEMON)
def bush_on(d, a, t): BK.leaves_on(d, a, 9, 6)
def dizzy_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; stars_round(d, x, B.head_y(s, f) - 220 * s / 0.74, t)

# ---------------- backgrounds ----------------
HILL_TOP = (330, 600)
def hill_y(x):
    """the race track surface on the hill: from HILL_TOP down to the lawn (y = 850) at x = 1150."""
    if x <= HILL_TOP[0]: return HILL_TOP[1]
    q = clamp((x - HILL_TOP[0]) / (1150 - HILL_TOP[0])); return HILL_TOP[1] + (850 - HILL_TOP[1]) * (0.5 - 0.5 * math.cos(math.pi * q))
def arch(d, x, y):
    for sx in (-1, 1): d.rectangle([x + sx * 150 - 12, y - 300, x + sx * 150 + 12, y], fill=(255, 255, 255), outline=OUTL, width=4)
    d.rounded_rectangle([x - 190, y - 360, x + 190, y - 270], radius=20, fill=RED, outline=OUTL, width=5)
    B.big_text(d, (x, y - 315), "START", 56, (255, 255, 255), 1.0)
    for k in range(8):
        c = OUTL if (k % 2 == 0) else (255, 255, 255); d.rectangle([x - 160 + 40 * k, y - 270, x - 120 + 40 * k, y - 250], fill=c)
def make_hill(cones=True):
    img = B.gradient(W, H, (110, 190, 255), (220, 242, 255)).convert("RGB"); d = ImageDraw.Draw(img); GD.sky(img, d)
    d.ellipse([1580, 60, 1720, 200], fill=(255, 240, 150)); d.ellipse([1595, 75, 1705, 185], fill=(255, 250, 200))
    d.ellipse([700, 560, 2400, 1000], fill=(160, 210, 110), outline=OUTL, width=4)
    for k, x in enumerate((1250, 1450, 1680, 1880)):
        d.rectangle([x - 14, 520, x + 14, 640], fill=(130, 90, 60)); d.ellipse([x - 90, 380, x + 90, 560], fill=[(80, 170, 80), (100, 190, 90)][k % 2], outline=OUTL, width=4)
    pts = [(-20, H)] + [(x, hill_y(x) - 10) for x in range(-20, 1400, 20)] + [(1400, H)]
    d.polygon(pts, fill=(120, 195, 85)); d.line([(x, hill_y(x) - 10) for x in range(-20, 1400, 20)], fill=OUTL, width=5)
    tr = [(x, hill_y(x) + 8) for x in range(-20, 1400, 20)] + [(x, hill_y(x) + 60) for x in range(1380, -40, -20)]
    d.polygon(tr, fill=TRACK)
    d.rectangle([0, 850, W, H], fill=GRASS); d.line([(1150, 850), (W, 850)], fill=OUTL, width=5)
    d.rectangle([0, 905, W, 975], fill=TRACK)
    for x in range(40, W, 160): d.rectangle([x, 936, x + 70, 944], fill=(255, 255, 255))
    arch(d, HILL_TOP[0] - 60, HILL_TOP[1] + 4)
    for j in range(9):                 # bunting along the hill
        q = (j + 0.5) / 9; fx = 400 + 700 * q; fy = hill_y(fx) - 300
        d.polygon([(fx - 28, fy), (fx + 28, fy), (fx, fy + 54)], fill=RC[j % 6], outline=OUTL)
    d.line([(400, hill_y(400) - 300), (1100, hill_y(1100) - 300)], fill=OUTL, width=3)
    if cones:
        for k, x in enumerate((1250, 1700)): cone(d, x, 905, 0.7)
    rnd = random.Random(4)
    for j in range(16):
        x, y = rnd.uniform(1200, W - 20), rnd.uniform(860, 900); d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=[RED, YEL, (255, 255, 255), PINK][j % 4])
    return img
HILL = make_hill(); HILL0 = make_hill(False)
_SUN = {}
def strip_bg(scroll): return GD.strip_bg(scroll)

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def clunk(mix, st, amp=0.2): mix.tone(st, 180, 0.12, amp * 0.5, "wood"); mix.thud(st, amp * 0.6)
def honk(mix, st, amp=0.1): mix.tone(st, 440, 0.18, amp, "toy"); mix.tone(st + 0.22, 440, 0.18, amp, "toy")
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 120); chimes(mix, T + 0.3); mix.chime(T + 1.0, (1568.0, 1975.5, 2349.3), 0.08)
    honk(mix, T + 2.4, 0.08); mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["G5", "B5", "D6", "G6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
SLIP_M, BALL_M, PUSH_M, OPEN_M = 2.4, 4.4, 6.0, 7.8
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + SLIP_M, "calm", 0.3, 104)
    for k in range(3): clunk(mix, T + 0.5 + 0.7 * k, 0.12)
    mix.add(T + SLIP_M, whoa(2), 0.6, mouth="papa"); mix.add(T + SLIP_M + 0.2, S.whistle_slide(900, 300, 1.2, 0.08))
    ST.bed(mix, T + SLIP_M, T + BALL_M, "sneaky", 0.3, 100)
    rumble(mix, T + BALL_M, PUSH_M - BALL_M + 1.4, 0.12); giggle(mix, T + BALL_M + 0.4, 0.08, 2)
    ST.bed(mix, T + PUSH_M, T + 17, "happy", 0.34, 120); pboing(mix, T + OPEN_M - 0.2, 0.3)
    roll(mix, T + OPEN_M + 0.4, 0.16); chimes(mix, T + 10.4, 0.12); mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["pom"] * 2 + ["all"] * 2, chords=CH)
    for L in L1:
        if L["li"] in (0, 6): honk(mix, L["t0"], 0.05)
        if L["li"] == 5: rumble(mix, L["t0"], 1.6, 0.08)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104); rumble(mix, T + 1.0, 6.8, 0.07)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("G5", "A5", "B5", "D6", "G6")); clunk(mix, T + st, 0.1)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
STEP1, DROP1, RUN1, FROG1 = 0.4, 2.2, 3.4, 12.8
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + DROP1, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.tone(T + STEP1 + 0.6, 300, 0.1, 0.1, "wood"); mix.add(T + DROP1 - 0.1, S.whoosh(0.35, 0.3, False, seed=12)); mix.thud(T + DROP1, 0.4)
    mix.add(T + DROP1 + 0.3, whoa(3), 0.8, mouth="papa")
    ST.bed(mix, T + RUN1, T + 21, "chase", 0.3)
    for k in range(int((21 - RUN1) / 0.22)): mix.tone(T + RUN1 + 0.22 * k, 260 + 40 * (k % 2), 0.04, 0.03, "wood")
    mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); honk(mix, T + 14.2, 0.1)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
PUSH2, POP2, SPIN2, STOP2 = 1.2, 2.8, 4.0, 10.0
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + POP2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): mix.pop(T + POP2 + 0.18 * k, 0.4)
    mix.thud(T + POP2 + 0.8, 0.4); ST.bed(mix, T + SPIN2, T + STOP2, "chase", 0.3)
    mix.add(T + SPIN2, S.whistle_slide(400, 1400, 2.0, 0.08)); rumble(mix, T + SPIN2, STOP2 - SPIN2, 0.1)
    mix.add(T + SPIN2 + 2.6, whoa(4), 0.6, mouth="papa"); mix.tone(T + STOP2, 220, 0.2, 0.1, "wood")
    ST.bed(mix, T + STOP2, T + 21, "happy", 0.3, 112); giggle(mix, T + 11.0, 0.1, 3)
    for k in range(4): mix.tone(T + 14.2 + 0.25 * k, NOTE[["C6", "B5", "A5", "G5"][k]], 0.2, 0.06, "glock")
    mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): honk(mix, T + 1.6 + 0.9 * k, 0.1)
    for k in range(3): mix.add(T + 5.6 + 0.8 * k, S.whoosh(0.4, 0.2, True, seed=k + 4))
    rumble(mix, T + 9.6, 3.0, 0.1)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
BOXES = [700, 980, 1260]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); clunk(mix, T + 2.0, 0.2)
    roll(mix, T + 3.6, 0.12); rumble(mix, T + 4.0, 3.0, 0.08)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.1)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); giggle(mix, T + 14.4, 0.1, 3)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + RAMP3, "chase", 0.32); S.banner_sfx(mix, T + 0.1, 0.5)
    rumble(mix, T + GO3, RAMP3 - GO3, 0.12); mix.add(T + GO3 + 0.4, S.whistle_slide(500, 1100, 1.4, 0.08))
    mix.thud(T + RAMP3, 0.3); mix.add(T + RAMP3, whoa(6), 0.8, mouth="papa"); mix.add(T + RAMP3, S.whistle_slide(700, 1700, 0.8, 0.1))
    mix.add(T + LAND3 - 0.5, S.whistle_slide(1600, 500, 0.5, 0.1)); mix.thud(T + LAND3, 0.4); S.hit(mix, T + LAND3, 0.5)
    mix.add(T + LAND3 + 0.05, S.whoosh(0.5, 0.25, False, seed=19)); mix.boing(T + LAND3 + 0.2, 0.3)
    mix.chime(T + SIT3, (1568.0, 1975.5, 2349.3, 3136.0), 0.1)
    ST.bed(mix, T + SIT3, T + 22, "happy", 0.3, 112); mix.add(T + 7.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(3): mix.add(T + 15.6 + 0.4 * k, S.whoosh(0.15, 0.06, True, seed=k + 9))
    giggle(mix, T + 18.6, 0.1, 3); chimes(mix, T + 19.2, 0.12)
    for k in range(4): mix.clap(T + 19.8 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
GO4, CRASH4 = 1.6, 5.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + CRASH4, "happy", 0.3, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(int((CRASH4 - GO4) / 0.6)): mix.add(T + GO4 + 0.6 * k, S.whistle_slide(700 + 200 * (k % 2), 900 - 200 * (k % 2), 0.3, 0.05))
    rumble(mix, T + GO4, CRASH4 - GO4, 0.1)
    mix.thud(T + CRASH4, 0.4); S.hit(mix, T + CRASH4, 0.5); mix.add(T + CRASH4, S.splash(1.2, 0.45, seed=8))
    mix.add(T + CRASH4 + 0.2, whoa(5), 0.8, mouth="papa")
    for k in range(5): mix.pop(T + CRASH4 + 0.4 + 0.15 * k, 0.2)
    ST.bed(mix, T + CRASH4 + 0.8, T + 19, "happy", 0.3, 112)
    mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(3): mix.tone(T + 15.6 + 0.3 * k, NOTE[["E6", "G6", "C7" if "C7" in NOTE else "A6"][k]], 0.2, 0.08, "toy")
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["D5", "C5", "B4", "A4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("A STRONG box", 1.0, 3.0), ("TIGHT wheels", 3.6, 5.0), ("Go SLOW", 5.4, 7.0), ("TEAMWORK!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); giggle(mix, T + 1.2, 0.08, 3); roll(mix, T + 18.4, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["pom"] * 2 + ["all"] * 6, chords=CH)
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.15); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, ROLL_U, AWAY_U = 2.0, 4.6, 8.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); honk(mix, T + HOPIN_U + 1.0, 0.08)
    mix.add(T + ROLL_U, S.whistle_slide(500, 1300, 1.0, 0.08)); rumble(mix, T + ROLL_U, AWAY_U - ROLL_U, 0.08)
    ST.bed(mix, T + ROLL_U, T + AWAY_U, "sneaky", 0.3, 104)
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); giggle(mix, T + 13.8, 0.12, 3)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1640; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.splash(1.0, 0.3, seed=5)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su + 0.1, S.whoosh(0.5, 0.15, False, seed=17))
    roll(mix, T + 40.4, 0.18); rumble(mix, T + 41.6, 5.0, 0.1); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
PASS_U, STOP_U, BOUNCE_U, HEAD_U = 0.0, 3.4, 4.6, 12.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + STOP_U, "chase", 0.3); rumble(mix, T, STOP_U, 0.12)
    pboing(mix, T + STOP_U, 0.4); mix.boing(T + BOUNCE_U, 0.4); mix.add(T + BOUNCE_U, S.whistle_slide(600, 1600, 1.0, 0.1))
    ST.bed(mix, T + STOP_U, T + HEAD_U, "calm", 0.3, 100)
    for k in range(8): mix.tone(T + BOUNCE_U + 1.2 + 0.8 * k, NOTE[["G6", "F#6", "E6", "D6", "C6", "B5", "A5", "G5"][k]], 0.25, 0.06, "glock")
    mix.boing(T + HEAD_U, 0.4); chimes(mix, T + HEAD_U + 0.2, 0.14)
    ST.bed(mix, T + HEAD_U, T + 18, "happy", 0.3, 116); mix.add(T + HEAD_U + 1.0, B.word_yay(), 1.0, mouth="kid")
GO_F, WIN_F = 11.6, 15.6
@a
def A_final(mix, T):
    ST.bed(mix, T, T + GO_F, "happy", 0.34, 108)
    for k in range(8): mix.tone(T + 0.6 + 0.6 * k, 300 + 30 * (k % 2), 0.06, 0.08, "wood")
    for k in range(3): mix.tone(T + 10.0 + 0.5 * k, NOTE[["G5", "G5", "G6"][k]], 0.3, 0.1, "toy")
    ST.bed(mix, T + GO_F, T + WIN_F, "chase", 0.34); rumble(mix, T + GO_F, WIN_F - GO_F, 0.1)
    mix.chime(T + WIN_F, (1568.0, 1975.5, 2349.3, 3136.0), 0.12); ST.bed(mix, T + WIN_F, T + 21, "happy", 0.34, 120)
    mix.add(T + 17.4, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 18.0 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(4): rumble(mix, T + 1.0 + 3.0 * k, 1.0, 0.06)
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
    """Pom rolling as a ball resting on base (ang in degrees, + = rolling left)."""
    k = dict(z=5, roll=1.0, laugh=True, noshadow=False); k.update(kw)
    return sc.actor("pom", "pom", x, base, s, rot=ang, cy=S.pom_ball_cy(base, s), **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, pom=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if pom: pm_at(sc, NX, FL, z=3, arm=30 + 8 * br)
def in_car(sc, nm, x, base, s_car=1.0, col=RED, t=0.0, wheels=(True, True), ctilt=0.0, num="1", mirror=False, **kw):
    """an actor sitting IN a box car: the car is drawn in sc.mid (in front of the legs)."""
    s = PS if nm == "papa" else KS
    sc.A[nm].update(x=x, feet=base - 100 * s_car, noshadow=True, **kw)
    sc.mid.append(lambda img, d: boxcar(d, x, base, s_car, col, wheels, t, num, ctilt, mirror))
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.cones = True; sc.box = False; sc.flowers = 0.0; sc.lemon = False; sc.bush = False; sc.dizzy = False; sc.pmroll = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return (HILL if sc.cones else HILL0).copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5 or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.box: box_on(d, a, t)
    if sc.flowers > 0: flower_on(d, a, t)
    if sc.lemon: lemonade_on(d, a, t)
    if sc.bush: bush_on(d, a, t)
    if sc.dizzy: dizzy_on(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.flowers > 0 or sc.lemon): hy -= 110
    if who == "pom" and a.get("roll", 0) > 0.5: hy = min(hy, a["feet"] - 330)
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    sc.under.append(lambda img, d: boxcar(d, 1250, FL + 10, 0.9, CARD, (False, False), 0.0, "?", 0.0, False, True, False))
    sc.over.append(lambda img, d: [wheel(d, 1520 + 70 * k, FL - 50, 50, 0.3 * k) for k in range(2)])
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("RACE DAY!", 1000, 300, 110, RED, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    if u > 7.0: sc.word("ZOOM! ZOOM!", 1250, 330, 100, BLUE, u - 7.0)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Box Car Race!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def brush(d, cx, cy, s=1.0, col=RED):
    d.rounded_rectangle([cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 60 * s], radius=int(8 * s), fill=(190, 140, 90), outline=OUTL, width=3)
    d.rectangle([cx - 22 * s, cy - 40 * s, cx + 22 * s, cy - 10 * s], fill=(200, 200, 210), outline=OUTL, width=3)
    d.polygon([(cx - 22 * s, cy - 40 * s), (cx + 22 * s, cy - 40 * s), (cx + 14 * s, cy - 70 * s), (cx - 14 * s, cy - 70 * s)], fill=col, outline=OUTL)
def flag_icon(d, cx, cy):
    d.line([(cx - 40, cy + 50), (cx - 40, cy - 60)], fill=OUTL, width=6)
    for i in range(3):
        for j in range(2):
            c = OUTL if (i + j) % 2 == 0 else (255, 255, 255); d.rectangle([cx - 38 + 26 * i, cy - 60 + 26 * j, cx - 12 + 26 * i, cy - 34 + 26 * j], fill=c)
def plan_icon(d, k, cx, cy):
    if k == 0: boxcar(d, cx, cy + 50, 0.28, CARD, (False, False), 0.0, "", 0.0, False, True, False)
    elif k == 1: wheel(d, cx - 30, cy + 10, 36, 0.2); wheel(d, cx + 40, cy + 10, 36, 0.8)
    elif k == 2: brush(d, cx, cy + 10, 1.2, RED)
    elif k == 3: flag_icon(d, cx, cy)
    else: boxcar(d, cx - 10, cy + 50, 0.26, RED, (True, True), 0.0, "1"); heart(d, cx + 60, cy - 50, 18)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["BOX", "WHEELS", "PAINT", "GO!", "RACE DAY!"], plan_icon, RED))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= RACE DAY!", 80, RED, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

def runaway_wheel(u):
    """the wheel Papa drops: rolls away to the right (off screen) and is pushed back by Pom."""
    if u < SLIP_M: return None
    if u < BALL_M:
        q = (u - SLIP_M); x = 1000 + 260 * q + 120 * q * q; return x, FL - 55, -q * 9
    if u < PUSH_M: return None
    q = clamp((u - PUSH_M) / 1.6); x = 2050 - 1000 * ease(q); return x, FL - 55, 4 + q * 9
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=330, look=(40, 0)); P.update(x=820, look=(40, 10), mirror=False); sc.A["frog"].update(x=470)
    sc.under.append(lambda img, d: boxcar(d, 1620, FL + 10, 0.9, RED, (True, False), 0.0, "1", 0.0, False, True, True))
    if u < SLIP_M:
        P.update(arm=95, arm_l=-60, look=(30, 20)); sc.over.append(lambda img, d: wheel(d, 1000, FL - 230, 55, u * 2))
        if u > 0.6: sc.word("ONE, TWO...", 1500, 330, 90, BLUE, (u - 0.6))
    w_ = runaway_wheel(u)
    if w_ is not None: sc.over.append(lambda img, d: wheel(d, w_[0], w_[1], 55, w_[2]))
    if SLIP_M < u < BALL_M:
        P.update(arm=170, arm_l=-60, mouth=0.9, brows=1, x=820 + 180 * ease(clamp((u - SLIP_M) / 1.2)), run=1.0)
        sc.word("MY WHEEL!", 1500, 300, 110, RED, u - SLIP_M)
    if BALL_M < u < OPEN_M:
        q = clamp((u - BALL_M) / (PUSH_M + 1.6 - BALL_M)); bx = 2150 - 1000 * ease(q)
        if u > PUSH_M: bx = max(bx, (w_[0] + 120) if w_ else bx)
        pm_ball(sc, bx, FL, (u - BALL_M) * 420)
        P.update(x=1000, mirror=False, arm=170, arm_l=-170, mouth=0.9, brows=1, shock=True)
        Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
        if u > BALL_M + 0.6: sc.word("WHAT'S THAT?!", 640, 260, 100, PMC, u - BALL_M - 0.6)
    elif u >= OPEN_M:
        q = u - OPEN_M; px_ = 1290 + 20 * math.sin(q * 3) * max(0, 1 - q)
        if q < 0.4: pm_ball(sc, px_, FL - 80 * math.sin(math.pi * q / 0.4), 0, laugh=True)
        else: pm_at(sc, 1290, FL - 50 * abs(math.sin(min(q, 1.6) * 6)) * max(0, 1 - q / 1.6), z=5, mirror=True, laugh=q < 3.0, arm=170 if q < 2.6 else 95, arm_l=-170 if q < 2.6 else -30, look=(-30, 0))
        if q < 2.4: sc.word("ROLY-POLY... ROLL!", 1300, 250, 96, PMC, q)
        if 2.6 < q < 5.8: sc.word("POM THE PANDA!", 1500, 240, 90, PMC, q - 2.6)
        P.update(x=1000, mirror=False, laugh=q > 1.0, arm=150 if q > 5.4 else 95, arm_l=-150 if q > 5.4 else -40)
        sc.over.append(lambda img, d: wheel(d, 1110, FL - 55, 55, 1.0))
        if q > 0.6: Kd.update(laugh=True, arm=150, arm_l=-150)
        if q > 7.0: sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    sc.under.append(lambda img, d: boxcar(d, 1680, FL + 10, 0.8, RED, (True, True), 0.0, "1"))
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Pm = sc.A["pom"]; Pm.update(x=1080 + 30 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5):
        q = ((t - L1[4]["t0"]) / (8 * b * 2)) % 1.0; bx = 1250 + 200 * math.sin(q * 2 * math.pi)
        del sc.A["pom"]; pm_ball(sc, bx, FL, -260 * math.sin(q * 2 * math.pi) / (2 * math.pi * NS * S.PM_BALL_R / 360) * 0.6)
    if li in (6, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi)) * 60, arm=170, arm_l=-170)
    sc.over.append(lambda img, d: [B.star(d, 150 + 420 * j + 50 * math.sin(t + j), (t * 90 + 230 * j) % 600 + 60, 20, RC[j % 6]) for j in range(4)])

CONE_X = [560, 760, 960, 1160, 1360]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False)
    sc.A["kid"].update(look=(30, -10), x=130); sc.A["papa"].update(look=(30, -10), x=1760, mirror=True); sc.A["frog"].update(x=255)
    n = sum(1 for st in COUNT_C if u >= st)
    def cones_(img, d):
        for k, x in enumerate(CONE_X):
            f = clamp((u - COUNT_C[k] + 0.05) / 0.25); cone(d, x + 50 * f, FL + 10, 1.0, f, 1)
    sc.under.append(cones_)
    if u < 1.0: pm_at(sc, 440, FL, mirror=False, arm=150, arm_l=-150, laugh=True)
    elif u < 8.0:
        bx = CONE_X[0] - 120 + (u - 1.0) / (COUNT_C[-1] + 0.3 - 1.0) * (CONE_X[-1] - CONE_X[0] + 120) if u < COUNT_C[-1] + 0.3 else CONE_X[-1] + 60 * (u - COUNT_C[-1] - 0.3)
        pm_ball(sc, bx, FL, -(u - 1.0) * 300)
    else:
        q = u - 8.0; pm_at(sc, 1460, FL - 40 * abs(math.sin(q * 5)) * max(0, 1 - q), mirror=True, laugh=True, arm=170, arm_l=-170)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CONE_X[k], 600, 120, RC[k], u - st)
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: cone(d, x, cy + 30, 0.4)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 300), "5 cones!", 100, ORANGE, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the bottom falls out -> BOX PAPA runs round ----------------
CARX = 1000
def box_run_x(r): return 1000 + 520 * math.sin(r * 0.9)
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=240); F.update(x=370); Pm.update(x=1720, mirror=True)
    badge_ui(sc, 1, "THE BOX!", RED, None if u < 19.0 else False)
    if u < STEP1 + 0.6:
        q = clamp(u / (STEP1 + 0.6)); P.update(x=760 + 240 * q, mirror=False, feet=FL - 120 * math.sin(math.pi * q), arm=150, arm_l=-150, laugh=True)
        sc.under.append(lambda img, d: boxcar(d, CARX, FL + 10, 1.0, RED, (False, False), 0.0, "1", 0.0, False, True, False))
        sc.word("IN I GO!", 1450, 380, 100, RED, u)
    elif u < DROP1:
        in_car(sc, "papa", CARX, FL + 10, 1.0, RED, 0.0, (False, False), mirror=False, arm=150, arm_l=-150, laugh=True)
        P.update(mirror=False)
        sc.word("BEEP BEEP!", 1500, 420, 100, BLUE, u - STEP1 - 0.6)
    elif u < RUN1:
        r = u - DROP1; sc.box = True; P.update(x=CARX, feet=FL, mirror=False, arm=170, arm_l=-170, mouth=0.9, brows=1)
        sc.word("CRACK!", 1450, 380, 130, RED, r); sc.shake = 6 * max(0, 1 - r * 2)
        sc.under.append(lambda img, d: [d.rectangle([CARX - 200 + 140 * k, FL - 20, CARX - 90 + 140 * k, FL + 4], fill=CARD, outline=OUTL, width=4) for k in range(3)])
    else:
        r = u - RUN1; sc.box = True; x_ = box_run_x(r); vx = math.cos(r * 0.9)
        P.update(x=x_, feet=FL - 14 * abs(math.sin(r * 9)), mirror=vx < 0, run=1.0, arm=170, arm_l=-170, laugh=r > 2.0, tilt=8 if vx > 0 else -8, mouth=0.8 if r < 1.4 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x_ - (240 if vx > 0 else -240), FL - 300, -1 if vx > 0 else 1, 3, 90))
        if 0.8 < r < 4.6 and not sc.hook: sc.word("BOX PAPA!", 960, 280, 120, RED, r - 0.8)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: Pm.update(laugh=True, arm=170, arm_l=-170)
        if u > FROG1:
            q = u - FROG1; top = B.head_y(PS, P["feet"]) + 120
            fx, fy = arc((370, FL + 5), (x_, top), clamp(q / 0.8), 300)
            F.update(x=fx if q < 0.8 else x_, feet=fy if q < 0.8 else top - 8 * abs(math.sin(q * 9)), z=9, noshadow=True, laugh=q > 0.8, arm=150, arm_l=-150)
            if 1.0 < q < 3.0: sc.word("GIDDY-UP!", 1450, 220, 90, GREEN, q - 1.0)

# ---------------- TRY 2: the wheels pop off, the box spins like a top = SPINNY PAPA ----------------
WHEEL_DIRS = [(-1, -0.6), (1, -0.9), (-1, -1.3), (1, -0.4)]
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=240); F.update(x=370); Pm.update(x=1720, mirror=True)
    badge_ui(sc, 2, "THE WHEELS!", BLUE, None if u < 19.0 else False)
    if u < POP2:
        q = clamp((u - PUSH2) / (POP2 - PUSH2)); x_ = 820 + 160 * q
        in_car(sc, "papa", x_, FL + 10, 1.0, RED, u, (True, True), arm=150 if u > PUSH2 else 60, arm_l=-60, laugh=u > PUSH2)
        P.update(mirror=False)
        if u > PUSH2: sc.word("PUSH OFF!", 1500, 400, 100, BLUE, u - PUSH2)
    elif u < SPIN2:
        r = u - POP2
        in_car(sc, "papa", 980, FL + 10 + 60 * clamp(r / 0.6), 1.0, RED, 0.0, (False, False), arm=170, arm_l=-170, mouth=0.9, brows=1)
        P.update(mirror=False)
        for k, (dx, dy) in enumerate(WHEEL_DIRS):
            rr = clamp(r - 0.18 * k); wx = 980 + dx * (200 + 700 * rr); wy = FL - 55 + dy * 400 * rr + 500 * rr * rr
            if rr > 0: sc.over.append(lambda img, d, wx=wx, wy=min(wy, FL - 55), rr=rr: wheel(d, wx, wy, 55, rr * 12))
        sc.word("POP! POP! POP! POP!", 960, 230, 100, ORANGE, r)
        if r > 0.8: sc.word("BUMP!", 980, 420, 100, RED, r - 0.8); sc.shake = 4 if r < 1.1 else 0
    elif u < STOP2:
        r = u - SPIN2; sp = min(1.0, r / 1.5) * (1 - clamp((r - 4.6) / 1.4)); ang = r * 7 * sp
        mir = math.cos(ang * 2) < 0; w_ = abs(math.cos(ang * 2))
        x_ = 980 + 30 * math.sin(r * 3)
        in_car(sc, "papa", x_, FL + 70, 1.0, RED, 0.0, (False, False), mirror=mir, arm=170, arm_l=-170, mouth=0.9, brows=1)
        P.update(mirror=mir)
        sc.over.append(lambda img, d: [d.arc([x_ - 360 - 30 * k, FL - 60 - 20 * k, x_ + 360 + 30 * k, FL + 40 + 20 * k], (t * 500 + 120 * k) % 360, (t * 500 + 120 * k + 70) % 360, fill=(255, 255, 255), width=8) for k in range(3)])
        if r < 3.0: sc.word("SPIN! SPIN!", 1480, 400, 110, PURP, r)
        elif not sc.hook: sc.word("SPINNY PAPA!", 1480, 400, 100, PURP, r - 3.0)
        Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1, laugh=r > 2.0)
    else:
        r = u - STOP2; sc.dizzy = r < 6.0
        in_car(sc, "papa", 980, FL + 70, 1.0, RED, 0.0, (False, False), arm=95 + 20 * math.sin(r * 4), arm_l=-95, tilt=10 * math.sin(r * 3) * max(0, 1 - r / 6), blink=r < 1.0)
        P.update(mirror=False, mouth=0.6 if r < 4 else None, laugh=r > 6.0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.0: Pm.update(x=1720 - 300 * ease(r), run=1.0)
        else:
            q = r - 1.0; pm_ball(sc, 1500 + 250 * math.sin(q * 1.2), FL, q * 300) if q < 4.0 else pm_at(sc, 1460, FL, mirror=True, laugh=True, arm=170, arm_l=-60)
            if 0.3 < q < 4.0:
                for k in range(4):
                    if q > 0.8 + 0.7 * k: sc.over.append(lambda img, d, k=k: wheel(d, 1600 + 70 * k, FL - 55, 50, 0))
        if 4.0 < r < 7.0: sc.word("DIZZY...", 1480, 400, 100, PURP, r - 4.0)
        if r > 6.6: cheer(sc, "kid", u)
        if r > 7.0: F.update(feet=FL + 5 - abs(math.sin(u * 5)) * 60, laugh=True)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.under.append(lambda img, d: boxcar(d, 1700, FL + 10, 0.8, RED, (True, True), 0.0, "1"))
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "BEEP! BEEP!", 160, RED, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "ZOOM!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "ROLL!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PMC, y=300))
    for nm in ("kid", "papa", "pom"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 8); a_.update(arm=95 + 30 * sw, arm_l=-95 - 30 * sw, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=90, arm_l=-90, tilt=14, feet=FL - 20 * abs(math.sin(u * 8)), laugh=True)
        if 9.4 < u < 13.4 and nm != "pom": a_.update(arm=170, arm_l=-170, tilt=20 * math.sin(u * 4), laugh=True)
    if 9.4 < u < 13.4:
        del sc.A["pom"]; pm_ball(sc, 1170 + 120 * math.sin((u - 9.4) * 2), FL, -120 * math.sin((u - 9.4) * 2) / (math.pi * NS * S.PM_BALL_R / 90))

def boxes_x(u):
    if 4.0 < u < 7.0:
        q = u - 4.0; return [x + 130 * math.sin(q * 3.3 + i * 2.1) for i, x in enumerate(BOXES)]
    return list(BOXES)
def plain_box(d, x, base, s=1.0, wig=0.0, col=CARD, t=0.0):
    wg = wig * 10 * math.sin(t * 25)
    pts = [(x - 130 * s + wg, base), (x + 130 * s + wg, base), (x + 125 * s + wg, base - 220 * s), (x - 125 * s + wg, base - 220 * s)]
    d.polygon(pts, fill=col); d.line(pts + pts[:1], fill=OUTL, width=6)
    for sx in (-1, 1):
        fl_ = [(x + sx * 125 * s + wg, base - 220 * s), (x + sx * 170 * s + wg, base - 260 * s), (x + sx * 40 * s + wg, base - 260 * s), (x + sx * 10 * s + wg, base - 220 * s)]
        d.polygon(fl_, fill=CARD_D); d.line(fl_ + fl_[:1], fill=OUTL, width=5)
    d.line([(x - 60 * s + wg, base - 120 * s), (x + 60 * s + wg, base - 120 * s)], fill=CARD_D, width=8)
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Pm = sc.A["pom"]
    sc.A["papa"].update(x=390, look=(40, -20)); Pm.update(x=1650, look=(-30, 10), mirror=True); sc.A["kid"].update(x=150, look=(40, -20)); sc.A["frog"].update(x=270)
    wig = 10.4 < u < 11.0; bx_ = boxes_x(u)
    def bxs(img, d):
        for i, x in enumerate(bx_): plain_box(d, x, FL + 10, 1.0, 1.0 if (wig and i == 2) else 0.0, [CARD, (230, 190, 130), (200, 155, 95)][i], t)
    sc.over.append(bxs)
    if 3.6 < u < 7.0:
        del sc.A["pom"]; q = u - 3.6; pm_ball(sc, 1650 - 1000 * (0.5 - 0.5 * math.cos(q * 1.85)), FL, q * 380, z=8)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (BOXES[1], FL - 200), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=bx_[1], feet=FL - 180 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", BOXES[1], 340, 110, GREEN, u - 11.6)
    if 4.0 < u < 7.0: sc.word("MIX, MIX!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which box is Froggy in?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, BOXES[i], 600, 90, [RED, ORANGE, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", BOXES[2], 560, 90, PINK, u - 10.4)
    if u > 13.6 and "pom" in sc.A: sc.A["pom"].update(laugh=True)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: down the hill, the RAMP -> FLOWER PAPA (hook) ----------------
RAMPX, BEDX = 1000, 1290
def t3_car(u):
    """the car's (x, base, tilt) rolling down the hill to the ramp."""
    q = clamp((u - GO3) / (RAMP3 - GO3)); x = 620 + (RAMPX - 620) * q ** 1.6
    x2 = x + 3; tilt = math.degrees(math.atan2(hill_y(x2) - hill_y(x), 3))
    base = hill_y(x) + 34 if x < 1150 else 885
    return x, base, tilt
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=1660, mirror=True); F.update(x=1530); Pm.update(x=1830, mirror=True)
    badge_ui(sc, 3, "THE RAMP!", PINK, None if u < 20.0 else False)
    sc.under.append(lambda img, d: flower_bed(d, BEDX, FL + 10, 300, 4, 1.0 if u < LAND3 else 0.7))
    if u < LAND3: sc.under.append(lambda img, d: BK.ramp(d, RAMPX + 60, 905, 300, 120))
    if u < RAMP3:
        x_, b_, tl = t3_car(u)
        in_car(sc, "papa", x_, b_, 0.95, RED, u if u > GO3 else 0.0, (True, True), tl, arm=170 if u > GO3 else 95, arm_l=-170 if u > GO3 else -40, laugh=u > GO3, tilt=-tl)
        P.update(mirror=False, z=1)
        if u > GO3: sc.word("DOWN THE HILL!", 960, 240, 100, RED, u - GO3); sc.over.append(lambda img, d: ST.whoosh_lines(d, x_ - 300, b_ - 200, -1, 3, 90))
        Kd.update(arm=150, arm_l=-150, look=(-40, -20)); Pm.update(look=(-40, -20))
    elif u < LAND3:
        r = (u - RAMP3) / (LAND3 - RAMP3); x_, f_ = arc((RAMPX + 120, 830), (BEDX, FL - 40), r, 330)
        P.update(x=x_, feet=f_, rot=-400 * r, cy=f_ - 270, mirror=False, mouth=0.9, brows=1, arm=170, arm_l=-170, noshadow=True)
        cx_, cy_ = arc((RAMPX + 150, 800), (BEDX - 330, 880), r, 300)
        sc.over.append(lambda img, d: boxcar(d, cx_, cy_ + 40, 0.8, RED, (True, True), u, "1", -200 * r))
        sc.word("WHEEEE!", 900, 220, 140, BLUE, u - RAMP3)
        Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1, look=(-30, -40)); Pm.update(shock=True, arm=170, arm_l=-170)
    else:
        r = u - LAND3; sc.flowers = 1.0
        sc.under.append(lambda img, d: boxcar(d, BEDX - 420, FL - 230, 0.8, RED, (True, True), 0.0, "1", 180.0))
        f_ = FL + 30 - (0 if r > 1.2 else 60 * math.sin(math.pi * clamp(r / 0.5)))
        P.update(x=BEDX, feet=f_, mirror=False, arm=150 + 15 * math.sin(r * 4), arm_l=-150 - 15 * math.sin(r * 4), blink=r < 0.5,
                 mouth=0.8 if r < 1.6 else None, laugh=r > 6.0, tilt=5 * math.sin(r * 2.5))
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.5: sc.shake = 6; sc.over.append(lambda img, d: [d.ellipse([BEDX + 300 * math.cos(j) - 14, FL - 160 - 260 * r + 40 * math.sin(j * 3) - 14, BEDX + 300 * math.cos(j) + 14, FL - 160 - 260 * r + 40 * math.sin(j * 3) + 14], fill=[RED, PINK, YEL, PURP][j % 4]) for j in range(10)])
        if 0.4 < r < 4.4 and not sc.hook: sc.word("FLOWER PAPA!", 960, 260, 130, PINK, r - 0.4)
        Kd.update(x=1660); F.update(x=1530)
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.4: Pm.update(laugh=True, arm=170, arm_l=-170)
        if 12.0 < u:
            q = u - 12.0; hy = B.head_y(PS, P["feet"])
            fx, fy = arc((1530, FL + 5), (BEDX + 160, hy - 175), clamp(q / 0.7), 300)
            F.update(x=fx if q < 0.7 else BEDX + 160, feet=fy if q < 0.7 else hy - 170 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.7)
            if 0.7 < q < 2.4: sc.word("SO PRETTY!", 620, 260, 90, GREEN, q - 0.7)
        if 15.0 < u < 17.6: P.update(brows=1, look=(-10, -30)); sc.word("SNIFF, SNIFF!", 620, 260, 90, PINK, u - 15.0)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the steering wheel goes zig-zag into the lemonade stand = LEMONADE PAPA ----------------
STANDX = 1460
@v
def V_try4(sc):
    u, t = sc.u, sc.t; sc.cones = False; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=140); F.update(x=40); Pm.update(x=1820, mirror=True)
    badge_ui(sc, 4, "THE STEERING!", YEL, None if u < 17.0 else False)
    if u < CRASH4 + 0.2: sc.under.append(lambda img, d: lemonade_stand(d, STANDX, FL - 30))
    if u < CRASH4:
        q = clamp((u - GO4) / (CRASH4 - GO4)); x_ = 640 + (STANDX - 300 - 640) * q
        zz = 22 * math.sin(max(0, u - GO4) * 5) if u > GO4 else 0
        in_car(sc, "papa", x_, FL + 10 + 0.0, 0.9, RED, u if u > GO4 else 0, (True, True), zz * 0.3, arm=95 + 40 * math.sin(u * 5), arm_l=-95 + 40 * math.sin(u * 5), laugh=u < 3.6, mouth=0.9 if u > 3.6 else None, tilt=zz * 0.4)
        P.update(mirror=False)
        if P.get("mouth") is None: P.pop("mouth", None)
        if GO4 < u < 3.6: sc.word("ZIG! ZAG!", 1150, 340, 110, ORANGE, u - GO4)
        if u > 3.6: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1); sc.word("LOOK OUT!", 1150, 340, 110, RED, u - 3.6)
    else:
        r = u - CRASH4; sc.lemon = r > 0.25
        sc.under.append(lambda img, d: lemonade_stand(d, STANDX + 60, FL - 30, 0.0))
        in_car(sc, "papa", STANDX - 200, FL + 10, 0.9, RED, 0.0, (True, True), -6, arm=150 if r > 1.0 else 95, arm_l=-150 if r > 1.0 else -95, blink=r < 0.5, laugh=r > 2.0,
               mouth=0.8 if r < 1.6 else None)
        P.update(mirror=False)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.2:
            sc.over.append(lambda img, d: [lemon(d, STANDX - 200 + 360 * math.cos(j * 1.2), FL - 520 - 300 * r + 500 * r * r + 30 * math.sin(j * 3), 1.2, 0) for j in range(6)])
            sc.over.append(lambda img, d: [d.ellipse([STANDX - 200 + 260 * math.cos(j * 0.8) * r * 2 - 16, FL - 600 + 200 * math.sin(j) - 300 * r + 600 * r * r - 16, STANDX - 200 + 260 * math.cos(j * 0.8) * r * 2 + 16, FL - 600 + 200 * math.sin(j) - 300 * r + 600 * r * r + 16], fill=(255, 225, 70)) for j in range(10)])
        if r < 0.5: sc.shake = 6
        if r < 1.4: sc.word("SPLASH!", 1500, 280, 130, YEL, r)
        if 1.4 < r < 5.4 and not sc.hook: sc.word("LEMONADE PAPA!", 960, 250, 110, (235, 170, 20), r - 1.4)
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        Pm.update(laugh=r > 1.0, arm=170, arm_l=-170)
        if r > 3.6:
            q = r - 3.6; hy = B.head_y(PS, FL + 10 - 90)
            fx, fy = arc((40, FL + 5), (STANDX - 200 + 120, hy - 175), clamp(q / 0.8), 320)
            F.update(x=fx if q < 0.8 else STANDX - 80, feet=fy if q < 0.8 else hy - 170 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.8 and q < 2.0, brows=1 if q > 2.0 else 0)
        if u > 15.6: P.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["pom"].update(x=1150, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)
    sc.under.append(lambda img, d: boxcar(d, 1500, FL + 10, 0.85, RED, (True, False), 0.0, "1", 8))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Pm = sc.A["pom"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    Pm.update(x=1100, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=820); Kd.update(x=520); sc.A["frog"].update(x=650)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6:
        sc.under.append(lambda img, d: plain_box(d, 1450, FL + 10, 1.0)); sc.word("STRONG!", 1450, 560, 90, RED, u - 1.0)
        P.update(arm=150, arm_l=-150, laugh=True)
    elif 3.6 <= u < 5.4:
        sc.over.append(lambda img, d: wheel(d, 1450, FL - 120, 80, u * 3)); sc.word("TIGHT!", 1450, 560, 90, BLUE, u - 3.6)
    elif 5.4 <= u < 7.4:
        del sc.A["pom"]; pm_ball(sc, 1100 + 60 * (u - 5.4), FL, -(u - 5.4) * 60); sc.word("SLOW...", 1450, 400, 90, GREEN, u - 5.4)
    elif 7.4 <= u < 10.6: Pm.update(laugh=True, arm=170, arm_l=-170); sc.word("TEAMWORK!", 1100, 300, 90, PURP, u - 7.4)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2 and "pom" in sc.A: sc.A["pom"].update(laugh=True, arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 5)))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 520 + 110 * k, 120
            if k < n: q = pop(t - CL_T[k], 0.3); wheel(d, x, y, 40 * (0.6 + 0.4 * q), t * 3)
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x, laugh=True, arm=95 + 60 * math.sin(ph * math.pi), arm_l=-95 + 60 * math.sin(ph * math.pi), tilt=8 * math.sin(ph * math.pi), feet=FL - (40 if jump else 0))
    if L is not None and L["li"] == 3:
        del sc.A["pom"]; q = (t - L["t0"]) / (8 * b); pm_ball(sc, 1500 - 600 * math.sin(math.pi * q), FL, 360 * q * 2)
    else: sc.A["pom"].update(x=1150, laugh=True, arm=150 + 20 * math.sin(ph * math.pi), arm_l=-150, feet=FL - (40 if jump else 0))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 520 + 110 * k, 290, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy's mini box car rolls away by itself ----------------
MINIX = 1300
def mini_xy(u):
    if u < ROLL_U: return MINIX, FL + 10
    q = u - ROLL_U; return MINIX + 120 * q * q + 40 * q, FL + 10
@v
def V_twist(sc):
    u, t = sc.u, sc.t
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Pm = sc.A["pom"]
    P.update(x=680); Kd.update(x=380); Pm.update(x=1060, mirror=False); F.update(x=540)
    mx, mb = mini_xy(u)
    if mx < W + 300:
        sc.mid.append(lambda img, d: boxcar(d, mx, mb, 0.55, BLUE, (True, True), u if u > ROLL_U else 0.0, "2"))
    if u < HOPIN_U: cheer(sc, "kid", u); Kd.update(x=400)
    elif u < HOPIN_U + 0.8: fx, fy = arc((560, FL + 5), (MINIX, FL - 65), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif mx < W + 200: F.update(x=mx, feet=mb - 75, z=1, noshadow=True, arm=150, arm_l=-150, laugh=u < ROLL_U + 1.0, mouth=0.9 if u > ROLL_U + 1.0 else None)
    else: F.update(nodraw=True)
    if F.get("mouth") is None: F.pop("mouth", None)
    if HOPIN_U + 0.8 < u < ROLL_U: sc.word("VROOM!", MINIX, 520, 90, GREEN, u - HOPIN_U - 0.8)
    if u > ROLL_U:
        if mx < W + 200: sc.over.append(lambda img, d: ST.whoosh_lines(d, mx - 220, FL - 120, -1, 3, 80))
        if u < ROLL_U + 1.8: sc.word("UH-OH!", 900, 260, 140, RED, u - ROLL_U)
        elif u < AWAY_U + 1: sc.word("BYE-BYE, FROGGY!", 1150, 300, 100, GREEN, u - ROLL_U - 1.8)
        P.update(arm=170, arm_l=-60, look=(40, -20), brows=1, tilt=-6); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -20), laugh=False)
    if 11.6 < u < 14.0: Pm.update(laugh=True, arm=170, arm_l=-60)
    if u > 14.0:
        P.update(x=700 + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=400 + 1800 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        Pm.update(x=950 + 1300 * ease(clamp((u - 14.6) / 1.6)), run=1.0, mirror=False)

# ---------------- chase along the sidewalk ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def mini_ahead(sc, x, u, t):
    sc.back.append(lambda img, d: boxcar(d, x, FL + 10, 0.55, BLUE, (True, True), u, "2"))
    sc.actor("frog", "frog", x, FL - 75, 0.42, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    mini_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], log, "back", "HOP!", ORANGE), ("duck", EV[1][1], flags, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], puddle, "under", "SPLASH!", BLUE), ("bump", EV[3][1], bush_at, "mid", "BUSH!", (60, 150, 60))]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.bush = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("BUSH PAPA!", 1450, 430, 110, (60, 150, 60), u - su - 0.3)
    if u < 40.4: pm_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=False, run=1.0, arm=95, arm_l=-95, tilt=-8)
    else:
        q = u - 40.4; hx_ = PXC + 330 + 900 * ease(clamp((q - 0.6) / 4.0))
        if q < 0.6: pm_at(sc, PXC + 330, FL, z=5, mirror=False, arm=170, arm_l=-170, laugh=True)
        else: pm_ball(sc, hx_, FL, -(q - 0.6) * 700)
        if q < 2.4: sc.word("ROLY-POLY... ROLL!", 1100, 230, 96, PMC, q)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CAR!", u + 0.3, RED, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0:
        for k in range(3): bamboo(d, cx - 40 * s + 40 * s * k, cy + 70 * s, cy - 70 * s + 15 * k * s, int(22 * s))
    elif i == 1:
        d.polygon([(cx - 80 * s, cy + 30 * s), (cx + 80 * s, cy + 30 * s), (cx + 80 * s, cy), (cx + 10 * s, cy - 20 * s), (cx - 20 * s, cy - 60 * s), (cx - 80 * s, cy - 60 * s)], fill=BLUE, outline=OUTL)
        d.rectangle([cx - 85 * s, cy + 25 * s, cx + 85 * s, cy + 45 * s], fill=(255, 255, 255), outline=OUTL, width=3)
    else:
        d.ellipse([cx - 80 * s, cy - 50 * s, cx + 80 * s, cy + 50 * s], fill=(150, 150, 160), outline=OUTL, width=4)
        d.ellipse([cx - 40 * s, cy - 30 * s, cx, cy - 5 * s], fill=(180, 180, 190))
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.bush = True
    mini_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What do pandas love to eat?", 84, PMC, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Bamboo"), ("B", "A shoe"), ("C", "A rock")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "BAMBOO! Yum, yum!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t
    LPX, LKX, CSTOP, PSTOP = 1620, 1340, 700, 950
    hy = B.head_y(PS, FL)
    # the mini car rolls in from the left; Pom (a ball) zooms past it, uncurls in front and stops it with a BOING
    if u < STOP_U:
        q = u / STOP_U; mx = -250 + (CSTOP + 250) * q
        sc.mid.append(lambda img, d: boxcar(d, mx, FL + 10, 0.55, BLUE, (True, True), u, "2"))
        sc.actor("frog", "frog", mx, FL - 75, 0.42, z=1, noshadow=True, arm=150, arm_l=-150, mouth=0.8)
        pm_ball(sc, -600 + (PSTOP + 600) * ease(clamp(q * 1.1)), FL, -u * 700, z=6)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, mx - 260, FL - 140, -1, 3, 80))
    else:
        mx = CSTOP + 40 * ease(clamp((u - STOP_U) / 0.3))
        sc.mid.append(lambda img, d: boxcar(d, mx, FL + 10, 0.55, BLUE, (True, True), 0.0, "2"))
        pm_at(sc, PSTOP, FL, z=6, mirror=True, arm=95 if u < STOP_U + 1.0 else 170, arm_l=-95 if u < STOP_U + 1.0 else -170, laugh=u > STOP_U + 0.6, look=(-30, 0))
        if u < STOP_U + 1.4: sc.word("BOING!", 620, 560, 130, PMC, u - STOP_U)
        if u < BOUNCE_U: sc.actor("frog", "frog", mx, FL - 75, 0.42, z=1, noshadow=True, mouth=0.8)
        elif u < HEAD_U:
            q = (u - BOUNCE_U) / (HEAD_U - BOUNCE_U); fx = mx + (LPX - mx) * q; fy = FL - 75 - 560 * math.sin(math.pi * q) + (hy - 240 - FL + 75) * q
            sc.actor("frog", "frog", fx, fy, 0.5, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150, rot=360 * q * 2)
            if q < 0.4: sc.word("WHEEE!", fx, max(200, fy - 200), 100, GREEN, u - BOUNCE_U)
        else:
            r = u - HEAD_U; sc.actor("frog", "frog", LPX, hy - 240 - 20 * abs(math.sin(r * 5)) * max(0, 1 - r / 3), 0.5, z=8, noshadow=True, laugh=True)
    sc.actor("papa", "papa", LPX, hop(u, 6, 30) if HEAD_U + 0.8 < u < HEAD_U + 3 else FL, PS, z=4, mirror=True, arm=170 if u > BOUNCE_U else 30, arm_l=-170 if u > BOUNCE_U else -30,
             laugh=u > HEAD_U + 0.6, look=(-40, -40), brows=1 if u < HEAD_U else 0)
    sc.actor("kid", "kid", LKX, hop(u, 7, 40) if HEAD_U + 0.8 < u < HEAD_U + 4 else FL, KS, z=5, mirror=True, arm=150 if u > 1.0 else 40, arm_l=-150 if u > 1.0 else -30, laugh=u > HEAD_U + 0.6, look=(-30, -40))
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_U + 1.4: sc.over.append(lambda img, d: [heart(d, 1300 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: build together, the big RACE, everyone wins ----------------
def finish_line(d, x, cut=0.0):
    for sx in (-1, 1): d.rectangle([x + sx * 10 - 8, FL - 520, x + sx * 10 + 8, FL + 10], fill=(255, 255, 255), outline=OUTL, width=3) if sx < 0 else None
    d.rectangle([x - 14, FL - 520, x + 14, FL + 10], fill=(255, 255, 255), outline=OUTL, width=4)
    for k in range(10):
        c = OUTL if k % 2 == 0 else (255, 255, 255); d.rectangle([x - 14, FL - 520 + 50 * k, x + 14, FL - 470 + 50 * k], fill=c)
    d.rounded_rectangle([x - 150, FL - 620, x + 150, FL - 520], radius=20, fill=GOLD, outline=OUTL, width=5)
    B.big_text(d, (x, FL - 570), "FINISH", 56, RED, 1.0)
@v
def V_final(sc):
    u, t = sc.u, sc.t; sc.cones = False
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    if u < 10.0:
        sw = math.sin(t * 6)
        P.update(x=760, mirror=False, laugh=True, arm=60 + 40 * sw, arm_l=-60); Kd.update(x=420, mirror=False, laugh=True, arm=150, arm_l=-60)
        Pm.update(x=1680, mirror=True, laugh=True, arm=95 + 40 * sw, arm_l=-95); F.update(x=1300)
        k = clamp(u / 8.0)
        sc.under.append(lambda img, d: boxcar(d, 1150, FL + 10, 1.05, RED, (k > 0.3, k > 0.6), 0.0, "1"))
        if u > 0.6 and u < 8.6: sc.over.append(lambda img, d: [B.star(d, 1150 + 300 * math.cos(u * 3 + j), FL - 400 + 60 * math.sin(u * 4 + j), 16, RC[j % 6]) for j in range(3)])
        if 0.6 < u < 3.4: sc.word("STRONG BOX!", 1150, 330, 90, RED, u - 0.6)
        elif 3.6 < u < 6.6: sc.word("TIGHT WHEELS!", 1150, 330, 90, BLUE, u - 3.6)
        elif 7.0 < u < 10.0: sc.word("TOGETHER!", 1150, 330, 100, PURP, u - 7.0)
    else:
        r = u - 10.0
        cx_ = 700 if r < GO_F - 10.0 else 700 + 1500 * ((r - (GO_F - 10.0)) / (WIN_F - GO_F)) ** 1.3
        cx_ = min(cx_, 1420)
        del sc.A["papa"]; del sc.A["kid"]
        sc.actor("kid", "kid", cx_ + 120, FL + 10 - 100, KS, z=2, mirror=True, arm=170, arm_l=-170, laugh=True, noshadow=True)
        sc.actor("papa", "papa", cx_ - 110, FL + 10 - 100, PS, z=1, mirror=True, arm=170 if r > GO_F - 10.0 else 95, arm_l=-170 if r > GO_F - 10.0 else -60, laugh=True, noshadow=True)
        sc.mid.append(lambda img, d: boxcar(d, cx_, FL + 10, 1.15, RED, (True, True), u if r > GO_F - 10.0 else 0.0, "1"))
        F.update(x=cx_ + 40, feet=B.head_y(PS, FL - 90) - 175, z=9, noshadow=True, laugh=True)
        if r < GO_F - 10.0:
            pm_at(sc, 1150 - 340, FL, mirror=False, arm=150, arm_l=-150, laugh=True)
            pm_x = None
            sc.word(["READY...", "SET...", "GO!"][min(2, int(r / 0.55))], 960, 260, 130, [RED, YEL, GREEN][min(2, int(r / 0.55))], r % 0.55)
        elif u < WIN_F:
            pm_ball(sc, min(1790, cx_ + 430), FL, -(u - GO_F) * 700)
        else:
            pm_at(sc, 1790, FL - 40 * abs(math.sin(u * 5)), mirror=True, laugh=True, arm=170, arm_l=-170)
        sc.under.append(lambda img, d: finish_line(d, 1250))
        if u > WIN_F - 0.3:
            q = u - WIN_F + 0.3
            sc.over.append(lambda img, d: K.confetti(d, 1250, 300, q % 2.5, 40, seed=3))
            sc.word("WE ALL WIN!", 900, 260, 130, GOLD, q)
        if r < 1.6: sc.word("RACE TIME!", 960, 260, 110, RED, r)
        if r > GO_F - 10.0 and u < WIN_F: sc.over.append(lambda img, d: ST.whoosh_lines(d, cx_ - 420, FL - 220, -1, 3, 110))

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc)
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 780))):
        sw = math.sin(u * math.pi * 1.0 + i)
        sc.A[nm].update(x=x, arm=95 + 60 * sw, arm_l=-95 + 60 * sw, laugh=True, tilt=14 * sw, mirror=int(u * 2 + i) % 2 == 0)
        sc.A[nm].update(feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    ph = (u % 4.0) / 4.0
    if ph < 0.5:
        del sc.A["pom"]; q = ph / 0.5; pm_ball(sc, 1180 + 300 * math.sin(math.pi * 2 * q), FL, -300 * math.sin(math.pi * 2 * q) / (math.pi * NS * S.PM_BALL_R / 180))
    else: sc.A["pom"].update(x=1180, laugh=True, arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 6)))
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    sc.over.append(lambda img, d: [B.star(d, 100 + 250 * j + 50 * math.sin(u + j), (u * 160 + 190 * j) % 800 + 40, 22, RC[j % 6]) for j in range(8)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "ROLY-POLY DANCE!", u + 0.4, PMC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["ROLL!", "SPIN!", "WHEEE!"][j], 960, 200, 120, [GREEN, ORANGE, RED][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    sc.under.append(lambda img, d: boxcar(d, 1580, FL + 10, 0.8, RED, (True, True), 0.0, "1"))
    for nm, x in (("kid", 420), ("papa", 780)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["pom"].update(x=1150 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, laugh=True, arm=150 + 20 * sw, arm_l=-150)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "RACE PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(x=780); sc.A["kid"].update(x=420); sc.A["frog"].update(x=600)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["pom"].update(x=1120, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Roly-poly... see you soon!", 64, PMC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _hill_bg(cx, cy, blur=3):
    img = make_hill(False).filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def _petals(d, n=16, seed=3):
    rnd = random.Random(seed)
    for j in range(n):
        x, y = rnd.uniform(80, W - 80), rnd.uniform(200, 900); r = rnd.uniform(14, 24)
        d.ellipse([x - r, y - r, x + r, y + r], fill=[RED, PINK, YEL, PURP, ORANGE][j % 5], outline=OUTL, width=3)
def thumb_a(path):
    """FLOWER PAPA?! - Papa flies off the ramp upside down, the box car flips, the flower bed below, Pom rolling."""
    img = _hill_bg(1000, 420); d = ImageDraw.Draw(img)
    flower_bed(d, 1150, 1100, 520, 7, 1.3)
    boxcar(d, 560, 1040, 1.0, RED, (True, True), 0.3, "1", -25)
    L = B.char_layer("papa", 0.8, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1).rotate(-35, expand=True, resample=Image.BICUBIC)
    _stick(img, L, 1050, 880, 12); d = ImageDraw.Draw(img)
    flower_on(d, dict(x=1110, s=0.8, feet=840), 0.3)
    _petals(d, 14, 5)
    S.pom_sticker(img, 0.5, 1720, 1060, 12, t=0.05, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    _stick(img, B.frog_img(0.5, 0.0), 1450, 560, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLOWER", "PAPA?!"], 360, 30, [160, 180], [PINK, RED])
    B.bubble(d, 1640, 90, "WHEEE!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """MEET POM! - Pom rolls down the hill as a giant ball, Papa + Barsy in the box car flee, Froggy flies."""
    img = _hill_bg(1000, 420); d = ImageDraw.Draw(img)
    L = S.pom_layer(0.95, 0.1, roll=1.0, laugh=True)
    c = int(S.PM_BALL_C * 0.95); hw = L.width // 2; L = L.crop((0, max(0, c - hw), L.width, c + hw)).rotate(25, expand=True, resample=Image.BICUBIC)
    for k in range(4): d.arc([1150 - 420 - 40 * k, 420 - 420 - 40 * k, 1150 + 420 + 40 * k, 420 + 420 + 40 * k], 150 + 10 * k, 210 + 10 * k, fill=(255, 255, 255), width=10)
    _stick(img, L, 1250, 1060, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.66, mirror=True, mouth=0.9, arm=170, arm_l=-170, brows=1), 520, 960, 12); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.52, mirror=True, laugh=True, arm=170, arm_l=-170), 300, 990, 12); d = ImageDraw.Draw(img)
    boxcar(d, 430, 1070, 1.05, RED, (True, True), 0.3, "1")
    ST.whoosh_lines(d, 900, 800, 1, 3, 140)
    _stick(img, B.frog_img(0.5, 0.3), 820, 420, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MEET", "POM!"], 360, 30, [170, 190], [BLUE, PMC])
    B.bubble(d, 1640, 90, "ROLL!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """LEMONADE PAPA - Papa crashes into the lemonade stand, lemons flying, Pom + Barsy laughing."""
    img = _hill_bg(1000, 420); d = ImageDraw.Draw(img)
    lemonade_stand(d, 1350, 1060, 0.0)
    _stick(img, B.char_layer("papa", 0.8, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1), 900, 1020, 12); d = ImageDraw.Draw(img)
    lemonade_on(d, dict(x=900, s=0.8, feet=1020), 0.3)
    boxcar(d, 900, 1110, 1.1, RED, (True, True), 0.3, "1", -8)
    rnd = random.Random(3)
    for j in range(9): lemon(d, rnd.uniform(500, 1500), rnd.uniform(220, 560), 1.6, 0)
    S.pom_sticker(img, 0.5, 1720, 1070, 12, t=0.2, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1100, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SOUR", "PAPA?!"], 360, 30, [170, 180], [YEL, RED])
    B.bubble(d, 1640, 90, "SPLASH!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_box_car_race_mix_up", (W, H))
