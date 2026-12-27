"""Papa's Gingerbread House Mix-Up! (Fizz returns) - 16:9 story cartoon, ~8 min (2026-12-24, second long video, HOME).
Setting: a cozy DINING ROOM on a snowy evening (big snowy window with curtains, striped wallpaper, a pendant lamp, a long
table with a green cloth, a white HUTCH with plates and a big marshmallow tin, a doorway to the hall) + the house strip
(hall / living / laundry tiles) for the chase.
Story: build a gingerbread house! PLAN walls / icing / roof / candy = HOUSE -> Fizz zips in from the snowy window ->
SONG 1 "Gingerbread Day" -> count 5 gumdrops -> TRY 1 a BIG squeeze of the piping bag -> SPLURT = ICING PAPA (Froggy licks
it) -> TRY 2 the walls wobble, FLOP, the roof slides onto Papa's head = ROOF PAPA -> call & response SQUEEZE! STICK! YUM!
-> which cookie tin is Froggy in? -> TRY 3 the candy jar tips, round candies roll, Papa skates across the floor on his
back, BONK into the hutch, the marshmallow tin pours = MARSHMALLOW PAPA (hook) -> sub BONK -> TRY 4 Papa juggles
gumdrops... they all land on him = GUMDROP PAPA -> sad -> Fizz: a LITTLE squeeze / hold and COUNT to 5 / let it DRY /
TOGETHER -> SONG 2 "Ten Little Gumdrops" (ten gumdrops pop onto the roof) -> TWIST the house goes on the tea cart, Froggy
hops on the roof, the cart rolls out the door -> CHASE through the house (baby gate HOP, low coat hooks DUCK, socks on the
shiny floor SLIDE, laundry bubbles = BUBBLE PAPA) -> QUIZ "What holds gingerbread walls together?" -> the cart rolls into
the dark closet... Fizz GLOWS, the cart stops in the pillows -> Fizz flies INSIDE the house: the windows glow! -> dance ->
reprise party -> outro.
Hook (first 5 s): Papa skating on candies -> BONK -> MARSHMALLOW PAPA! -> "How did THIS happen?!" -> "Earlier that evening..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import lights as LT
import cookies as CK
import stars as SR
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
Tf = LT.Tf
firefly_dot, night_veil = SR.firefly_dot, SR.night_veil

W, H = 1920, 1080
FL = 950
PX, PS = 560, 0.74
BX, KS = 240, 0.62
FX, FS = 400, 0.5
ZX, ZS = 1550, 0.34
HOV = 170
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); TEAL = (20, 140, 155); VIO = (150, 60, 190)
LIME = (75, 150, 20); GB = (196, 120, 58); GB2 = (160, 92, 40); ICE = (255, 255, 255)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
GUMC = [(235, 60, 70), (60, 190, 90), (255, 200, 40), (80, 140, 240), (240, 120, 190), (255, 150, 50), (160, 90, 220), (235, 60, 70), (60, 190, 90), (80, 140, 240)]
TX0, TX1, TTOP = 760, 1380, 640
GX = 1070
HX0, HX1 = 1440, 1660
DOOR0, DOOR1 = 1720, 1900
WIN = (110, 150, 560, 500)

mel = S.mel
SONG1 = [
    mel("Roll the dough and cut it out,", "G4 G4 A4 B4 D5 B4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Gin ~ger walls go up and out!", "A4 A4 B4 C5 E5 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Squeeze the ic ~ing, white and sweet,", "B4 D5 G5 F#5 E5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Stick the walls so neat, so neat!", "C5 B4 A4 G4 A4 B4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Gum ~drops red and gum ~drops blue,", "D5 E5 D5 B4 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Fizz will glow and help us too!", "E5 F#5 G5 E5 D5 C5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Gin ~ger ~bread, gin ~ger ~bread house,", "G5 D5 B4 G5 D5 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Build it up with ev ~'ry ~one!", "A4 B4 C5 D5 E5 F#5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, gum ~drops on the roof,", "D5 B4 G4 A4 B4 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, red and green and blue,", "E5 C5 A4 B4 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, yel ~low, pink and white,", "F#5 D5 B4 C5 D5 E5 F#5", ".5 .5 .5 .5 1 1 4"),
    mel("Gum ~drops shin ~ing, oh so bright!", "G5 F#5 E5 D5 C5 B4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, a sweet ~ie row,", "B4 C5 D5 B4 G4 A4 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, look at it glow!", "C5 D5 E5 C5 A4 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten small gum ~drops, count with me,", "D5 E5 F#5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Gin ~ger house as sweet can be!", "E5 D5 C5 B4 A4 F#4 G4", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Gin ~ger fun with Fizz, hoo ~ray!", "A4 B4 C5 D5 E5 F#5 G5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 110, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 16.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 19.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
TIP3, SLIDE3, HIT3, POUR3 = 2.6, 4.4, 7.4, 7.8         # try3
HOOK_BEAT, HOOK_U = "try3", 6.4
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Gingerbread day!"), ("open", 3.4, "papa", "I'll build the best gingerbread house!"), ("open", 7.0, "kid", "Walls, icing, candy!"),
    ("open", 9.6, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Walls, icing, roof..."), ("plan", 4.4, "kid", "...and lots of candy!"), ("plan", 8.4, "star", "A sweet little house!"),
    ("meet", 0.6, "kid", "Look! A light!"), ("meet", 3.2, "fizz", "Zip, zap... GLOW TIME!"), ("meet", 6.2, "kid", "Fizz! You came back!"),
    ("meet", 8.8, "fizz", "It's snowy out there!"), ("meet", 11.4, "papa", "Come in, Fizz!"), ("meet", 13.6, "fizz", "Ooh, a gingerbread house!"),
    ("count", 0.6, "fizz", "Let's count gumdrops!"), ("count", 9.0, "kid", "FIVE gumdrops!"),
    ("try1", 0.6, "papa", "First, the icing!"), ("try1", 3.0, "kid", "A little squeeze, Papa!"), ("try1", 5.4, "papa", "A BIG squeeze!"),
    ("try1", 9.4, "fizz", "An ICING PAPA!"), ("try1", 13.4, "frog", "Ribbit! Yummy!"), ("try1", 16.4, "papa", "Froggy, that tickles!"),
    ("try2", 0.6, "papa", "Now, the walls!"), ("try2", 3.4, "kid", "They're wobbly!"), ("try2", 6.4, "papa", "Hold still, walls!"),
    ("try2", 11.2, "fizz", "A ROOF PAPA!"), ("try2", 15.4, "papa", "I'm a little house!"),
    ("callresp", 0.6, "fizz", "Say it with us!"), ("callresp", 4.6, "fizz", "Now STICK!"), ("callresp", 8.6, "kid", "And... YUM!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "fizz", "In a cookie tin!"), ("froggy", 7.0, "fizz", "Which tin is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "More candy!"), ("try3", 3.0, "kid", "Papa, look out!"),
    ("try3", 10.8, "fizz", "A MARSHMALLOW PAPA!"), ("try3", 14.2, "kid", "So puffy!"), ("try3", 17.4, "papa", "I'm soft and squishy!"),
    ("try4", 0.4, "papa", "I can juggle gumdrops!"), ("try4", 3.4, "kid", "Wow, Papa!"), ("try4", 6.4, "papa", "One more!"),
    ("try4", 11.6, "fizz", "A GUMDROP PAPA!"), ("try4", 15.0, "frog", "Ribbit! Gumdrop nose!"),
    ("sad", 1.0, "papa", "Gingerbread is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "fizz", "I know a trick!"), ("lesson", 3.6, "fizz", "A little squeeze..."), ("lesson", 7.2, "fizz", "...hold, and let it dry!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "fizz", "Let's add gumdrops!"),
    ("twist", 0.6, "papa", "On the cart it goes!"), ("twist", 3.2, "frog", "Ribbit! A house ride!"), ("twist", 6.2, "kid", "The cart is rolling!"),
    ("twist", 9.0, "papa", "Come back, house!"), ("twist", 11.8, "fizz", "Follow that cart!"), ("twist", 14.0, "fizz", "Zip, zap... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "fizz", "A baby gate! HOP!"), ("chase", 12.4, "kid", "Coat hooks!"),
    ("chase", 16.6, "fizz", "DUCK!"), ("chase", 22.0, "kid", "A shiny floor!"), ("chase", 27.4, "papa", "Sock skating!"),
    ("chase", 31.4, "fizz", "Bubbles! Look out!"), ("chase", 36.6, "papa", "Bubble hair!"), ("chase", 39.4, "fizz", "Zip, zap!"),
    ("chase", 44.0, "kid", "Into the closet!"),
    ("land", 0.8, "kid", "It's so dark!"), ("land", 3.0, "fizz", "GLOW TIME!"), ("land", 7.4, "kid", "There's the house!"),
    ("land", 10.8, "papa", "Hooray for Fizz!"), ("land", 14.2, "kid", "Not one crumb broke!"),
    ("final", 0.6, "fizz", "Watch this!"), ("final", 4.0, "kid", "Fizz went inside!"), ("final", 7.2, "papa", "The windows glow!"),
    ("final", 11.0, "kid", "A glowing house!"), ("final", 13.6, "fizz", "The coziest house ever!"), ("final", 16.2, "papa", "Party time!"),
    ("dance", 1.8, "fizz", "Gumdrop wiggle dance!"), ("dance", 5.0, "kid", "Wiggle, wiggle!"), ("dance", 9.2, "papa", "I'm a gingerbread papa!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def gumdrop(d, x, y, r=14, col=RED):
    if r < 2: return
    d.chord([x - r, y - r * 1.3, x + r, y + r * 0.7], 180, 360, fill=col, outline=OUTL, width=max(2, int(r / 5)))
    d.rectangle([x - r, y - r * 0.3, x + r, y + r * 0.35], fill=col); d.line([(x - r, y + r * 0.35), (x + r, y + r * 0.35)], fill=OUTL, width=max(2, int(r / 5)))
    d.line([(x - r, y - r * 0.3), (x - r, y + r * 0.35)], fill=OUTL, width=max(2, int(r / 5))); d.line([(x + r, y - r * 0.3), (x + r, y + r * 0.35)], fill=OUTL, width=max(2, int(r / 5)))
    d.ellipse([x - r * 0.45, y - r * 0.8, x - r * 0.05, y - r * 0.45], fill=(255, 255, 255))
GUMPOS = [(-150, -230), (-100, -270), (-50, -310), (50, -310), (100, -270), (150, -230), (-120, -205), (120, -205), (0, -345), (0, -250)]
def ghouse(d, x, base, s=1.0, walls=True, roof=True, icing=True, gum=10, glow=0.0, door=True, tilt=0.0, flat=0.0):
    """the gingerbread house; flat 0..1 = walls fall flat; glow = windows lit."""
    def P(px, py): return (x + px * s, base + py * s)
    d.rounded_rectangle([x - 240 * s, base - 18 * s, x + 240 * s, base], radius=int(8 * s) + 1, fill=(250, 250, 255), outline=OUTL, width=max(2, int(5 * s)))
    if not walls: return
    if flat > 0:
        # the walls lie flat on the board
        for k, dx in enumerate((-110, 110)):
            d.rounded_rectangle([x + (dx - 100) * s, base - 40 * s, x + (dx + 100) * s, base - 18 * s], radius=int(6 * s) + 1, fill=GB, outline=OUTL, width=max(2, int(5 * s)))
        return
    T = Tf(x, base - 18 * s, s, tilt)
    body = [T(-170, 0), T(170, 0), T(170, -200), T(-170, -200)]
    d.polygon(body, fill=GB, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(6 * s)))
    gq = clamp(glow * 1.2); wc = tuple(int(a_ + (b_ - a_) * gq) for a_, b_ in zip((110, 65, 40), (255, 225, 120)))
    for wx in (-110, 110):
        w = [T(wx - 36, -150), T(wx + 36, -150), T(wx + 36, -80), T(wx - 36, -80)]
        d.polygon(w, fill=wc, outline=OUTL)
        d.line(w + w[:1], fill=ICE if icing else OUTL, width=max(2, int(6 * s)))
        d.line([T(wx, -150), T(wx, -80)], fill=ICE if icing else GB2, width=max(2, int(4 * s))); d.line([T(wx - 36, -115), T(wx + 36, -115)], fill=ICE if icing else GB2, width=max(2, int(4 * s)))
    if door:
        dp = [T(-34, 0), T(34, 0), T(34, -90), T(0, -120), T(-34, -90)]
        d.polygon(dp, fill=GB2 if glow < 0.05 else (255, 210, 110), outline=OUTL); d.line(dp + dp[:1], fill=ICE if icing else OUTL, width=max(2, int(5 * s)))
        cx_, cy_ = T(20, -50); r = 6 * s; d.ellipse([cx_ - r, cy_ - r, cx_ + r, cy_ + r], fill=YEL)
    if icing:
        for k in range(9): px_, py_ = T(-160 + 40 * k, -6); r = 9 * s; d.ellipse([px_ - r, py_ - r, px_ + r, py_ + r], fill=ICE, outline=(220, 220, 230))
    if roof:
        L = [T(-215, -190), T(0, -380), T(0, -340), T(-185, -170)]; R = [T(215, -190), T(0, -380), T(0, -340), T(185, -170)]
        for pl in (L, R): d.polygon(pl, fill=GB2, outline=OUTL); d.line(pl + pl[:1], fill=OUTL, width=max(2, int(6 * s)))
        if icing:
            for side in (-1, 1):
                for k in range(8):
                    q = k / 7; px_, py_ = T(side * (215 - 215 * q), -190 - 190 * q); r = 11 * s; d.ellipse([px_ - r, py_ - r, px_ + r, py_ + r], fill=ICE, outline=(220, 220, 230))
        cp = [T(70, -330), T(120, -290), T(120, -390), T(70, -390)]
        d.polygon(cp, fill=(200, 80, 70), outline=OUTL); d.line(cp + cp[:1], fill=OUTL, width=max(2, int(5 * s)))
        for k in range(min(gum, 10)):
            gx_, gy_ = T(*GUMPOS[k]); gumdrop(d, gx_, gy_, 16 * s, GUMC[k])
def piping_bag(d, x, y, ang=0.6, squeeze=0.0, burst=False):
    """the white piping bag; (x, y) = hand, ang = nozzle direction."""
    ca, sa = math.cos(ang), math.sin(ang); w = 50 * (1 - 0.3 * squeeze)
    tip = (x + 120 * ca, y + 120 * sa); bk = (x - 110 * ca, y - 110 * sa)
    pts = [(bk[0] - w * sa, bk[1] + w * ca), (bk[0] + w * sa, bk[1] - w * ca), tip]
    d.polygon(pts, fill=(250, 250, 255), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=6)
    for q in (0.25, 0.5, 0.75):
        a_ = (bk[0] + (tip[0] - bk[0]) * q, bk[1] + (tip[1] - bk[1]) * q); ww = w * (1 - q)
        d.line([(a_[0] - ww * sa, a_[1] + ww * ca), (a_[0] + ww * sa, a_[1] - ww * ca)], fill=RED, width=6)
    d.ellipse([tip[0] - 10, tip[1] - 10, tip[0] + 10, tip[1] + 10], fill=(200, 200, 210), outline=OUTL, width=3)
    if burst:
        for k in range(6):
            a_ = k * 1.05; d.ellipse([bk[0] + 50 * math.cos(a_) - 18, bk[1] + 50 * math.sin(a_) - 14, bk[0] + 50 * math.cos(a_) + 18, bk[1] + 50 * math.sin(a_) + 14], fill=ICE, outline=(210, 210, 220), width=3)
def icing_on(d, a, t, k=1.0):
    """swirly icing on Papa's head + dots on his face."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); top = hy - 150 * s
    if k <= 0: return
    for j in range(4):
        r = (110 - 22 * j) * s / 0.74 * k
        d.ellipse([x - r, top - 30 * j * k - r * 0.45, x + r, top - 30 * j * k + r * 0.45], fill=ICE, outline=(205, 205, 220), width=4)
    d.ellipse([x - 12, top - 150 * k, x + 12, top - 126 * k], fill=RED, outline=OUTL, width=3)
    for (dx, dy, r) in ((-80, 20, 20), (70, 50, 16), (-30, 90, 14), (100, -10, 12)):
        d.ellipse([x + dx * s / 0.74 - r, hy + dy * s / 0.74 - r, x + dx * s / 0.74 + r, hy + dy * s / 0.74 + r], fill=ICE, outline=(205, 205, 220), width=3)
