"""Papa's Stargazing Mix-Up! (Meet Fizz the Firefly) - 16:9 story cartoon, ~8 min (2026-12-24, first long video of
the day: debut of FIZZ THE FIREFLY, Ollie the Owl visits at the end).
Setting: OUTDOORS a grassy backyard HILL at twilight (purple-blue sky, a big moon, twinkling stars, far town lights,
a big oak tree with a rope swing, a checked picnic blanket, a telescope, a lantern, a red wagon) and a scrolling
NIGHT MEADOW for the chase (fence, bushes, mushrooms, puddles with the moon in them).
Story: star night! PLAN blanket / cocoa / telescope / wish = STARS! -> a tiny light zig-zags in the bushes... WHO'S
THAT?! -> "Zip, zap... GLOW TIME!" it's Fizz -> SONG 1 "Starry Night Out" -> count 5 stars -> TRY 1 Papa looks in the
telescope... a GIANT EYE (Froggy at the other end!), he jumps, the tube lands on his head = TELESCOPE PAPA -> TRY 2 a
gust lifts the blanket, it wraps Papa = BURRITO PAPA -> call & response BLINK! GLOW! WOW! -> which picnic basket is
Froggy under? -> TRY 3 the rope swing goes higher and higher "to the moon" = SWING PAPA (hook), LAUNCH into the oak =
TREE PAPA -> sub BONK -> TRY 4 a butterfly net for a "shooting star" (it's Fizz!), the net lands on Papa, acorns rain =
NET PAPA -> sad -> Fizz: be QUIET / look UP / wait for the DARK / TOGETHER -> SONG 2 "Ten Little Glows" (ten fireflies
light up) -> TWIST Froggy hops into the red wagon and it rolls down the hill -> CHASE through the night meadow (fence
HOP, low branch DUCK, puddle SLIDE, bush = BUSH PAPA) -> QUIZ "What comes out at night?" -> too dark... Fizz GLOWS super
bright, the wagon stops in the hay -> a shooting star, make a wish, Ollie hoots hello -> glow wiggle dance -> reprise
party -> outro.
Hook (first 5 s): SWING PAPA! -> "How did THIS happen?!" -> "Earlier that evening..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import lights as LT
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk, plop, squeak = TY.whoa, TY.chimes, TY.bonk, TY.plop, TY.squeak
Tf = LT.Tf

W, H = 1920, 1080
FL = 950
PX, PS = 820, 0.74
BX, KS = 300, 0.62
FX, FS = 500, 0.5
ZX, ZS = 1380, 0.34          # Fizz (hovers: feet = FL - HOV)
HOV = 170
OLX, OS = 1600, 0.41
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); TEAL = (20, 140, 155); VIO = (150, 60, 190)
GOLD = (255, 200, 60); LIME = (75, 150, 20); GLOW = (255, 240, 120); NAVY = (40, 50, 110)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
MOON = (1180, 150, 88)
TX = 1060                      # telescope tripod
SWX, PIVY, ROPE = 1480, 300, 480
TRX = 1810                     # oak trunk
WGX = 120                      # red wagon
LANX = 640

mel = S.mel
SONG1 = [
    mel("Pack the blan ~ket, grab a cup,", "D5 B4 G4 B4 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Climb the hill and look way up!", "E5 C5 A4 C5 E5 F#5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Moon is shin ~ing, big and round,", "G5 F#5 E5 D5 E5 C5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Crick ~ets sing a chirp ~y sound!", "C5 D5 E5 D5 B4 A4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Fizz goes zip and Fizz goes zap,", "B4 D5 G5 D5 B4 D5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Glow ~ing bright just like a lamp!", "A5 G5 F#5 E5 D5 E5 F#5", ".5 .5 .5 .5 1 1 4"),
    mel("Star ~ry, star ~ry, star ~ry night,", "G5 E5 G5 E5 A5 F#5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Ev ~'ry star is shin ~ing bright!", "E5 D5 C5 B4 A4 F#4 G4", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, lit ~tle lights a ~glow,", "G4 B4 D5 D5 E5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, blink ~ing soft and slow,", "A4 C5 E5 E5 F#5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, danc ~ing in the dark,", "B4 D5 F#5 F#5 G5 F#5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Lit ~tle lights in ev ~'ry park!", "G5 E5 D5 B4 C5 A4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they zip and zoom,", "D5 D5 E5 D5 B4 A4 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten light up the gloom!", "E5 E5 F#5 E5 C5 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten small glows, now count with me,", "G5 F#5 E5 C5 D5 B4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Twink ~ling bright for you and me!", "B4 D5 G5 F#5 E5 F#5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Star ~ry fun with Fizz, hoo ~ray!", "E5 F#5 G5 E5 D5 F#5 G5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 108, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 17.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 19.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
SIT3, PUSH3, LAUNCH3, LAND3 = 1.6, 3.0, 10.125, 11.3      # try3 (swing)
HOOK_BEAT, HOOK_U = "try3", 8.9
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Star night!"), ("open", 3.6, "papa", "I'll find the biggest star!"), ("open", 6.4, "kid", "Blanket, cocoa, telescope!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Blanket, cocoa, telescope..."), ("plan", 4.4, "kid", "...and a wish!"), ("plan", 8.4, "star", "Hello, stars!"),
    ("meet", 0.6, "kid", "A little light!"), ("meet", 3.0, "papa", "Who's that?!"), ("meet", 6.2, "fizz", "Zip, zap... GLOW TIME!"),
    ("meet", 9.0, "kid", "A firefly! Hi!"), ("meet", 11.2, "fizz", "I'm Fizz! I love the night!"), ("meet", 14.0, "papa", "Welcome, Fizz!"),
    ("count", 0.6, "fizz", "Let's count stars!"), ("count", 9.0, "kid", "FIVE stars!"),
    ("try1", 0.6, "papa", "First, the telescope!"), ("try1", 4.4, "papa", "A GIANT EYE!"), ("try1", 8.6, "papa", "Who turned off the moon?"),
    ("try1", 11.0, "fizz", "A TELESCOPE PAPA!"), ("try1", 14.6, "frog", "Ribbit! Peek-a-boo!"), ("try1", 17.6, "papa", "Silly Froggy!"),
    ("try2", 0.6, "papa", "Now, the comfy blanket!"), ("try2", 3.6, "kid", "Papa, the wind!"), ("try2", 7.4, "papa", "Help! I'm wrapped!"),
    ("try2", 10.2, "fizz", "A BURRITO PAPA!"), ("try2", 15.4, "kid", "Unroll, Papa!"),
    ("callresp", 0.6, "fizz", "Say it with us!"), ("callresp", 4.6, "fizz", "Now GLOW!"), ("callresp", 8.6, "kid", "And... WOW!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "fizz", "In a basket!"), ("froggy", 7.0, "fizz", "Which basket is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "I'll swing to the moon!"), ("try3", 3.2, "kid", "Higher, Papa!"), ("try3", 6.0, "papa", "WHEEE!"),
    ("try3", 13.4, "kid", "Papa is in the tree!"), ("try3", 16.0, "fizz", "A TREE PAPA!"), ("try3", 18.6, "papa", "I can see the moon!"),
    ("try4", 0.4, "papa", "A shooting star!"), ("try4", 3.0, "papa", "I'll catch it!"), ("try4", 6.6, "fizz", "Zip! Zap! It's me!"),
    ("try4", 12.8, "fizz", "A NET PAPA!"), ("try4", 15.4, "papa", "Acorns! Acorns everywhere!"),
    ("sad", 1.0, "papa", "Stargazing is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "fizz", "I know night tricks!"), ("lesson", 3.6, "fizz", "Be quiet... look up..."), ("lesson", 7.2, "fizz", "...and wait for the dark!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "fizz", "Let's count glows!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! A wagon ride!"), ("twist", 5.6, "kid", "The wagon is rolling!"),
    ("twist", 8.6, "papa", "Come back, wagon!"), ("twist", 11.6, "fizz", "Follow that wagon!"), ("twist", 13.8, "fizz", "Zip, zap... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "fizz", "A fence! HOP!"), ("chase", 12.4, "kid", "A low branch!"),
    ("chase", 16.6, "fizz", "DUCK!"), ("chase", 22.0, "kid", "A big puddle!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "fizz", "A bush! Look out!"), ("chase", 36.6, "papa", "Leafy hair!"), ("chase", 39.4, "fizz", "Zip, zap!"),
    ("chase", 44.0, "kid", "It's getting dark!"),
    ("land", 0.8, "kid", "I can't see!"), ("land", 3.0, "fizz", "GLOW TIME!"), ("land", 7.4, "kid", "There's the wagon!"),
    ("land", 10.8, "papa", "Hooray for Fizz!"), ("land", 14.2, "kid", "The best light!"),
    ("final", 0.6, "fizz", "Now, quiet... look up!"), ("final", 4.0, "kid", "A shooting star!"), ("final", 7.2, "papa", "Make a wish!"),
    ("final", 11.0, "ollie", "Hoo-hoo! Lovely stars!"), ("final", 13.4, "kid", "Ollie is here!"), ("final", 16.0, "fizz", "Star time!"),
    ("dance", 1.8, "fizz", "Glow wiggle dance!"), ("dance", 5.0, "kid", "Wiggle, wiggle!"), ("dance", 9.2, "papa", "I'm a glowing star!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def star5(d, x, y, r, col=GLOW):
    if r > 1.5: B.star(d, x, y, r, col)
def moon(d, x=MOON[0], y=MOON[1], r=MOON[2], face=True, t=0.0):
    for k in range(4):
        rr = r + 26 + 18 * k; d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=None, outline=(120 + 10 * k, 110 + 8 * k, 190), width=10)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 248, 210), outline=(230, 210, 150), width=5)
    for (cx_, cy_, cr) in ((-30, -25, 16), (25, 20, 12), (-10, 35, 9), (35, -30, 8)):
        d.ellipse([x + cx_ - cr, y + cy_ - cr, x + cx_ + cr, y + cy_ + cr], fill=(240, 230, 180))
    if face:
        for sx in (-1, 1): d.arc([x + sx * 30 - 12, y - 8, x + sx * 30 + 12, y + 10], 200, 340, fill=(180, 150, 90), width=4)
        d.arc([x - 22, y + 10, x + 22, y + 40], 20, 160, fill=(180, 150, 90), width=4)
def twinkles(d, t, n=40, seed=2, y1=560):
    rnd = random.Random(seed)
    for k in range(n):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(20, y1); ph = rnd.uniform(0, 6)
        if abs(x - MOON[0]) < 140 and y < 280: continue
        r = 5 + 4 * (0.5 + 0.5 * math.sin(t * 2.5 + ph))
        if k % 4 == 0: star5(d, x, y, r + 4, (255, 250, 200))
        else: d.ellipse([x - r / 2, y - r / 2, x + r / 2, y + r / 2], fill=(255, 250, 220))
def blanket(d, x0=470, x1=1010, y0=915, y1=990):
    pts = [(x0 + 40, y0), (x1 - 40, y0), (x1, y1), (x0, y1)]
    d.polygon(pts, fill=(255, 255, 255), outline=OUTL)
    n = 8
    for i in range(n):
        for j in range(3):
            if (i + j) % 2 == 0:
                q0, q1 = i / n, (i + 1) / n; v0, v1 = j / 3, (j + 1) / 3
                def P(q, v): return (x0 + 40 * (1 - v) + (x1 - 40 * (1 - v) - x0 - 40 * (1 - v)) * q, y0 + (y1 - y0) * v)
                d.polygon([P(q0, v0), P(q1, v0), P(q1, v1), P(q0, v1)], fill=RED)
    d.line(pts + pts[:1], fill=OUTL, width=5)
def lantern(d, x=LANX, base=930, t=0.0, on=1.0):
    if on > 0:
        for k in range(4):
            r = 60 + 30 * k + 4 * math.sin(t * 5); d.ellipse([x - r, base - 70 - r, x + r, base - 70 + r], outline=(255, 230, 130), width=3)
    d.rectangle([x - 34, base - 120, x + 34, base - 20], fill=(255, 235, 140) if on else (200, 200, 190), outline=OUTL, width=5)
    d.rectangle([x - 44, base - 20, x + 44, base], fill=(60, 60, 80), outline=OUTL, width=4)
    d.polygon([(x - 44, base - 120), (x + 44, base - 120), (x, base - 160)], fill=(60, 60, 80), outline=OUTL)
    d.arc([x - 26, base - 190, x + 26, base - 140], 180, 360, fill=OUTL, width=6)
    if on > 0: d.ellipse([x - 12, base - 90, x + 12, base - 50], fill=(255, 170, 40))
def thermos(d, x, base, s=1.0):
    d.rounded_rectangle([x - 30 * s, base - 140 * s, x + 30 * s, base], radius=int(14 * s), fill=BLUE, outline=OUTL, width=max(2, int(5 * s)))
    d.rectangle([x - 32 * s, base - 160 * s, x + 32 * s, base - 132 * s], fill=(220, 220, 230), outline=OUTL, width=max(2, int(4 * s)))
    for k in range(3): star5(d, x, base - 100 * s + 30 * k * s, 10 * s, YEL)
def mug(d, x, base, s=1.0, col=RED, steam=0.0, t=0.0):
    d.rounded_rectangle([x - 34 * s, base - 70 * s, x + 34 * s, base], radius=int(10 * s), fill=col, outline=OUTL, width=max(2, int(5 * s)))
    d.arc([x + 22 * s, base - 56 * s, x + 56 * s, base - 18 * s], 270, 90, fill=OUTL, width=max(2, int(7 * s)))
    d.ellipse([x - 28 * s, base - 78 * s, x + 28 * s, base - 62 * s], fill=(130, 80, 50))
    for k in range(3):
        if steam > 0:
            q = (t * 0.6 + k / 3) % 1.0; sx = x - 18 * s + 18 * k * s + 8 * math.sin(t * 4 + k)
            d.arc([sx - 10 * s, base - 110 * s - 60 * q * s, sx + 10 * s, base - 80 * s - 60 * q * s], 270, 90, fill=(240, 240, 250), width=max(2, int(4 * s)))
def telescope(d, x=TX, base=FL + 5, tube=True, ang=-0.42, t=0.0, wob=0.0):
    hx, hy = x, base - 330
    for dx in (-110, 0, 110): d.line([(hx, hy), (x + dx, base)], fill=OUTL, width=16); d.line([(hx, hy), (x + dx, base)], fill=(200, 170, 120), width=9)
    d.ellipse([hx - 22, hy - 22, hx + 22, hy + 22], fill=(90, 90, 110), outline=OUTL, width=4)
    if tube:
        a = ang + wob; L0, L1 = -150, 260; ca, sa = math.cos(a), math.sin(a)
        def R(px, py): return (hx + px * ca - py * sa, hy - 30 + px * sa + py * ca)
        bd = [R(L0, -30), R(L1, -48), R(L1, 48), R(L0, 30)]
        d.polygon(bd, fill=(70, 120, 220), outline=OUTL); d.line(bd + bd[:1], fill=OUTL, width=6)
        for q in (0.35, 0.75): px = L0 + (L1 - L0) * q; d.line([R(px, -36 - 14 * q), R(px, 36 + 14 * q)], fill=GOLD, width=10)
        ex, ey = R(L1 + 6, 0); d.ellipse([ex - 22, ey - 52, ex + 22, ey + 52], fill=(150, 210, 255), outline=OUTL, width=5)
        ex, ey = R(L0 - 18, 0); d.rectangle([ex - 16, ey - 18, ex + 16, ey + 18], fill=(60, 60, 80), outline=OUTL, width=4)
def tube_hat(d, a, t):
    """the telescope tube stuck on Papa's head (pointing up like a chimney)."""
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 150 * s; tl = 10 * math.sin(t * 3)
    bd = [(x - 70 + tl * 0.2, top + 40), (x + 70 + tl * 0.2, top + 40), (x + 52 + tl, top - 300), (x - 52 + tl, top - 300)]
    d.polygon(bd, fill=(70, 120, 220), outline=OUTL); d.line(bd + bd[:1], fill=OUTL, width=6)
    for q in (0.3, 0.7): yy = top + 40 - 340 * q; d.line([(x - 66 + 18 * q + tl * q, yy), (x + 66 - 18 * q + tl * q, yy)], fill=GOLD, width=10)
    d.ellipse([x - 54 + tl, top - 318, x + 54 + tl, top - 282], fill=(150, 210, 255), outline=OUTL, width=5)
