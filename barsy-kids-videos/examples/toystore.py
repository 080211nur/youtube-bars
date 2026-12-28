"""Papa's Toy Store Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-29, third long video of the day: Hazel the Squirrel
returns, IN TOWN).
Setting: a bright TOY STORE on Main Street (polka-dot wall, a tall toy shelf with teddies / blocks / balls, a pinwheel
stand, a glass door to the street); the Main Street strip (bike.strip_bg shops) for the chase.
Story: toy store day! PLAN look / pick / pay / PLAY = TOY DAY -> a big toy box wiggles... HAZEL pops out! "Twirly-
whirly... WHOOSH!" all the pinwheels spin -> SONG 1 "Toy Store Day" -> count 5 bouncy balls -> TRY 1 Papa reaches over
the ball bin and tips into it = BALL PAPA -> TRY 2 a block tower wobbles and the blocks land stacked on his head =
BLOCK PAPA -> call & response STACK! BOUNCE! PLAY! -> which toy box is Froggy in? -> TRY 3 Papa cranks the giant
jack-in-the-box, Hazel's wind cranks it super fast, he falls in... POP! = SPRINGY PAPA (hook) -> sub BONK -> TRY 4 the
giant bubble wand: Hazel blows, a huge bubble wraps Papa and he floats = BUBBLE PAPA -> sad -> Hazel's tips: LOOK
first / ASK for help / GENTLE hands / TOGETHER -> SONG 2 "Ten Little Toys" -> TWIST Froggy rides the wind-up toy train
out of the door -> CHASE down Main Street (shopping bag HOP, low sign DUCK, puddle SLIDE, balloon cart = BALLOON PAPA)
-> QUIZ "Which one is a TOY?" -> the train rolls back, Froggy bounces up, Hazel twirls and catches him, he lands on
Papa's head -> pick one toy each, BEEP at the counter, play together -> wind-up dance -> reprise party -> outro.
Hook (first 5 s): SPRINGY PAPA! -> "How did THIS happen?!" -> "Earlier that day..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import long_kit as LK
import bike as BK
import planes as PL
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
swish, twirl, whirr, chitter = LK.swish, LK.twirl, LK.whirr, LK.chitter
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
HZC = LK.HZC
teddy = PL.teddy
BALLC = [(240, 80, 80), (80, 150, 240), (255, 200, 50), (90, 200, 110), (200, 110, 230), (255, 150, 60)]
WOOD = (200, 150, 100); WOOD2 = (160, 110, 70)

W, H = 1920, 1080
FL = 950
PX, PS = 760, 0.74
BX, KS = 300, 0.62
FX, FS = 470, 0.5
NX, NS = 1150, 0.42                 # Hazel
DOOR = (1660, 360, 1900, 835)

mel = S.mel
SONG1 = [
    mel("Balls and blocks and trains that go,", "C5 D5 E5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ted ~dy bears all in a row!", "E5 F5 G5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Spin ~ning tops go round and round,", "G5 A5 B5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Boun ~cy balls go up and down!", "A5 G5 F5 E5 F5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ha ~zel twirls her fluf ~fy tail,", "E5 G5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pin ~wheels spin like boats with sails!", "F5 A5 C6 D6 C6 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Toy store, toy store, come and play,", "G5 E5 G5 E5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Ev ~'ry ~day's a toy store day!", "C6 B5 A5 G5 A5 B5 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, boun ~cy balls that bounce,", "C5 E5 G5 G5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, blocks we stack and count!", "D5 F5 A5 A5 F5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, trains go choo ~choo ~choo,", "E5 G5 B5 B5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Ha ~zel's twirl ~ing, whoosh, woo ~hoo!", "C6 C6 B5 A5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the tops spin round,", "G5 G5 C6 D6 E6 D6 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, they all fall down!", "B5 C6 D6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the toys from one to ten,", "F5 A5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go count them all a ~gain!", "E5 F5 G5 C6 B5 D6 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Hap ~py, hap ~py toy store day!", "C6 B5 A5 G5 C6 D6 C6", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 108, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 17.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 20.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 19.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
CRANK3, FAST3, IN3, POP3 = 0.6, 2.4, 3.8, 5.2           # try3 (the jack-in-the-box)
HOOK_BEAT, HOOK_U = "try3", 6.4
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "SPRINGY PAPA!", PURP, 1000, 400, "Earlier that day..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Toy store day!"), ("open", 3.8, "papa", "One toy each!"), ("open", 7.0, "kid", "Yay! Let's look!"),
    ("plan", 0.6, "papa", "Look, pick..."), ("plan", 4.4, "kid", "...pay..."), ("plan", 8.4, "star", "And PLAY!"),
    ("meet", 0.6, "kid", "That box is wiggling!"), ("meet", 3.2, "papa", "What's inside?"),
    ("meet", 6.0, "hazel", "Surprise! It's me, Hazel!"), ("meet", 9.2, "hazel", "Twirly-whirly... WHOOSH!"), ("meet", 13.0, "kid", "The pinwheels spin!"),
    ("count", 0.6, "hazel", "Count the balls!"), ("count", 9.0, "kid", "FIVE balls!"),
    ("try1", 0.2, "papa", "That big red ball!"), ("try1", 3.0, "papa", "Almost... got it..."), ("try1", 8.4, "kid", "Papa's in the balls!"),
    ("try1", 11.0, "hazel", "A BALL PAPA!"), ("try1", 13.8, "frog", "Ribbit! Boing!"), ("try1", 17.0, "papa", "So many balls!"),
    ("try2", 0.2, "papa", "A tall block tower!"), ("try2", 3.6, "kid", "It's wobbling!"), ("try2", 7.6, "kid", "Blocks on Papa's head!"),
    ("try2", 10.4, "hazel", "A BLOCK PAPA!"), ("try2", 14.0, "papa", "A, B, C... ha ha!"), ("try2", 17.2, "kid", "Ha ha ha!"),
    ("callresp", 0.6, "hazel", "Say it with us!"), ("callresp", 4.6, "hazel", "Now BOUNCE!"), ("callresp", 8.6, "kid", "And... PLAY!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "hazel", "In a toy box!"), ("froggy", 7.0, "hazel", "Which box?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "hazel", "Chit-chit!"),
    ("try3", 0.2, "papa", "Turn the crank..."), ("try3", 2.0, "hazel", "I'll help!"), ("try3", 8.0, "kid", "Papa is SPRINGY!"),
    ("try3", 10.4, "hazel", "Oops! Too fast!"), ("try3", 13.0, "frog", "Ribbit! Boing boing!"), ("try3", 15.6, "papa", "Pop goes the Papa!"),
    ("try3", 18.6, "hazel", "Let me help!"),
    ("try4", 0.4, "papa", "A giant bubble wand!"), ("try4", 2.2, "hazel", "I'll blow!"), ("try4", 5.4, "kid", "Papa's in a bubble!"),
    ("try4", 8.0, "hazel", "A BUBBLE PAPA!"), ("try4", 10.4, "frog", "Ribbit! He's floating!"), ("try4", 15.6, "papa", "Oof! Ha ha!"),
    ("sad", 1.0, "papa", "Toy stores are tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "hazel", "Four easy tips!"), ("lesson", 3.6, "hazel", "Look first, ask for help..."), ("lesson", 7.2, "hazel", "...gentle hands, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "hazel", "Let's count toys!"),
    ("twist", 0.6, "kid", "A wind-up train!"), ("twist", 2.6, "frog", "Ribbit! All aboard!"), ("twist", 5.6, "kid", "Oh no, too fast!"),
    ("twist", 8.6, "papa", "Froggy, come back!"), ("twist", 11.6, "hazel", "Follow that train!"), ("twist", 13.8, "hazel", "Chit-chit... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "hazel", "A big bag! HOP!"), ("chase", 12.4, "kid", "A low sign!"),
    ("chase", 16.6, "hazel", "DUCK!"), ("chase", 22.0, "kid", "A puddle!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "hazel", "Balloons! Look out!"), ("chase", 36.6, "papa", "I'm floating!"), ("chase", 40.4, "hazel", "Back to the store!"),
    ("land", 0.8, "kid", "Here it comes!"), ("land", 3.4, "hazel", "Twirly-whirly!"), ("land", 7.4, "kid", "Hazel got Froggy!"),
    ("land", 10.4, "hazel", "Safe and sound!"), ("land", 14.2, "papa", "Thank you, Hazel!"),
    ("final", 0.6, "hazel", "Look first!"), ("final", 3.6, "kid", "One toy each!"), ("final", 7.0, "papa", "Beep! Now... PLAY!"),
    ("final", 11.0, "hazel", "Let's play together!"), ("final", 15.4, "kid", "Best toy day ever!"),
    ("dance", 1.8, "hazel", "Wind-up dance!"), ("dance", 5.0, "kid", "Click, clack!"), ("dance", 9.2, "hazel", "Chit-chit!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def ball(d, x, y, r=40, col=BALLC[0]):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=max(3, int(r / 9)))
    d.chord([x - r * 0.9, y - r * 0.35, x + r * 0.9, y + r * 0.35], 0, 180, fill=(255, 255, 255))
    d.line([(x - r * 0.9, y), (x + r * 0.9, y)], fill=OUTL, width=max(2, int(r / 14)))
    d.ellipse([x - r * 0.55, y - r * 0.7, x - r * 0.25, y - r * 0.45], fill=(255, 255, 255))
def block(d, x, y, s=1.0, col=RED, letter="A", rot=0.0):
    """a toy block, centre (x, y), side 120 * s, with a letter."""
    h = 60 * s; ca, sa = math.cos(rot), math.sin(rot)
    pts = [(x + (px * ca - py * sa), y + (px * sa + py * ca)) for px, py in ((-h, -h), (h, -h), (h, h), (-h, h))]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(6 * s)))
    inn = [(x + (px * ca - py * sa) * 0.72, y + (px * sa + py * ca) * 0.72) for px, py in ((-h, -h), (h, -h), (h, h), (-h, h))]
    d.polygon(inn, fill=tuple(min(255, int(v * 1.2) + 30) for v in col))
    if abs(rot) < 0.5: B.big_text(d, (x, y + 2 * s), letter, int(70 * s), col, 1.0)
LET = "ABCDE"
def ball_bin(d, x, base, s=1.0, n=1.0, front=True, back=True, t=0.0):
    w, h = 300 * s, 260 * s
    rnd = random.Random(5)
    if back:
        d.rounded_rectangle([x - w, base - h, x + w, base], radius=int(30 * s), fill=(190, 225, 250), outline=OUTL, width=6)
        for j in range(int(26 * n)):
            bx_, by_ = x - w + 40 * s + rnd.uniform(0, 2 * w - 80 * s), base - h - rnd.uniform(-20, 40) * s
            ball(d, bx_, by_ + 3 * math.sin(t * 4 + j), 36 * s, BALLC[j % 6])
    if front:
        d.rounded_rectangle([x - w, base - h + 40 * s, x + w, base], radius=int(30 * s), fill=(150, 200, 245), outline=OUTL, width=6)
        for k in range(3): d.line([(x - w + 20, base - h + 90 * s + 55 * k * s), (x + w - 20, base - h + 90 * s + 55 * k * s)], fill=(120, 175, 230), width=5)
        B.big_text(d, (x, base - h * 0.45), "BALLS", int(60 * s), BLUE, 1.0)
def toy_box(d, x, base, s=1.0, col=RED, lid=0.0, wig=0.0):
    w, h = 140 * s, 170 * s; x = x + wig
    d.rectangle([x - w, base - h, x + w, base], fill=col, outline=OUTL, width=6)
    d.rectangle([x - 22 * s, base - h, x + 22 * s, base], fill=YEL, outline=OUTL, width=3)
    ly = base - h - 260 * s * lid; lr = -0.8 * lid
    ca, sa = math.cos(lr), math.sin(lr)
    pts = [(x + (px * ca - py * sa), ly + (px * sa + py * ca)) for px, py in ((-w - 12 * s, -40 * s), (w + 12 * s, -40 * s), (w + 12 * s, 0), (-w - 12 * s, 0))]
    d.polygon(pts, fill=tuple(min(255, int(v * 1.15)) for v in col), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    B.star(d, x, base - h * 0.5, 34 * s, (255, 255, 255))
def jack_box(d, x, base, crank=0.0, open_=0.0, front_only=False):
    """the giant jack-in-the-box: a striped box with a crank on the side; lid flips open."""
    w, h = 230, 230
    if not front_only:
        lx = x - w - 10; ly = base - h - 20
        a_ = -1.9 * open_
        p2 = (lx + (2 * w + 20) * math.cos(a_), ly + (2 * w + 20) * math.sin(a_))
        d.line([(lx, ly), p2], fill=OUTL, width=34); d.line([(lx, ly), p2], fill=YEL, width=24)
    d.rectangle([x - w, base - h, x + w, base], fill=(250, 245, 235), outline=OUTL, width=7)
    for k in range(5): d.rectangle([x - w + 4 + 92 * k, base - h + 4, x - w + 50 + 92 * k, base - 4], fill=[RED, BLUE, RED, BLUE, RED][k])
    d.ellipse([x - 60, base - h * 0.5 - 60, x + 60, base - h * 0.5 + 60], fill=YEL, outline=OUTL, width=6); B.star(d, x, base - h * 0.5, 44, RED)
    cx_, cy_ = x + w + 10, base - h * 0.5
    d.ellipse([cx_ - 18, cy_ - 18, cx_ + 18, cy_ + 18], fill=(200, 200, 210), outline=OUTL, width=4)
    ex, ey = cx_ + 80 * math.cos(crank), cy_ + 80 * math.sin(crank)
    d.line([(cx_, cy_), (ex, ey)], fill=OUTL, width=16); d.line([(cx_, cy_), (ex, ey)], fill=(200, 200, 210), width=8)
    d.ellipse([ex - 22, ey - 22, ex + 22, ey + 22], fill=RED, outline=OUTL, width=4)
def spring(d, x, y0, y1, w=70):
    n = 7; pts = []
    for k in range(n * 2 + 1):
        pts.append((x + (w if k % 2 else -w) * (0 if k in (0, n * 2) else 1), y0 + (y1 - y0) * k / (n * 2)))
    d.line(pts, fill=OUTL, width=20); d.line(pts, fill=(200, 205, 215), width=11)
def wand(d, x, y, s=1.0):
    d.line([(x, y), (x, y + 260 * s)], fill=OUTL, width=int(24 * s)); d.line([(x, y), (x, y + 260 * s)], fill=PINK, width=int(14 * s))
    d.ellipse([x - 110 * s, y - 220 * s, x + 110 * s, y], outline=OUTL, width=int(22 * s)); d.ellipse([x - 110 * s, y - 220 * s, x + 110 * s, y], outline=PURP, width=int(12 * s))
def bubble_layer(img, cx, cy, r, t, a=1.0):
    """a soap bubble: faint fill, rainbow rim, two shine arcs (alpha-composited)."""
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
    o.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 230, 255, int(55 * a)))
    for k, c in enumerate(((255, 150, 220), (150, 220, 255), (200, 255, 200))):
        rr = r - 4 * k; o.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=c + (int(200 * a),), width=6)
    o.arc([cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8], 200, 250, fill=(255, 255, 255, int(230 * a)), width=16)
    o.ellipse([cx + r * 0.35, cy - r * 0.6, cx + r * 0.5, cy - r * 0.45], fill=(255, 255, 255, int(230 * a)))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
def train(d, x, base, s=1.0, t=0.0, key=0.0):
    """a wind-up toy train (engine at the right, one car), wheels at base."""
    d.rounded_rectangle([x - 300 * s, base - 140 * s, x - 60 * s, base - 40 * s], radius=int(16 * s), fill=BLUE, outline=OUTL, width=5)
    for k in range(3): ball(d, x - 250 * s + 80 * k * s, base - 160 * s, 26 * s, BALLC[k + 2])
    d.rectangle([x - 60 * s, base - 70 * s, x - 30 * s, base - 60 * s], fill=OUTL)
    d.rounded_rectangle([x - 30 * s, base - 150 * s, x + 200 * s, base - 40 * s], radius=int(16 * s), fill=RED, outline=OUTL, width=5)
    d.rectangle([x - 20 * s, base - 250 * s, x + 90 * s, base - 140 * s], fill=RED, outline=OUTL, width=5)
    d.rectangle([x + 5 * s, base - 225 * s, x + 65 * s, base - 170 * s], fill=(200, 235, 255), outline=OUTL, width=4)
    d.rectangle([x + 130 * s, base - 230 * s, x + 175 * s, base - 150 * s], fill=OUTL); d.rectangle([x + 115 * s, base - 245 * s, x + 190 * s, base - 225 * s], fill=YEL, outline=OUTL, width=3)
    for wx in (x - 250 * s, x - 110 * s, x + 20 * s, x + 150 * s):
        d.ellipse([wx - 34 * s, base - 70 * s, wx + 34 * s, base - 2 * s], fill=YEL, outline=OUTL, width=4)
        a_ = t * 9; d.line([(wx - 22 * s * math.cos(a_), base - 36 * s - 22 * s * math.sin(a_)), (wx + 22 * s * math.cos(a_), base - 36 * s + 22 * s * math.sin(a_))], fill=OUTL, width=4)
    kx, ky = x + 40 * s, base - 270 * s; ka = key * 6
    d.line([(kx, base - 250 * s), (kx, ky)], fill=OUTL, width=int(10 * s))
    for sx in (-1, 1): d.ellipse([kx + sx * 40 * s * abs(math.cos(ka)) - 22 * s, ky - 40 * s, kx + sx * 40 * s * abs(math.cos(ka)) + 22 * s, ky], fill=GOLD, outline=OUTL, width=3)
def pinwheel(d, x, y, r=50, ang=0.0, cols=(RED, YEL, BLUE, GREEN)):
    d.line([(x, y), (x, y + 170)], fill=OUTL, width=10); d.line([(x, y), (x, y + 170)], fill=(240, 240, 240), width=5)
    for k in range(4):
        a_ = ang + k * math.pi / 2
        p0 = (x, y); p1 = (x + r * math.cos(a_), y + r * math.sin(a_)); p2 = (x + r * 0.9 * math.cos(a_ + 0.9), y + r * 0.9 * math.sin(a_ + 0.9))
        d.polygon([p0, p1, p2], fill=cols[k], outline=OUTL)
    d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=YEL, outline=OUTL, width=3)
def counter(d, x, base):
    d.rounded_rectangle([x - 260, base - 300, x + 260, base], radius=14, fill=(250, 180, 90), outline=OUTL, width=6)
    d.rectangle([x - 280, base - 320, x + 280, base - 290], fill=WOOD, outline=OUTL, width=5)
    d.rectangle([x + 80, base - 420, x + 220, base - 320], fill=(70, 75, 95), outline=OUTL, width=5); d.rectangle([x + 95, base - 405, x + 205, base - 360], fill=(140, 255, 170))
    B.star(d, x - 100, base - 150, 50, YEL)
def balloons_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    hx_, hy_ = x + 140 * sc_, hy + 160 * sc_
    for j in range(5):
        bx_, by_ = x - 200 * sc_ + 100 * j * sc_ + 15 * math.sin(t * 2 + j), hy - 380 * sc_ - 50 * (j % 2) * sc_ + 10 * math.sin(t * 3 + j)
        d.line([(hx_, hy_), (bx_, by_ + 75 * sc_)], fill=OUTL, width=3)
        d.ellipse([bx_ - 60 * sc_, by_ - 75 * sc_, bx_ + 60 * sc_, by_ + 75 * sc_], fill=BALLC[j], outline=OUTL, width=5)
        d.ellipse([bx_ - 35 * sc_, by_ - 55 * sc_, bx_ - 15 * sc_, by_ - 25 * sc_], fill=(255, 255, 255))
def block_hat(d, a, t, n=4):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for k in range(n):
        wob = 8 * math.sin(t * 4 + k) * (k / 3)
        block(d, x + wob + 6 * (k % 2), hy - 165 * sc_ - 42 * sc_ - 84 * k * sc_, 0.7 * sc_, RC[k], LET[k], 0.05 * math.sin(t * 3 + k) * (k / 3))
def balls_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (dx, dy) in enumerate(((-60, -190), (60, -185), (0, -245), (-170, -100), (175, -90))):
        ball(d, x + dx * sc_, hy + dy * sc_ + 4 * math.sin(t * 5 + j), 38 * sc_, BALLC[j])

# ---------------- backgrounds ----------------
def make_store():
    img = Image.new("RGB", (W, H), (255, 236, 180)); d = ImageDraw.Draw(img)
    for yy in range(40, 820, 90):
        for xx in range(40 + 45 * ((yy // 90) % 2), W, 90): d.ellipse([xx - 10, yy - 10, xx + 10, yy + 10], fill=(255, 220, 140))
    # sign
    d.rounded_rectangle([700, 40, 1220, 150], radius=30, fill=(255, 255, 255), outline=OUTL, width=6)
    B.rainbow_text(d, 960, 95, "TOY STORE", 80, 1.0)
    # tall shelf
    d.rectangle([20, 210, 590, 830], fill=WOOD2, outline=OUTL, width=6)
    for k in range(3): d.rectangle([36, 400 + 190 * k, 574, 416 + 190 * k], fill=WOOD, outline=OUTL, width=3)
    for k in range(4): teddy(d, 100 + 130 * k, 300, 0.55)
    for k in range(4): block(d, 100 + 130 * k, 346 + 190 - 2, 0.6, RC[k], LET[k])
    for k in range(5): ball(d, 85 + 105 * k, 545 + 190 - 2 + 0, 42, BALLC[k])
    # door to the street
    x0, y0, x1, y1 = DOOR
    d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1], fill=(255, 255, 255), outline=OUTL, width=5)
    sky_ = B.gradient(x1 - x0, y1 - y0, (120, 190, 250), (220, 240, 255)).convert("RGB"); img.paste(sky_, (x0, y0)); d = ImageDraw.Draw(img)
    d.rectangle([x0, y0 + 160, x1, y1 - 120], fill=(250, 200, 220), outline=OUTL, width=3); d.rectangle([x0 + 30, y0 + 230, x0 + 120, y0 + 320], fill=(225, 240, 255), outline=OUTL, width=3)
    d.rectangle([x0, y1 - 120, x1, y1], fill=(200, 200, 210)); d.line([(x0, y1 - 120), (x1, y1 - 120)], fill=OUTL, width=3)
    d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1], outline=OUTL, width=5); d.ellipse([x0 + 16, (y0 + y1) / 2, x0 + 40, (y0 + y1) / 2 + 24], fill=GOLD, outline=OUTL, width=3)
    d.rounded_rectangle([x0 + 40, y0 + 40, x1 - 40, y0 + 110], radius=14, fill=(255, 255, 255), outline=OUTL, width=4); B.big_text(d, ((x0 + x1) / 2, y0 + 75), "OPEN", 46, GREEN, 1.0)
    # pinwheel stand base + pictures
    d.rounded_rectangle([1460, 700, 1620, 830], radius=12, fill=(150, 200, 255), outline=OUTL, width=5)
    d.rectangle([660, 240, 900, 420], fill=(255, 250, 235), outline=WOOD2, width=12); block(d, 780, 330, 0.7, BLUE, "B")
    d.rectangle([1000, 260, 1220, 420], fill=(255, 250, 235), outline=WOOD2, width=12); ball(d, 1110, 340, 50, RED)
    # floor
    d.rectangle([0, 808, W, 834], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, 834, W, H], fill=(235, 235, 245)); d.line([(0, 834), (W, 834)], fill=OUTL, width=4)
    for xx in range(0, W, 120):
        for row, yy in enumerate((834, 916, 998)):
            if ((xx // 120) + row) % 2 == 0: d.rectangle([xx, yy, xx + 120, yy + 82], fill=(255, 205, 215))
    return img
STORE = make_store()
def strip_bg(scroll): return BK.strip_bg(scroll)

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def boing_balls(mix, st, n=6, amp=0.18):
    for k in range(n): mix.boing(st + 0.17 * k, amp * (1 - k / (n + 2)))
def clack(mix, st, n=3, amp=0.14):
    for k in range(n): mix.tone(st + 0.12 * k, 520 + 90 * k, 0.07, amp, "wood")
def tinkle(mix, st, dur, amp=0.06):
    notes = ["C6", "E6", "G6", "E6", "D6", "F6", "A6", "F6"]
    for k in range(int(dur / 0.25)): mix.tone(st + 0.25 * k, NOTE[notes[k % 8]], 0.2, amp, "glock")
def chug(mix, st, dur, amp=0.05):
    for k in range(int(dur / 0.22)): mix.tone(st + 0.22 * k, 180 + 40 * (k % 2), 0.05, amp, "wood")
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.3); mix.chime(T + 1.0, (1318.5, 1568.0, 2093.0), 0.08)
    boing_balls(mix, T + 2.0, 3, 0.12); clack(mix, T + 4.4); mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
WIG_M, OPEN_M, TW_M = 0.4, 5.0, 9.2
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + OPEN_M, "sneaky", 0.3, 100)
    for k in range(8): mix.tone(T + WIG_M + 0.5 * k, 300 + 30 * (k % 2), 0.08, 0.14, "wood")
    mix.pop(T + OPEN_M, 0.5); mix.boing(T + OPEN_M + 0.1, 0.4); chimes(mix, T + OPEN_M + 0.3, 0.12)
    ST.bed(mix, T + OPEN_M + 0.3, T + 17, "happy", 0.34, 116); chitter(mix, T + OPEN_M + 0.6, 0.1, 4)
    twirl(mix, T + TW_M, 0.22); whirr(mix, T + TW_M + 1.6, 3.0, 0.06)
    mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["hazel"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 3: boing_balls(mix, L["t0"] + 0.2, 3, 0.08)
        if L["li"] == 0: clack(mix, L["t0"] + 0.2, 2, 0.06)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); mix.boing(T + st - 0.3, 0.12)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
REACH1, TIP1, IN1, FROG1 = 1.0, 3.6, 4.6, 12.8
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + TIP1, "sneaky", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + TIP1 - 0.2, whoa(3), 0.8, mouth="papa"); mix.add(T + TIP1, S.whistle_slide(900, 300, 0.8, 0.1))
    boing_balls(mix, T + IN1, 10, 0.2); mix.thud(T + IN1, 0.3)
    ST.bed(mix, T + IN1 + 0.4, T + 21, "happy", 0.3, 116); mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(T + FROG1 + 0.8, 0.3)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
STACK2, WOB2, FALL2 = 0.8, 4.4, 5.8
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + WOB2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(5): clack(mix, T + STACK2 + 0.7 * k, 1, 0.16); mix.tone(T + STACK2 + 0.7 * k, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.2, 0.08, "glock")
    ST.bed(mix, T + WOB2, T + FALL2, "sneaky", 0.3, 104)
    for k in range(6): mix.tone(T + WOB2 + 0.22 * k, 300 - 20 * (k % 2), 0.08, 0.12, "wood")
    mix.add(T + FALL2 - 0.1, whoa(4), 0.7, mouth="papa"); clack(mix, T + FALL2 + 0.3, 4, 0.2); mix.thud(T + FALL2 + 0.4, 0.3)
    ST.bed(mix, T + FALL2 + 0.8, T + 21, "happy", 0.3, 112); mix.chime(T + 10.4, (1568.0, 2093.0, 2637.0), 0.1)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); chimes(mix, T + 16.8, 0.12)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): clack(mix, T + 1.6 + 0.6 * k, 1, 0.12)
    for k in range(4): mix.boing(T + 5.6 + 0.7 * k, 0.2)
    for k in range(3): mix.tone(T + 9.6 + 0.9 * k, NOTE[["C6", "E6", "G6"][k]], 0.3, 0.1, "glock")
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
BOXES = [820, 1090, 1360]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); chitter(mix, T + 14.4, 0.1, 4)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + FAST3, "calm", 0.3, 100); S.banner_sfx(mix, T + 0.1, 0.5); tinkle(mix, T + CRANK3, FAST3 - CRANK3, 0.07)
    twirl(mix, T + FAST3 - 0.3, 0.18); whirr(mix, T + FAST3, IN3 - FAST3 + 0.4, 0.12)
    for k in range(int((POP3 - FAST3) / 0.1)): mix.tone(T + FAST3 + 0.1 * k, NOTE[["C6", "E6", "G6", "E6"][k % 4]], 0.08, 0.07, "glock")
    mix.add(T + IN3 - 0.2, whoa(6), 0.8, mouth="papa"); mix.thud(T + IN3 + 0.2, 0.3)
    mix.pop(T + POP3, 0.6); mix.boing(T + POP3, 0.6); mix.add(T + POP3, S.whistle_slide(400, 1500, 0.4, 0.1))
    ST.bed(mix, T + POP3 + 0.4, T + 22, "happy", 0.3, 112)
    for k in range(8): mix.boing(T + POP3 + 0.9 + 0.7 * k, 0.15)
    mix.add(T + 8.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); chimes(mix, T + 19.4, 0.12)
    for k in range(4): mix.clap(T + 20.0 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
DIP4, BLOW4, WRAP4, POP4, LAND4 = 0.6, 2.2, 3.6, 12.0, 12.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + BLOW4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    twirl(mix, T + BLOW4 - 0.3, 0.16); whirr(mix, T + BLOW4, WRAP4 - BLOW4 + 0.3, 0.1)
    mix.add(T + BLOW4 + 0.2, S.whistle_slide(400, 900, 1.2, 0.08)); mix.pop(T + WRAP4, 0.3); chimes(mix, T + WRAP4 + 0.2, 0.12)
    ST.bed(mix, T + WRAP4, T + POP4, "calm", 0.3, 96)
    for k in range(8): mix.tone(T + WRAP4 + 0.8 + 0.9 * k, NOTE[["C6", "E6", "G6", "A6", "G6", "E6", "D6", "G6"][k]], 0.3, 0.06, "glock")
    mix.pop(T + POP4, 0.8); mix.add(T + POP4 + 0.1, whoa(5), 0.7, mouth="papa"); mix.thud(T + LAND4, 0.35)
    ST.bed(mix, T + LAND4 + 0.3, T + 20, "happy", 0.3, 112); mix.add(T + 14.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 18.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("LOOK first", 1.0, 3.0), ("ASK for help", 3.6, 5.0), ("GENTLE hands", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); chitter(mix, T + 1.2, 0.08, 3); twirl(mix, T + 18.4, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["hazel"] * 2 + ["all"] * 6, chords=("C", "F", "G", "C"))
    for k, ht in enumerate(CL_T): mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock"); mix.pop(ht, 0.12)
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPON_U, WIND_U, GO_U = 2.0, 3.4, 5.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + GO_U, "happy", 0.32, 112); mix.boing(T + HOPON_U, 0.5)
    for k in range(10): mix.tone(T + WIND_U + 0.17 * k, 900 + 40 * (k % 2), 0.05, 0.1, "wood")
    mix.add(T + GO_U, S.whistle_slide(700, 1700, 0.6, 0.1)); chug(mix, T + GO_U, 4.0, 0.08)
    ST.bed(mix, T + GO_U, T + 9, "sneaky", 0.3, 104)
    ST.bed(mix, T + 9, T + 17, "chase", 0.34); chitter(mix, T + 13.8, 0.12, 4)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36); chug(mix, T, 47, 0.03)
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.whistle_slide(600, 1400, 0.8, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su + 0.2, S.whistle_slide(500, 1200, 1.2, 0.08))
    chitter(mix, T + 40.4, 0.12, 4); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
IN_L, BUMP_L, CATCH_L, HEAD_L = 0.0, 2.0, 4.4, 11.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + CATCH_L, "chase", 0.3); chug(mix, T, BUMP_L, 0.08); mix.boing(T + BUMP_L, 0.5); mix.pop(T + BUMP_L + 0.2, 0.5)
    twirl(mix, T + BUMP_L + 0.3, 0.18); whirr(mix, T + BUMP_L + 1.2, 6.0, 0.06)
    mix.pop(T + CATCH_L, 0.4); chitter(mix, T + CATCH_L + 0.2, 0.1, 3)
    ST.bed(mix, T + CATCH_L, T + HEAD_L, "calm", 0.3, 100)
    for k in range(6): mix.tone(T + 5.6 + 0.9 * k, NOTE[["G6", "E6", "D6", "C6", "A5", "G5"][k]], 0.25, 0.06, "glock")
    mix.boing(T + HEAD_L, 0.4); chimes(mix, T + HEAD_L + 0.2, 0.14)
    ST.bed(mix, T + HEAD_L, T + 18, "happy", 0.3, 116); mix.add(T + HEAD_L + 1.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k in range(3): mix.pop(T + 1.0 + 0.8 * k, 0.3)
    mix.tone(T + 7.2, 1880, 0.12, 0.16, "toy"); mix.chime(T + 7.6, (1318.5, 1568.0, 2093.0), 0.1)
    boing_balls(mix, T + 9.0, 6, 0.12); clack(mix, T + 10.0, 4, 0.1); twirl(mix, T + 11.0, 0.1)
    mix.add(T + 15.8, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 16.4 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): mix.tone(T + 0.5 + k, 700 + 100 * (k % 2), 0.06, 0.1, "wood")
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"], chords=("C", "F", "G", "C"))
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def hz_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("hazel", "hazel", x, feet, s, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, hazel=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if hazel: hz_at(sc, NX, FL, z=3, arm=30 + 8 * br)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.posts = []; sc.pin = 0.0; sc.balls = False; sc.blocks = 0; sc.balloons = False; sc.hzfly = False; sc.counter = False; sc.stand = True
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    img = STORE.copy(); d = ImageDraw.Draw(img)
    if sc.stand:
        for k, (px_, py_) in enumerate(((1490, 560), (1540, 520), (1590, 565))):
            pinwheel(d, px_, py_, 50, sc.pin * (1 + 0.2 * k) + k, (RED, YEL, BLUE, GREEN) if k != 1 else (PINK, TEAL, ORANGE, PURP))
    if sc.counter: counter(d, 1350, FL - 50)
    return img
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5 or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.blocks: block_hat(d, a, t, sc.blocks)
    if sc.balloons: balloons_on(d, a, t)
    if sc.balls: balls_on(d, a, t)
    return img
def post_fx(img, sc):
    for f in sc.posts: img = f(img)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "hazel" and (sc.hzfly or a.get("twirl", 0) > 0.5):
        hx = hx - 420 if hx > 700 else hx + 420; hy = max(hy, 330)
    if who == "papa" and (sc.blocks or sc.balloons): hy -= 160
    return hx, max(150, hy)
def hover_y(t): return 40 + LK.hover(t, 14, 2.6)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("TOY DAY!", 1100, 320, 110, BLUE, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10)); sc.word("ONE EACH!", 1150, 330, 90, ORANGE, u - 3.8)
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    q = (u * 0.5) % 1.0; bx_ = 1000 + 400 * q; by_ = FL - 30 - 260 * abs(math.sin(q * math.pi * 3)) * (1 - q * 0.5)
    sc.over.append(lambda img, d: ball(d, bx_, by_, 42, BALLC[0]))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Toy Store!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0:
        d.ellipse([cx - 50, cy - 25, cx - 6, cy + 19], fill=(255, 255, 255), outline=OUTL, width=4); d.ellipse([cx + 6, cy - 25, cx + 50, cy + 19], fill=(255, 255, 255), outline=OUTL, width=4)
        d.ellipse([cx - 34, cy - 10, cx - 18, cy + 6], fill=OUTL); d.ellipse([cx + 22, cy - 10, cx + 38, cy + 6], fill=OUTL)
    elif k == 1: teddy(d, cx, cy - 10, 0.4)
    elif k == 2:
        d.rounded_rectangle([cx - 50, cy - 30, cx + 50, cy + 30], radius=8, fill=(140, 220, 160), outline=OUTL, width=4); B.big_text(d, (cx, cy), "$", 50, GREEN, 1.0)
    elif k == 3: ball(d, cx - 20, cy + 10, 30, BALLC[0]); block(d, cx + 30, cy - 10, 0.35, BLUE, "A")
    else: ball(d, cx - 10, cy + 10, 30, BALLC[2]); heart(d, cx + 40, cy - 40, 18)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["LOOK", "PICK", "PAY", "PLAY!", "TOY DAY!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= TOY DAY!", 80, BLUE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

BIGBOX = 1250
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=330, look=(40, 0)); P.update(x=760, look=(40, 0), mirror=False); sc.A["frog"].update(x=470)
    lid = clamp((u - OPEN_M) / 0.4); wig = 14 * math.sin(t * 22) if WIG_M < u < OPEN_M else 0
    sc.under.append(lambda img, d: toy_box(d, BIGBOX, FL + 10, 1.3, PURP, lid, wig))
    if WIG_M < u < OPEN_M:
        sc.word("WIGGLE, WIGGLE!", BIGBOX, 420, 90, PURP, (u - WIGGLE_W) % 2.0)
        Kd.update(arm=150, arm_l=-30, mouth=0.8, look=(60, 0)); P.update(brows=1, look=(60, 10))
    if u >= OPEN_M:
        q = u - OPEN_M
        if q < 0.9: x_, f_ = arc((BIGBOX, FL - 120), (BIGBOX + 150, FL), q / 0.9, 360)
        else: x_, f_ = BIGBOX + 150, FL
        tw = 1.0 if TW_M < u < TW_M + 4.0 else 0.0
        hz_at(sc, x_, f_, z=5, mirror=True, twirl=tw, laugh=0.6 < q < 4.0 and not tw, look=(-30, 0), arm=150 if tw or q < 0.9 else 30, arm_l=-150 if tw or q < 0.9 else -30)
        if q < 2.2: sc.word("SURPRISE!", 960, 260, 130, HZC, q)
        if q < 0.6: sc.over.append(lambda img, d: K.confetti(d, BIGBOX, FL - 300, q, 26, seed=3))
        if tw:
            r = u - TW_M; sc.pin = r * r * 4
            sc.under.append(lambda img, d: LK.wind(d, BIGBOX + 100, FL - 300, 1560, 520, 0.9, t, 240, leaves=False))
            if r < 1.6: sc.word("TWIRLY-WHIRLY...", 900, 230, 90, HZC, r)
            else: sc.word("SPIN, SPIN, SPIN!", 900, 230, 100, BLUE, r - 1.6)
            Kd.update(arm=170, arm_l=-170, laugh=True, look=(60, -30)); P.update(arm=150, arm_l=-150, mouth=0.8, look=(60, -30))
        elif u > TW_M: sc.pin = 16 * 4 + (u - TW_M - 4.0) * 3
    if u > 14.4: Kd.update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)
WIGGLE_W = WIG_M

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    sc.pin = t * 2
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Hz = sc.A["hazel"]; Hz.update(x=1180 + 30 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    for j in range(3):
        bq = (ph / 2 + j / 3) % 1.0; bx_ = 200 + 1500 * ((j * 0.37 + t * 0.05) % 1.0); by_ = 160 + 160 * abs(math.cos(bq * math.pi))
        sc.over.append(lambda img, d, bx_=bx_, by_=by_, j=j: ball(d, bx_, by_, 34, BALLC[j + 1]))
    if li in (4, 5):
        Hz.update(twirl=1.0, laugh=False, mouth=0.6, arm=150, arm_l=-150); sc.pin = t * 9
        sc.under.append(lambda img, d: LK.wind(d, 1100, FL - 280, 1560, 520, 0.8, t, 240, leaves=False))
    if li in (6, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(arm=95, arm_l=-95, tilt=14 * math.sin(ph * math.pi / 2))

ROW = [470, 600, 730, 860, 990]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Hz = sc.A["hazel"]
    sc.A["kid"].update(look=(30, -10), x=260); sc.A["papa"].update(look=(30, -10), x=1240, mirror=True, arm=95, arm_l=-60); sc.A["frog"].update(x=400)
    n = sum(1 for st in COUNT_C if u >= st)
    Hz.update(x=1650, laugh=n == 5, mirror=True, look=(-30, 0))
    for k, st in enumerate(COUNT_C):
        if u >= st - 0.6:
            q = clamp((u - st + 0.6) / 0.6); ex, ey = arc((1240, 640), (ROW[k], 560), q, 160)
            bb = 30 * abs(math.sin((u - st) * 6)) * max(0, 1 - (u - st)) if u > st else 0
            sc.over.append(lambda img, d, ex=ex, ey=ey, k=k, bb=bb: ball(d, ex, ey - bb, 44, BALLC[k]))
        if st < u < st + 1.4: sc.word(str(k + 1), ROW[k], 420, 110, RC[k], u - st)
        if st - 0.6 < u < st: sc.A["papa"].update(arm=150, arm_l=-60)
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: ball(d, x, cy, 20, BALLC[1])))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 280), "5 balls!", 100, BLUE, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: reaching over the ball bin -> tips in = BALL PAPA ----------------
BINX = 1250
def papa_feet_for_head(head_cy): return FL + (head_cy - B.head_y(PS, FL))
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=260); F.update(x=400); Hz.update(x=1720, mirror=True); sc.stand = False
    badge_ui(sc, 1, "THE BALL BIN!", BLUE, None if u < 19.0 else False)
    sc.under.append(lambda img, d: ball_bin(d, BINX, FL + 10, 1.0, 1.0, front=False, t=t))
    sc.mid.append(lambda img, d: ball_bin(d, BINX, FL + 10, 1.0, 1.0, back=False))
    bigb = (BINX + 120, FL - 290)
    if u < TIP1:
        q = clamp((u - REACH1) / 1.6); P.update(x=760 + 260 * q, mirror=False, arm=150, arm_l=-40, look=(40, -10), tilt=-14 * clamp((u - 2.6) / 1.0), run=1.0 if 1.0 < u < 2.6 else 0)
        if u > 2.6: P.update(feet=FL - 20 * math.sin(t * 9) ** 2)
        sc.over.append(lambda img, d: ball(d, bigb[0], bigb[1], 60, RED))
        if u > 2.8: sc.word("ALMOST...", 760, 300, 90, ORANGE, u - 2.8)
    elif u < IN1:
        q = (u - TIP1) / (IN1 - TIP1); x_, f_ = arc((1020, FL), (BINX, papa_feet_for_head(FL - 330)), q, 160)
        P.update(x=x_, feet=f_, rot=-120 * math.sin(math.pi * q), cy=f_ - 270, mouth=0.9, brows=1, arm=170, arm_l=-170, mirror=False, noshadow=True)
        sc.word("WHOOPS!", 960, 260, 120, RED, u - TIP1)
    else:
        r = u - IN1; sc.balls = True
        P.update(x=BINX, feet=papa_feet_for_head(FL - 330), mirror=False, arm=150 if r > 1.0 else 95, arm_l=-150 if r > 1.0 else -95, laugh=r > 2.0, blink=r < 0.5,
                 z=1, noshadow=True, mouth=0.8 if r < 1.6 else None, look=(-20, -30))
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 2.4:
            for j in range(10):
                rr = random.Random(j); vx, vy = rr.uniform(-700, 700), rr.uniform(-1100, -700); q = r * 0.9
                bx_, by_ = BINX + vx * q, FL - 300 + vy * q + 1400 * q * q
                if by_ < FL - 20: sc.over.append(lambda img, d, bx_=bx_, by_=by_, j=j: ball(d, bx_, by_, 36, BALLC[j % 6]))
        if r < 0.5: sc.shake = 5
        if 0.6 < r < 4.4 and not sc.hook: sc.word("BALL PAPA!", 760, 300, 130, BLUE, r - 0.6)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: Hz.update(laugh=True, arm=170, arm_l=-170)
        if u > FROG1:
            q = u - FROG1; hy2 = B.head_y(PS, P["feet"])
            fx, fy = arc((400, FL + 5), (BINX, hy2 - 290), clamp(q / 0.8), 300)
            F.update(x=fx if q < 0.8 else BINX, feet=fy if q < 0.8 else hy2 - 290 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.8)

# ---------------- TRY 2: the block tower falls -> blocks stack on his head = BLOCK PAPA ----------------
TOWX = 1150
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=260); F.update(x=400); Hz.update(x=1720, mirror=True); sc.stand = False
    badge_ui(sc, 2, "THE BLOCK TOWER!", YEL, None if u < 19.0 else False)
    P.update(x=820, mirror=False, look=(40, -20))
    n = min(5, int(max(0, u - STACK2) / 0.7) + (1 if u > STACK2 else 0)) if u < FALL2 else 5
    hy = B.head_y(PS, FL)
    if u < FALL2:
        wob = 0.12 * math.sin(t * 9) * clamp((u - WOB2) / 0.4) if u > WOB2 else 0.0
        def tower(img, d, n=n, wob=wob):
            for k in range(n):
                yy = FL - 60 - 120 * k; xx = TOWX + (FL - 60 - yy) * math.sin(wob)
                block(d, xx, yy, 1.0, RC[k], LET[k], wob)
        sc.under.append(tower)
        P.update(arm=150 if u < WOB2 else 170, arm_l=-60 if u < WOB2 else -170, laugh=u < WOB2, mouth=0.9 if u > WOB2 else None, brows=1 if u > WOB2 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if STACK2 < u < WOB2: sc.word(LET[max(0, n - 1)] + "!", TOWX + 220, FL - 120 * n - 40, 90, RC[max(0, n - 1)], (u - STACK2) % 0.7)
        if u > WOB2: sc.word("WOBBLE, WOBBLE!", 760, 250, 100, RED, u - WOB2); Kd.update(arm=170, arm_l=-170, mouth=0.9)
    else:
        r = u - FALL2
        if r < 0.6:
            q = r / 0.6
            def fall(img, d):
                for k in range(4):
                    x0_, y0_ = TOWX + 80 * k, FL - 60 - 120 * k; x1_, y1_ = 820 + 6 * (k % 2), hy - 207 - 84 * k
                    block(d, x0_ + (x1_ - x0_) * q, y0_ + (y1_ - y0_) * q - 120 * math.sin(math.pi * q), 1.0 - 0.3 * q, RC[k], LET[k], 3 * q * (1 - q))
                block(d, TOWX + 200 + 200 * q, FL - 60, 1.0, RC[4], LET[4], 1.2 * q)
            sc.over.append(fall); P.update(mouth=0.9, brows=1, arm=170, arm_l=-170)
        else:
            sc.blocks = 4; sc.under.append(lambda img, d: block(d, TOWX + 400, FL - 60, 1.0, RC[4], LET[4], 0.3))
            P.update(arm=95 if r < 3 else 150, arm_l=-95 if r < 3 else -150, blink=r < 1.0, laugh=r > 3.0, look=(0, -40), tilt=3 * math.sin(r * 3))
            if r < 0.9: sc.shake = 5
            if 0.8 < r < 4.6 and not sc.hook: sc.word("BLOCK PAPA!", 1250, 300, 120, ORANGE, r - 0.8)
            if r > 1.2: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if r > 2.0: Hz.update(laugh=True, arm=170, arm_l=-170)
            if 14.0 - FALL2 < r < 17.0 - FALL2:
                k = int((r - (14.0 - FALL2)) / 0.6)
                if k < 4: sc.word(LET[k], 600, 380 - 0 * k, 110, RC[k], (r - (14.0 - FALL2)) % 0.6)
            if r > 6.0: F.update(feet=FL + 5 - abs(math.sin(u * 5)) * 60, laugh=True)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pin = t * 2
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "STACK!", 170, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "BOUNCE!", 170, RED, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "PLAY!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, HZC, y=300))
    for i, nm in enumerate(("kid", "papa", "hazel")):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 8); a_.update(arm=95 + 20 * sw, arm_l=-95 + 20 * sw, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(feet=FL - 50 * abs(math.sin((u - 5.4) * 4.5 + i)), arm=150, arm_l=-150, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=95, arm_l=-95, tilt=16 * math.sin(u * 3), laugh=True)
    if 1.4 < u < 4.4:
        nn = min(4, int((u - 1.4) / 0.6) + 1)
        sc.over.append(lambda img, d: [block(d, 1500, FL - 60 - 120 * k, 1.0, RC[k], LET[k]) for k in range(nn)])
    if 5.4 < u < 8.4:
        for j in range(3): sc.over.append(lambda img, d, j=j: ball(d, 1380 + 120 * j, FL - 40 - 300 * abs(math.sin((u - 5.4) * 3 + j)), 40, BALLC[j]))

def boxes_x(u):
    if 4.0 < u < 7.0:
        q = u - 4.0; return [x + 130 * math.sin(q * 3.3 + i * 2.1) for i, x in enumerate(BOXES)]
    return list(BOXES)
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Hz = sc.A["hazel"]; sc.stand = False
    sc.A["papa"].update(x=520, look=(40, -20)); Hz.update(x=1700, look=(-30, 10), mirror=True); sc.A["kid"].update(x=200, look=(40, -20))
    wig = 10.4 < u < 11.0; lid = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; bx_ = boxes_x(u)
    def bxs(img, d):
        for i, x in enumerate(bx_): toy_box(d, x, FL + 10, 0.8, [RED, YEL, BLUE][i], lid if i == 1 else 0.0, 10 * math.sin(t * 25) if (wig and i == 2) else 0)
    sc.over.append(bxs)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (BOXES[1], FL - 150), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=BOXES[1], feet=FL - 130 - 140 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", BOXES[1], 320, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, BOXES[1], 600, u - 11.6, 26, seed=4))
    if 4.0 < u < 7.0: sc.word("SHUFFLE, SHUFFLE!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which box is Froggy in?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, BOXES[i], 600, 90, [RED, ORANGE, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", BOXES[2], 560, 90, PINK, u - 10.4)
    if u > 13.6: Hz.update(laugh=True)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the jack-in-the-box -> Hazel's wind cranks it too fast -> POP = SPRINGY PAPA (hook) ----------------
JX = 1000
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=260); F.update(x=420); Hz.update(x=1650, mirror=True); sc.stand = False
    badge_ui(sc, 3, "THE JACK-IN-THE-BOX!", RED, None if u < 20.0 else False)
    top = FL + 10 - 230
    if u < FAST3: crank = (u - CRANK3) * 2.5 if u > CRANK3 else 0.0
    elif u < POP3: crank = (FAST3 - CRANK3) * 2.5 + (u - FAST3) ** 2 * 12
    else: crank = (FAST3 - CRANK3) * 2.5 + (POP3 - FAST3) ** 2 * 12 + (u - POP3) * 0.5
    opn = clamp((u - POP3) / 0.2) if u > POP3 else 0.0
    if u < IN3:
        sc.under.append(lambda img, d: jack_box(d, JX, FL + 10, crank, 0.0))
        lean = clamp((u - FAST3) / (IN3 - FAST3))
        P.update(x=JX + 330 - 60 * lean, mirror=True, arm=95 + 60 * math.sin(crank), arm_l=-60, look=(-40, 10), tilt=-20 * lean, laugh=u < FAST3, mouth=0.9 if u > FAST3 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if CRANK3 < u < FAST3: sc.word("TURN, TURN...", 640, 330, 90, ORANGE, u - CRANK3)
        if u > FAST3 - 0.4:
            Hz.update(twirl=1.0, arm=150, arm_l=-150, mouth=0.7)
            sc.under.append(lambda img, d: LK.wind(d, 1620, FL - 300, JX + 420, FL - 160, 1.0, t, 220, leaves=False))
            sc.word("SUPER FAST!", 600, 360, 110, RED, u - FAST3 + 0.4); Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
    elif u < POP3:
        q = clamp((u - IN3) / 0.5)
        sc.under.append(lambda img, d: jack_box(d, JX, FL + 10, crank, 0.0))
        if q < 1:
            x_, f_ = arc((JX + 270, FL), (JX, top + 200), q, 200)
            P.update(x=x_, feet=f_, rot=150 * q, cy=f_ - 270, mouth=0.9, brows=1, arm=170, arm_l=-170, mirror=True, noshadow=True)
            sc.mid.append(lambda img, d: jack_box(d, JX, FL + 10, crank, 0.0, True))
        else: P.update(nodraw=True); sc.shake = 3 if (u * 10) % 2 < 1 else 0
        sc.word("WHOOPS!", 640, 300, 120, RED, u - IN3)
        Hz.update(twirl=1.0, arm=150, arm_l=-150, mouth=0.7); Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
        sc.under.append(lambda img, d: LK.wind(d, 1620, FL - 300, JX + 420, FL - 160, 1.0, t, 220, leaves=False))
    else:
        r = u - POP3
        bob = 110 * clamp(r / 0.25) if r < 0.25 else 75 + 35 * math.cos((r - 0.25) * 7) * math.exp(-0.05 * r) + 8 * math.sin(r * 2)
        f_ = top + 70 - bob
        sc.under.append(lambda img, d: jack_box(d, JX, FL + 10, crank, opn))
        sc.under.append(lambda img, d: spring(d, JX, min(f_ - 10, top - 20), top + 20, 60))
        sc.mid.append(lambda img, d: jack_box(d, JX, FL + 10, crank, opn, True))
        P.update(x=JX, feet=f_, mirror=False, z=1, noshadow=True, arm=150 + 20 * math.sin(r * 7), arm_l=-150 - 20 * math.sin(r * 7), tilt=8 * math.sin(r * 3.5),
                 laugh=r > 2.6, blink=r < 0.3, mouth=0.9 if r < 2.0 else None, look=(0, -20))
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.4: sc.shake = 7; sc.over.append(lambda img, d: K.confetti(d, JX, top - 200, r, 30, seed=5))
        if 0.3 < r < 2.0: sc.word("POP!", JX + 380, 260, 150, RED, r - 0.3)
        if 2.0 < r < 5.4 and not sc.hook: sc.word("SPRINGY PAPA!", 1350, 300, 110, PURP, r - 2.0)
        if r > 1.4: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        Hz.update(arm=170, arm_l=-60, mouth=0.6, brows=1) if r < 7 else Hz.update(laugh=True, arm=170, arm_l=-170)
        if 13.0 < u:
            q = u - 13.0; hy = B.head_y(PS, f_)
            fx, fy = arc((420, FL + 5), (JX, hy - 175), clamp(q / 0.7), 300)
            F.update(x=fx if q < 0.7 else JX, feet=fy if q < 0.7 else hy - 175, z=9, noshadow=True, laugh=q > 0.7)
            if 0.7 < q < 2.2: sc.word("BOING BOING!", 1400, 420, 90, GREEN, q - 0.7)
        if u > 18.6: Hz.update(laugh=True, arm=150, arm_l=-150)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the giant bubble wand -> BUBBLE PAPA floats ----------------
WX = 1080
def bub_xy(u):
    hy = B.head_y(PS, FL); base = (760, hy + 150)
    if u < WRAP4: return base, 0.0
    q = clamp((u - WRAP4) / (POP4 - WRAP4))
    lift = 190 * ease(clamp(q / 0.4))
    return (760 + 200 * math.sin(q * 2 * math.pi), hy + 150 - lift + 20 * math.sin(u * 2)), lift
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=260); F.update(x=420); Hz.update(x=1450, mirror=True); sc.stand = False
    badge_ui(sc, 4, "THE BUBBLE WAND!", TEAL, None if u < 18.0 else False)
    P.update(x=760, mirror=False, look=(40, -10)); hy = B.head_y(PS, FL)
    if u < WRAP4:
        sc.over.append(lambda img, d: wand(d, WX, hy + 40, 1.0))
        P.update(arm=150, arm_l=-40)
        if u > BLOW4 - 0.3:
            Hz.update(twirl=1.0, arm=150, arm_l=-150, mouth=0.7)
            sc.under.append(lambda img, d: LK.wind(d, 1400, FL - 300, WX + 80, hy - 60, 1.0, t, 200, leaves=False))
            k = clamp((u - BLOW4) / (WRAP4 - BLOW4)); r_ = 80 + 250 * k
            sc.posts.append(lambda img: bubble_layer(img, WX - 260 * k, hy - 70 + 200 * k, r_, t))
            if u > BLOW4: sc.word("BLOOOW!", 1250, 260, 110, TEAL, u - BLOW4)
        if u > DIP4 and u < BLOW4: sc.word("A GIANT WAND!", 1300, 380, 100, PURP, u - DIP4)
    elif u < POP4:
        r = u - WRAP4; (cx_, cy_), lift = bub_xy(u)
        P.update(x=cx_, feet=FL - lift + 20 * math.sin(u * 2), noshadow=True, arm=150 + 15 * math.sin(r * 3), arm_l=-150 - 15 * math.sin(r * 3), laugh=r > 1.2, tilt=8 * math.sin(r * 1.7),
                 mouth=0.8 if r < 1.2 else None, look=(0, 20))
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.posts.append(lambda img: bubble_layer(img, cx_, B.head_y(PS, P["feet"]) + 150, 330, t))
        if 1.0 < r < 5.0 and not sc.hook: sc.word("BUBBLE PAPA!", 1350, 280, 120, TEAL, r - 1.0)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170, look=(30, -40))
        Hz.update(laugh=r > 1.0, arm=170, arm_l=-170, look=(-30, -30))
        if r > 6.0: F.update(feet=FL + 5 - abs(math.sin(u * 5)) * 80, laugh=True, look=(20, -40))
        if POP4 - 1.0 < u: sc.word("POP?", cx_ + 300, 300, 90, RED, u - POP4 + 1.0)
    else:
        r = u - POP4; (cx_, cy_), lift = bub_xy(POP4 - 0.01)
        if r < 0.6:
            q = r / 0.6; P.update(x=cx_, feet=FL - lift * (1 - q * q), noshadow=True, arm=170, arm_l=-170, mouth=0.9, brows=1)
            if r < 0.3: sc.over.append(lambda img, d: K.confetti(d, cx_, B.head_y(PS, FL - lift) + 150, r, 30, seed=9))
            sc.word("POP!", cx_, 260, 150, RED, r)
        else:
            P.update(x=cx_, feet=FL, arm=150, arm_l=-150, laugh=r > 1.4, blink=r < 1.0, tilt=6 * math.sin(r * 3))
            if r < 0.9: sc.shake = 5
        if r > 1.0: cheer(sc, "kid", u)
        Hz.update(laugh=r > 1.0, arm=170, arm_l=-170)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["hazel"].update(x=1270, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)
    sc.over.append(lambda img, d: ball(d, 1060, FL - 30, 36, BALLC[0]))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Hz = sc.A["hazel"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    Hz.update(x=1270, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=820); Kd.update(x=520); sc.A["frog"].update(x=650)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6: P.update(look=(60, -30)); Kd.update(look=(60, -30)); sc.word("LOOK!", 1480, 300, 90, ORANGE, u - 1.0)
    elif 3.6 <= u < 5.4: P.update(arm=170, arm_l=-30); sc.word("PLEASE?", 1480, 300, 90, BLUE, u - 3.6)
    elif 5.4 <= u < 7.4:
        P.update(arm=95, arm_l=-95); sc.over.append(lambda img, d: teddy(d, 820, B.head_y(PS, FL) + 300, 0.5)); sc.word("GENTLY!", 1480, 300, 90, GREEN, u - 5.4)
    elif 7.4 <= u < 10.6: Hz.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Hz.update(laugh=True, twirl=1.0, arm=150, arm_l=-150); sc.pin = (u - 18.2) * 8

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x); sc.pin = t * 6
    KINDS = ["ball", "ball", "block", "block", "train", "train", "top", "top", "teddy", "teddy"]
    def icon(d, k, x, y, q):
        kk = KINDS[k]
        if kk == "ball": ball(d, x, y, 24 * q, BALLC[k % 6])
        elif kk == "block": block(d, x, y, 0.38 * q, RC[k % 6], LET[k % 5])
        elif kk == "train": d.rounded_rectangle([x - 30 * q, y - 18 * q, x + 30 * q, y + 14 * q], radius=6, fill=RED, outline=OUTL, width=3); d.ellipse([x - 22 * q, y + 6 * q, x - 6 * q, y + 22 * q], fill=YEL, outline=OUTL, width=2); d.ellipse([x + 6 * q, y + 6 * q, x + 22 * q, y + 22 * q], fill=YEL, outline=OUTL, width=2)
        elif kk == "top": d.polygon([(x - 30 * q, y - 10 * q), (x + 30 * q, y - 10 * q), (x, y + 28 * q)], fill=PURP, outline=OUTL); d.line([(x, y - 10 * q), (x, y - 30 * q)], fill=OUTL, width=4)
        else: teddy(d, x, y - 6 * q, 0.28 * q)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 520 + 110 * k, 120
            if k < n: icon(d, k, x, y, 0.6 + 0.4 * pop(t - CL_T[k], 0.3))
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x, laugh=True, arm=95, arm_l=-95, tilt=12 * math.sin(ph * math.pi / 2))
    sc.A["hazel"].update(x=1150, laugh=True, twirl=1.0, arm=150, arm_l=-150, feet=FL - hover_y(t))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 520 + 110 * k, 290, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L
    sc.hzfly = True

# ---------------- TWIST: Froggy rides the wind-up train out of the door ----------------
TRX = 1250
def train_x(u):
    if u < GO_U: return TRX
    q = u - GO_U; return TRX + 260 * q + 120 * q * q
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Hz = sc.A["hazel"]
    P.update(x=600); Kd.update(x=900, mirror=True); Hz.update(x=200, mirror=False); F.update(x=1020)
    tx = train_x(u)
    if tx < W + 400: sc.mid.append(lambda img, d: train(d, tx, FL + 10, 0.9, t if u > GO_U else 0, (u - WIND_U) if WIND_U < u < GO_U else 0))
    if u < HOPON_U: Kd.update(arm=150, arm_l=-40, laugh=True, look=(60, 10)); sc.word("A WIND-UP TRAIN!", 1400, 300, 90, RED, u) if u < 1.8 else None
    elif u < HOPON_U + 0.8: fx, fy = arc((1020, FL + 5), (TRX - 180, FL - 160), (u - HOPON_U) / 0.8, 260); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif tx < W + 200: F.update(x=tx - 180 * 0.9 / 0.9 - 30, feet=FL - 150 - (8 * abs(math.sin(t * 9)) if u > GO_U else 0), z=9, noshadow=True, arm=150, arm_l=-150, laugh=u < GO_U + 1.0, mouth=0.9 if u > GO_U + 1.0 else None)
    else: F.update(nodraw=True)
    if F.get("mouth") is None: F.pop("mouth", None)
    if WIND_U < u < GO_U: Kd.update(arm=95 + 40 * math.sin(t * 12), arm_l=-60, look=(40, 20)); sc.word("CLICK, CLICK, CLICK...", 1250, 380, 80, ORANGE, u - WIND_U)
    if u > GO_U:
        if u < GO_U + 1.8: sc.word("CHOO-CHOO!", 1300, 300, 130, BLUE, u - GO_U)
        elif u < 10: sc.word("BYE-BYE, FROGGY!", 960, 300, 100, GREEN, u - GO_U - 1.8)
        P.update(arm=170, arm_l=-60, look=(40, -10), brows=1, tilt=-6); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False, mouth=0.8)
        Hz.update(mouth=0.8, shock=True) if u < GO_U + 3 else None
    if 11.6 < u < 14.0: Hz.update(laugh=True, arm=170, arm_l=-60, shock=False)
    if u > 14.0:
        P.update(x=600 + 1700 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=880 + 1400 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        Hz.update(x=200 + 2000 * ease(clamp((u - 14.6) / 2.0)), run=1.0, mirror=False, shock=False)

# ---------------- chase down Main Street ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def train_ahead(sc, x, u, t):
    sc.back.append(lambda img, d: train(d, x + 120, FL - 30, 0.7, t))
    sc.actor("frog", "frog", x - 10, FL - 150 - 8 * abs(math.sin(t * 9)), 0.4, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def shop_bag(d, x):
    d.polygon([(x - 130, FL - 230), (x + 130, FL - 230), (x + 150, FL), (x - 150, FL)], fill=(250, 190, 200), outline=OUTL); d.line([(x - 130, FL - 230), (x + 130, FL - 230), (x + 150, FL), (x - 150, FL), (x - 130, FL - 230)], fill=OUTL, width=6)
    d.arc([x - 70, FL - 320, x + 70, FL - 160], 180, 360, fill=OUTL, width=10); heart(d, x, FL - 110, 40)
def low_sign(d, x):
    d.line([(x - 250, 0), (x - 250, FL - 560)], fill=OUTL, width=8); d.line([(x + 250, 0), (x + 250, FL - 560)], fill=OUTL, width=8)
    d.rounded_rectangle([x - 300, FL - 640, x + 300, FL - 500], radius=24, fill=YEL, outline=OUTL, width=6); B.big_text(d, (x, FL - 570), "SALE!", 80, RED, 1.0)
def puddle(d, x):
    d.ellipse([x - 280, FL - 30, x + 280, FL + 40], fill=(120, 180, 240), outline=OUTL, width=4); d.ellipse([x - 200, FL - 16, x - 40, FL + 6], fill=(200, 230, 255))
def balloon_cart(d, x):
    d.rounded_rectangle([x - 150, FL - 220, x + 150, FL - 60], radius=16, fill=(250, 250, 250), outline=OUTL, width=6)
    for wx in (x - 90, x + 90): d.ellipse([wx - 40, FL - 80, wx + 40, FL], fill=(60, 60, 70), outline=OUTL, width=5)
    for j in range(6):
        bx_, by_ = x - 150 + 60 * j, FL - 520 - 40 * (j % 2)
        d.line([(x, FL - 220), (bx_, by_ + 60)], fill=OUTL, width=3); d.ellipse([bx_ - 48, by_ - 60, bx_ + 48, by_ + 60], fill=BALLC[j], outline=OUTL, width=4)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    train_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], shop_bag, "back", "HOP!", PURP), ("duck", EV[1][1], low_sign, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], puddle, "under", "SPLASH!", BLUE), ("bump", EV[3][1], balloon_cart, "mid", "BALLOONS!", PINK)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at):
        sc.balloons = True; P.update(feet=P["feet"] - 40 - 20 * math.sin(u * 3), noshadow=True)
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("BALLOON PAPA!", 1450, 430, 100, PINK, u - su - 0.3)
    hz_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=False, run=1.0, arm=95, arm_l=-95, tilt=-8)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT TRAIN!", u + 0.3, RED, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0: ball(d, cx, cy, 55 * s, BALLC[0])
    elif i == 1:
        d.rectangle([cx - 14 * s, cy, cx + 14 * s, cy + 70 * s], fill=(150, 200, 110), outline=OUTL, width=3)
        for (dx, dy) in ((-35, -10), (0, -35), (35, -10), (-18, 15), (18, 15)): d.ellipse([cx + (dx - 30) * s, cy + (dy - 30) * s, cx + (dx + 30) * s, cy + (dy + 30) * s], fill=(80, 170, 80), outline=OUTL, width=3)
    else:
        d.polygon([(cx - 70 * s, cy + 40 * s), (cx + 80 * s, cy + 40 * s), (cx + 80 * s, cy + 10 * s), (cx + 10 * s, cy - 10 * s), (cx - 10 * s, cy - 50 * s), (cx - 70 * s, cy - 50 * s)], fill=(150, 100, 70), outline=OUTL)
        d.line([(cx - 80 * s, cy + 40 * s), (cx + 85 * s, cy + 40 * s)], fill=OUTL, width=int(10 * s))
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.balloons = True
    train_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL - 50, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Which one is a TOY?", 90, BLUE, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "A ball"), ("B", "Broccoli"), ("C", "A shoe")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A BALL! Bounce, bounce!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.hzfly = BUMP_L < u < HEAD_L; sc.balloons = u < BUMP_L + 0.2; sc.stand = True; sc.pin = t * 3
    hy = B.head_y(PS, FL)
    tx = -300 + 900 * clamp(u / BUMP_L) if u < BUMP_L else 600 + 60 * clamp((u - BUMP_L) / 0.4)
    sc.mid.append(lambda img, d: train(d, tx, FL + 10, 0.8, t if u < BUMP_L else 0))
    sc.under.append(lambda img, d: ball(d, 860, FL - 26, 30, BALLC[2]))
    if u < BUMP_L:
        sc.actor("frog", "frog", tx - 160, FL - 140 - 8 * abs(math.sin(t * 9)), 0.42, z=7, noshadow=True, arm=150, arm_l=-150, mouth=0.8)
        hz_at(sc, 1500, FL, z=8, mirror=True, arm=150, arm_l=-150, look=(-30, 0))
        if u < 1.8: sc.word("HERE IT COMES!", 960, 260, 100, RED, u)
    elif u < CATCH_L:
        q = (u - BUMP_L) / (CATCH_L - BUMP_L)
        fx, fy = arc((tx - 160, FL - 140), (1200, FL - 450), q, 200)
        sc.actor("frog", "frog", fx, fy, 0.42, z=9, noshadow=True, arm=150, arm_l=-150, mouth=0.9, rot=360 * q)
        q2 = clamp((u - BUMP_L - 0.3) / (CATCH_L - BUMP_L - 0.3)); hz_at(sc, 1500 - 300 * q2, FL - 330 * ease(q2), z=8, mirror=True, twirl=1.0, arm=150, arm_l=-150, look=(-30, -20))
        if u - BUMP_L < 1.4: sc.word("BUMP! WHEEE!", 900, 250, 110, ORANGE, u - BUMP_L)
    else:
        q = u - CATCH_L; dq = clamp(q / (HEAD_L - CATCH_L))
        hx_, hf = 1200 - 260 * dq + 100 * math.sin(q * 1.6) * (1 - dq), FL - 330 + 330 * ease(dq)
        hz_at(sc, hx_ + (180 if dq >= 1 else 0), hf, z=8, mirror=True, twirl=1.0 if dq < 1 else 0.0, arm=150, arm_l=-150, laugh=q > 1.0)
        if u < HEAD_L:
            sc.actor("frog", "frog", hx_ - 130, hf - 120, 0.42, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
            if DOWN_TXT[0] < q < DOWN_TXT[1]: sc.word("SAFE AND SOUND!", 960, 230, 100, HZC, q - DOWN_TXT[0])
        else:
            qq = clamp((u - HEAD_L) / 0.7); fx, fy = arc((hx_ + 50, hf - 120), (PX, hy - 175), qq, 160)
            sc.actor("frog", "frog", fx, fy if qq < 1 else hy - 175 - 8 * abs(math.sin(u * 5)), 0.42, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
            if qq >= 1 and u < HEAD_L + 2.6: sc.word("ON PAPA'S HEAD!", 960, 230, 100, GREEN, u - HEAD_L - 0.7)
    sc.actor("papa", "papa", PX, hop(u, 6, 30) if HEAD_L + 1.4 < u < HEAD_L + 3 else FL, PS, z=4, mirror=False, arm=170 if u > CATCH_L else 30, arm_l=-170 if u > CATCH_L else -30,
             laugh=u > HEAD_L + 0.6, look=(40, -40), brows=1 if u < CATCH_L else 0)
    sc.actor("kid", "kid", 380, hop(u, 7, 40) if HEAD_L + 0.8 < u < HEAD_L + 4 else FL, KS, z=5, mirror=False, arm=150 if u > 1.0 else 40, arm_l=-150 if u > 1.0 else -30, laugh=u > HEAD_L + 0.6, look=(30, -40))
    sc.actor("star", "star", 1000 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_L + 1.4: sc.over.append(lambda img, d: [heart(d, 500 + 90 * k, 560 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
DOWN_TXT = (3.0, 5.6)

# ---------------- FINAL: one toy each, BEEP at the counter, play together ----------------
@v
def V_final(sc):
    u, t = sc.u, sc.t; sc.counter = u < 8.6; sc.stand = u >= 8.6; sc.pin = t * 3
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    hy = B.head_y(PS, FL)
    if u < 8.6:
        P.update(x=760, mirror=False, look=(40, 0)); Kd.update(x=400, mirror=False); Hz.update(x=1700, mirror=True, laugh=True); F.update(x=560)
        items = [("ball", 1.0), ("block", 1.8), ("teddy", 2.6)]
        for k, (kind, st) in enumerate(items):
            if u > st:
                q = clamp((u - st) / 0.5); x_ = 1190 + 115 * k; y_ = FL - 420 - 30 * (1 - q)
                def dr(img, d, kind=kind, x_=x_, y_=y_, k=k):
                    if kind == "ball": ball(d, x_, y_, 40, BALLC[0])
                    elif kind == "block": block(d, x_, y_, 0.55, BLUE, "A")
                    else: teddy(d, x_, y_ - 20, 0.45)
                sc.over.append(dr)
                if u < st + 1.0: sc.word(["A BALL!", "A BLOCK!", "A TEDDY!"][k], 1250, 330, 90, RC[k], u - st)
        if 6.8 < u < 8.4: sc.word("BEEP!", 1450, 330, 130, GREEN, u - 6.8); P.update(arm=150, arm_l=-40, laugh=True)
        for nm in ("kid", "papa"): sc.A[nm].update(laugh=True) if u > 3.6 else None
    else:
        r = u - 8.6
        P.update(x=760, mirror=False); Kd.update(x=380, mirror=False); Hz.update(x=1330, mirror=False); F.update(x=560)
        bb = abs(math.sin(r * 3.2)); sc.over.append(lambda img, d: ball(d, 470, FL - 40 - 260 * bb, 40, BALLC[0]))
        sc.over.append(lambda img, d: [block(d, 1060, FL - 60 - 120 * k, 1.0, RC[k], LET[k]) for k in range(min(4, int(r / 0.8) + 1))])
        Kd.update(arm=150 - 60 * bb, arm_l=-60, laugh=True, look=(20, -30)); P.update(arm=95, arm_l=-95, laugh=True, look=(40, 10))
        Hz.update(twirl=1.0 if 2.4 < r < 5.6 else 0.0, arm=150, arm_l=-150, laugh=True)
        if 0.2 < r < 2.4: sc.word("LET'S PLAY!", 960, 230, 120, RED, r - 0.2)
        if r > 6.0: cheer(sc, "kid", u); P.update(arm=150, arm_l=-150)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pin = t * 5
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 780), ("hazel", 1120))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x + 40 * math.sin(u * 1.5 + i), arm=[150, 95, 30, 95][st], arm_l=[-30, -95, -150, -95][st], laugh=True, tilt=[12, 0, -12, 0][st])
        sc.A[nm].update(feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    sc.A["hazel"].update(twirl=1.0 if (u % 4) < 2 else 0.0)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "WIND-UP DANCE!", u + 0.4, HZC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["CLICK!", "CLACK!", "SPIN!"][j], 960, 200, 120, [GREEN, ORANGE, BLUE][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.pin = t * 4
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 420), ("papa", 780)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["hazel"].update(x=1120 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, twirl=1.0 if int(ph / 4) % 2 else 0.0, laugh=True, arm=150, arm_l=-150)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    for j in range(3):
        bx_ = 200 + 1500 * ((j * 0.37 + t * 0.05) % 1.0); by_ = 170 + 140 * abs(math.cos(ph * math.pi / 2 + j))
        sc.over.append(lambda img, d, bx_=bx_, by_=by_, j=j: ball(d, bx_, by_, 34, BALLC[j + 2]))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "TOY PARTY!", u + 0.4, HZC, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.pin = t * 2
    sc.A["papa"].update(x=780); sc.A["kid"].update(x=420); sc.A["frog"].update(x=600)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["hazel"].update(x=1120, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Look first, gentle hands... see you soon!", 60, HZC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _store_bg(cx, cy, blur=3):
    img = STORE.copy(); d = ImageDraw.Draw(img)
    for k, (px_, py_) in enumerate(((1490, 560), (1540, 520), (1590, 565))): pinwheel(d, px_, py_, 50, 0.5 * k)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """SPRINGY PAPA?! - Papa popping out of the giant jack-in-the-box on a spring."""
    img = _store_bg(1000, 420); d = ImageDraw.Draw(img)
    jx, base = 980, 1100; top = base - 230
    jack_box(d, jx, base, 2.2, 1.0); spring(d, jx, top - 120, top + 20, 70)
    _stick(img, B.char_layer("papa", 0.78, mirror=False, mouth=0.9, arm=165, arm_l=-165, brows=1), jx, top - 80, 12, rot=8); d = ImageDraw.Draw(img)
    jack_box(d, jx, base, 2.2, 1.0, True)
    K.confetti(d, jx, 300, 0.25, 30, seed=5)
    S.hazel_sticker(img, 0.55, 1730, 1080, 12, t=0.05, twirl=1.0, arm=150, arm_l=-150, mouth=0.6); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    _stick(img, B.frog_img(0.5, 0.0), 1420, 420, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SPRINGY", "PAPA?!"], 360, 30, [150, 180], [PURP, RED])
    B.bubble(d, 1640, 90, "POP!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """BUBBLE PAPA?! - Papa floating inside a giant soap bubble."""
    img = _store_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.8, mirror=False, laugh=True, arm=165, arm_l=-165), 960, 1000, 12, rot=-6); d = ImageDraw.Draw(img)
    img = bubble_layer(img, 960, 640, 400, 0.3); d = ImageDraw.Draw(img)
    for j, (bx_, by_, r_) in enumerate(((1380, 300, 70), (560, 260, 50), (1450, 760, 40))): img = bubble_layer(img, bx_, by_, r_, 0.3)
    d = ImageDraw.Draw(img)
    S.hazel_sticker(img, 0.55, 1730, 1080, 12, t=0.05, twirl=1.0, arm=150, arm_l=-150, mouth=0.6); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BUBBLE", "PAPA?!"], 360, 30, [160, 180], [TEAL, BLUE])
    B.bubble(d, 1640, 90, "FLOAT!", PURP, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """BLOCK PAPA! - a tower of letter blocks on Papa's head, balls bouncing."""
    img = _store_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.85, mirror=True, laugh=True, arm=170, arm_l=-170), 980, 1230, 12); d = ImageDraw.Draw(img)
    block_hat(d, dict(x=980, s=0.85, feet=1230), 0.3, 4)
    for j, (bx_, by_) in enumerate(((560, 420), (1400, 320), (1300, 700))): ball(d, bx_, by_, 60, BALLC[j])
    S.hazel_sticker(img, 0.55, 1730, 1080, 12, t=0.6, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BLOCK", "PAPA!"], 360, 30, [170, 180], [ORANGE, BLUE])
    B.bubble(d, 1640, 90, "A-B-C!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_toy_store_mix_up", (W, H))