def roof_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 120 * s; tl = 8 * math.sin(t * 3)
    for side in (-1, 1):
        pl = [(x + side * 230, top + 60 + tl * side), (x + tl, top - 170), (x + tl, top - 130), (x + side * 196, top + 80 + tl * side)]
        d.polygon(pl, fill=GB2, outline=OUTL); d.line(pl + pl[:1], fill=OUTL, width=6)
        for k in range(7):
            q = k / 6; px_, py_ = x + side * (230 - 230 * q) + tl * q, top + 60 - 230 * q; d.ellipse([px_ - 11, py_ - 11, px_ + 11, py_ + 11], fill=ICE, outline=(220, 220, 230))
    gumdrop(d, x + tl, top - 180, 20, RED)
def marsh_pile(d, a, t, k=1.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); bot = a["feet"] + 30; top = hy + 70 * s
    rnd = random.Random(7); sc_ = s / 0.74
    h = (bot - top) * clamp(k * 1.1)
    if h < 10: return
    d.chord([x - 300 * sc_, bot - h, x + 300 * sc_, bot + h], 180, 360, fill=(255, 252, 245), outline=(200, 195, 210), width=5)
    for j in range(int(70 * k)):
        q = rnd.random() ** 1.3; yy = bot - h * q; w_ = 290 * sc_ * math.sqrt(max(0.0, 1 - q * q))
        mx = x + rnd.uniform(-w_, w_); r = rnd.uniform(36, 52) * sc_
        d.rounded_rectangle([mx - r, yy - r * 0.8, mx + r, yy + r * 0.8], radius=int(r * 0.6), fill=(255, 252, 245), outline=(195, 190, 205), width=4)
        if j % 5 == 0: d.rounded_rectangle([mx - r * 0.5, yy - r * 0.5, mx - r * 0.1, yy - r * 0.2], radius=4, fill=(255, 255, 255))
def marsh(d, x, y, r=28):
    d.rounded_rectangle([x - r, y - r * 0.8, x + r, y + r * 0.8], radius=int(r * 0.6), fill=(255, 252, 245), outline=(190, 185, 200), width=4)
def gum_face(d, a, t, n=8):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    pos = [(-90, -130), (60, -170), (-20, -200), (120, -100), (-130, -40), (100, 40), (0, 60), (-60, 100)]
    for k in range(min(n, 8)):
        dx, dy = pos[k]; gumdrop(d, x + dx * s / 0.74, hy + dy * s / 0.74 + 3 * math.sin(t * 5 + k), 22, GUMC[k])
def bubble_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 150 * s
    for k in range(9):
        an = -math.pi + k * math.pi / 8; bx, by = x + 130 * s / 0.74 * math.cos(an), top + 50 * math.sin(an) + 20
        r = 34 + 8 * math.sin(t * 3 + k); d.ellipse([bx - r, by - r, bx + r, by + r], fill=(225, 240, 255), outline=(150, 190, 235), width=4)
        d.ellipse([bx - r * 0.5, by - r * 0.6, bx - r * 0.1, by - r * 0.25], fill=(255, 255, 255))
def candy_ball(d, x, y, r=16, col=RED, rot=0.0):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=3)
    for k in range(3):
        a_ = rot + k * 2.1; d.line([(x, y), (x + r * 0.8 * math.cos(a_), y + r * 0.8 * math.sin(a_))], fill=(255, 255, 255), width=4)