def wagon(d, x, base, roll=0.0, tip=0.0):
    T = Tf(x, base, 1.0, tip)
    bx = [T(-120, -150), T(120, -150), T(105, -50), T(-105, -50)]
    d.polygon(bx, fill=RED, outline=OUTL); d.line(bx + bx[:1], fill=OUTL, width=6)
    d.line([T(-112, -120), T(112, -120)], fill=(255, 255, 255), width=8)
    for sx in (-1, 1):
        wx, wy = T(sx * 75, -35); r = 36
        d.ellipse([wx - r, wy - r, wx + r, wy + r], fill=(60, 60, 70), outline=OUTL, width=5)
        for j in range(3): a = roll + j * 2.1; d.line([(wx, wy), (wx + 28 * math.cos(a), wy + 28 * math.sin(a))], fill=(200, 200, 210), width=4)
    hx, hy = T(120, -110); ex, ey = T(230, -40); d.line([(hx, hy), (ex, ey)], fill=OUTL, width=10); d.ellipse([ex - 14, ey - 14, ex + 14, ey + 14], fill=OUTL)
def basket(d, x, base, s=1.0, up=False, col=(200, 140, 70)):
    """a picnic basket; up=False = upside-down (hiding Froggy)."""
    w, h = 130 * s, 130 * s
    d.rounded_rectangle([x - w, base - h, x + w, base], radius=int(18 * s), fill=col, outline=OUTL, width=max(2, int(6 * s)))
    for k in range(1, 4): d.line([(x - w, base - h * k / 4), (x + w, base - h * k / 4)], fill=(160, 100, 45), width=max(2, int(5 * s)))
    for k in range(1, 6): d.line([(x - w + 2 * w * k / 6, base - h), (x - w + 2 * w * k / 6, base)], fill=(160, 100, 45), width=max(2, int(4 * s)))
    if up: d.arc([x - 80 * s, base - h - 90 * s, x + 80 * s, base - h + 70 * s], 180, 360, fill=OUTL, width=max(3, int(10 * s)))
    else: d.rectangle([x - w - 8 * s, base - 22 * s, x + w + 8 * s, base], fill=RED, outline=OUTL, width=max(2, int(4 * s)))
def oak(d, t=0.0, top=True):
    d.polygon([(TRX - 60, FL + 30), (TRX + 70, FL + 30), (TRX + 50, 240), (TRX - 40, 240)], fill=(120, 80, 50), outline=OUTL)
    d.line([(TRX - 60, FL + 30), (TRX - 40, 240)], fill=OUTL, width=6); d.line([(TRX + 70, FL + 30), (TRX + 50, 240)], fill=OUTL, width=6)
    d.line([(TRX - 20, 330), (SWX - 140, PIVY - 20)], fill=OUTL, width=46); d.line([(TRX - 20, 330), (SWX - 140, PIVY - 20)], fill=(120, 80, 50), width=34)
    if top:
        for (cx_, cy_, r) in ((TRX - 40, 150, 170), (TRX + 90, 210, 150), (TRX - 200, 230, 120), (TRX + 40, 60, 140), (SWX - 60, 250, 90)):
            d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=(45, 120, 75), outline=OUTL, width=5)
        for k in range(6): a = k * 1.1; d.ellipse([TRX - 60 + 150 * math.cos(a) - 14, 170 + 110 * math.sin(a) - 14, TRX - 60 + 150 * math.cos(a) + 14, 170 + 110 * math.sin(a) + 14], fill=(140, 90, 50), outline=OUTL, width=3)