def candy_jar(d, x, base, tip=0.0, full=1.0):
    T = Tf(x, base, 1.0, tip)
    body = [T(-70, 0), T(70, 0), T(80, -150), T(-80, -150)]
    d.polygon(body, fill=(230, 245, 255), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=5)
    if full > 0:
        for k in range(int(12 * full)):
            cx_, cy_ = T(-50 + 34 * (k % 4), -20 - 34 * (k // 4)); candy_ball(d, cx_, cy_, 15, RC[k % 6])
    lid = [T(-86, -150), T(86, -150), T(86, -176), T(-86, -176)]; d.polygon(lid, fill=RED, outline=OUTL); d.line(lid + lid[:1], fill=OUTL, width=4)
def tin(d, x, base, s=1.0, col=BLUE, lid=0.0):
    w, h = 110 * s, 120 * s
    d.rounded_rectangle([x - w, base - h, x + w, base], radius=int(16 * s), fill=col, outline=OUTL, width=max(2, int(6 * s)))
    for k in range(3): B.star(d, x - 60 * s + 60 * k * s, base - h / 2, 18 * s, (255, 240, 180))
    ly = base - h - 240 * lid
    d.rounded_rectangle([x - w - 10 * s, ly - 26 * s, x + w + 10 * s, ly], radius=int(12 * s), fill=tuple(int(c * 0.8) for c in col), outline=OUTL, width=max(2, int(5 * s)))
def hutch(d, doors=0.0, t=0.0, wob=0.0):
    x0, x1 = HX0 + wob, HX1 + wob
    d.rectangle([x0, 300, x1, FL], fill=(250, 248, 240), outline=OUTL, width=6)
    d.rectangle([x0 - 16, 284, x1 + 16, 304], fill=(240, 236, 225), outline=OUTL, width=5)
    for k, y in enumerate((400, 500)):
        d.line([(x0 + 10, y), (x1 - 10, y)], fill=OUTL, width=5)
        for j in range(3): cx_ = x0 + 45 + 65 * j; d.ellipse([cx_ - 30, y - 68, cx_ + 30, y - 8], fill=[(150, 200, 240), (250, 200, 210), (200, 235, 200)][(j + k) % 3], outline=OUTL, width=4)
    d.rectangle([x0, 520, x1, 560], fill=(240, 236, 225), outline=OUTL, width=4)
    # the marshmallow tin on top
    d.rounded_rectangle([x0 + 40, 196, x1 - 40, 286], radius=16, fill=PINK, outline=OUTL, width=5)
    for j in range(3): marsh(d, x0 + 70 + 40 * j, 180, 18)
    if doors < 0.05:
        for j in range(2):
            dx0 = x0 + 12 + j * (x1 - x0 - 24) / 2; dx1 = dx0 + (x1 - x0 - 24) / 2 - 8
            d.rectangle([dx0, 580, dx1, FL - 16], fill=(245, 242, 232), outline=OUTL, width=4)
            d.ellipse([dx1 - 26 if j == 0 else dx0 + 14, 740, dx1 - 14 if j == 0 else dx0 + 26, 752], fill=YEL, outline=OUTL)
def tea_cart(d, x, base, roll=0.0, house=True, gum=10, glow=0.0):
    d.rectangle([x - 150, base - 220, x + 150, base - 196], fill=(240, 236, 225), outline=OUTL, width=5)
    d.rectangle([x - 150, base - 90, x + 150, base - 70], fill=(240, 236, 225), outline=OUTL, width=5)
    for sx in (-1, 1): d.line([(x + sx * 140, base - 210), (x + sx * 140, base - 40)], fill=OUTL, width=10); d.line([(x + sx * 140, base - 210), (x + sx * 140, base - 40)], fill=(200, 170, 120), width=5)
    for sx in (-1, 1):
        wx, wy, r = x + sx * 120, base - 26, 26
        d.ellipse([wx - r, wy - r, wx + r, wy + r], fill=(60, 60, 70), outline=OUTL, width=4)
        for j in range(3): a_ = roll + j * 2.1; d.line([(wx, wy), (wx + 20 * math.cos(a_), wy + 20 * math.sin(a_))], fill=(200, 200, 210), width=3)
    d.line([(x - 150, base - 210), (x - 200, base - 270)], fill=OUTL, width=10)
    if house: ghouse(d, x, base - 218, 0.55, gum=gum, glow=glow)
def cart_top(x, base): return base - 218 - 0.55 * 390

# ---------------- the dining room ----------------
def make_room():
    img = Image.new("RGB", (W, H), (230, 245, 225)); d = ImageDraw.Draw(img)
    for x in range(0, W, 90): d.rectangle([x, 0, x + 45, 780], fill=(214, 236, 208))
    d.rectangle([0, 560, W, 780], fill=(250, 240, 220)); d.line([(0, 560), (W, 560)], fill=OUTL, width=4)
    for x in range(0, W, 120): d.line([(x, 580), (x, 770)], fill=(230, 215, 190), width=4)
    d.rectangle([0, 770, W, H], fill=(196, 140, 95))
    for k in range(6): d.line([(0, 800 + 50 * k), (W, 800 + 50 * k)], fill=(176, 122, 80), width=3)
    d.rectangle([0, 760, W, 784], fill=(255, 255, 255), outline=OUTL, width=4)
    x0, y0, x1, y1 = WIN
    sky = B.gradient(x1 - x0, y1 - y0, (40, 55, 125), (110, 110, 190)).convert("RGB"); img.paste(sky, (x0, y0)); d = ImageDraw.Draw(img)
    d.chord([x0 - 100, y1 - 90, x0 + 300, y1 + 90], 180, 360, fill=(240, 245, 255)); d.chord([x0 + 180, y1 - 70, x1 + 80, y1 + 110], 180, 360, fill=(225, 232, 250))
    for (px, py) in ((220, 340), (450, 360)):
        d.polygon([(px - 40, py + 70), (px + 40, py + 70), (px, py - 20)], fill=(40, 120, 80), outline=OUTL); d.polygon([(px - 30, py + 20), (px + 30, py + 20), (px, py - 50)], fill=(50, 140, 90), outline=OUTL)
    d.ellipse([440, 190, 490, 240], fill=(255, 250, 220))
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=8); d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=10)
    d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=10)
    d.rectangle([x0 - 30, y1, x1 + 30, y1 + 22], fill=(255, 255, 255), outline=OUTL, width=4)
    for sx, xx in ((-1, x0 - 26), (1, x1 + 26)):
        d.polygon([(xx - 50, y0 - 40), (xx + 50, y0 - 40), (xx + 34 * sx + 24, y1 + 50), (xx - 34 + 34 * sx, y1 + 50)], fill=(235, 180, 70), outline=OUTL)
        for j in range(4): d.ellipse([xx - 8 + 6 * j * sx, y0 + 10 + 80 * j, xx + 8 + 6 * j * sx, y0 + 26 + 80 * j], fill=(255, 255, 255))
    d.rectangle([x0 - 90, y0 - 52, x1 + 90, y0 - 34], fill=(160, 100, 60), outline=OUTL, width=3)
    # pendant lamp
    d.line([(GX, 0), (GX, 150)], fill=OUTL, width=5)
    d.chord([GX - 110, 120, GX + 110, 280], 180, 360, fill=(250, 200, 80), outline=OUTL, width=6)
    d.ellipse([GX - 20, 186, GX + 20, 218], fill=(255, 250, 200), outline=OUTL, width=3)
    # pictures
    d.rectangle([700, 220, 880, 380], fill=(255, 250, 235), outline=(160, 100, 60), width=12); heart(d, 790, 302, 44, PINK)
    d.rectangle([1250, 230, 1390, 370], fill=(255, 250, 235), outline=(160, 100, 60), width=12); B.star(d, 1320, 300, 46, YEL)
    # doorway to the hall
    d.rectangle([DOOR0 - 14, 236, DOOR1 + 14, 784], fill=(160, 100, 60), outline=OUTL, width=6)
    hall = B.gradient(DOOR1 - DOOR0, 784 - 250, (225, 215, 250), (205, 195, 240)).convert("RGB"); img.paste(hall, (DOOR0, 250)); d = ImageDraw.Draw(img)
    d.rectangle([DOOR0, 680, DOOR1, 784], fill=(190, 135, 90)); d.line([(DOOR0, 680), (DOOR1, 680)], fill=OUTL, width=4)
    return img
ROOM = make_room()
def table(d):
    d.rectangle([TX0 + 30, TTOP, TX0 + 60, FL], fill=(150, 95, 55), outline=OUTL, width=5); d.rectangle([TX1 - 60, TTOP, TX1 - 30, FL], fill=(150, 95, 55), outline=OUTL, width=5)
    d.polygon([(TX0 - 20, TTOP - 20), (TX1 + 20, TTOP - 20), (TX1 + 40, TTOP + 110), (TX0 - 40, TTOP + 110)], fill=(70, 160, 100), outline=OUTL)
    d.line([(TX0 - 40, TTOP + 110), (TX1 + 40, TTOP + 110)], fill=OUTL, width=6)
    for k in range(16): x = TX0 - 30 + k * (TX1 - TX0 + 60) / 15; d.ellipse([x - 12, TTOP + 100, x + 12, TTOP + 124], fill=(255, 255, 255), outline=OUTL, width=2)
    d.line([(TX0 - 20, TTOP - 20), (TX1 + 20, TTOP - 20)], fill=OUTL, width=6)

# ---------------- audio ----------------
def swish(mix, st, amp=0.25): mix.add(st, S.whoosh(0.4, amp, True, seed=int(st * 7) % 50 + 2))
def glow(mix, st, amp=0.2): S.fizz_glow_sfx(mix, st, amp)
def buzz(mix, st, amp=0.05, dur=0.8): S.fizz_buzz_sfx(mix, st, amp, dur)
def rattle(mix, a, b, amp=0.05):
    t = a
    while t < b: mix.tone(t, 180 + 30 * ((t * 13) % 2), 0.05, amp, "wood"); t += 0.09
def splurt(mix, st, amp=0.4): mix.add(st, S.whistle_slide(300, 120, 0.4, amp * 0.4)); mix.thud(st + 0.05, amp * 0.6); mix.pop(st, amp)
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
    ST.bed(mix, T, T + 12, "calm", 0.32, 104); chimes(mix, T + 0.4); mix.add(T + 1.6, B.word_yay(), 0.6, mouth="kid")
    mix.add(T + 10.4, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
REVEAL_U = 3.0
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + REVEAL_U, "sneaky", 0.32)
    for st in (0.4, 1.2, 2.0): buzz(mix, T + st, 0.05, 0.5)
    glow(mix, T + REVEAL_U + 0.2, 0.3); mix.pop(T + REVEAL_U + 1.0, 0.4); chimes(mix, T + REVEAL_U + 1.2, 0.12)
    ST.bed(mix, T + REVEAL_U + 1.2, T + 16, "happy", 0.34, 112)
    mix.add(T + 6.0, B.word_yay(), 0.9, mouth="kid"); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["fizz"] * 2 + ["all"] * 2, chords=("G", "C", "D", "G"))
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): mix.chime(T + st, (NOTE[["C5", "D5", "E5", "G5", "A5"][k]],), 0.12); mix.pop(T + st, 0.25)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
SQ1, BIG1, SPL1 = 2.0, 5.4, 6.4
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + BIG1, "calm", 0.32, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.add(T + SQ1 + 0.5 * k, S.whistle_slide(500, 400, 0.15, 0.05))
    mix.riser(T + BIG1, SPL1 - BIG1, 0.12); splurt(mix, T + SPL1, 0.6); mix.add(T + SPL1 + 0.2, whoa(3), 0.9, mouth="papa")
    ST.bed(mix, T + SPL1 + 0.6, T + 21, "happy", 0.3, 112)
    mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(T + 12.6, 0.4)
    for k in range(4): mix.tone(T + 13.4 + 0.3 * k, 1400, 0.05, 0.05, "glock")
    for k, n in enumerate(["D6", "B5", "G5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
WOB2, FLOP2, ROOF2 = 3.0, 8.4, 9.2
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + WOB2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    ST.bed(mix, T + WOB2, T + FLOP2, "sneaky", 0.32, 104)
    for k in range(9): mix.tone(T + WOB2 + 0.55 * k, 300 + 40 * (k % 2), 0.12, 0.08, "wood")
    mix.thud(T + FLOP2, 0.5); mix.add(T + FLOP2, S.whoosh(0.4, 0.3, False, seed=3)); mix.add(T + ROOF2 - 0.4, S.whistle_slide(900, 300, 0.4, 0.1))
    bonk(mix, T + ROOF2, 0.4); mix.add(T + ROOF2 + 0.2, whoa(4), 0.8, mouth="papa")
    ST.bed(mix, T + ROOF2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 12.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["D6", "B5", "G5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): mix.add(T + 1.6 + 0.7 * k, S.whistle_slide(500, 380, 0.2, 0.06))
    for k in range(4): mix.pop(T + 5.6 + 0.7 * k, 0.3)
    mix.add(T + 9.6, S.whistle_slide(400, 1200, 0.8, 0.08)); chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
TINX = [1500, 1170, 840]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.tone(T + 2.0, 900, 0.08, 0.1, "glock")
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + TIP3, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + TIP3, S.whistle_slide(800, 400, 0.4, 0.1)); mix.thud(T + TIP3 + 0.4, 0.3)
    for k in range(14): mix.tone(T + TIP3 + 0.4 + 0.1 * k, 1200 + 90 * (k % 5), 0.05, 0.08, "glock")
    ST.bed(mix, T + SLIDE3, T + HIT3, "chase", 0.38)
    mix.add(T + SLIDE3, S.whistle_slide(400, 1300, HIT3 - SLIDE3, 0.1)); mix.add(T + SLIDE3 + 0.2, whoa(6), 0.7, mouth="papa")
    for k in range(int((HIT3 - SLIDE3) / 0.15)): mix.tone(T + SLIDE3 + 0.15 * k, 700 + 100 * (k % 3), 0.04, 0.05, "glock")
    S.hit(mix, T + HIT3, 0.6); bonk(mix, T + HIT3, 0.5)
    for k in range(16): mix.tone(T + POUR3 + 0.14 * k, 380 + 30 * (k % 4), 0.06, 0.09, "wood"); mix.pop(T + POUR3 + 0.14 * k + 0.05, 0.08)
    ST.bed(mix, T + POUR3 + 2.0, T + 22, "happy", 0.3, 116); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 19.4 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
JUG4, FALL4 = 1.4, 8.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + FALL4, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    k = 0
    while JUG4 + 0.6 * k < FALL4 - 0.4: mix.tone(T + JUG4 + 0.6 * k, NOTE[["C5", "E5", "G5"][k % 3]], 0.12, 0.08, "toy"); k += 1
    mix.add(T + FALL4 - 1.2, S.whistle_slide(1400, 500, 1.0, 0.1))
    for j in range(8): mix.pop(T + FALL4 + 0.12 * j, 0.25)
    mix.add(T + FALL4 + 0.4, whoa(2), 0.8, mouth="papa")
    ST.bed(mix, T + FALL4 + 1.2, T + 19, "happy", 0.3, 112); mix.add(T + 13.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(T + 16.6, 0.4)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("A LITTLE squeeze", 1.0, 3.0), ("HOLD & count to 5", 3.6, 5.0), ("Let it DRY", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); glow(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(5): mix.tone(T + 3.8 + 0.25 * k, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.12, 0.08, "glock")
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["fizz"] * 2 + ["all"] * 6, chords=("G", "C", "D", "G"))
    for k, ht in enumerate(GL_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A6", "B6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
CARTX = 1560
HOPIN_U, AWAY_U = 2.4, 4.6
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + AWAY_U, "happy", 0.32, 112); rattle(mix, T + 0.4, T + 1.6, 0.03); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.8, 0.2)
    mix.add(T + AWAY_U, S.whistle_slide(300, 900, 0.8, 0.1)); rattle(mix, T + AWAY_U, T + 9, 0.05)
    ST.bed(mix, T + AWAY_U + 0.4, T + 17, "chase", 0.34); glow(mix, T + 14.0, 0.2)
GATE_U, HOOKS_U, SOCK_U, BUB_U = 8.0, 17.0, 26.0, 32.0
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    rattle(mix, T, T + 47, 0.02)
    bu = GATE_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = HOOKS_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = SOCK_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1400, 1.0, 0.12)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = BUB_U + PAPA_LAG
    for k in range(8): mix.pop(T + su + 0.12 * k, 0.15)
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
    ST.bed(mix, T, T + GLOW_U, "sneaky", 0.3, 96)
    glow(mix, T + GLOW_U, 0.34); mix.riser(T + GLOW_U - 0.6, 0.6, 0.1)
    rattle(mix, T + GLOW_U + 0.6, T + STOP_U, 0.05); mix.thud(T + STOP_U, 0.3); mix.add(T + STOP_U, S.whoosh(0.4, 0.2, False, seed=7))
    ST.bed(mix, T + STOP_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); mix.pop(T + HOPF_U + 0.7, 0.5); chimes(mix, T + HOPF_U + 0.8, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
IN_U, LIT_U = 2.4, 3.6
@a
def A_final(mix, T):
    ST.bed(mix, T, T + LIT_U, "calm", 0.3, 100); buzz(mix, T + 1.0, 0.06, 1.2)
    glow(mix, T + LIT_U, 0.3); chimes(mix, T + LIT_U + 0.4, 0.14)
    ST.bed(mix, T + LIT_U + 0.6, T + 19, "happy", 0.34, 112)
    mix.add(T + 8.6, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(7): mix.pop(T + 2 * k + 0.5, 0.12)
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
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", ZS)
    return sc.actor("fizz", "fizz", x, feet, s, **k)
def room(sc, house=True, gum=None, hut=True, jar=True, flat=0.0, walls=True, roof=True, icing=True, glow=0.0, hx=GX):
    t = sc.t
    if gum is None: gum = 5 if sc.te < TL["song2"] else 10
    if sc.te < TL["count"] + 1.0: gum = 0
    if hut: sc.back.append(lambda img, d: hutch(d))
    sc.back.append(lambda img, d: table(d))
    if jar: sc.back.append(lambda img, d: candy_jar(d, 860, TTOP - 16))
    if house: sc.back.append(lambda img, d: ghouse(d, hx, TTOP - 14, 0.8, walls=walls, roof=roof, icing=icing, gum=gum, glow=glow, flat=flat))
def cast(sc, papa=True, kid=True, frog=True, star=True, fizz=True):
    t = sc.t; br = math.sin(t * 2.2)
    if fizz is True: fizz = sc.te >= TL["meet"] + REVEAL_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 920 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if fizz: fz_at(sc, ZX + 20 * math.sin(t * 1.1), FL - HOV + 14 * math.sin(t * 2.3), z=3, arm=30 + 8 * br)
def hand(px, feet=FL, s=PS): return px + 230 * s / 0.74, B.head_y(s, feet) + 250 * s / 0.74
V = {}
def v(f): V[f.__name__[2:]] = f; return f

@v
def V_open(sc):
    u, t = sc.u, sc.t; room(sc, walls=False); cast(sc, fizz=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.4 < u < 7.0: P.update(arm=150, arm_l=-40, laugh=True, look=(30, -40))
    if 7.0 < u < 9.4: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.6: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 520, "Gingerbread Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 7.2 < u < 8.0: sc.word("WALLS!", 1070, 440, 90, ORANGE, u - 7.2)
    if 7.9 < u < 8.7: sc.word("ICING!", 1250, 330, 90, BLUE, u - 7.9)
    if 8.6 < u < 9.4: sc.word("CANDY!", 860, 330, 90, RED, u - 8.6)

@v
def V_sub(sc): room(sc, walls=False); cast(sc, fizz=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: d.rectangle([cx - 36, cy - 30, cx + 36, cy + 30], fill=GB, outline=OUTL, width=4); d.rectangle([cx - 14, cy - 14, cx + 14, cy + 6], fill=(255, 230, 140), outline=OUTL, width=3)
        elif k == 1: piping_bag(d, cx - 20, cy - 10, 0.9)
        elif k == 2: d.polygon([(cx - 46, cy + 20), (cx, cy - 34), (cx + 46, cy + 20)], fill=GB2, outline=OUTL)
        elif k == 3: gumdrop(d, cx - 18, cy + 6, 20, RED); gumdrop(d, cx + 20, cy + 10, 18, GREEN)
        else: ghouse(d, cx, cy + 44, 0.2, gum=6)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["WALLS", "ICING", "ROOF", "CANDY", "HOUSE!"][k], 32, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; room(sc, walls=False); cast(sc, fizz=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1290, 300, 940, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(arm=150, arm_l=-40)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1290, 560), "= GINGERBREAD HOUSE!", 72, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc, fizz=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(-30, -30))
    if u < REVEAL_U:
        lx, ly = 340 + 120 * math.sin(u * 3), 320 + 60 * math.sin(u * 4.3)
        sc.back.append(lambda img, d: firefly_dot(d, lx, ly, t, 0, 16))
        if u > 0.4: sc.word("A LIGHT!", 340, 560, 90, LIME, u - 0.4)
        Kd.update(arm=150, arm_l=-40, look=(-40, -40))
    else:
        q = u - REVEAL_U
        if q < 1.4:
            k = clamp(q / 1.2); fx, fy = arc((340, 620), (ZX, FL - HOV), k, 260)
            fz_at(sc, fx, fy, glow=1.0, arm=170, arm_l=-170, z=5, s=ZS * (0.4 + 0.6 * k), mirror=k < 0.5)
            sc.over.append(lambda img, d: [B.star(d, fx + 200 * math.cos(j * 1.25 + q * 4), fy - 260 + 150 * math.sin(j * 1.25 + q * 4), 24, RC[j % 6]) for j in range(6)])
            sc.word("GLOW TIME!", 1150, 220, 130, LIME, q)
        else:
            fz_at(sc, ZX, FL - HOV + 12 * math.sin(t * 2.3), laugh=6.0 < u < 8.6 or u > 13.6, arm=160 if u < 8.6 else 95, arm_l=-60, glow=0.6, z=6, look=(-30, 0))
            if 5.0 < u < 8.6: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
            if 8.8 < u < 11.2: sc.over.append(lambda img, d: [d.ellipse([ZX - 120 + 60 * j - 8, 420 + 30 * math.sin(t * 3 + j) - 8, ZX - 120 + 60 * j + 8, 420 + 30 * math.sin(t * 3 + j) + 8], fill=(255, 255, 255), outline=(200, 210, 240)) for j in range(5)])
            if 11.4 < u < 13.6: P.update(arm=150, arm_l=-150, laugh=True)
            for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -20))

@v
def V_song1(sc):
    t = sc.t; room(sc, gum=0); cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 260), ("papa", 580)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["fizz"]; C.update(x=ZX + 60 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - HOV - abs(math.sin(ph * math.pi + 1)) * 60, glow=0.5 + 0.5 * abs(sw))
    sc.A["frog"].update(x=420, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(glow=1.0)
    if li in (2, 3): sc.over.append(lambda img, d: piping_bag(d, *hand(sc.A["papa"]["x"]), 0.3 + 0.2 * sw))

@v
def V_count(sc):
    u, t = sc.u, sc.t; n = sum(1 for st in COUNT_C if u >= st + 0.3)
    room(sc, gum=n); cast(sc); C = sc.A["fizz"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -20))
    for k, st in enumerate(COUNT_C):
        if st - 0.6 < u < st + 0.3:
            q = clamp((u - st + 0.6) / 0.6); gx_, gy_ = GX + GUMPOS[k][0] * 0.8, TTOP - 14 - 18 * 0.8 + GUMPOS[k][1] * 0.8
            sx_, sy_ = arc((ZX - 60, 560), (gx_, gy_), q, 160)
            sc.over.append(lambda img, d, sx_=sx_, sy_=sy_, k=k: gumdrop(d, sx_, sy_, 14, GUMC[k]))
        if st < u < st + 1.4: sc.word(str(k + 1), GX + GUMPOS[k][0] * 0.8, 180, 110, RED, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=170, arm_l=-40, feet=hop(u - st, 6, 30))
    if 1.0 < u < 8.0: C.update(arm=170, arm_l=-40, glow=0.8)
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: gumdrop(d, x, 106, 22, GUMC[k])
        if u > 8.6: B.big_text(d, (W / 2, 560), "5 gumdrops!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, glow=1.0 if 9.4 < u < 10.4 else 0.5)

# ---------------- TRY 1: the piping bag -> SPLURT -> ICING PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]; F = sc.A["frog"]
    badge_ui(sc, 1, "THE ICING!", BLUE, None if u < 19.0 else False)
    px = 700
    P.update(x=px)
    if u < SPL1:
        sq = 0.0
        if SQ1 < u < SQ1 + 1.6: sq = 0.4 * abs(math.sin((u - SQ1) * 6))
        if u > BIG1: sq = clamp((u - BIG1) / (SPL1 - BIG1)); sc.shake = 2 * sq
        P.update(arm=80, arm_l=-30, look=(40, 10), brows=1 if u > BIG1 else 0, mouth=0.8 if u > BIG1 else None, laugh=u < BIG1)
        if P.get("mouth") is None: P.pop("mouth", None)
        hx, hy = hand(px)
        sc.over.append(lambda img, d: piping_bag(d, hx, hy, 0.5, sq))
        if SQ1 < u < SQ1 + 1.6: sc.over.append(lambda img, d: [d.ellipse([hx + 100 + 14 * j - 8, hy + 80 + 6 * j - 8, hx + 100 + 14 * j + 8, hy + 80 + 6 * j + 8], fill=ICE, outline=(210, 210, 225)) for j in range(int((u - SQ1) * 3))])
        if u > BIG1: sc.word("SQUEEEEZE!", 900, 300, 120, RED, u - BIG1)
        if 2.6 < u < 5.0: Kd.update(arm=150, arm_l=-40)
    else:
        r = u - SPL1
        P.update(arm=95 + 20 * math.sin(r * 4), arm_l=-95, brows=1 if r < 3 else 0, mouth=0.9 if r < 1.6 else None, laugh=r > 6.0 and not (7.0 < r < 10.0), tilt=6 * math.sin(r * 2), blink=r < 0.6)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.icing = clamp(r / 0.4)
        if r < 0.5: sc.over.append(lambda img, d: [d.ellipse([px + 200 - 260 * r * 2 + 40 * j - 20, B.head_y(PS, FL) - 60 + 30 * j - 20, px + 200 - 260 * r * 2 + 40 * j + 20, B.head_y(PS, FL) - 60 + 30 * j + 20], fill=ICE, outline=(210, 210, 225), width=3) for j in range(4)])
        hx, hy = hand(px)
        if r < 3.0: sc.over.append(lambda img, d: piping_bag(d, hx, hy, 0.5, 1.0, burst=True))
        if r < 1.0: sc.word("SPLURT!", 1050, 430, 150, BLUE, r); sc.shake = 6 * (1 - r)
        if 2.8 < r < 5.8: sc.word("ICING PAPA!", 1100, 250, 130, BLUE, r - 2.8)
        if r > 1.6: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.0: C.update(laugh=True)
        # Froggy hops on Papa's head and licks the icing
        if 6.4 < r < 12.4:
            q = r - 6.4
            if q < 0.7: fx, fy = arc((FX, FL + 5), (px, B.head_y(PS, FL) - 210), q / 0.7, 260); F.update(x=fx, feet=fy, z=7, noshadow=True)
            else: F.update(x=px + 6 * math.sin(t * 6), feet=B.head_y(PS, FL) - 210 - 12 * abs(math.sin(t * 5)), z=7, noshadow=True, laugh=True)
            if 6.8 < r < 8.6: sc.word("LICK! LICK!", px + 300, 330, 90, GREEN, r - 6.8)
        elif r >= 12.4:
            q = r - 12.4; fx, fy = arc((px, B.head_y(PS, FL) - 210), (FX, FL + 5), clamp(q / 0.7), 200); F.update(x=fx, feet=fy, noshadow=q < 0.7)

# ---------------- TRY 2: wobbly walls -> FLOP -> ROOF PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; P = sc.A
    wob = 0.0
    if WOB2 < u < FLOP2: wob = 9 * math.sin((u - WOB2) * 7) * (0.4 + 0.6 * (u - WOB2) / (FLOP2 - WOB2))
    flat = 1.0 if u >= FLOP2 else 0.0
    room(sc, roof=False, flat=flat)
    sc.back[-1] = (lambda img, d: ghouse(d, GX, TTOP - 14, 0.8, roof=False, gum=0, flat=flat, tilt=wob))
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    badge_ui(sc, 2, "THE WALLS!", ORANGE, None if u < 19.0 else False)
    px = 840
    if u < 1.2: P.update(x=PX + (px - PX) * ease(u / 1.2), run=0.6, laugh=True)
    elif u < ROOF2:
        P.update(x=px, arm=150, arm_l=-40, look=(40, -20), brows=1 if u > WOB2 else 0, laugh=u < WOB2)
        if WOB2 < u < FLOP2: P.update(arm=110 + 20 * math.sin(u * 7), arm_l=-60, mouth=0.7, tilt=wob * 0.5)
        if u < FLOP2:
            hx, hy = hand(px)
            sc.over.append(lambda img, d: roof_piece(d, hx + 80, hy - 120, -0.3 + wob * 0.02))
        else:
            q = u - FLOP2; k = clamp(q / (ROOF2 - FLOP2)); rx, ry = arc((hand(px)[0] + 80, hand(px)[1] - 120), (px, B.head_y(PS, FL) - 200), k, 220)
            sc.over.append(lambda img, d: roof_piece(d, rx, ry, -0.3 + 3.0 * k))
            sc.word("FLOP!", GX, 420, 140, ORANGE, q); sc.shake = 4
            P.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
        if WOB2 < u < FLOP2: sc.word("WIBBLE WOBBLE!", GX, 220, 100, PURP, u - WOB2)
        if 3.2 < u < 6.0: Kd.update(arm=150, arm_l=-40, brows=1)
    else:
        r = u - ROOF2
        P.update(x=px + 20 * math.sin(r * 1.5), arm=95 + 30 * math.sin(r * 5) if r < 5 else 150, arm_l=-95 if r < 5 else -150, brows=1 if r < 2.4 else 0, laugh=r > 5.4, mouth=0.9 if r < 1.0 else None, tilt=5 * math.sin(r * 2))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.roofhat = True
        if r < 1.0: sc.word("BONK!", px, 200, 140, RED, r); sc.shake = 6 * (1 - r)
        if 1.8 < r < 4.8: sc.word("ROOF PAPA!", 1150, 250, 130, ORANGE, r - 1.8)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 1.8: C.update(laugh=True)
def roof_piece(d, x, y, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    pl = [R(-130, -20), R(130, -20), R(130, 20), R(-130, 20)]
    d.polygon(pl, fill=GB2, outline=OUTL); d.line(pl + pl[:1], fill=OUTL, width=6)
    for k in range(6): px_, py_ = R(-110 + 44 * k, -20); d.ellipse([px_ - 10, py_ - 10, px_ + 10, py_ + 10], fill=ICE, outline=(220, 220, 230))

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["fizz"]
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "SQUEEZE!", 160, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "STICK!", 170, ORANGE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "YUM!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, VIO, y=300))
    for nm in ("kid", "papa", "fizz"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: op = (u * 3) % 1 < 0.5; a_.update(arm=110 if op else 60, arm_l=-110 if op else -60)
        if 5.4 < u < 8.4: a_.update(arm=170, arm_l=-30, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=95, arm_l=-95, laugh=True)
    if 9.4 < u < 13.4: sc.over.append(lambda img, d: [heart(d, 300 + 400 * k, 420 - 30 * ((u * 1.5 + k) % 2), 30) for k in range(4)])

# ---------------- which cookie tin is Froggy in? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; room(sc, jar=False); cast(sc); F = sc.A["frog"]; C = sc.A["fizz"]
    sc.A["papa"].update(x=460, look=(40, -20)); C.update(x=1750, look=(-30, 10)); sc.A["kid"].update(x=200, look=(40, -20))
    sc.A["star"].update(x=640, feet=260)
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def tins(img, d):
        for i, x in enumerate(TINX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL + 10 - (12 * abs(math.sin(t * 20)) if (wig and i == 2) else 0)
            tin(d, xx, yy, 1.0, [BLUE, RED, GREEN][i], lift if i == 1 else 0.0)
    sc.over.append(tins)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (TINX[1], FL - 40), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=TINX[1], feet=FL - 40 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)) if u < 12.2 else FL - 100, z=9, noshadow=True)
        sc.word("SURPRISE!", TINX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, TINX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1170, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which tin is Froggy?", 100, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, TINX[i], 700, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", TINX[2], 620, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the candy jar -> candy skating -> BONK -> MARSHMALLOW PAPA (hook) ----------------
CANDY = [(random.Random(k).uniform(-260, 260), random.Random(k + 50).uniform(0, 70), RC[k % 6]) for k in range(16)]
@v
def V_try3(sc):
    u, t = sc.u, sc.t
    tip = 0.0 if u < TIP3 else -min(1.5, (u - TIP3) * 4)
    room(sc, jar=False, hut=False); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    badge_ui(sc, 3, "MORE CANDY!", RED, None if u < 20.0 else False)
    C.update(x=420, feet=FL - HOV - 200, look=(40, -10)); Kd.update(x=200)
    wob = 14 * math.sin((u - HIT3) * 20) * max(0.0, 1 - (u - HIT3) / 1.0) if u > HIT3 else 0.0
    sc.back.insert(0, lambda img, d: hutch(d, 0.0, t, wob))
    sc.back.append(lambda img, d: candy_jar(d, 860, TTOP - 16, tip, 1.0 if u < TIP3 + 0.4 else 0.0))
    if u > TIP3 + 0.3:
        def candies(img, d):
            for k, (dx, dy, col) in enumerate(CANDY):
                q = clamp((u - TIP3 - 0.3) / 1.0)
                x = 820 + dx * q - 60 * q; y = TTOP - 40 + (FL + 10 - dy * 0.4 - TTOP + 40) * min(1.0, q * 1.6)
                candy_ball(d, x, y, 15, col, u * 6 + k)
        sc.under.append(candies)
    if TIP3 < u < TIP3 + 1.2: sc.word("TIP!", 860, 420, 110, ORANGE, u - TIP3)
    if TIP3 + 0.4 < u < SLIDE3 + 0.6: sc.word("ROLL, ROLL!", 900, 300, 100, PINK, u - TIP3 - 0.4)
    if u < 1.0: P.update(x=PX, laugh=True, arm=150, arm_l=-40)
    elif u < SLIDE3:
        P.update(x=PX + 100 * clamp((u - 1.0) / 1.0), arm=170 if u < TIP3 else 95, arm_l=-60, laugh=u < TIP3, brows=1 if u > TIP3 else 0, mouth=0.8 if u > TIP3 + 0.6 else None, look=(30, 10))
        if P.get("mouth") is None: P.pop("mouth", None)
        if u > SLIDE3 - 0.8: P.update(tilt=-15 * math.sin((u - SLIDE3 + 0.8) * 18), arm=170, arm_l=-170)
        if 2.8 < u < 4.4: Kd.update(arm=150, arm_l=-40, brows=1, mouth=0.8)
    elif u < HIT3:
        q = (u - SLIDE3) / (HIT3 - SLIDE3); x = PX + 100 + (HX0 - 60 - PX - 100) * q
        P.update(x=x, rot=-70, cy=FL - 140, arm=170, arm_l=-170, mouth=1.0, noshadow=True)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 260, FL - 160, 1, 3, 140))
        sc.word("WHEEEE!", 1100, 300, 130, PURP, u - SLIDE3)
        for k in range(3): sc.under.append(lambda img, d, k=k: candy_ball(d, x - 60 + 60 * k, FL + 6, 15, RC[k], u * 20))
        Kd.update(arm=170, arm_l=-60, mouth=0.8, brows=1)
    else:
        r = u - HIT3; x = HX0 - 150
        n = clamp((u - POUR3) / 2.2)
        P.update(x=x, feet=FL, arm=170, arm_l=-170, mouth=0.9 if r < 1.6 else None, laugh=r > 4.2, brows=1 if r < 2.0 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.marsh = n
        if r < 1.0: sc.word("BONK!", HX0 + 100, 400, 150, RED, r); sc.shake = 8 * (1 - r)
        if POUR3 < u < POUR3 + 2.4:
            q = u - POUR3
            sc.over.append(lambda img, d: [marsh(d, HX0 + 80 + 60 * math.sin(j * 1.7) - 140 * clamp(q * 1.5 - j * 0.1), 200 + ((q * 700 + j * 80) % 700), 24) for j in range(10)])
            sc.word("PLOP! PLOP! PLOP!", 1300, 160, 90, PINK, q)
        if 2.8 < r < 6.4 and not sc.hook: sc.word("MARSHMALLOW PAPA!", 960, 250, 110, PINK, r - 2.8)
        if sc.hook and r > 2.2: sc.word("MARSHMALLOW PAPA!", 960, 250, 110, PINK, r - 2.2)
        if r > 1.6: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.0: C.update(laugh=True)
        if r > 6.0: sc.A["frog"].update(x=x + 140, feet=FL - 230 - 20 * abs(math.sin(t * 4)), z=8, noshadow=True)
    for nm in ("kid",): pass

@v
def V_bonk(sc):
    room(sc); cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: juggling gumdrops -> GUMDROP PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["fizz"]
    badge_ui(sc, 4, "JUGGLE!", GREEN, None if u < 17.0 else False)
    px = 760; P.update(x=px)
    hx = px; hy0 = B.head_y(PS, FL) + 160
    if u < FALL4:
        n = 3 if u < 6.4 else 3 + min(5, int((u - 6.4) * 4))
        hgt = 260 + 60 * clamp((u - 5.0) / 3.0) * 4
        def jug(img, d):
            for k in range(n):
                ph = (u * 1.3 + k / n) % 1.0
                x = hx - 160 + 320 * ph if int(u * 1.3 + k / n) % 2 == 0 else hx + 160 - 320 * ph
                y = hy0 - hgt * 4 * ph * (1 - ph)
                gumdrop(d, x, y, 22, GUMC[k])
        if u > JUG4: sc.over.append(jug)
        P.update(arm=120 + 40 * math.sin(u * 8), arm_l=-120 - 40 * math.sin(u * 8 + 1), look=(0, -40), laugh=u < 6.4, mouth=0.7 if u > 6.4 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 3.4 < u < 6.0: Kd.update(arm=170, arm_l=-170, laugh=True); sc.word("WOW!", 300, 420, 100, ORANGE, u - 3.4)
        if 6.4 < u < 7.4: sc.word("ONE MORE!", px, 200, 100, BLUE, u - 6.4)
        if u > 6.4: C.update(arm=170, arm_l=-60)
        if u > 7.0: sc.word("HIGHER! HIGHER!", 1250, 300, 90, PURP, u - 7.0)
    else:
        r = u - FALL4
        n = min(8, int(r * 8) + 1)
        P.update(arm=95, arm_l=-95, brows=1 if r < 3 else 0, mouth=0.8 if r < 1.4 else None, laugh=r > 5.0, tilt=5 * math.sin(r * 2), blink=r < 0.5)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.gum = n
        if r < 1.0: sc.word("PLINK! PLONK!", px, 200, 110, ORANGE, r); sc.shake = 3
        if 2.8 < r < 5.8: sc.word("GUMDROP PAPA!", 1150, 250, 120, GREEN, r - 2.8)
        if r > 1.4: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.8: C.update(laugh=True)
        if 6.4 < r < 9.4:
            q = r - 6.4; fx, fy = arc((FX, FL + 5), (px + 60, B.head_y(PS, FL) - 30), clamp(q / 0.7), 260)
            sc.A["frog"].update(x=fx, feet=fy, z=8, noshadow=True, laugh=q > 0.7)
            if q > 0.7: sc.gum = 7; sc.word("CHOMP!", px + 300, 400, 100, GREEN, q - 0.7)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10)
    sc.A["fizz"].update(look=(-10, 20), brows=2, glow=0.1)
    sc.A["kid"].update(brows=2, look=(20, 10), x=330, arm=120, arm_l=-30); sc.A["frog"].update(x=160)
    sc.over.append(lambda img, d: [gumdrop(d, 700 + 70 * j, FL + 10, 18, GUMC[j]) for j in range(4)])

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; room(sc); cast(sc); C = sc.A["fizz"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(arm=150, arm_l=-40, look=(-10, 10), glow=0.6); P.update(look=(30, 10))
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 38, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6:
        sc.word("A LITTLE!", 1200, 420, 90, BLUE, u - 1.0); hx, hy = hand(P["x"]); P.update(arm=80, arm_l=-30)
        sc.over.append(lambda img, d: piping_bag(d, hx, hy, 0.5, 0.3 * abs(math.sin(u * 6))))
    elif 3.6 <= u < 5.4: sc.word(str(1 + min(4, int((u - 3.6) * 2.8))), 1200, 420, 120, PURP, (u - 3.6) % 0.36)
    elif 5.4 <= u < 7.4: sc.word("DRY...", 1200, 420, 100, TEAL, u - 5.4)
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170, glow=1.0)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - HOV - 40 * abs(math.sin(u * 5)), glow=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; n = sum(1 for x in GL_T if t >= x)
    room(sc, gum=n); cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t)
    for nm, x in (("kid", 240), ("papa", 560)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["fizz"].update(laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - HOV - abs(math.sin(ph * math.pi + 1)) * 40, glow=0.6 + 0.4 * abs(math.sin(ph * math.pi / 2)))
    sc.A["frog"].update(x=400, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9:
            sc.word(str(k + 1), GX + GUMPOS[k][0] * 0.8, 160, 90, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 40, x + 34, 108], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: gumdrop(d, x, 82, 18, GUMC[k])
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: the house goes on the tea cart, Froggy hops on, it rolls away ----------------
def cart_x(u):
    if u < AWAY_U: return CARTX
    q = u - AWAY_U; return CARTX + 120 * q + 30 * q * q
@v
def V_twist(sc):
    u, t = sc.u, sc.t
    on_cart = u > 1.4
    room(sc, house=not on_cart); cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["fizz"]
    C.update(x=1250, feet=FL - HOV - 260)
    x = cart_x(u); roll = (x - CARTX) / 26
    if u < 1.4:
        q = clamp((u - 0.2) / 1.2); hx_, hy_ = arc((GX, TTOP - 14), (CARTX, FL - 218), q, 120)
        sc.mid.append(lambda img, d: tea_cart(d, CARTX, FL, 0, house=False))
        sc.mid.append(lambda img, d: ghouse(d, hx_, hy_, 0.8 - 0.25 * q))
        P.update(x=900 + 300 * q, arm=150, arm_l=-150, look=(40, 0), run=0.5)
    else:
        if x < W + 400: sc.mid.append(lambda img, d: tea_cart(d, x, FL + (4 * math.sin(u * 20) if u > AWAY_U else 0), roll))
        P.update(x=1200)
    if u < HOPIN_U: pass
    elif u < HOPIN_U + 0.8:
        fx, fy = arc((FX, FL + 5), (CARTX, cart_top(CARTX, FL) + 20), (u - HOPIN_U) / 0.8, 400); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif x < W + 200: F.update(x=x, feet=cart_top(x, FL) + 20 + 4 * math.sin(t * 4), z=6, noshadow=True, s=0.42)
    else: F.update(nodraw=True)
    if HOPIN_U + 0.8 < u < HOPIN_U + 2.0: sc.word("PLOP!", CARTX, 330, 110, GREEN, u - HOPIN_U - 0.8)
    if AWAY_U < u < AWAY_U + 1.6: sc.word("ROLL, ROLL!", 1300, 300, 110, RED, u - AWAY_U)
    if u > AWAY_U and x < W + 200: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 260, FL - 120, 1, 2, 100))
    if u > 5.6: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10))
    if 11.6 < u < 14.0: C.update(laugh=True)
    if 13.8 < u < 14.8: C.update(glow=1.0, mouth=0.8)
    if u > 14.0:
        P.update(x=1200 + 900 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1800 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=920 + 1100 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1250 + 800 * ease(clamp((u - 14.6) / 1.4)))