def swing_pos(ang): return SWX + ROPE * math.sin(ang), PIVY + ROPE * math.cos(ang)
def swing(d, ang, part="all"):
    sx, sy = swing_pos(ang); ca, sa = math.cos(ang), math.sin(ang)
    if part in ("ropes", "all"):
        for o in (-70, 70):
            px, py = SWX + o * ca, PIVY - o * sa; ex, ey = sx + o * ca, sy - o * sa
            d.line([(px, py), (ex, ey)], fill=OUTL, width=12); d.line([(px, py), (ex, ey)], fill=(230, 200, 140), width=6)
    if part in ("seat", "all"):
        pts = [(sx - 90 * ca, sy + 90 * sa), (sx + 90 * ca, sy - 90 * sa), (sx + 90 * ca + 24 * sa, sy - 90 * sa + 24 * ca), (sx - 90 * ca + 24 * sa, sy + 90 * sa + 24 * ca)]
        d.polygon(pts, fill=(170, 110, 60), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
def burrito(d, a, t, k=1.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); top = hy + 120 * s; bot = a["feet"] + 10
    if bot - top < 20: return
    d.rounded_rectangle([x - 150, top, x + 150, bot], radius=60, fill=(255, 255, 255), outline=OUTL, width=6)
    for j in range(5):
        yy = top + (bot - top) * (j + 0.5) / 5
        for i in range(-2, 3):
            if (i + j) % 2 == 0: d.rectangle([x + i * 56 - 26, yy - (bot - top) / 10 + 2, x + i * 56 + 26, yy + (bot - top) / 10 - 2], fill=RED)
    d.rounded_rectangle([x - 150, top, x + 150, bot], radius=60, outline=OUTL, width=6)
    d.arc([x - 150, top - 20, x + 150, top + 70], 0, 180, fill=OUTL, width=6)
    for sx in (-1, 1): d.ellipse([x + sx * 40 - 34, bot - 26, x + sx * 40 + 34, bot + 14], fill=(255, 255, 255), outline=OUTL, width=4)
def net_over(d, a, t, acorns=0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); r = 190 * s / 0.74
    d.ellipse([x - r, hy - r - 30, x + r, hy + r * 0.8], outline=(240, 240, 250), width=4)
    for k in range(-4, 5):
        d.line([(x + k * r / 5, hy - r * math.sqrt(max(0.0, 1 - (k / 5) ** 2)) - 20), (x + k * r / 5, hy + r * 0.7)], fill=(235, 235, 245), width=2)
    for k in range(-3, 4): yy = hy + k * r / 4; w_ = r * math.sqrt(max(0.0, 1 - (k / 4.2) ** 2)); d.line([(x - w_, yy), (x + w_, yy)], fill=(235, 235, 245), width=2)
    d.ellipse([x - r - 8, hy + r * 0.6, x + r + 8, hy + r * 0.85], outline=YEL, width=10)
    d.line([(x + r, hy + r * 0.72), (x + r + 220, hy + r * 0.72 + 160)], fill=OUTL, width=18); d.line([(x + r, hy + r * 0.72), (x + r + 220, hy + r * 0.72 + 160)], fill=(200, 150, 90), width=11)
    for k in range(acorns): acorn(d, x - 90 + 45 * (k % 5), hy - 120 + 60 * (k // 5) + 6 * math.sin(t * 4 + k), 0.8)
def acorn(d, x, y, s=1.0):
    d.ellipse([x - 16 * s, y - 10 * s, x + 16 * s, y + 24 * s], fill=(200, 140, 60), outline=OUTL, width=max(2, int(3 * s)))
    d.chord([x - 20 * s, y - 22 * s, x + 20 * s, y + 6 * s], 180, 360, fill=(120, 80, 45), outline=OUTL, width=max(2, int(3 * s)))
    d.line([(x, y - 22 * s), (x + 4 * s, y - 32 * s)], fill=OUTL, width=max(2, int(4 * s)))
def butterfly_net(d, x, y, ang=-0.8):
    ex, ey = x + 260 * math.cos(ang), y + 260 * math.sin(ang)
    d.line([(x, y), (ex, ey)], fill=OUTL, width=18); d.line([(x, y), (ex, ey)], fill=(200, 150, 90), width=11)
    d.ellipse([ex - 80, ey - 80, ex + 80, ey + 80], outline=YEL, width=10); d.ellipse([ex - 74, ey - 74, ex + 74, ey + 74], fill=(240, 245, 255))
    for k in range(-3, 4): d.line([(ex + 20 * k, ey - 70 + abs(k) * 6), (ex + 20 * k, ey + 70 - abs(k) * 6)], fill=(210, 215, 230), width=2)
def leafy(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 160 * s
    for k in range(9):
        an = -math.pi + k * math.pi / 8; lx, ly = x + 140 * s * math.cos(an), top + 60 * s * math.sin(an) + 20
        d.ellipse([lx - 40, ly - 22, lx + 40, ly + 22], fill=[(60, 160, 80), (90, 190, 90), (45, 130, 70)][k % 3], outline=OUTL, width=3)
    d.line([(x, top - 20), (x + 30, top - 90)], fill=(120, 80, 50), width=8); d.ellipse([x + 20, top - 120, x + 70, top - 80], fill=(90, 190, 90), outline=OUTL, width=3)
def firefly_dot(d, x, y, t, k=0, r=10):
    a = 0.5 + 0.5 * math.sin(t * 4 + k * 1.7)
    for j in range(3):
        rr = r * (3 - j) * (0.6 + 0.6 * a); c = (255, 250, 150) if j == 2 else (255, 240, 120 + 40 * j)
        if j < 2: d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=c, width=3)
        else: d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=c)

# ---------------- the hill ----------------
def sky(d, top=(40, 40, 105), bot=(150, 100, 170), y1=780):
    for y in range(0, y1, 6):
        q = y / y1; c = tuple(int(top[i] * (1 - q) + bot[i] * q) for i in range(3)); d.rectangle([0, y, W, y + 6], fill=c)
def town(d, y=770):
    rnd = random.Random(4); x = 0
    while x < W:
        w = rnd.uniform(60, 110); h = rnd.uniform(50, 120)
        d.rectangle([x, y - h, x + w, y + 10], fill=(70, 60, 120))
        d.polygon([(x - 6, y - h), (x + w + 6, y - h), (x + w / 2, y - h - 40)], fill=(70, 60, 120))
        for j in range(int(w // 30)):
            if rnd.random() < 0.6: d.rectangle([x + 10 + 30 * j, y - h + 20, x + 24 + 30 * j, y - h + 36], fill=(255, 220, 120))
        x += w + rnd.uniform(10, 60)
def make_hill():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    sky(d); town(d)
    d.polygon([(0, 760)] + [(x, 760 - 40 * math.sin(x / W * math.pi)) for x in range(0, W + 1, 40)] + [(W, H), (0, H)], fill=(70, 150, 90))
    d.line([(x, 760 - 40 * math.sin(x / W * math.pi)) for x in range(0, W + 1, 40)], fill=OUTL, width=4)
    for y in range(820, H, 6):
        q = (y - 820) / (H - 820); d.rectangle([0, y, W, y + 6], fill=(int(70 - 20 * q), int(150 - 30 * q), int(90 - 15 * q)))
    rnd = random.Random(8)
    for k in range(70):
        gx, gy = rnd.uniform(0, W), rnd.uniform(830, H)
        d.line([(gx, gy), (gx - 6, gy - 18)], fill=(50, 120, 70), width=3); d.line([(gx, gy), (gx + 6, gy - 16)], fill=(50, 120, 70), width=3)
    for k in range(14):
        fx_, fy_ = rnd.uniform(0, W), rnd.uniform(860, H - 20)
        for j in range(5): a = j * 1.256; d.ellipse([fx_ + 9 * math.cos(a) - 6, fy_ + 9 * math.sin(a) - 6, fx_ + 9 * math.cos(a) + 6, fy_ + 9 * math.sin(a) + 6], fill=[(255, 255, 255), (250, 200, 230), (200, 210, 255)][k % 3])
        d.ellipse([fx_ - 5, fy_ - 5, fx_ + 5, fy_ + 5], fill=YEL)
    return img
HILL = make_hill()
def make_meadow_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    sky(d)
    rnd = random.Random(30 + i)
    for k in range(4):
        cx_ = rnd.uniform(0, W); r = rnd.uniform(200, 380); d.ellipse([cx_ - r * 1.5, 760 - r * 0.45, cx_ + r * 1.5, 760 + r * 0.45], fill=(60, 110, 120))
    d.rectangle([0, 780, W, H], fill=(65, 140, 85)); d.line([(0, 780), (W, 780)], fill=OUTL, width=4)
    for k in range(5):
        tx = 200 + 400 * k + rnd.uniform(-60, 60); r = rnd.uniform(110, 160)
        d.rectangle([tx - 18, 780 - r * 1.6, tx + 18, 790], fill=(90, 70, 60))
        d.ellipse([tx - r, 780 - r * 2.6, tx + r, 780 - r * 0.9], fill=(45, 105, 80), outline=OUTL, width=4)
    d.rectangle([0, 830, W, 880], fill=(150, 120, 80)); d.line([(0, 830), (W, 830)], fill=OUTL, width=3); d.line([(0, 880), (W, 880)], fill=OUTL, width=3)
    for k in range(10):
        mx, my = rnd.uniform(0, W), rnd.uniform(900, H - 30)
        d.rectangle([mx - 8, my - 20, mx + 8, my + 10], fill=(250, 240, 220), outline=OUTL, width=3)
        d.chord([mx - 30, my - 46, mx + 30, my - 4], 180, 360, fill=[RED, (250, 160, 60), (190, 120, 220)][k % 3], outline=OUTL, width=3)
    for k in range(50):
        gx, gy = rnd.uniform(0, W), rnd.uniform(890, H)
        d.line([(gx, gy), (gx - 6, gy - 18)], fill=(50, 120, 70), width=3)
    return img
_TILES = {}
def tile(i):
    key = i % 4
    if key not in _TILES: _TILES[key] = make_meadow_tile(key)
    return _TILES[key]
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    return img

# ---------------- audio ----------------
def swish(mix, st, amp=0.25): mix.add(st, S.whoosh(0.4, amp, True, seed=int(st * 7) % 50 + 2))
def glow(mix, st, amp=0.2): S.fizz_glow_sfx(mix, st, amp)
def buzz(mix, st, amp=0.05, dur=0.8): S.fizz_buzz_sfx(mix, st, amp, dur)
def crickets(mix, a, b, amp=0.03):
    t = a
    while t < b:
        for j in range(3): mix.tone(t + 0.05 * j, 4200, 0.03, amp, "glock")
        t += 0.9
def creak(mix, st, amp=0.06): mix.add(st, S.whistle_slide(330, 260, 0.35, amp))
def rattle(mix, a, b, amp=0.05):
    t = a
    while t < b: mix.tone(t, 180 + 30 * ((t * 13) % 2), 0.05, amp, "wood"); t += 0.09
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
    ST.bed(mix, T, T + 12, "calm", 0.32, 100); chimes(mix, T + 0.4); mix.add(T + 1.6, B.word_yay(), 0.6, mouth="kid"); crickets(mix, T, T + 12)
    mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["G4", "B4", "D5", "G5"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
REVEAL_U = 5.6
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + REVEAL_U, "sneaky", 0.34); crickets(mix, T, T + REVEAL_U, 0.04)
    for st in (0.4, 1.4, 2.4, 3.6): buzz(mix, T + st, 0.05, 0.5); mix.tone(T + st + 0.2, 1800, 0.08, 0.05, "glock")
    mix.riser(T + 4.4, 1.0, 0.12); glow(mix, T + REVEAL_U + 0.4, 0.3)
    mix.pop(T + REVEAL_U + 1.2, 0.5); chimes(mix, T + REVEAL_U + 1.4, 0.12)
    ST.bed(mix, T + REVEAL_U + 1.4, T + 17, "happy", 0.34, 112)
    mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid"); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["fizz"] * 2 + ["all"] * 2, chords=("G", "C", "D", "G"))
    for L in L1:
        if L["li"] in (4, 5): glow(mix, L["t1"] - 0.8, 0.1)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
STARS5 = [(380, 180), (620, 110), (860, 230), (1480, 120), (1700, 330)]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 100)
    for k, st in enumerate(COUNT_C): mix.chime(T + st, (NOTE[["G5", "A5", "B5", "D6", "E6"][k]],), 0.12); mix.pop(T + st, 0.2)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
LOOK1, EYE1, JUMP1, LAND1 = 1.8, 3.6, 6.0, 7.2
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + EYE1, "calm", 0.32, 100); S.banner_sfx(mix, T + 0.2, 0.5); creak(mix, T + LOOK1)
    mix.riser(T + LOOK1 + 0.4, EYE1 - LOOK1 - 0.4, 0.08); mix.tone(T + EYE1, 110, 0.6, 0.25, "bass"); mix.add(T + EYE1 + 0.1, whoa(3), 0.9, mouth="papa")
    ST.bed(mix, T + EYE1, T + JUMP1, "sneaky", 0.34, 104)
    mix.boing(T + JUMP1, 0.5); mix.add(T + JUMP1, S.whoosh(0.5, 0.4, True, seed=9)); mix.thud(T + LAND1, 0.5); bonk(mix, T + LAND1 + 0.05, 0.4)
    ST.bed(mix, T + LAND1 + 0.6, T + 21, "happy", 0.3, 112)
    mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(T + 14.2, 0.4); mix.pop(T + 14.3, 0.3)
    for k, n in enumerate(["D6", "B5", "G5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
GUST2, WRAP2, ROLL2, OUT2 = 3.0, 5.6, 12.0, 16.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + GUST2, "calm", 0.3, 100); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + GUST2, S.whoosh(1.2, 0.5, False, seed=3)); mix.add(T + GUST2 + 1.0, S.whoosh(1.0, 0.4, False, seed=4))
    ST.bed(mix, T + GUST2, T + WRAP2, "chase", 0.32)
    for k in range(4): swish(mix, T + WRAP2 - 1.4 + 0.35 * k, 0.3)
    S.hit(mix, T + WRAP2, 0.5); mix.add(T + WRAP2 + 0.2, whoa(4), 0.8, mouth="papa")
    ST.bed(mix, T + WRAP2 + 0.8, T + 21, "happy", 0.3, 112)
    for k in range(5): mix.boing(T + 8.0 + 0.7 * k, 0.25)
    mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(int((OUT2 - ROLL2) / 0.3)): mix.tone(T + ROLL2 + 0.3 * k, 200, 0.06, 0.08, "wood")
    mix.add(T + OUT2, S.whistle_slide(500, 1200, 0.5, 0.1)); mix.boing(T + OUT2 + 0.4, 0.5)
    for k, n in enumerate(["D6", "B5", "G5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): mix.pop(T + 1.6 + 0.6 * k, 0.2)
    glow(mix, T + 5.6, 0.16); mix.add(T + 9.6, S.whistle_slide(400, 1200, 0.8, 0.08))
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [950, 1250, 1550]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
def swing_ang(u):
    if u < PUSH3: return 0.0
    if u < LAUNCH3:
        q = u - PUSH3; amp = min(0.88, 0.22 + 0.09 * q); return -amp * math.sin(2 * math.pi * q / 1.9)
    q = u - LAUNCH3; a0 = swing_ang(LAUNCH3 - 1e-3); return a0 * math.exp(-q * 0.5) * math.cos(q * 3.3)
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + PUSH3, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5); mix.thud(T + SIT3, 0.2)
    ST.bed(mix, T + PUSH3, T + LAUNCH3, "chase", 0.38)
    q = 0.0
    while q < LAUNCH3 - PUSH3: swish(mix, T + PUSH3 + q + 0.47, 0.12 + 0.03 * q); creak(mix, T + PUSH3 + q, 0.04); q += 0.95
    mix.riser(T + LAUNCH3 - 2.5, 2.5, 0.15); mix.add(T + 6.0, whoa(6), 0.7, mouth="papa")
    mix.boing(T + LAUNCH3, 0.6); mix.add(T + LAUNCH3, S.whistle_slide(400, 1500, 1.0, 0.12))
    S.hit(mix, T + LAND3, 0.6); mix.thud(T + LAND3, 0.5); mix.add(T + LAND3 + 0.1, S.whoosh(0.8, 0.3, False, seed=21))
    for k in range(5): mix.tone(T + LAND3 + 0.4 + 0.25 * k, 300, 0.05, 0.08, "wood")
    ST.bed(mix, T + LAND3 + 0.8, T + 22, "happy", 0.3, 116); mix.add(T + 14.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 19.4 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
STAR4, SWIPE4, NET4, ACORN4 = 1.0, 7.6, 8.4, 10.0
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + STAR4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + STAR4, S.whistle_slide(1800, 900, 1.0, 0.08)); chimes(mix, T + STAR4 + 0.4, 0.1)
    ST.bed(mix, T + STAR4 + 1.0, T + NET4 + 0.6, "chase", 0.34)
    for k in range(6): buzz(mix, T + 3.4 + 0.7 * k, 0.05, 0.4); swish(mix, T + 3.6 + 0.7 * k, 0.15)
    mix.add(T + SWIPE4, S.whoosh(0.5, 0.5, True, seed=8)); mix.thud(T + NET4, 0.3); mix.add(T + NET4 + 0.1, whoa(2), 0.8, mouth="papa")
    for k in range(3): bonk(mix, T + ACORN4 - 0.6 + 0.2 * k, 0.15)
    for k in range(10): mix.tone(T + ACORN4 + 0.12 * k, 700 + 60 * (k % 4), 0.05, 0.1, "wood")
    ST.bed(mix, T + ACORN4 + 1.4, T + 19, "happy", 0.3, 112); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80); crickets(mix, T, T + 9, 0.02)
    for k, n in enumerate(["D5", "C5", "B4", "A4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("Be QUIET", 1.0, 3.0), ("Look UP", 3.6, 5.0), ("Wait for the DARK", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); glow(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    buzz(mix, T + 18.6, 0.05)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
FF = [(560, 330), (760, 250), (980, 360), (1200, 240), (1420, 330), (660, 470), (880, 520), (1100, 470), (1320, 520), (1540, 450)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["fizz"] * 2 + ["all"] * 6, chords=("G", "D", "C", "G"))
    for k, ht in enumerate(GL_T): mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A6", "B6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, AWAY_U = 2.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + AWAY_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.8, 0.2)
    mix.add(T + AWAY_U, S.whistle_slide(300, 900, 0.8, 0.1)); rattle(mix, T + AWAY_U, T + 10, 0.05)
    ST.bed(mix, T + AWAY_U + 0.4, T + 17, "chase", 0.34); glow(mix, T + 14.0, 0.2)
FENCE_U, BRANCH_U, PUD_U, BUSH_U = 8.0, 17.0, 26.0, 32.0
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    rattle(mix, T, T + 47, 0.02)
    bu = FENCE_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = BRANCH_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = PUD_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1400, 1.0, 0.12)); mix.add(T + tu, S.whoosh(0.8, 0.2, False, seed=6)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = BUSH_U + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su, S.whoosh(0.6, 0.2, False, seed=3)); mix.pop(T + su + 0.3, 0.3)
    glow(mix, T + 39.6, 0.2); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); chimes(mix, T + 11.2); mix.riser(T + 12.0, 2.5, 0.12)