# ---------------- chase through the house ----------------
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
def cart_ahead(sc, x, u, t):
    sc.over.append(lambda img, d: tea_cart(d, x, FL + 4 * math.sin(u * 20), u * 8))
    sc.actor("frog", "frog", x, cart_top(x, FL) + 20 + 6 * math.sin(t * 6), 0.42, z=0, noshadow=True)
def baby_gate(d, x):
    d.rectangle([x - 200, FL - 220, x + 200, FL - 200], fill=(250, 250, 250), outline=OUTL, width=4); d.rectangle([x - 200, FL - 20, x + 200, FL], fill=(250, 250, 250), outline=OUTL, width=4)
    for k in range(11): px = x - 190 + 38 * k; d.rectangle([px - 6, FL - 210, px + 6, FL - 10], fill=(250, 250, 250), outline=OUTL, width=3)
def coat_hooks(d, x):
    d.rectangle([x - 320, 380, x + 320, 410], fill=(160, 100, 60), outline=OUTL, width=5)
    for k, col in enumerate([RED, BLUE, YEL, GREEN]):
        hx = x - 240 + 160 * k; d.ellipse([hx - 10, 400, hx + 10, 420], fill=OUTL)
        d.polygon([(hx - 70, 420), (hx + 70, 420), (hx + 90, 720), (hx - 90, 720)], fill=col, outline=OUTL)
        for j in range(3): d.line([(hx - 80 + 10 * j, 700), (hx + 80 - 10 * j, 700)], fill=(255, 255, 255), width=4) if j == 0 else None