GLOW_U, STOP_U, HOPF_U = 3.0, 6.4, 8.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GLOW_U, "sneaky", 0.3, 96); crickets(mix, T, T + GLOW_U, 0.04)
    glow(mix, T + GLOW_U, 0.34); mix.riser(T + GLOW_U - 0.6, 0.6, 0.1)
    rattle(mix, T + GLOW_U + 0.6, T + STOP_U, 0.05); mix.thud(T + STOP_U, 0.4); mix.add(T + STOP_U, S.whoosh(0.4, 0.2, False, seed=7))
    ST.bed(mix, T + STOP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
SHOOT_U, OWL_U, GO_U = 4.0, 10.4, 16.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + OWL_U, "calm", 0.32, 96); crickets(mix, T, T + OWL_U, 0.03)
    mix.add(T + SHOOT_U, S.whistle_slide(2000, 900, 1.2, 0.08)); chimes(mix, T + SHOOT_U + 0.6, 0.14); mix.add(T + 8.6, B.word_yay(), 0.8, mouth="kid")
    S.ollie_flap_sfx(mix, T + OWL_U, 3, 0.2); S.ollie_hoot_sfx(mix, T + OWL_U + 1.0, 0.22, 2)
    ST.bed(mix, T + OWL_U + 0.6, T + 19, "happy", 0.34, 112)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(7): mix.tone(T + 2 * k + 0.5, 1568.0, 0.08, 0.04, "glock")
    glow(mix, T + 4.0, 0.12); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("G", "C", "D", "G"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); glow(mix, e + 3.0, 0.16); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    glow(mix, T + 9.0, 0.16)

MOUTH = {}

# ---------------- scene helpers ----------------
def fz_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw); s = k.pop("s", ZS)
    return sc.actor("fizz", "fizz", x, feet, s, **k)
def hill(sc, scope=True, tube=True, lamp=True, blank=True, wag=True, swing_ang_=0.0, baskets=False, moonface=True):
    t = sc.t
    sc.back.append(lambda img, d: (twinkles(d, t), moon(d, face=moonface, t=t)))
    sc.back.append(lambda img, d: oak(d, t))
    sc.back.append(lambda img, d: swing(d, swing_ang_))
    if wag: sc.back.append(lambda img, d: wagon(d, WGX, FL - 20))
    if blank: sc.back.append(lambda img, d: (blanket(d), thermos(d, 900, 960), mug(d, 960, 975, 0.7, RED, 1.0, t)))
    if lamp: sc.back.append(lambda img, d: lantern(d, LANX, 960, t))
    if scope: sc.back.append(lambda img, d: telescope(d, TX, FL + 5, tube, t=t))
def cast(sc, papa=True, kid=True, frog=True, star=True, fizz=None):
    t = sc.t; br = math.sin(t * 2.2)
    if fizz is None: fizz = sc.te >= TL["meet"] + REVEAL_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1240 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if fizz: fz_at(sc, ZX + 20 * math.sin(t * 1.1), FL - HOV + 14 * math.sin(t * 2.3), z=3, arm=30 + 8 * br)
def hand(px, feet=FL, s=PS): return px + 230 * s / 0.74, B.head_y(s, feet) + 250 * s / 0.74
V = {}
def v(f): V[f.__name__[2:]] = f; return f

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc, fizz=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(30, -40))
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 560, "Star Night!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 6.6 < u < 7.4: sc.word("BLANKET!", 740, 760, 90, RED, u - 6.6)
    if 7.4 < u < 8.2: sc.word("COCOA!", 930, 640, 90, BLUE, u - 7.4)
    if 8.2 < u < 9.0: sc.word("TELESCOPE!", TX, 470, 90, PURP, u - 8.2)