def shiny(d, x):
    d.ellipse([x - 340, FL - 16, x + 340, FL + 40], fill=(255, 250, 220), outline=(230, 220, 170), width=3)
    for k in range(4): B.star(d, x - 240 + 160 * k, FL + 10, 14, (255, 255, 255))
def bubbles(d, x, t):
    for k in range(14):
        bx = x - 260 + 40 * k + 20 * math.sin(t * 2 + k); by = FL - 60 - 50 * ((k * 37) % 7) - 20 * math.sin(t * 3 + k); r = 26 + 10 * ((k * 13) % 3)
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(225, 240, 255), outline=(150, 190, 235), width=4)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    dark = clamp((u - 40.0) / 7.0) * 0.35
    if dark > 0: sc.night = dark
    cart_ahead(sc, chase_hx(u), u, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(GATE_U); bu = GATE_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: baby_gate(d, xb))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 320 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, VIO, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(HOOKS_U); gu = HOOKS_U + PAPA_LAG
    if -800 < xg < W + 800: sc.mid.append(lambda img, d: coat_hooks(d, xg))
    if gu - 0.5 < u < gu + 0.6: P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SOCK_U); tu = SOCK_U + PAPA_LAG
    if -700 < xw < W + 700: sc.under.append(lambda img, d: shiny(d, xw))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-25, arm=170, arm_l=-170, mouth=0.9, feet=FL - 10, run=0.0)
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 330, 380, 120, ORANGE, u - tu + 0.2)
    xs = at(BUB_U); su = BUB_U + PAPA_LAG
    if -500 < xs < W + 500: sc.mid.append(lambda img, d: bubbles(d, xs + 60, t))
    if su < u < su + 1.2: P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("POP! POP!", PXC + 200, 260, 110, BLUE, u - su)
    if u > su + 0.3: sc.bub = True
    cxx = PXC + 330 + 20 * math.sin(u * 2); ckw = dict(z=3, glow=0.6, mirror=True)
    if 39.4 < u < 41.0: ckw.update(glow=1.0, z=7); sc.word("ZIP, ZAP!", 1250, 250, 100, LIME, u - 39.4)
    fz_at(sc, cxx, FL - HOV - abs(math.sin(u * 9)) * 20, **ckw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CART!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    cart_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.bub = True
    fz_at(sc, PXC + 330, FL - HOV, z=3, glow=0.6, mirror=True)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: piping_bag(d, cx - 20 * s, cy - 10 * s, 0.9)
        elif i == 1:
            d.polygon([(cx, cy - 50 * s), (cx + 34 * s, cy + 10 * s), (cx, cy + 40 * s), (cx - 34 * s, cy + 10 * s)], fill=(120, 180, 250), outline=OUTL)
        else:
            for k in range(3): d.ellipse([cx - 50 * s + 34 * k * s, cy - 24 * s - 10 * k * s, cx - 10 * s + 34 * k * s, cy + 16 * s - 10 * k * s], fill=(80, 180, 90), outline=OUTL, width=3)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What holds the walls together?", 80, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Icing"), ("B", "Water"), ("C", "Leaves")], u - 1.0, 0 if u > 11.0 else None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "ICING! Sweet and sticky!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