@v
def V_sub(sc): hill(sc); cast(sc, fizz=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0:
            d.rectangle([cx - 40, cy - 26, cx + 40, cy + 26], fill=(255, 255, 255), outline=OUTL, width=4)
            for i in range(4):
                for j in range(2):
                    if (i + j) % 2 == 0: d.rectangle([cx - 40 + 20 * i, cy - 26 + 26 * j, cx - 20 + 20 * i, cy + 26 * j], fill=RED)
        elif k == 1: mug(d, cx - 6, cy + 34, 0.8, BLUE)
        elif k == 2: d.line([(cx - 40, cy + 30), (cx + 40, cy - 30)], fill=OUTL, width=26); d.line([(cx - 40, cy + 30), (cx + 40, cy - 30)], fill=(70, 120, 220), width=16)
        elif k == 3: star5(d, cx, cy, 40, YEL)
        else: d.rectangle([cx - 44, cy - 34, cx + 44, cy + 34], fill=NAVY, outline=OUTL, width=4); [star5(d, cx - 24 + 24 * j, cy - 10 + 18 * (j % 2), 12, GLOW) for j in range(3)]
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["BLANKET", "COCOA", "SCOPE", "WISH", "STARS!"][k], 32, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc, fizz=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1300, 330, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230); sc.A["frog"].update(x=400)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1300, 600), "= STAR NIGHT!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc, fizz=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -20))
    if u < REVEAL_U:
        # a tiny light zig-zags around the scene
        q = u / REVEAL_U; lx = 1500 - 900 * q + 260 * math.sin(u * 2.6); ly = 560 + 160 * math.sin(u * 3.7)
        sc.over.append(lambda img, d: firefly_dot(d, lx, ly, t, 0, 14))
        for nm in ("kid", "papa"): sc.A[nm].update(look=(int(clamp((lx - sc.A[nm]["x"]) / 20, -40, 40)), -20))
        if 0.4 < u < 2.4: sc.word("BLINK... BLINK...", 1200, 250, 90, LIME, u - 0.4)
        if u > 3.0: sc.word("WHO'S THAT?!", 960, 180, 130, ORANGE, u - 3.0); Kd.update(arm=150, arm_l=-40); P.update(arm=60, arm_l=-60, brows=1, mouth=0.8)
    else:
        q = u - REVEAL_U
        if q < 1.4:
            k = clamp(q / 1.2); fx, fy = arc((660, 600), (ZX, FL - HOV), k, 200)
            fz_at(sc, fx, fy, glow=1.0, arm=170, arm_l=-170, z=5, noshadow=True, s=ZS * (0.3 + 0.7 * k))
            sc.over.append(lambda img, d: [B.star(d, fx + 220 * math.cos(j * 1.25 + q * 4), fy - 260 + 160 * math.sin(j * 1.25 + q * 4), 26, RC[j % 6]) for j in range(6)])
            sc.word("GLOW TIME!", 1250, 250, 130, LIME, q)
        else:
            fz_at(sc, ZX, FL - HOV + 12 * math.sin(t * 2.3), laugh=9.0 < u < 11.0 or u > 14.6, arm=160 if u < 11.0 else 95, arm_l=-60, wink=12.2 < u < 13.0, glow=0.6, z=6)
            if 9.0 < u < 11.4: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
            if 14.0 < u < 16.4: P.update(arm=150, arm_l=-150, laugh=True)
            if 9.0 < u < 10.8: sc.word("A FIREFLY!", 960, 300, 110, LIME, u - 9.0)
            if u > 14.6: Kd.update(laugh=True)

@v
def V_song1(sc):
    t = sc.t; hill(sc); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 820)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["fizz"]; C.update(x=ZX + 120 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - HOV - abs(math.sin(ph * math.pi + 1)) * 60, glow=0.5 + 0.5 * abs(sw))
    sc.A["frog"].update(x=500, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(glow=1.0)
    if li in (2, 6, 7):
        for k in range(5): sc.over.append(lambda img, d, k=k: firefly_dot(d, 400 + 280 * k + 40 * math.sin(t * 2 + k), 420 + 60 * math.sin(t * 1.6 + k * 2), t, k, 9))

@v
def V_count(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc); C = sc.A["fizz"]
    sc.A["kid"].update(look=(30, -40)); sc.A["papa"].update(look=(30, -40))
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    def stars(img, d):
        for k, st in enumerate(COUNT_C):
            if u > st:
                q = clamp((u - st) / 0.4); x, y = STARS5[k]; star5(d, x, y, (40 + 6 * math.sin(t * 4 + k)) * pop(u - st, 0.3), YEL)
                if q < 1: S.ring(d, x, y, 60 + 60 * q, (255, 250, 200), 6)
    sc.over.append(stars)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), STARS5[k][0], STARS5[k][1] + 110, 110, RED, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    if 1.4 < u < 8.0:
        k = min(4, int((u - 1.4) / 1.4)); C.update(x=STARS5[k][0] + 20 * math.sin(t * 3), feet=STARS5[k][1] + 330, glow=1.0)
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: star5(d, x, 100, 28, YEL)
        if u > 8.6: B.big_text(d, (W / 2, 560), "5 stars!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, x=ZX, feet=FL - HOV, glow=1.0 if 9.4 < u < 10.4 else 0.5)

# ---------------- TRY 1: the telescope -> a GIANT EYE -> TELESCOPE PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t
    tube_on = u < JUMP1
    hill(sc, tube=tube_on); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]; F = sc.A["frog"]
    badge_ui(sc, 1, "THE TELESCOPE!", BLUE, None if u < 19.0 else False)
    px = TX - 240
    if u < LOOK1: P.update(x=PX + (px - PX) * ease(clamp(u / 1.4)), run=0.6 if u < 1.4 else 0, laugh=True, arm=150, arm_l=-40)
    elif u < JUMP1:
        P.update(x=px, tilt=-8, arm=95, arm_l=-30, look=(40, -6), blink=u < EYE1 and (u * 3) % 2 < 1, brows=1 if u > EYE1 else 0, shock=u > EYE1, mouth=0.9 if u > EYE1 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        # Froggy hops to the far end of the tube
        if u < 2.8:
            fx, fy = arc((FX, FL + 5), (TX + 270, 560), clamp((u - LOOK1) / 0.9), 200); F.update(x=fx, feet=fy, z=6, noshadow=True)
        else: F.update(x=TX + 270, feet=560 + 4 * math.sin(t * 4), z=6, noshadow=True, s=0.42)
        if u > EYE1:
            def view(img, d):
                cx, cy, r = 1250, 330, 230 * pop(u - EYE1, 0.3)
                if r < 6: return
                d.ellipse([cx - r - 16, cy - r - 16, cx + r + 16, cy + r + 16], fill=(60, 60, 80), outline=OUTL, width=6)
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(110, 200, 100))
                er = r * 0.75; d.ellipse([cx - er, cy - er, cx + er, cy + er], fill=(255, 255, 255), outline=OUTL, width=6)
                pr = er * 0.5 + 8 * math.sin(t * 5); d.ellipse([cx - pr, cy - pr, cx + pr, cy + pr], fill=(25, 25, 30))
                d.ellipse([cx + pr * 0.2, cy - pr * 0.7, cx + pr * 0.6, cy - pr * 0.3], fill=(255, 255, 255))
                d.line([(1050, 560), (cx - r * 0.7, cy + r * 0.7)], fill=(255, 255, 255), width=4)
            sc.ui.append(view)
            sc.word("A GIANT EYE?!", 1250, 620, 100, RED, u - EYE1); sc.shake = 3
            Kd.update(arm=170, arm_l=-60, mouth=0.8, brows=1)
    else:
        q = u - JUMP1
        if q < LAND1 - JUMP1:
            k = q / (LAND1 - JUMP1); P.update(x=px - 160 * k, feet=FL - 300 * math.sin(math.pi * k), arm=170, arm_l=-170, mouth=1.0, noshadow=True)
            tx_, ty_ = arc((TX + 30, FL - 380), (px - 160, B.head_y(PS, FL) - 260), k, 260)
            sc.over.append(lambda img, d: telescope_tube_fly(d, tx_, ty_, k))
            if q < 0.9: sc.word("BOING!", px, 260, 140, PINK, q)
        else:
            r = u - LAND1; P.update(x=px - 160 + 30 * math.sin(r * 1.6), arm=95 + 30 * math.sin(r * 5), arm_l=-95, brows=1 if r < 6 else 0, laugh=r > 10.4, tilt=6 * math.sin(r * 2.2))
            sc.tube = True
            if r < 1.0: sc.word("THUNK!", px - 160, 200, 130, ORANGE, r); sc.shake = 6 * (1 - r)
            if 3.6 < r < 6.6: sc.word("TELESCOPE PAPA!", 1150, 250, 120, BLUE, r - 3.6)
            if r > 2.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if r > 3.6: C.update(laugh=True)
            # Froggy pops out of the top of the tube
            if 6.8 < r < 10.0:
                hy = B.head_y(PS, FL) - 150 * PS - 300; F.update(x=px - 160 + 30 * math.sin(r * 1.6) + 10 * math.sin(t * 3), feet=hy + 20 - 60 * pop(r - 6.8, 0.3), z=7, noshadow=True, s=0.42)
                if r < 8.0: sc.word("PEEK-A-BOO!", px - 160, 200, 100, GREEN, r - 6.8)
            elif r >= 10.0: F.update(x=FX, feet=FL + 5)
            else: F.update(nodraw=True)
        if q >= LAND1 - JUMP1 and False: pass
        if q < LAND1 - JUMP1: F.update(x=TX + 270, feet=560, nodraw=q > 0.3, noshadow=True)
def telescope_tube_fly(d, x, y, k):
    a = -0.42 + 2.0 * k; ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    bd = [R(-200, -30), R(200, -48), R(200, 48), R(-200, 30)]
    d.polygon(bd, fill=(70, 120, 220), outline=OUTL); d.line(bd + bd[:1], fill=OUTL, width=6)

# ---------------- TRY 2: the wind and the blanket -> BURRITO PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t
    lifted = u > GUST2
    hill(sc, blank=not lifted); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    badge_ui(sc, 2, "THE BLANKET!", RED, None if u < 19.0 else False)
    if u > GUST2 and u < WRAP2 + 1:
        sc.over.append(lambda img, d: ST.whoosh_lines(d, 300, 500, 1, 4, 200))
        sc.over.append(lambda img, d: [d.ellipse([(200 + 300 * j + u * 600) % W - 18, 300 + 120 * math.sin(j + u * 3) - 10, (200 + 300 * j + u * 600) % W + 18, 300 + 120 * math.sin(j + u * 3) + 10], fill=(90, 190, 90), outline=OUTL, width=3) for j in range(6)])
    if u < GUST2:
        P.update(arm=150, arm_l=-40, laugh=True, look=(-20, 10))
        if u > 1.0: P.update(feet=FL - 10, blink=True)
    elif u < WRAP2:
        q = u - GUST2; k = clamp(q / (WRAP2 - GUST2))
        bx, by = 740 + 300 * math.sin(q * 2.4), 700 - 220 * math.sin(math.pi * k)
        P.update(x=PX + 80 * math.sin(q * 2.4), arm=170, arm_l=-170, mouth=0.9, brows=1, run=1.0, tilt=10 * math.sin(q * 3))
        sc.over.append(lambda img, d: flying_blanket(d, bx, by, q))
        if q < 1.2: sc.word("WHOOSH!", 960, 250, 140, BLUE, q); Kd.update(arm=170, arm_l=-60, mouth=0.9)
    else:
        q = u - WRAP2
        if q < ROLL2 - WRAP2:
            P.update(feet=FL - (abs(math.sin(q * 4.5)) * 50 if 2.4 < q < 6.0 else 0), arm=0, arm_l=0, mouth=0.9 if q < 1.6 else None, laugh=q > 5.0, brows=1 if q < 3 else 0, tilt=8 * math.sin(q * 4))
            if P.get("mouth") is None: P.pop("mouth", None)
            sc.burrito = True
            if q < 1.0: sc.word("WRAP!", PX, 280, 140, RED, q); sc.shake = 6 * (1 - q)
            if 1.8 < q < 4.8: sc.word("BURRITO PAPA!", 1150, 250, 120, RED, q - 1.8)
            if 2.4 < q < 6.0: sc.word("HOP, HOP!", PX + 300, 420, 90, ORANGE, q - 2.4)
        elif u < OUT2:
            r = u - ROLL2; rx = PX - 180 * r
            P.update(x=rx, rot=-r * 220, cy=B.head_y(PS, FL) + 160, arm=0, arm_l=0, mouth=0.9)
            sc.over.append(lambda img, d: roll_burrito(d, rx, B.head_y(PS, FL) + 160, -r * 220))
            sc.word("ROLL, ROLL!", 900, 330, 110, ORANGE, r)
        else:
            r = u - OUT2; fx, fy = arc((PX - 180 * (OUT2 - ROLL2), FL), (PX - 60, FL), clamp(r / 0.8), 260)
            P.update(x=fx, feet=fy, arm=170, arm_l=-170, laugh=r > 0.8, noshadow=r < 0.8)
            sc.over.append(lambda img, d: blanket(d, 300 - 60 * clamp(r), 760, 930, 990))
            if r < 1.2: sc.word("BOING!", 600, 300, 130, PINK, r)
        if q > 1.6: cheer(sc, "kid", u) if q < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 2.2: C.update(laugh=True)