def closet_bg():
    img = Image.new("RGB", (W, H), (110, 90, 140)); d = ImageDraw.Draw(img)
    for x in range(0, W, 80): d.rectangle([x, 0, x + 40, 830], fill=(100, 82, 130))
    d.rectangle([0, 830, W, H], fill=(150, 110, 80)); d.line([(0, 830), (W, 830)], fill=OUTL, width=4)
    d.rectangle([200, 240, 1700, 262], fill=(170, 120, 80), outline=OUTL, width=4)
    for k in range(9): d.rectangle([260 + 160 * k, 280, 360 + 160 * k, 640], fill=RC[k % 6], outline=OUTL, width=4); d.ellipse([300 + 160 * k, 250, 320 + 160 * k, 290], outline=OUTL, width=4)
    for k in range(4): d.rounded_rectangle([1400 + 70 * (k % 2), 730 - 100 * k, 1720 + 70 * (k % 2), 830 - 100 * k], radius=40, fill=[(250, 200, 210), (200, 220, 250), (250, 240, 190), (210, 240, 210)][k], outline=OUTL, width=5)
    return img
CLOSET = closet_bg()
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "closet"
    g = clamp((u - GLOW_U) / 0.6) if u > GLOW_U else 0.0
    sc.night = 0.62 * (1 - g) + 0.12 * g
    x = 1300 + (10 * math.sin(u * 20) * (1 - (u - GLOW_U) / (STOP_U - GLOW_U)) if GLOW_U < u < STOP_U else 0)
    sc.mid.append(lambda img, d: tea_cart(d, x, FL, (x - 1300) / 30))
    if u < HOPF_U: sc.actor("frog", "frog", x, cart_top(x, FL) + 20 + 4 * math.sin(t * 4), 0.42, z=0, noshadow=True)
    else:
        q = u - HOPF_U; fx, fy = arc((x, cart_top(x, FL) + 20), (760, B.head_y(PS, FL) - 150), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else B.head_y(PS, FL) - 150 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 760, 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("GOT YOU!", 760, 220, 120, GREEN, q - 0.7)
    fz_at(sc, 1050, FL - HOV - 60 * g, glow=0.2 + 0.8 * g if u < 13.0 else 0.6, arm=170 if g > 0 and u < 10.0 else 95, arm_l=-170 if g > 0 and u < 10.0 else -60, mouth=0.9 if 3.0 < u < 4.2 else None, laugh=u > STOP_U + 0.4, z=9)
    if sc.A["fizz"].get("mouth") is None: sc.A["fizz"].pop("mouth", None)
    sc.light = (1050, FL - HOV - 60 * g - 70, g)
    if GLOW_U < u < GLOW_U + 1.6: sc.word("GLOW TIME!", 1050, 250, 130, LIME, u - GLOW_U)
    if u < GLOW_U: sc.word("SO DARK...", 960, 300, 100, (200, 200, 255), u - 0.4)
    if STOP_U < u < STOP_U + 1.2: sc.word("THERE!", 1300, 420, 110, ORANGE, u - STOP_U)
    sc.actor("papa", "papa", 760, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -10), brows=1 if u < GLOW_U else 0)
    sc.actor("kid", "kid", 420, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.bub = u < 11.0
    sc.actor("star", "star", 300 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 900 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

@v
def V_final(sc):
    u, t = sc.u, sc.t
    g = clamp((u - LIT_U) / 0.5) if u > LIT_U else 0.0
    room(sc, glow=g); cast(sc, fizz=u < IN_U); P = sc.A["papa"]; Kd = sc.A["kid"]
    sc.dim = 0.35 * (1 - clamp((u - 12.0) / 1.0))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10))
    if u < IN_U:
        q = clamp((u - 0.6) / 1.6); fx, fy = arc((ZX, FL - HOV), (GX, TTOP - 100), q, 200)
        sc.A["fizz"].update(x=fx, feet=fy, s=ZS * (1 - 0.7 * q), glow=1.0, mirror=True)
    if LIT_U < u < LIT_U + 1.4: sc.over.append(lambda img, d: [B.star(d, GX + 260 * math.cos(j * 1.05 + u * 2), TTOP - 180 + 160 * math.sin(j * 1.05 + u * 2), 22, RC[j % 6]) for j in range(6)])
    if LIT_U < u < LIT_U + 2.6: sc.word("WOW!", GX, 180, 140, ORANGE, u - LIT_U)
    if u > 5.0: P.update(arm=150, arm_l=-150, laugh=True); Kd.update(arm=170, arm_l=-170, laugh=True)
    if u > 12.6:
        fz_at(sc, GX + 200 * ease(clamp((u - 12.6) / 0.8)) + 120 * clamp((u - 12.6) / 0.8), TTOP - 100 - 80 * clamp((u - 12.6) / 0.8), glow=0.8, laugh=True, arm=170, arm_l=-170, z=6)
    if u > 16.0: sc.word("PARTY TIME!", 960, 250, 130, PINK, u - 16.0)