def flying_blanket(d, x, y, q):
    pts = []
    for k in range(4):
        a = q * 3 + k * math.pi / 2; pts.append((x + 200 * math.cos(a) * (1 + 0.2 * math.sin(q * 6 + k)), y + 110 * math.sin(a)))
    d.polygon(pts, fill=(255, 255, 255), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=6)
    cx, cy = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
    for i in range(4):
        for j in range(4):
            if (i + j) % 2 == 0:
                def P(a, b): return (pts[0][0] + (pts[1][0] - pts[0][0]) * a + (pts[3][0] - pts[0][0]) * b, pts[0][1] + (pts[1][1] - pts[0][1]) * a + (pts[3][1] - pts[0][1]) * b)
                d.polygon([P(i / 4, j / 4), P((i + 1) / 4, j / 4), P((i + 1) / 4, (j + 1) / 4), P(i / 4, (j + 1) / 4)], fill=RED)
    d.line(pts + pts[:1], fill=OUTL, width=6)
def roll_burrito(d, x, y, rot):
    r = 150; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=OUTL, width=6)
    for k in range(8):
        a = math.radians(rot) + k * math.pi / 4
        if k % 2 == 0: d.pieslice([x - r, y - r, x + r, y + r], math.degrees(a), math.degrees(a) + 45, fill=RED)
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=6)
    hx, hy = x + 0.55 * r * math.cos(math.radians(rot)), y + 0.55 * r * math.sin(math.radians(rot))
    d.ellipse([hx - 70, hy - 70, hx + 70, hy + 70], fill=(245, 245, 250), outline=OUTL, width=5)
    for sx in (-1, 1): d.ellipse([hx + sx * 24 - 10, hy - 18, hx + sx * 24 + 10, hy + 2], fill=OUTL)
    d.ellipse([hx - 16, hy + 14, hx + 16, hy + 40], fill=(140, 35, 60), outline=OUTL, width=3)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc); C = sc.A["fizz"]
    def f(img, d):
        if 1.4 < u < 4.4:
            B.big_text(d, (W / 2, 160), "BLINK!", 160, LIME, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4:
            B.big_text(d, (W / 2, 160), "GLOW!", 170, ORANGE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "WOW!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, VIO, y=300))
    for nm in ("kid", "papa", "fizz"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4:
            op = (u * 3) % 1 < 0.5; a_.update(arm=150 if op else 95, arm_l=-150 if op else -95, blink=not op)
        if 5.4 < u < 8.4: a_.update(arm=170, arm_l=-170, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=95, arm_l=-95, look=(0, -40), shock=True)
    if 5.4 < u < 8.4: C.update(glow=1.0)

# ---------------- which basket is Froggy under? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; hill(sc, scope=False, lamp=False); cast(sc); F = sc.A["frog"]; C = sc.A["fizz"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=1700, look=(-30, 10)); sc.A["kid"].update(x=230, look=(40, -20))
    wig = 10.4 < u < 11.0
    lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0
    sh = 4.0 < u < 7.0
    def baskets(img, d):
        for i, x in enumerate(FRX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (240 * lift if i == 1 else 0)
            basket(d, xx, yy, 1.0, False, [(200, 140, 70), (180, 120, 60), (215, 160, 80)][i])
    sc.over.append(baskets)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which basket is Froggy?", 100, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 640, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the rope swing -> SWING PAPA (hook) -> TREE PAPA ----------------
@v
def V_try3(sc):
    u, t = sc.u, sc.t
    ang = swing_ang(u)
    hill(sc, swing_ang_=ang); sc.back = [f for f in sc.back]; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]; F = sc.A["frog"]
    badge_ui(sc, 3, "TO THE MOON!", PURP, None if u < 20.0 else False)
    Kd.update(x=300, look=(40, -30)); C.update(x=620, feet=FL - HOV - 120, look=(40, -30))
    if u < SIT3: P.update(x=PX + (SWX - PX) * ease(clamp(u / SIT3)), run=0.8, laugh=True, arm=150, arm_l=-40)
    elif u < LAUNCH3:
        sx, sy = swing_pos(ang)
        P.update(x=sx, feet=sy + 70, noshadow=True, z=2, arm=170, arm_l=-170, tilt=-math.degrees(ang) * 0.6, laugh=u < 5.0 or u > 8.0, mouth=0.9 if 5.0 <= u <= 8.0 else None, look=(-40, -30))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.mid.append(lambda img, d: swing(d, ang, "seat"))
        if u > PUSH3: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 4, 20))
        if PUSH3 < u < PUSH3 + 1.2 and not sc.hook: sc.word("PUSH!", 700, 420, 100, BLUE, u - PUSH3)
        if 5.4 < u < 7.4 and not sc.hook: sc.word("HIGHER!", 560, 420, 110, ORANGE, u - 5.4)
        if 7.6 < u < LAUNCH3 and not sc.hook: sc.word("SWING PAPA!", 700, 330, 130, PURP, u - 7.6)
        if u > 8.0: sc.over.append(lambda img, d: ST.whoosh_lines(d, sx + (-160 if ang > 0 else 160), sy - 200, 1 if ang > 0 else -1, 3, 140))
        C.update(shock=u > 8.0, arm=170, arm_l=-170)
    else:
        q = u - LAUNCH3
        if q < LAND3 - LAUNCH3:
            k = q / (LAND3 - LAUNCH3); s0 = swing_pos(swing_ang(LAUNCH3 - 1e-3))
            fx, fy = arc((s0[0], s0[1] + 70), (TRX - 120, 420), k, 360)
            P.update(x=fx, feet=fy, noshadow=True, arm=170, arm_l=-170, mouth=1.0, rot=-360 * k, cy=fy - 280, z=0)
            sc.word("WHOOOA!", 1100, 230, 130, RED, q) if not sc.hook else None
        else:
            r = u - LAND3
            # hangs upside-down from the branch by his knees
            P.update(x=TRX - 150, rot=180, cy=470 + 10 * math.sin(r * 2), feet=900, noshadow=True, z=0, mouth=0.9 if r < 1.4 else None, laugh=r > 4.0, arm=170, arm_l=-170, brows=1 if r < 2.6 else 0)
            if P.get("mouth") is None: P.pop("mouth", None)
            sc.mid.append(lambda img, d: oak_leaves_front(d, t))
            if r < 1.0 and not sc.hook: sc.word("CRASH!", TRX - 150, 230, 140, ORANGE, r); sc.shake = 8 * (1 - r)
            if r < 3.0: sc.over.append(lambda img, d: [d.ellipse([TRX - 300 + 70 * j - 16, 300 + 260 * r + 40 * math.sin(j * 2 + r * 4) - 10, TRX - 300 + 70 * j + 16, 300 + 260 * r + 40 * math.sin(j * 2 + r * 4) + 10], fill=(90, 190, 90), outline=OUTL, width=3) for j in range(7)])
            if 1.4 < r < 4.4: sc.word("TREE PAPA!", 1000, 250, 130, GREEN, r - 1.4)
            if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if r > 2.0: C.update(laugh=True)
            sc.mid.append(lambda img, d: swing(d, swing_ang(u), "seat"))
def oak_leaves_front(d, t):
    for (cx_, cy_, r) in ((TRX - 230, 300, 70), (TRX - 60, 330, 60)):
        d.ellipse([cx_ - r, cy_ - r * 0.7, cx_ + r, cy_ + r * 0.7], fill=(55, 135, 80), outline=OUTL, width=4)

@v
def V_bonk(sc):
    hill(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the "shooting star" net -> NET PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc, fizz=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    badge_ui(sc, 4, "CATCH A STAR!", TEAL, None if u < 17.0 else False)
    Kd.update(x=300, look=(30, -20))
    if u < STAR4 + 1.4:
        q = clamp((u - STAR4) / 1.2)
        if u > STAR4: sc.over.append(lambda img, d: (ST.whoosh_lines(d, 1700 - 1000 * q, 140 + 200 * q, -1, 3, 160), firefly_dot(d, 1700 - 1000 * q, 140 + 200 * q, t, 0, 16)))
        P.update(arm=150, arm_l=-40, look=(40, -40), laugh=True)
        fz_at(sc, ZX, FL - HOV, z=3, glow=0.3, look=(-30, -20))
    elif u < NET4:
        # Fizz zooms around (the "shooting star"), Papa chases with the net
        q = u - STAR4 - 1.4; fx = 960 + 520 * math.sin(q * 1.9); fy = 520 + 200 * math.sin(q * 3.1)
        fz_at(sc, fx, fy + 170, z=5, glow=1.0, laugh=True, arm=170, arm_l=-170, noshadow=True, s=0.28)
        px = 960 + 420 * math.sin(q * 1.9 - 0.7)
        P.update(x=px, run=1.0, arm=170, arm_l=-60, mouth=0.8, mirror=math.cos(q * 1.9 - 0.7) > 0)
        nang = -1.2 + 0.6 * math.sin(q * 6)
        sc.over.append(lambda img, d: butterfly_net(d, *hand(px if P["mirror"] else px - 460, FL), nang if P["mirror"] else math.pi - nang))
        if u > 6.6 and u < 7.6: sc.word("IT'S ME!", fx, fy - 100, 90, LIME, u - 6.6)
        Kd.update(arm=150, arm_l=-40, laugh=True)
    else:
        q = u - NET4; px = 960 + 420 * math.sin((NET4 - STAR4 - 1.4) * 1.9 - 0.7)
        wob = 40 * math.sin(q * 1.8) if q < 5 else 0
        P.update(x=px + wob, arm=95 + 20 * math.sin(q * 4), arm_l=-95, brows=1 if q < 5 else 0, mouth=0.8 if q < 2.4 else None, laugh=q > 6.0, tilt=8 * math.sin(q * 2))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.net = min(10, int(max(0.0, q - (ACORN4 - NET4)) * 8))
        fz_at(sc, ZX, FL - HOV, z=3, laugh=q > 3.0, glow=0.5)
        if q < 1.0: sc.word("SWOOSH!", px, 250, 130, BLUE, q)
        if ACORN4 - NET4 - 0.6 < q < ACORN4 - NET4 + 1.4:
            qq = q - (ACORN4 - NET4 - 0.6)
            sc.over.append(lambda img, d: [acorn(d, px + wob - 120 + 40 * j, 120 + 700 * clamp(qq / 0.9) - 60 * (j % 3), 1.0) for j in range(7)] if qq < 0.9 else None)
            if qq > 0.6: sc.word("PLINK! PLONK!", px + 300, 300, 100, ORANGE, qq - 0.6)
        if 3.6 < q < 6.6: sc.word("NET PAPA!", 1250, 250, 130, TEAL, q - 3.6)
        if q > 2.0: cheer(sc, "kid", u) if q < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=820, feet=FL)
    sc.A["fizz"].update(look=(-10, 20), brows=2, glow=0.1)
    sc.A["kid"].update(brows=2, look=(20, 10), x=480, arm=120, arm_l=-30); sc.A["frog"].update(x=260)
    sc.over.append(lambda img, d: [acorn(d, 700 + 70 * j, FL + 10, 0.9) for j in range(4)])

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc); C = sc.A["fizz"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(arm=150, arm_l=-40, look=(-10, 10), glow=0.6); P.update(look=(30, 10))
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6: sc.word("SHHH...", 1170, 420, 90, BLUE, u - 1.0); P.update(arm=30, arm_l=-30, blink=True); Kd.update(blink=True)
    elif 3.6 <= u < 5.4: sc.word("LOOK UP!", 1170, 420, 90, PURP, u - 3.6); [sc.A[n].update(look=(0, -40)) for n in ("kid", "papa", "fizz")]
    elif 5.4 <= u < 7.4: sc.word("WAIT...", 1170, 420, 100, TEAL, u - 5.4); sc.veil = 0.0
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170, glow=1.0)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - HOV - 40 * abs(math.sin(u * 5)), glow=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; hill(sc); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    def flies(img, d):
        for k in range(n):
            x, y = FF[k]; firefly_dot(d, x + 30 * math.sin(t * 1.5 + k), y + 20 * math.sin(t * 2 + k * 2), t, k, 16)
    sc.over.append(flies)
    for nm, x in (("kid", 300), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["fizz"].update(laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - HOV - abs(math.sin(ph * math.pi + 1)) * 40, glow=0.6 + 0.4 * abs(math.sin(ph * math.pi / 2)))
    sc.A["frog"].update(x=520, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), FF[k][0], FF[k][1] - 90, 90, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: d.ellipse([x - 14, 80, x + 14, 108], fill=(255, 230, 90))
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy hops into the red wagon and it rolls away ----------------
def wagon_x(u):
    if u < AWAY_U: return WGX
    q = u - AWAY_U; return WGX + 140 * q + 34 * q * q
@v
def V_twist(sc):
    u, t = sc.u, sc.t; hill(sc, wag=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["fizz"]
    x = wagon_x(u); roll = (x - WGX) / 36
    if x < W + 300: sc.mid.append(lambda img, d: wagon(d, x, FL - 20 + (6 * math.sin(u * 20) if u > AWAY_U else 0), roll))
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8:
        fx, fy = arc((FX, FL + 5), (WGX, FL - 160), (u - HOPIN_U) / 0.8, 380); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif x < W + 200: F.update(x=x, feet=FL - 160 + 4 * math.sin(t * 4), z=0, noshadow=True, s=0.44)
    else: F.update(nodraw=True)
    if HOPIN_U + 0.8 < u < HOPIN_U + 2.0: sc.word("PLOP!", WGX + 60, 600, 110, GREEN, u - HOPIN_U - 0.8)
    if AWAY_U < u < AWAY_U + 1.6: sc.word("ROLL, ROLL!", 1100, 300, 110, RED, u - AWAY_U)
    if u > AWAY_U and x < W + 200: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 200, FL - 120, 1, 2, 100))
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: C.update(glow=1.0, laugh=False, mouth=0.8)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=1240 + 600 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=ZX + 800 * ease(clamp((u - 14.6) / 1.4)))