def dance_floor(sc, t):
    sc.over.append(lambda img, d: [gumdrop(d, W / 2 + 760 * math.cos(t * 0.7 + k * 0.63), 380 + 200 * math.sin(t * 1.1 + k * 0.63), 18, GUMC[k]) for k in range(10)])
@v
def V_dance(sc):
    u, t = sc.u, sc.t; room(sc, glow=0.6); cast(sc)
    for i, (nm, x) in enumerate((("kid", 300), ("papa", 620), ("fizz", 1550))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        if nm != "fizz": sc.A[nm].update(feet=FL - (24 if st % 2 else 0))
    sc.A["fizz"].update(glow=[0.2, 0.6, 1.0, 0.6][int(u * 2) % 4])
    sc.A["frog"].update(x=440, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    dance_floor(sc, t)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "GUMDROP WIGGLE DANCE!", u + 0.4, PINK, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 960, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; room(sc, glow=0.6); cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 620)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["fizz"].update(x=1550 + 60 * math.sin(ph * math.pi / 8), feet=FL - HOV - abs(math.sin(ph * math.pi / 2)) * 60, arm=150 + 25 * sw, arm_l=-150, laugh=True, glow=0.5 + 0.5 * abs(sw))
    sc.A["frog"].update(x=440, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=300)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    dance_floor(sc, t)
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "GINGERBREAD PARTY!", u + 0.4, ORANGE, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; room(sc, glow=0.6); cast(sc)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["fizz"].update(arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, glow=0.7)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Fizz will be back! GLOW TIME!", 66, LIME, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["fizz"].update(glow=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "room"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0; sc.dim = 0.0
    sc.icing = 0.0; sc.roofhat = False; sc.marsh = 0.0; sc.gum = 0; sc.bub = False; sc.night = 0.0; sc.light = None
    V[beat](sc)
    img = ROOM.copy() if sc.bg == "room" else (CLOSET.copy() if sc.bg == "closet" else CK.strip_bg(sc.scroll))
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    shc = (150, 105, 70)
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] not in ("custom", "fizz"):
            ST.shadow(d, a, FL + 4, shc)
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.icing > 0: icing_on(d, a, t, sc.icing)
            if sc.roofhat: roof_hat(d, a, t)
            if sc.marsh > 0: marsh_pile(d, a, t, sc.marsh)
            if sc.gum > 0: gum_face(d, a, t, sc.gum)
            if sc.bub: bubble_hat(d, a, t)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if sc.dim > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (20, 20, 50)), sc.dim); d = ImageDraw.Draw(img)
        ghouse(d, GX, TTOP - 14, 0.8, gum=10, glow=clamp((sc.u - LIT_U) / 0.5) if sc.u > LIT_U else 0.0)
    if sc.night > 0:
        img = night_veil(img, sc.night, sc.light); d = ImageDraw.Draw(img)
        if sc.light is not None and sc.light[2] > 0:
            fa = sc.A.get("fizz")
            if fa is not None: img = ST.draw_actor(img, fa, t, MOUTH); d = ImageDraw.Draw(img)
    if sc.flash > 0: img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 230)), clamp(sc.flash)); d = ImageDraw.Draw(img)
    if sc.veil > 0: img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), clamp(sc.veil)); d = ImageDraw.Draw(img)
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
                if who == "papa" and (sc.icing > 0 or sc.roofhat or sc.bub): hy -= 180
                if who == "papa" and sc.marsh > 0: hy -= 60
                if who == "papa" and abs(a_.get("rot", 0.0)) > 40: hy = 300
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1250, 560
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.3, 1.4, 0.8, (1.0,), 34)
        img = ST.hook_ui(img, t, "MARSHMALLOW PAPA!", PINK, rw_txt="Earlier that evening...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _room_bg(cx, cy, blur=3):
    img = ROOM.copy(); d = ImageDraw.Draw(img); table(d); hutch(d); img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 230, 200), (255, 200, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=120)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """MARSHMALLOW PAPA?! - Papa buried in a mountain of marshmallows, marshmallows raining, Fizz + gingerbread house."""
    img = _room_bg(980, 560); d = ImageDraw.Draw(img)
    ghouse(d, 1640, 1000, 0.75, gum=10, glow=0.6)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 960, 1230, 14); d = ImageDraw.Draw(img)
    marsh_pile(d, dict(x=960, feet=1230, s=0.95), 0.3, 1.0)
    for j in range(12): marsh(d, 560 + 80 * j, 140 + 230 * ((j * 7) % 4), 30)
    S.fizz_sticker(img, 0.46, 1380, 620, 12, t=0.3, laugh=True, arm=170, arm_l=-170, glow=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    fr = B.frog_img(0.5); img.paste(fr, (1180, 760), fr)
    S.thumb_words(d, ["MARSHMALLOW", "PAPA?!"], 420, 30, [100, 170], [PINK, ORANGE])
    B.bubble(d, 1680, 90, "PLOP!", RED, 1.1)
    return S.thumb_save(img, path)
def thumb_b(path):
    """ICING PAPA?! - Papa with a swirl of icing on his head, the burst piping bag, Froggy licking."""
    img = _room_bg(980, 520); d = ImageDraw.Draw(img)
    ghouse(d, 1600, 1000, 0.75, gum=10, glow=0.4)
    a_ = dict(x=960, feet=1200, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=150, arm_l=-150, mirror=True), 960, 1200, 14); d = ImageDraw.Draw(img)
    icing_on(d, a_, 0.3, 1.0)
    piping_bag(d, 1250, 560, 0.5, 1.0, burst=True)
    fr = B.frog_img(0.5); img.paste(fr, (900, int(B.head_y(0.9, 1200) - 150 * 0.9 - 190 - fr.height + 20)), fr); d = ImageDraw.Draw(img)
    S.fizz_sticker(img, 0.46, 1640, 620, 12, t=0.3, laugh=True, arm=170, arm_l=-170, glow=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["ICING", "PAPA?!"], 330, 30, [180, 180], [BLUE, ORANGE])
    B.bubble(d, 1680, 90, "SPLURT!", PINK, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """ROOF PAPA?! - the gingerbread roof on Papa's head like a hat, walls flat."""
    img = _room_bg(980, 520); d = ImageDraw.Draw(img)
    a_ = dict(x=960, feet=1230, s=0.9)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=150, arm_l=-150, mirror=True), 960, 1230, 14); d = ImageDraw.Draw(img)
    roof_hat(d, a_, 0.3)
    for k in range(6): gumdrop(d, 600 + 150 * k, 1000 - 40 * (k % 2), 26, GUMC[k])
    S.fizz_sticker(img, 0.46, 1620, 760, 12, t=0.3, laugh=True, arm=170, arm_l=-170, glow=1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    img.paste(B.frog_img(0.5), (1300, 940), B.frog_img(0.5))
    S.thumb_words(d, ["ROOF", "PAPA?!"], 330, 30, [180, 180], [GB2, ORANGE])
    B.bubble(d, 1680, 90, "BONK!", RED, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_gingerbread_house_mix_up", (W, H))