# ---------------- chase through the night meadow ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def wagon_ahead(sc, x, u, t):
    sc.over.append(lambda img, d: wagon(d, x, FL - 20 + 6 * math.sin(u * 20), u * 8))
    sc.actor("frog", "frog", x, FL - 160 + 6 * math.sin(t * 6), 0.44, z=0, noshadow=True)
def fence(d, x):
    for k in range(4): px = x - 180 + 120 * k; d.rectangle([px - 16, FL - 230, px + 16, FL + 10], fill=(250, 245, 235), outline=OUTL, width=5); d.polygon([(px - 16, FL - 230), (px + 16, FL - 230), (px, FL - 260)], fill=(250, 245, 235), outline=OUTL)
    for yy in (FL - 190, FL - 90): d.rectangle([x - 210, yy - 14, x + 210, yy + 14], fill=(250, 245, 235), outline=OUTL, width=4)
def low_branch(d, x):
    d.line([(x + 500, 0), (x - 260, 470)], fill=OUTL, width=60); d.line([(x + 500, 0), (x - 260, 470)], fill=(120, 80, 50), width=46)
    for k in range(6): lx, ly = x + 400 - 130 * k, 60 + 80 * k; d.ellipse([lx - 60, ly - 30, lx + 60, ly + 30], fill=(60, 150, 80), outline=OUTL, width=4)
def puddle(d, x):
    d.ellipse([x - 320, FL - 20, x + 320, FL + 60], fill=(60, 80, 160), outline=OUTL, width=5)
    d.ellipse([x - 40, FL - 4, x + 40, FL + 30], fill=(255, 248, 210))
def bush(d, x, squash=0.0):
    for (dx, dy, r) in ((-120, -80, 110), (0, -150, 130), (120, -80, 110), (0, -40, 140)):
        d.ellipse([x + dx - r, FL + dy - r * (1 - squash * 0.4), x + dx + r, FL + dy + r], fill=(55, 140, 80), outline=OUTL, width=5)
    for k in range(5): d.ellipse([x - 120 + 60 * k - 10, FL - 170 + 30 * (k % 2) - 10, x - 120 + 60 * k + 10, FL - 170 + 30 * (k % 2) + 10], fill=(250, 200, 230))
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sc.back.append(lambda img, d: (twinkles(d, t, 30, 5, 520), moon(d, 1500, 140, 70, True, t)))
    dark = clamp((u - 40.0) / 7.0) * 0.35
    if dark > 0: sc.night = dark
    wagon_ahead(sc, chase_hx(u), u, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(FENCE_U); bu = FENCE_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: fence(d, xb))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 320 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, VIO, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(BRANCH_U); gu = BRANCH_U + PAPA_LAG
    if -800 < xg < W + 800: sc.mid.append(lambda img, d: low_branch(d, xg))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(PUD_U); tu = PUD_U + PAPA_LAG
    if -700 < xw < W + 700: sc.under.append(lambda img, d: puddle(d, xw))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-25, arm=170, arm_l=-170, mouth=0.9, feet=FL - 10, run=0.0)
        if u < tu + 1.0: sc.over.append(lambda img, d: [d.ellipse([PXC - 200 + 70 * k - 12, FL - 60 - 100 * math.sin(math.pi * clamp((u - tu + 0.2) * 1.2)) - 12, PXC - 200 + 70 * k + 12, FL - 60 - 100 * math.sin(math.pi * clamp((u - tu + 0.2) * 1.2)) + 12], fill=(150, 190, 255), outline=OUTL, width=3) for k in range(6)])
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 330, 380, 120, ORANGE, u - tu + 0.2)
    xs = at(BUSH_U); su = BUSH_U + PAPA_LAG
    if -500 < xs < W + 500: sc.mid.append(lambda img, d: bush(d, xs + 60, 0.5 if su < u < su + 0.8 else 0.0))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("RUSTLE!", PXC + 200, 260, 110, GREEN, u - su)
    if u > su + 0.3: sc.leafy = True
    cxx = PXC + 330 + 20 * math.sin(u * 2); ckw = dict(z=3, glow=0.6)
    if 39.4 < u < 41.0:
        ckw.update(glow=1.0, z=7); sc.word("ZIP, ZAP!", 1250, 250, 100, LIME, u - 39.4)
    fz_at(sc, cxx, FL - HOV - abs(math.sin(u * 9)) * 20, **ckw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT WAGON!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    wagon_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.leafy = True
    fz_at(sc, PXC + 330, FL - HOV, z=3, glow=0.6)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: moon(d, cx, cy, int(46 * s), True)
        elif i == 1:
            d.ellipse([cx - 44 * s, cy - 44 * s, cx + 44 * s, cy + 44 * s], fill=(255, 200, 50), outline=OUTL, width=4)
            for k in range(8): a = k * math.pi / 4; d.line([(cx + 54 * s * math.cos(a), cy + 54 * s * math.sin(a)), (cx + 72 * s * math.cos(a), cy + 72 * s * math.sin(a))], fill=(255, 170, 40), width=8)
        else:
            for k in range(5): d.arc([cx - (70 - 10 * k) * s, cy - (50 - 10 * k) * s, cx + (70 - 10 * k) * s, cy + (70 - 10 * k) * s], 180, 360, fill=RC[k], width=max(3, int(10 * s)))
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What comes out at night?", 84, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "The moon"), ("B", "The sun"), ("C", "A rainbow")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "THE MOON! (and stars!)", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + TL.dur["quiz"]) * SPEED + 600
    sc.back.append(lambda img, d: (twinkles(d, t, 30, 5, 520), moon(d, 1500, 140, 70, True, t)))
    g = clamp((u - GLOW_U) / 0.6) if u > GLOW_U else 0.0
    sc.night = 0.62 * (1 - g) + 0.12 * g
    if u < GLOW_U: x = 1500
    elif u < STOP_U: x = 1500 + 10 * math.sin(u * 20) * (1 - (u - GLOW_U) / (STOP_U - GLOW_U))
    else: x = 1500
    sc.back.append(lambda img, d: hay(d, 1700))
    sc.mid.append(lambda img, d: wagon(d, x, FL - 20, (x - 1500) / 40, -0.08 if u > STOP_U else 0.0))
    if u < HOPF_U:
        sc.actor("frog", "frog", x, FL - 160 + 4 * math.sin(t * 4), 0.44, z=0, noshadow=True)
    else:
        q = u - HOPF_U; fx, fy = arc((x, FL - 160), (760, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 760, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 760, 220, 120, GREEN, q - 0.7)
    fz_at(sc, 1150, FL - HOV - 60 * g, glow=0.2 + 0.8 * g if u < 13.0 else 0.6, arm=170 if g > 0 and u < 10.0 else 95, arm_l=-170 if g > 0 and u < 10.0 else -60, mouth=0.9 if 3.0 < u < 4.2 else None, laugh=u > STOP_U + 0.4, z=9)
    if sc.A["fizz"].get("mouth") is None: sc.A["fizz"].pop("mouth", None)
    sc.light = (1150, FL - HOV - 60 * g - 70, g)
    if GLOW_U < u < GLOW_U + 1.6: sc.word("GLOW TIME!", 1150, 250, 130, LIME, u - GLOW_U)
    if u < GLOW_U: sc.word("SO DARK...", 960, 300, 100, (200, 200, 255), u - 0.4)
    if STOP_U < u < STOP_U + 1.2: sc.word("THERE!", 1500, 420, 110, ORANGE, u - STOP_U)
    sc.actor("papa", "papa", 760, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -10), brows=1 if u < GLOW_U else 0)
    sc.actor("kid", "kid", 420, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.leafy = u < 11.0
    sc.actor("star", "star", 300 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 900 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
def hay(d, x):
    d.rounded_rectangle([x - 200, FL - 200, x + 200, FL + 20], radius=40, fill=(240, 200, 90), outline=OUTL, width=6)
    for k in range(8): d.line([(x - 180 + 50 * k, FL - 190), (x - 170 + 50 * k, FL + 10)], fill=(210, 160, 60), width=5)

@v
def V_final(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    P.update(x=820, look=(20, -40)); Kd.update(x=420, look=(20, -40)); C.update(x=1150, look=(-10, -30)); sc.A["frog"].update(x=620)
    if u < SHOOT_U:
        P.update(arm=30, arm_l=-30, blink=1.0 < u < 3.0)
        if 1.0 < u < 3.6: sc.word("SHHH... LOOK UP!", 760, 200, 90, BLUE, u - 1.0)
    else:
        q = u - SHOOT_U
        if q < 1.6:
            sx, sy = 1700 - 1300 * q / 1.6, 80 + 220 * q / 1.6
            sc.over.append(lambda img, d: (ST.whoosh_lines(d, sx + 160, sy - 20, -1, 4, 220), star5(d, sx, sy, 34, GLOW)))
        if 0.4 < q < 3.0: sc.word("A SHOOTING STAR!", 960, 330, 100, ORANGE, q - 0.4)
        if 3.0 < q < 6.0:
            sc.word("MAKE A WISH!", 960, 330, 110, PURP, q - 3.0)
            for nm in ("kid", "papa"): sc.A[nm].update(blink=True, arm=95, arm_l=-95)
    if u > OWL_U:
        q = u - OWL_U; ox, oy = arc((W + 200, 160), (SWX - 160, PIVY + 70), clamp(q / 1.2), 120)
        sc.actor("ollie", "ollie", ox, oy, OS, z=0, mirror=False, noshadow=True, arm=150 if q < 1.2 else 40, arm_l=-150 if q < 1.2 else -40, laugh=q > 1.4)
        if 0.6 < q < 2.4: sc.word("HOO-HOO!", 760, 200, 100, (150, 95, 55), q - 0.6)
    if u > GO_U:
        sc.word("STAR TIME!", 960, 250, 130, LIME, u - GO_U)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-170, laugh=True)
        C.update(glow=1.0)

def dance_floor(sc, t):
    sc.over.append(lambda img, d: [firefly_dot(d, W / 2 + 700 * math.cos(t * 0.7 + k * 0.63), 420 + 220 * math.sin(t * 1.1 + k * 0.63), t, k, 11) for k in range(10)])
@v
def V_dance(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc)
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 760), ("fizz", 1150))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        if nm != "fizz": sc.A[nm].update(feet=FL - (24 if st % 2 else 0))
    sc.A["fizz"].update(glow=[0.2, 0.6, 1.0, 0.6][int(u * 2) % 4])
    sc.actor("ollie", "ollie", 1500, FL, OS, z=3, mirror=True, arm=150 + 25 * math.sin(u * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=700)
    dance_floor(sc, t)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "GLOW WIGGLE DANCE!", u + 0.4, LIME, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 960, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; hill(sc); cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 420), ("papa", 760)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["fizz"].update(x=1150 + 60 * math.sin(ph * math.pi / 8), feet=FL - HOV - abs(math.sin(ph * math.pi / 2)) * 60, arm=150 + 25 * sw, arm_l=-150, laugh=True, glow=0.5 + 0.5 * abs(sw))
    sc.actor("ollie", "ollie", 1500, FL - abs(math.sin(ph * math.pi / 2)) * 30, OS, z=3, mirror=True, arm=150 + 25 * sw, arm_l=-150, laugh=True)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=700)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    dance_floor(sc, t)
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "STAR PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; hill(sc); cast(sc)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=420); sc.A["frog"].update(x=1000)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["fizz"].update(x=1150, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, glow=0.7)
    sc.actor("ollie", "ollie", 1500, FL, OS, z=3, mirror=True, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=700)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Fizz will be back! GLOW TIME!", 66, LIME, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["fizz"].update(glow=1.0, laugh=False)

# ---------------- render ----------------
def night_veil(img, k, light=None):
    if k <= 0: return img
    dark = Image.new("RGB", img.size, (10, 10, 40))
    if light is None or light[2] <= 0: return Image.blend(img, dark, clamp(k))
    m = Image.new("L", img.size, int(255 * clamp(k)))
    lx, ly, g = light; md = ImageDraw.Draw(m)
    for j in range(10):
        r = (900 - 70 * j) * g; md.ellipse([lx - r, ly - r * 0.75, lx + r, ly + r * 0.75], fill=int(255 * clamp(k) * j / 10))
    return Image.composite(dark, img, m.filter(ImageFilter.GaussianBlur(40)))
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "hill"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.tube = False; sc.burrito = False; sc.net = None; sc.leafy = False; sc.night = 0.0; sc.light = None
    V[beat](sc)
    img = HILL.copy() if sc.bg == "hill" else strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    shc = (40, 90, 60)
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] not in ("custom", "fizz"):
            ST.shadow(d, a, FL + 4, shc)
    for a in acts:
        if a.get("nodraw"): continue
        if a["kind"] == "papa" and sc.burrito and abs(a.get("rot", 0.0)) < 0.5:
            img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img); burrito(d, a, t); continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.tube: tube_hat(d, a, t)
            if sc.net is not None: net_over(d, a, t, sc.net)
            if sc.leafy: leafy(d, a, t)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.night > 0:
        img = night_veil(img, sc.night, sc.light); d = ImageDraw.Draw(img)
        if sc.light is not None and sc.light[2] > 0:
            fa = sc.A.get("fizz")
            if fa is not None: img = ST.draw_actor(img, fa, t, MOUTH); d = ImageDraw.Draw(img)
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
                if a_ is None or a_.get("hide") or a_.get("nodraw"): continue
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.tube or sc.leafy): hy -= 180
                if who == "papa" and abs(a_.get("rot", 0.0)) > 90: hy = 300; hx = min(hx, W - 400)
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1200, 450
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.3, 1.4, 0.8, (0.4,), 34)
        img = ST.hook_ui(img, t, "SWING PAPA!", PURP, rw_txt="Earlier that evening...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _hill_bg(cx, cy, blur=3):
    img = HILL.copy(); d = ImageDraw.Draw(img); twinkles(d, 0.5, 50, 9); oak(d); img = img.filter(ImageFilter.GaussianBlur(blur))
    d = ImageDraw.Draw(img); moon(d, 1180, 170, 110, True)
    rays = B.rays(W, H, (255, 230, 200), (200, 160, 255), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """SWING PAPA?! - Papa flying high on the rope swing in front of the big moon, Fizz glowing."""
    img = _hill_bg(1100, 420); d = ImageDraw.Draw(img)
    pv = (1250, 40); ang = -0.75; sx, sy = pv[0] + 640 * math.sin(ang), pv[1] + 640 * math.cos(ang)
    for o in (-80, 80):
        d.line([(pv[0] + o, pv[1]), (sx + o * math.cos(ang), sy - o * math.sin(ang))], fill=OUTL, width=16); d.line([(pv[0] + o, pv[1]), (sx + o * math.cos(ang), sy - o * math.sin(ang))], fill=(230, 200, 140), width=8)
    _stick(img, B.char_layer("papa", 0.78, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), sx, sy + 90, 14, rot=30); d = ImageDraw.Draw(img)
    d.polygon([(sx - 120, sy + 40), (sx + 110, sy - 40), (sx + 120, sy - 10), (sx - 110, sy + 70)], fill=(170, 110, 60), outline=OUTL)
    ST.whoosh_lines(d, sx + 260, sy - 160, -1, 4, 200)
    for k in range(9): firefly_dot(d, 300 + (k * 211) % 1400, 380 + (k * 97) % 400, 0.3, k, 12)
    S.fizz_sticker(img, 0.5, 1640, 900, 12, t=0.3, laugh=True, arm=170, arm_l=-170, glow=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (480, 930), B.frog_img(0.5))
    S.thumb_words(d, ["SWING", "PAPA?!"], 330, 30, [180, 180], [PURP, ORANGE])
    B.bubble(d, 1680, 90, "WHEEE!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """BURRITO PAPA?! - Papa wrapped in the checked blanket, hopping, everyone laughing."""
    img = _hill_bg(1000, 540); d = ImageDraw.Draw(img)
    a_ = dict(x=960, feet=1200, s=0.95)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=0, arm_l=0, mirror=True), 960, 1200, 14); d = ImageDraw.Draw(img)
    burrito(d, a_, 0.3)
    S.fizz_sticker(img, 0.5, 1600, 860, 12, t=0.3, laugh=True, arm=170, arm_l=-60, glow=0.8); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (1380, 940), B.frog_img(0.5))
    S.thumb_words(d, ["BURRITO", "PAPA?!"], 400, 30, [160, 180], [RED, ORANGE])
    B.bubble(d, 1680, 90, "HOP!", BLUE, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """TELESCOPE PAPA?! - the telescope tube stuck on Papa's head, Froggy peeking out of the top."""
    img = _hill_bg(1000, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=980, feet=1230, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=150, arm_l=-150, mirror=True), 980, 1230, 14); d = ImageDraw.Draw(img)
    tube_hat(d, a_, 0.3)
    fr = B.frog_img(0.5); img.paste(fr, (980 - fr.width // 2, int(B.head_y(0.9, 1230) - 150 * 0.9 - 300 - fr.height + 30)), fr); d = ImageDraw.Draw(img)
    S.fizz_sticker(img, 0.5, 1620, 880, 12, t=0.3, laugh=True, arm=170, arm_l=-170, glow=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["TELESCOPE", "PAPA?!"], 380, 30, [130, 180], [BLUE, ORANGE])
    B.bubble(d, 1680, 90, "PEEK!", GREEN, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_stargazing_mix_up", (W, H))
