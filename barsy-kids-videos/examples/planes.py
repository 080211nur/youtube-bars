"""Papa's Paper Airplane Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-29, second long video of the day: Hazel the
Squirrel returns, AT HOME).
Setting: AT HOME a sunny PLAYROOM (striped wall, a big window on the right with a tree outside, a green couch, a craft
table with a paper stack, a toy basket with a teddy bear), the house strip (kitchen / hall / laundry, fort.strip_bg)
for the chase.
Story: paper airplane day! PLAN paper / fold / throw / ZOOM = PLANE DAY! -> Papa's first plane flops straight down...
tap-tap on the window: HAZEL! "Twirly-whirly... WHOOSH!" her wind makes the plane loop round the room -> SONG 1 "Fold
and Fly" -> count 5 planes -> TRY 1 Papa folds a GIANT plane and folds HIMSELF into it = PLANE PAPA -> TRY 2 a big
throw, the plane boomerangs and sticks on his forehead = UNICORN PAPA -> call & response FOLD! THROW! ZOOM! -> which
paper hat is Froggy under? -> TRY 3 Hazel blows a whole stack of planes, they all stick in Papa's fur = SPIKY PAPA
(hook) -> sub BONK -> TRY 4 Papa launches from the couch, BOING, he flips into the toy basket = TEDDY PAPA -> sad ->
Hazel's tips: FOLD neatly / THROW gently / AIM up / TOGETHER -> SONG 2 "Ten Little Planes" -> TWIST Froggy rides the
best plane out of the playroom -> CHASE through the house (toy truck HOP, shelf DUCK, sock SLIDE, laundry basket =
SOCK PAPA) -> QUIZ "Which one can FLY?" -> the plane loops back, Hazel twirls up, catches Froggy, the plane lands on
Papa's nose -> five planes fly together -> airplane dance -> reprise party -> outro.
Hook (first 5 s): SPIKY PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import long_kit as LK
import fort as FT
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
swish, twirl, whirr, chitter = LK.swish, LK.twirl, LK.whirr, LK.chitter
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
HZC = LK.HZC
PCOL = [(255, 255, 255), (255, 220, 90), (140, 200, 255), (255, 160, 190), (170, 230, 140), (255, 180, 110)]
COUCH = (90, 170, 130); COUCH_D = (60, 130, 95)
WOOD = (200, 150, 100); WOOD2 = (160, 110, 70)

W, H = 1920, 1080
FL = 950
PX, PS = 860, 0.74
BX, KS = 300, 0.62
FX, FS = 470, 0.5
NX, NS = 1170, 0.42                 # Hazel
WIN = (1330, 170, 1760, 560)        # the big window (right)
SHADOW = (175, 125, 85)

mel = S.mel
SONG1 = [
    mel("Fold it once and fold it twice,", "C5 D5 E5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Pa ~per plane looks ver ~y nice!", "E5 F5 G5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Hold it up and let it go,", "G5 A5 B5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Zoom! It's fly ~ing high and low!", "A5 G5 F5 E5 F5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ha ~zel twirls and blows the air,", "E5 G5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Loop the loop up ev ~'ry ~where!", "F5 A5 C6 D6 C6 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Fold and fly, and fold and fly,", "G5 E5 G5 E5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Pa ~per planes up in the sky!", "C6 B5 A5 G5 A5 B5 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, pa ~per planes take off,", "C5 E5 G5 G5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, gli ~ding nice and soft!", "D5 F5 A5 A5 F5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, loop ~ing round the room,", "E5 G5 B5 B5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Ha ~zel's tail goes zoom, zoom, zoom!", "C6 C6 B5 A5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they fly so high,", "G5 G5 C6 D6 E6 D6 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, wave them good ~bye!", "B5 C6 D6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the planes from one to ten,", "F5 A5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go fold and fly a ~gain!", "E5 F5 G5 C6 B5 D6 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Pa ~per planes, let's touch the sky!", "C6 B5 A5 G5 C6 D6 C6", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 108, 120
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
STACK3, BLOW3, HIT3, SPIKY3 = 0.6, 2.0, 3.4, 4.2        # try3 (the plane storm)
HOOK_BEAT, HOOK_U = "try3", 3.6
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "SPIKY PAPA!", BLUE, 900, 560, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Paper airplane day!"), ("open", 3.8, "papa", "Let's fold!"), ("open", 7.0, "kid", "And make them ZOOM!"),
    ("plan", 0.6, "papa", "Paper, fold..."), ("plan", 4.4, "kid", "...throw..."), ("plan", 8.4, "star", "And ZOOM!"),
    ("meet", 0.4, "papa", "Go, little plane!"), ("meet", 2.8, "kid", "It fell down..."), ("meet", 4.6, "kid", "Who's knocking?"),
    ("meet", 6.6, "hazel", "It's me, Hazel!"), ("meet", 9.2, "hazel", "Twirly-whirly... WHOOSH!"), ("meet", 13.0, "papa", "A loop-the-loop!"),
    ("count", 0.6, "hazel", "Count our planes!"), ("count", 9.0, "kid", "FIVE planes!"),
    ("try1", 0.2, "papa", "A GIANT plane!"), ("try1", 4.4, "papa", "Fold, fold, fold..."), ("try1", 8.4, "kid", "Papa IS the plane!"),
    ("try1", 11.0, "hazel", "A PLANE PAPA!"), ("try1", 13.8, "frog", "Ribbit! Fly, Papa!"), ("try1", 17.0, "papa", "Vroooom!"),
    ("try2", 0.2, "papa", "A super throw!"), ("try2", 3.6, "kid", "It's coming back!"), ("try2", 7.6, "kid", "On Papa's head!"),
    ("try2", 10.4, "hazel", "A UNICORN PAPA!"), ("try2", 14.0, "papa", "Neigh! Ha ha!"), ("try2", 17.2, "kid", "Ha ha ha!"),
    ("callresp", 0.6, "hazel", "Say it with us!"), ("callresp", 4.6, "hazel", "Now THROW!"), ("callresp", 8.6, "kid", "And... ZOOM!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "hazel", "Under a hat!"), ("froggy", 7.0, "hazel", "Which hat?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "hazel", "Chit-chit!"),
    ("try3", 0.2, "papa", "All the planes!"), ("try3", 7.6, "kid", "Papa is SPIKY!"),
    ("try3", 10.0, "hazel", "Oops! Too much wind!"), ("try3", 12.6, "frog", "Ribbit! Pokey!"), ("try3", 15.4, "papa", "I'm a porcupine!"),
    ("try3", 18.4, "hazel", "Let me help!"),
    ("try4", 0.4, "papa", "Launch from the couch!"), ("try4", 4.2, "kid", "Boing! Boing!"), ("try4", 7.6, "kid", "Papa's in the toys!"),
    ("try4", 10.0, "frog", "Ribbit! A teddy hat!"), ("try4", 12.6, "hazel", "A TEDDY PAPA!"), ("try4", 15.6, "papa", "Hello, Teddy!"),
    ("sad", 1.0, "papa", "Planes are too tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "hazel", "Four easy tips!"), ("lesson", 3.6, "hazel", "Fold neat, throw gently..."), ("lesson", 7.2, "hazel", "...aim up, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "hazel", "Let's count planes!"),
    ("twist", 0.6, "kid", "The best plane!"), ("twist", 2.6, "frog", "Ribbit! I'm the pilot!"), ("twist", 5.6, "kid", "It's flying away!"),
    ("twist", 8.6, "papa", "Froggy, come back!"), ("twist", 11.6, "hazel", "Follow that plane!"), ("twist", 13.8, "hazel", "Chit-chit... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "hazel", "A truck! HOP!"), ("chase", 12.4, "kid", "A shelf!"),
    ("chase", 16.6, "hazel", "DUCK!"), ("chase", 22.0, "kid", "Socks!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "hazel", "The laundry! Look out!"), ("chase", 36.6, "papa", "Socks on my ears!"), ("chase", 40.4, "hazel", "Back to the playroom!"),
    ("land", 0.8, "kid", "Here it comes!"), ("land", 3.4, "hazel", "Twirly-whirly!"), ("land", 7.4, "kid", "Hazel got Froggy!"),
    ("land", 10.4, "hazel", "Safe and sound!"), ("land", 14.2, "papa", "Thank you, Hazel!"),
    ("final", 0.6, "hazel", "Fold neat!"), ("final", 3.6, "kid", "Aim up!"), ("final", 7.0, "papa", "Gently... TOGETHER!"),
    ("final", 11.0, "hazel", "Look at them go!"), ("final", 15.4, "kid", "Best plane day ever!"),
    ("dance", 1.8, "hazel", "Airplane dance!"), ("dance", 5.0, "kid", "Wings out!"), ("dance", 9.2, "hazel", "Chit-chit!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def plane(d, x, y, s=1.0, rot=0.0, col=PCOL[0]):
    """a paper airplane (side-ish view), nose to the right at rot = 0; (x, y) = centre."""
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    top = [P(-90, -10), P(95, 0), P(-70, -42)]
    bot = [P(-90, -10), P(95, 0), P(-60, 22), P(-80, 6)]
    dk = tuple(int(v * 0.8) for v in col)
    d.polygon(bot, fill=dk, outline=OUTL); d.line(bot + bot[:1], fill=OUTL, width=max(2, int(4 * s)))
    d.polygon(top, fill=col, outline=OUTL); d.line(top + top[:1], fill=OUTL, width=max(2, int(4 * s)))
    d.line([P(-88, -10), P(92, 0)], fill=OUTL, width=max(2, int(3 * s)))
def giant_plane_on(d, a, t):
    """PLANE PAPA: Papa folded into a giant paper plane - wings out on both sides, nose in front, face visible."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74; mir = -1 if a.get("mirror") else 1
    cy = hy + 230 * sc_; fl = 6 * math.sin(t * 8)
    wing_l = [(x - 40 * sc_, cy - 60 * sc_), (x - 470 * sc_, cy - 230 * sc_ + fl), (x - 420 * sc_, cy - 120 * sc_ + fl), (x - 40 * sc_, cy + 50 * sc_)]
    wing_r = [(x + 40 * sc_, cy - 60 * sc_), (x + 470 * sc_, cy - 230 * sc_ - fl), (x + 420 * sc_, cy - 120 * sc_ - fl), (x + 40 * sc_, cy + 50 * sc_)]
    for wpts in (wing_l, wing_r):
        d.polygon(wpts, fill=(250, 250, 245), outline=OUTL); d.line(wpts + wpts[:1], fill=OUTL, width=6)
        d.line([wpts[0], ((wpts[1][0] + wpts[2][0]) / 2, (wpts[1][1] + wpts[2][1]) / 2)], fill=(200, 200, 205), width=4)
    body = [(x - 150 * sc_, hy + 170 * sc_), (x + 150 * sc_, hy + 170 * sc_), (x + 60 * sc_, f - 20), (x - 60 * sc_, f - 20)]
    d.polygon(body, fill=(255, 255, 250), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=6)
    d.line([(x, hy + 175 * sc_), (x, f - 25)], fill=(200, 200, 205), width=4)
    for k in range(3): d.ellipse([x - 12 * sc_, hy + (240 + 70 * k) * sc_, x + 12 * sc_, hy + (264 + 70 * k) * sc_], fill=(140, 200, 255), outline=OUTL, width=2)
def unicorn_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    plane(d, x + 10 * sc_, hy - 230 * sc_, 1.3 * sc_, -1.45 + 0.05 * math.sin(t * 6), PCOL[1])
    for k in range(3): B.star(d, x + 120 * math.cos(t * 4 + k * 2.1) * sc_, hy - 300 * sc_ + 25 * math.sin(t * 4 + k * 2.1), 14, PINK)
SPIKES = [(-1.9, 0.95), (-1.5, 1.0), (-1.1, 1.0), (-0.7, 0.95), (-0.3, 0.9), (0.2, 0.9), (0.6, 0.95), (-2.3, 0.9), (-2.7, 0.95),
          (3.1, 0.95), (2.6, 0.95), (1.0, 1.0), (1.4, 1.0), (1.9, 1.0), (2.2, 1.0)]
def spiky_on(d, a, t, k=1.0):
    """SPIKY PAPA: lots of paper planes stuck nose-first in his fur, sticking out all round like a porcupine."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    n = int(len(SPIKES) * k)
    for j, (ang, rr) in enumerate(SPIKES[:n]):
        cy = hy + 140 * sc_ if ang < 0 else hy + 300 * sc_
        rx, ry = 250 * sc_ * rr, (230 if ang < 0 else 300) * sc_ * rr
        px_, py_ = x + rx * math.cos(ang), cy + ry * math.sin(ang)
        wob = 0.08 * math.sin(t * 6 + j)
        plane(d, px_ + 45 * sc_ * math.cos(ang), py_ + 45 * sc_ * math.sin(ang), 0.9 * sc_, ang + math.pi + wob, PCOL[j % 6])
def teddy(d, x, y, s=1.0, rot=0.0):
    """a teddy bear sitting (centre of the head at (x, y))."""
    c, cd = (190, 130, 80), (150, 95, 55)
    d.ellipse([x - 70 * s, y + 40 * s, x + 70 * s, y + 190 * s], fill=c, outline=OUTL, width=4)
    for sx in (-1, 1): d.ellipse([x + sx * 60 * s - 26 * s, y - 70 * s, x + sx * 60 * s + 26 * s, y - 18 * s], fill=c, outline=OUTL, width=4)
    d.ellipse([x - 65 * s, y - 60 * s, x + 65 * s, y + 60 * s], fill=c, outline=OUTL, width=4)
    d.ellipse([x - 30 * s, y + 5 * s, x + 30 * s, y + 45 * s], fill=(240, 210, 170), outline=OUTL, width=3)
    d.ellipse([x - 10 * s, y + 8 * s, x + 10 * s, y + 22 * s], fill=OUTL)
    for sx in (-1, 1): d.ellipse([x + sx * 25 * s - 7 * s, y - 20 * s, x + sx * 25 * s + 7 * s, y - 6 * s], fill=OUTL)
    d.polygon([(x - 26 * s, y + 52 * s), (x, y + 64 * s), (x - 26 * s, y + 76 * s)], fill=RED, outline=OUTL); d.polygon([(x + 26 * s, y + 52 * s), (x, y + 64 * s), (x + 26 * s, y + 76 * s)], fill=RED, outline=OUTL)
def toy_basket(d, x, base, s=1.0, toys=True):
    if toys:
        teddy(d, x - 60 * s, base - 260 * s, 0.6 * s)
        d.ellipse([x + 20 * s, base - 250 * s, x + 110 * s, base - 160 * s], fill=RED, outline=OUTL, width=4)
        d.rectangle([x + 60 * s, base - 300 * s, x + 130 * s, base - 200 * s], fill=YEL, outline=OUTL, width=4)
    d.rounded_rectangle([x - 190 * s, base - 200 * s, x + 190 * s, base], radius=int(20 * s), fill=(110, 160, 230), outline=OUTL, width=6)
    for k in range(3): d.line([(x - 180 * s, base - 160 * s + 50 * k * s), (x + 180 * s, base - 160 * s + 50 * k * s)], fill=(80, 130, 200), width=5)
def basket_front(d, x, base, s=1.0):
    d.rounded_rectangle([x - 190 * s, base - 200 * s, x + 190 * s, base], radius=int(20 * s), fill=(110, 160, 230), outline=OUTL, width=6)
    for k in range(3): d.line([(x - 180 * s, base - 160 * s + 50 * k * s), (x + 180 * s, base - 160 * s + 50 * k * s)], fill=(80, 130, 200), width=5)
def paper_hat(d, x, base, s=1.0, col=RED, lift=0.0, wig=0.0):
    y = base - 240 * s * lift
    pts = [(x - 120 * s + wig, y), (x + 120 * s + wig, y), (x + wig, y - 190 * s)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=6)
    d.rectangle([x - 128 * s + wig, y - 30 * s, x + 128 * s + wig, y], fill=tuple(min(255, int(v * 1.15)) for v in col), outline=OUTL, width=4)
    B.star(d, x + wig, y - 95 * s, 24 * s, YEL)
def couch(d, x0, x1, base):
    d.rounded_rectangle([x0, base - 330, x1, base - 140], radius=40, fill=COUCH, outline=OUTL, width=6)
    d.rounded_rectangle([x0 + 20, base - 170, x1 - 20, base - 60], radius=30, fill=COUCH, outline=OUTL, width=6)
    for k in range(3):
        cx0 = x0 + 40 + (x1 - x0 - 80) * k / 3; cx1 = x0 + 40 + (x1 - x0 - 80) * (k + 1) / 3
        d.rounded_rectangle([cx0 + 6, base - 200, cx1 - 6, base - 140], radius=24, fill=(120, 195, 150), outline=OUTL, width=4)
    for xx in (x0 - 20, x1 - 70):
        d.rounded_rectangle([xx, base - 250, xx + 90, base - 60], radius=30, fill=COUCH_D, outline=OUTL, width=6)
    for xx in (x0 + 30, x1 - 50): d.rectangle([xx, base - 60, xx + 20, base - 20], fill=WOOD2, outline=OUTL, width=3)
def table(d, x, base, stack=12, w=230):
    d.rectangle([x - w, base - 260, x + w, base - 230], fill=WOOD, outline=OUTL, width=5)
    for xx in (x - w + 20, x + w - 44): d.rectangle([xx, base - 230, xx + 24, base], fill=WOOD2, outline=OUTL, width=4)
    for k in range(stack): d.rectangle([x - 130 + 2 * (k % 3), base - 262 - 7 * k, x - 10 + 2 * (k % 3), base - 256 - 7 * k], fill=PCOL[k % 6], outline=OUTL, width=2)
    d.rectangle([x + 40, base - 330, x + 70, base - 262], fill=RED, outline=OUTL, width=3); d.rectangle([x + 90, base - 320, x + 120, base - 262], fill=BLUE, outline=OUTL, width=3)
def socks_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (dx, dy, r, c) in enumerate(((-150, -150, -0.6, RED), (150, -150, 0.6, BLUE), (0, -240, 0.1, YEL), (-200, 150, -1.2, GREEN), (210, 200, 1.0, PINK))):
        cx_, cy_ = x + dx * sc_, hy + dy * sc_; ca, sa_ = math.cos(r + 0.1 * math.sin(t * 5 + j)), math.sin(r + 0.1 * math.sin(t * 5 + j))
        pts = [(cx_ - 20 * ca + 0 * sa_, cy_ - 20 * sa_), (cx_ + 20 * ca, cy_ + 20 * sa_)]
        d.line([(cx_ - 50 * sa_ * sc_, cy_ + 50 * ca * sc_), (cx_ + 30 * sa_ * sc_, cy_ - 30 * ca * sc_)], fill=OUTL, width=int(46 * sc_))
        d.line([(cx_ - 50 * sa_ * sc_, cy_ + 50 * ca * sc_), (cx_ + 30 * sa_ * sc_, cy_ - 30 * ca * sc_)], fill=c, width=int(34 * sc_))
        d.ellipse([cx_ - 50 * sa_ * sc_ - 30 * sc_, cy_ + 50 * ca * sc_ - 22 * sc_, cx_ - 50 * sa_ * sc_ + 30 * sc_, cy_ + 50 * ca * sc_ + 22 * sc_], fill=c, outline=OUTL, width=4)

# ---------------- backgrounds ----------------
def make_room(sun=False):
    img = Image.new("RGB", (W, H), (255, 240, 220)); d = ImageDraw.Draw(img); FT.wall(d, (235, 245, 255), (222, 236, 252))
    x0, y0, x1, y1 = WIN
    d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=(255, 255, 255), outline=OUTL, width=5)
    sky_ = B.gradient(x1 - x0, y1 - y0, (120, 195, 250), (215, 240, 255)).convert("RGB"); img.paste(sky_, (x0, y0)); d = ImageDraw.Draw(img)
    K.cloud(d, x0 + 120, y0 + 90, 0.45); d.ellipse([x1 - 120, y0 + 30, x1 - 30, y0 + 120], fill=(255, 220, 90), outline=(255, 190, 60), width=5)
    d.rectangle([x0, y1 - 110, x1, y1], fill=(120, 195, 100))
    d.rectangle([x0 + 250, y1 - 250, x0 + 280, y1 - 100], fill=(130, 90, 60)); d.ellipse([x0 + 160, y1 - 380, x0 + 370, y1 - 210], fill=(235, 140, 50), outline=OUTL, width=3)
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=10); d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=10)
    d.rectangle([x0 - 40, y1 + 10, x1 + 40, y1 + 34], fill=(255, 255, 255), outline=OUTL, width=4)
    for sx, xx in ((-1, x0 - 30), (1, x1 + 30)):
        d.polygon([(xx - 50, y0 - 50), (xx + 50, y0 - 50), (xx + 30 * sx + 25, y1 + 70), (xx - 35 + 30 * sx, y1 + 70)], fill=(255, 190, 80), outline=OUTL)
    d.rectangle([x0 - 110, y0 - 60, x1 + 110, y0 - 40], fill=WOOD2, outline=OUTL, width=3)
    # garland of paper planes on a string + pictures
    d.line([(60, 110), (640, 160), (1180, 110)], fill=OUTL, width=3)
    for k in range(9): plane(d, 100 + 125 * k, 125 + 30 * math.sin(k * 0.7), 0.45, 0.3 * math.sin(k), PCOL[(k + 1) % 6])
    d.rectangle([140, 260, 420, 470], fill=(255, 250, 235), outline=WOOD2, width=12); plane(d, 280, 365, 1.0, -0.3, PCOL[2])
    d.rectangle([520, 280, 720, 440], fill=(255, 250, 235), outline=WOOD2, width=12); B.star(d, 620, 360, 50, YEL)
    FT.floor(d, 830, (215, 165, 115))
    d.ellipse([560, 915, 1700, 1065], fill=(110, 160, 230), outline=OUTL, width=5); d.ellipse([640, 935, 1620, 1045], fill=(160, 200, 245))
    if sun:
        for k in range(14):
            a_ = k * math.pi / 7; cx_, cy_ = x1 - 75, y0 + 75
            d.line([(cx_ + 60 * math.cos(a_), cy_ + 60 * math.sin(a_)), (cx_ + 85 * math.cos(a_), cy_ + 85 * math.sin(a_))], fill=(255, 210, 80), width=5)
    return img
ROOM = make_room(); _SUN = {}
def strip_bg(scroll):
    img = FT.strip_bg(scroll); d = ImageDraw.Draw(img)
    return img

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def zoom(mix, st, amp=0.1): mix.add(st, S.whistle_slide(700, 1500, 0.5, amp))
def fold(mix, st, amp=0.1, n=2):
    for k in range(n): mix.add(st + 0.18 * k, S.whoosh(0.12, amp, False, seed=int(st * 11 + k) % 40 + 2))
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.3); mix.chime(T + 1.0, (1318.5, 1568.0, 2093.0), 0.08)
    zoom(mix, T + 2.0, 0.08); fold(mix, T + 4.2, 0.1, 3); mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
FLOP_M, KNOCK_M, IN_M, TW_M = 1.0, 4.2, 5.6, 9.2
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + FLOP_M, "happy", 0.3, 112); zoom(mix, T + 0.4, 0.08); mix.add(T + FLOP_M, S.whistle_slide(1200, 300, 0.6, 0.1)); mix.thud(T + FLOP_M + 0.7, 0.15)
    ST.bed(mix, T + FLOP_M + 0.8, T + KNOCK_M, "sad", 0.25, 90)
    for k in range(3): mix.tone(T + KNOCK_M + 0.25 * k, 420, 0.08, 0.2, "wood")
    ST.bed(mix, T + KNOCK_M + 0.8, T + 17, "happy", 0.34, 116); chitter(mix, T + IN_M, 0.1, 4); mix.boing(T + IN_M + 0.5, 0.3)
    twirl(mix, T + TW_M, 0.22); whirr(mix, T + TW_M + 1.6, 2.2, 0.06)
    for k in range(4): zoom(mix, T + TW_M + 1.2 + 0.6 * k, 0.06)
    mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["hazel"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 0: fold(mix, L["t0"], 0.06, 2)
        if L["li"] in (3, 5): zoom(mix, L["t0"] + 0.2, 0.06)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); fold(mix, T + st - 0.3, 0.06, 1)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
UNF1, WRAP1, DONE1, FROG1 = 1.2, 4.2, 6.4, 12.8
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WRAP1, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + UNF1, S.whoosh(0.6, 0.15, True, seed=4))
    ST.bed(mix, T + WRAP1, T + DONE1, "sneaky", 0.3, 104)
    for k in range(6): fold(mix, T + WRAP1 + 0.35 * k, 0.12, 1)
    mix.add(T + DONE1 - 0.3, whoa(3), 0.7, mouth="papa"); mix.pop(T + DONE1, 0.4)
    ST.bed(mix, T + DONE1, T + 21, "happy", 0.3, 116); mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): zoom(mix, T + 15.0 + 0.8 * k, 0.05)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
THROW2, BACK2, STICK2 = 1.4, 3.4, 5.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + THROW2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + THROW2, S.whoosh(0.4, 0.2, True, seed=6)); zoom(mix, T + THROW2 + 0.2, 0.1)
    ST.bed(mix, T + THROW2, T + STICK2, "sneaky", 0.3, 104); mix.add(T + BACK2, S.whistle_slide(1500, 700, 1.0, 0.1))
    mix.thud(T + STICK2, 0.3); mix.boing(T + STICK2, 0.4); mix.add(T + STICK2 + 0.2, whoa(4), 0.6, mouth="papa")
    ST.bed(mix, T + STICK2 + 0.6, T + 21, "happy", 0.3, 112); mix.chime(T + 10.4, (1568.0, 2093.0, 2637.0), 0.1)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); chimes(mix, T + 16.8, 0.12)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): fold(mix, T + 1.6 + 0.6 * k, 0.1, 1)
    for k in range(3): mix.add(T + 5.6 + 0.8 * k, S.whoosh(0.35, 0.12, True, seed=k + 5))
    for k in range(3): zoom(mix, T + 9.6 + 0.9 * k, 0.1)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
HATS = [820, 1090, 1360]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); chitter(mix, T + 14.4, 0.1, 4)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + BLOW3, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.1, 0.5); fold(mix, T + STACK3, 0.1, 4)
    twirl(mix, T + BLOW3 - 0.4, 0.18); whirr(mix, T + BLOW3, HIT3 - BLOW3 + 0.6, 0.14); ST.bed(mix, T + BLOW3, T + SPIKY3, "chase", 0.32)
    for k in range(12): mix.add(T + BLOW3 + 0.1 * k, S.whistle_slide(900 + 60 * (k % 4), 1600, 0.25, 0.04))
    for k in range(10): mix.tone(T + HIT3 + 0.07 * k, 500 + 70 * (k % 5), 0.06, 0.12, "wood")
    mix.add(T + HIT3 + 0.3, whoa(6), 0.8, mouth="papa"); mix.thud(T + HIT3 + 0.7, 0.3)
    ST.bed(mix, T + SPIKY3, T + 22, "happy", 0.3, 112); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(T + 12.4, 0.4); twirl(mix, T + 18.4, 0.12); chimes(mix, T + 19.4, 0.12)
    for k in range(4): mix.clap(T + 20.0 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
CLIMB4, JUMP4, FLIP4, LAND4 = 1.0, 3.0, 5.0, 6.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + FLIP4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): mix.boing(T + JUMP4 + 0.5 * k, 0.25)
    mix.add(T + FLIP4, S.whistle_slide(500, 1600, 0.8, 0.1)); mix.add(T + FLIP4 + 0.2, whoa(5), 0.8, mouth="papa")
    mix.thud(T + LAND4, 0.35); mix.boing(T + LAND4 + 0.1, 0.2)
    ST.bed(mix, T + LAND4 + 0.4, T + 19, "happy", 0.3, 112); mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("FOLD it neatly", 1.0, 3.0), ("THROW it gently", 3.6, 5.0), ("AIM a little up", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); chitter(mix, T + 1.2, 0.08, 3); twirl(mix, T + 18.4, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["hazel"] * 2 + ["all"] * 6, chords=("C", "F", "G", "C"))
    for k, ht in enumerate(CL_T): zoom(mix, ht, 0.04); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPON_U, GO_U, AWAY_U = 2.0, 4.6, 8.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + GO_U, "happy", 0.32, 112); mix.boing(T + HOPON_U, 0.5)
    twirl(mix, T + GO_U - 1.0, 0.14); zoom(mix, T + GO_U, 0.14); mix.add(T + GO_U + 0.6, S.whistle_slide(700, 1700, 1.0, 0.08))
    ST.bed(mix, T + GO_U, T + AWAY_U, "sneaky", 0.3, 104)
    for k in range(3): zoom(mix, T + GO_U + 1.2 + 0.8 * k, 0.08)
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); chitter(mix, T + 13.8, 0.12, 4)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.whistle_slide(600, 1400, 0.8, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su + 0.1, S.whoosh(0.5, 0.15, False, seed=17))
    chitter(mix, T + 40.4, 0.12, 4); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
IN_L, UP_L, CATCH_L, HEAD_L = 0.0, 2.4, 4.4, 11.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + CATCH_L, "chase", 0.3); zoom(mix, T + 0.4, 0.12); twirl(mix, T + UP_L, 0.18); whirr(mix, T + UP_L + 1.0, 6.0, 0.06)
    mix.pop(T + CATCH_L, 0.4); chitter(mix, T + CATCH_L + 0.2, 0.1, 3)
    ST.bed(mix, T + CATCH_L, T + HEAD_L, "calm", 0.3, 100)
    for k in range(6): mix.tone(T + 5.6 + 0.9 * k, NOTE[["G6", "E6", "D6", "C6", "A5", "G5"][k]], 0.25, 0.06, "glock")
    zoom(mix, T + HEAD_L - 0.6, 0.1); mix.boing(T + HEAD_L, 0.4); chimes(mix, T + HEAD_L + 0.2, 0.14)
    ST.bed(mix, T + HEAD_L, T + 18, "happy", 0.3, 116); mix.add(T + HEAD_L + 1.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k in range(6): fold(mix, T + 0.6 + 0.5 * k, 0.07, 1)
    for k in range(5): zoom(mix, T + 7.4 + 0.3 * k, 0.08)
    twirl(mix, T + 9.0, 0.12); mix.chime(T + 10.6, (1318.5, 1568.0, 2093.0, 2637.0), 0.12)
    mix.add(T + 15.8, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 16.4 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(7): zoom(mix, T + 0.5 + 2 * k, 0.06)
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
    sc.sun = False; sc.gplane = False; sc.uni = False; sc.spiky = 0.0; sc.socks = False; sc.hzfly = False
    sc.couch = True; sc.table = True; sc.stack = 12; sc.basket = True
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    if sc.sun:
        if "s" not in _SUN: _SUN["s"] = make_room(True)
        img = _SUN["s"].copy()
    else: img = ROOM.copy()
    d = ImageDraw.Draw(img)
    if sc.couch: couch(d, 330, 1010, FL - 110)
    if sc.table: table(d, 1500, FL - 60, sc.stack)
    if sc.basket: toy_basket(d, 160, FL - 60, 0.8)
    return img
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5 or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.gplane: giant_plane_on(d, a, t)
    if sc.uni: unicorn_on(d, a, t)
    if sc.spiky > 0: spiky_on(d, a, t, sc.spiky)
    if sc.socks: socks_on(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "hazel" and (sc.hzfly or a.get("twirl", 0) > 0.5):
        hx = hx - 420 if hx > 700 else hx + 420; hy = max(hy, 330)
    if who == "papa" and (sc.uni or sc.spiky > 0): hy -= 130
    return hx, max(150, hy)
def hover_y(t): return 40 + LK.hover(t, 14, 2.6)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("PLANE DAY!", 1000, 300, 110, BLUE, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    q = (u * 0.35) % 1.0; px_, py_ = 200 + 1500 * q, 380 + 80 * math.sin(q * 6.3)
    sc.over.append(lambda img, d: plane(d, px_, py_, 1.1, 0.4 * math.cos(q * 6.3), PCOL[1]))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Paper Planes!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0:
        for j in range(3): d.rectangle([cx - 45 + 6 * j, cy - 40 + 6 * j, cx + 45 + 6 * j, cy + 40 + 6 * j], fill=PCOL[j], outline=OUTL, width=3)
    elif k == 1:
        d.polygon([(cx - 50, cy + 40), (cx + 50, cy + 40), (cx, cy - 40)], fill=(255, 255, 255), outline=OUTL); d.line([(cx, cy - 40), (cx, cy + 40)], fill=OUTL, width=3)
    elif k == 2:
        d.ellipse([cx - 30, cy + 10, cx + 10, cy + 50], fill=(240, 240, 240), outline=OUTL, width=3); plane(d, cx + 20, cy - 20, 0.5, -0.4, PCOL[2])
    elif k == 3:
        plane(d, cx, cy, 0.6, -0.2, PCOL[1])
        for j in range(3): d.line([(cx - 90 - 10 * j, cy + 10 + 12 * j), (cx - 50 - 10 * j, cy + 6 + 12 * j)], fill=OUTL, width=3)
    else: plane(d, cx - 10, cy + 10, 0.55, -0.3, PCOL[3]); heart(d, cx + 50, cy - 40, 18)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["PAPER", "FOLD", "THROW", "ZOOM!", "PLANE DAY!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= PLANE DAY!", 80, BLUE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=330, look=(40, 0)); P.update(x=760, look=(40, 0), mirror=False); sc.A["frog"].update(x=470)
    hy = B.head_y(PS, FL)
    # Papa's first plane flops straight down
    if u < FLOP_M + 0.8:
        if u < FLOP_M: px_, py_, r_ = 860 + 300 * u / FLOP_M, hy + 150 - 40 * u, -0.1
        else: q = (u - FLOP_M) / 0.8; px_, py_, r_ = 1160 + 60 * q, hy + 110 + (FL - hy - 120) * q * q, 0.2 + 1.2 * q
        sc.over.append(lambda img, d: plane(d, px_, py_, 1.0, r_, PCOL[0]))
        P.update(arm=150, arm_l=-30) if u < 0.5 else None
    elif u < TW_M + 0.4: sc.over.append(lambda img, d: plane(d, 1220, FL - 10, 1.0, 0.15, PCOL[0]))
    if FLOP_M + 0.6 < u < KNOCK_M: P.update(brows=2, look=(40, 30)); Kd.update(brows=2); sc.word("FLOP...", 1220, 700, 80, (120, 120, 140), u - FLOP_M - 0.6)
    # tap-tap on the window, Hazel peeks in, hops down
    x0, y0, x1, y1 = WIN
    if KNOCK_M < u < IN_M:
        hz_at(sc, x0 + 120, y1 + 20, s=NS * 0.9, z=0, look=(-30, 10), mirror=True, arm=150, arm_l=-30, laugh=u > KNOCK_M + 0.8)
        sc.word("TAP-TAP!", x0 + 200, y0 + 40, 90, HZC, u - KNOCK_M)
        Kd.update(look=(60, -20), arm=150, arm_l=-30)
    elif u >= IN_M:
        q = u - IN_M
        if q < 0.8: x_, f_ = arc((x0 + 120, y1 + 20), (1250, FL), q / 0.8, 160)
        else: x_, f_ = 1250, FL
        tw = 1.0 if TW_M < u < TW_M + 3.6 else 0.0
        hz_at(sc, x_, f_, z=5, mirror=True, twirl=tw, laugh=0.8 < q < 3.6 and not tw, look=(-30, 0), arm=150 if tw else 30, arm_l=-150 if tw else -30)
        if q < 2.0: sc.word("HAZEL!", 1250, 300, 120, HZC, q)
        if tw:
            r = u - TW_M; ang = r * 2.2
            lx, ly = 960 + 420 * math.cos(ang), 230 + 110 * math.sin(ang)
            sc.over.append(lambda img, d: plane(d, lx, ly, 1.2, ang + math.pi / 2, PCOL[0]))
            sc.under.append(lambda img, d: LK.wind(d, 1180, FL - 300, 800, 420, 0.9, t, 260))
            if r < 1.6: sc.word("TWIRLY-WHIRLY...", 1100, 200, 90, HZC, r)
            else: sc.word("LOOP-THE-LOOP!", 960, 200, 110, BLUE, r - 1.6)
            Kd.update(arm=170, arm_l=-170, laugh=True, look=(30, -40)); P.update(arm=150, arm_l=-150, mouth=0.8, look=(30, -40))
    if 13.0 < u < 15.0: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    if u > 14.4: Kd.update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Hz = sc.A["hazel"]; Hz.update(x=1160 + 30 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    for j in range(3):
        ang = t * 1.2 + j * 2.1; lx, ly = 960 + 650 * math.cos(ang), 230 + 70 * math.sin(ang)
        sc.over.append(lambda img, d, lx=lx, ly=ly, ang=ang, j=j: plane(d, lx, ly, 1.0, ang + math.pi / 2, PCOL[j + 1]))
    if li in (4, 5):
        Hz.update(twirl=1.0, laugh=False, mouth=0.6, arm=150, arm_l=-150)
        sc.under.append(lambda img, d: LK.wind(d, 1000, FL - 280, 500, 360, 0.8, t, 240, leaves=False))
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
            q = clamp((u - st + 0.6) / 0.6); ex, ey = arc((1240, 640), (ROW[k], 520), q, 140)
            sc.over.append(lambda img, d, ex=ex, ey=ey, k=k: plane(d, ex, ey + 6 * math.sin(t * 3 + k), 0.9, -0.1, PCOL[k + 1]))
        if st < u < st + 1.4: sc.word(str(k + 1), ROW[k], 400, 110, RC[k], u - st)
        if st - 0.6 < u < st: sc.A["papa"].update(arm=150, arm_l=-60)
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: plane(d, x, cy, 0.35, -0.2, PCOL[2])))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 280), "5 planes!", 100, BLUE, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the GIANT plane folds Papa into it = PLANE PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=260); F.update(x=380); Hz.update(x=1650, mirror=True)
    badge_ui(sc, 1, "THE GIANT PLANE!", BLUE, None if u < 19.0 else False)
    P.update(x=860, mirror=False, look=(30, 20))
    if u < WRAP1:
        k = clamp((u - UNF1) / 0.8)
        def sheet(img, d):
            w_, h_ = 80 + 360 * k, 60 + 260 * k
            d.polygon([(860 - w_, FL - 20), (860 + w_, FL - 20), (860 + w_ - 20, FL - 20 - h_ * 0.3), (860 - w_ + 20, FL - 20 - h_ * 0.3)], fill=(250, 250, 245), outline=OUTL)
        sc.under.append(sheet)
        P.update(arm=95, arm_l=-95)
        if u > UNF1: sc.word("A GIANT PAPER!", 960, 300, 100, BLUE, u - UNF1)
    elif u < DONE1:
        r = u - WRAP1; sw = math.sin(r * 9)
        P.update(arm=95 + 60 * sw, arm_l=-95 + 60 * sw, tilt=10 * sw, mouth=0.8)
        sc.over.append(lambda img, d: [d.polygon([(860 - 300 + 60 * j + 30 * math.sin(r * 7 + j), FL - 500 + 90 * j), (860 + 300 - 60 * j, FL - 520 + 100 * j + 30 * math.cos(r * 7 + j)), (860, FL - 300 + 40 * j)], fill=(250, 250, 245), outline=OUTL) for j in range(3)])
        sc.word("FOLD, FOLD, FOLD!", 960, 260, 100, ORANGE, r % 1.2)
        Kd.update(arm=150, arm_l=-150, mouth=0.8, brows=1)
    else:
        r = u - DONE1; sc.gplane = True
        run = r > 6.0
        P.update(x=860 + (300 * math.sin((r - 6.0) * 0.9) if run else 0), feet=FL - (20 * abs(math.sin(r * 7)) if run else 0), arm=95, arm_l=-95, laugh=r > 1.4, blink=r < 0.5,
                 mirror=run and math.cos((r - 6.0) * 0.9) < 0, mouth=0.8 if r < 1.2 else None, tilt=10 * math.sin(r * 2) if run else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.4: sc.shake = 4
        if 0.6 < r < 4.4 and not sc.hook: sc.word("PLANE PAPA!", 960, 240, 130, BLUE, r - 0.6)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: Hz.update(laugh=True, arm=170, arm_l=-170)
        if run and r < 11: sc.word("VROOOM!", 1400, 300, 100, RED, (r - 6.0) % 1.8)
        if u > FROG1:
            q = u - FROG1; hy2 = B.head_y(PS, P["feet"])
            fx, fy = arc((380, FL + 5), (P["x"], hy2 - 175), clamp(q / 0.8), 300)
            F.update(x=fx if q < 0.8 else P["x"], feet=fy if q < 0.8 else hy2 - 175 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.8)

# ---------------- TRY 2: the boomerang throw -> the plane sticks on his forehead = UNICORN PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=260); F.update(x=380); Hz.update(x=1650, mirror=True)
    badge_ui(sc, 2, "THE BIG THROW!", YEL, None if u < 19.0 else False)
    P.update(x=760, mirror=False, look=(40, -10)); hy = B.head_y(PS, FL)
    if u < THROW2:
        P.update(arm=-60 + 200 * clamp((u - 0.4) / 1.0), arm_l=-40)
        sc.over.append(lambda img, d: plane(d, 760 + 130, hy + 100 - 120 * clamp((u - 0.4) / 1.0), 1.1, -0.3, PCOL[1]))
        if u > 0.4: sc.word("A SUPER THROW!", 960, 300, 100, ORANGE, u - 0.4)
    elif u < STICK2:
        r = u - THROW2; ang = r / (STICK2 - THROW2) * 2 * math.pi
        lx, ly = 1250 + 400 * math.sin(ang - 0.6) - 60 * r, 420 - 180 * math.sin(ang / 2) + 40 * r
        if r > (STICK2 - THROW2) - 0.6:
            q = (r - (STICK2 - THROW2) + 0.6) / 0.6; lx, ly = lx + (770 - lx) * q, ly + (hy - 230 - ly) * q
        sc.over.append(lambda img, d: plane(d, lx, ly, 1.1, ang + math.pi + 0.3, PCOL[1]))
        P.update(arm=150, arm_l=-40, laugh=r < 1.5, look=(40, -40))
        if r < 1.6: sc.word("ZOOOM!", 1300, 260, 120, BLUE, r)
        elif r < 3.4: sc.word("IT'S COMING BACK!", 960, 260, 100, RED, r - 1.6); P.update(mouth=0.9, brows=1, laugh=False); Kd.update(arm=170, arm_l=-170, mouth=0.9)
    else:
        r = u - STICK2; sc.uni = True
        P.update(arm=150 if r > 2 else 60, arm_l=-150 if r > 2 else -60, blink=r < 0.6, brows=1 if r < 2.0 else 0, laugh=r > 2.6, tilt=8 * math.sin(r * 5) * max(0, 1 - r / 2), look=(0, -40))
        if r < 0.5: sc.shake = 6; sc.word("BOINK!", 900, 220, 130, RED, r)
        if 0.6 < r < 4.2 and not sc.hook: sc.word("UNICORN PAPA!", 1150, 300, 110, PINK, r - 0.6)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: Hz.update(laugh=True, arm=170, arm_l=-170)
        if 14.0 - STICK2 < r: P.update(feet=FL - 40 * abs(math.sin(r * 4)), arm=95, arm_l=-95)
        if r > 6.0: F.update(feet=FL + 5 - abs(math.sin(u * 5)) * 60, laugh=True)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "FOLD!", 170, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "THROW!", 170, RED, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "ZOOM!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, HZC, y=300))
    for nm in ("kid", "papa", "hazel"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 8); a_.update(arm=40 + 30 * sw, arm_l=-40 + 30 * sw, mouth=0.8)
        if 5.4 < u < 8.4: q = (u - 5.4) % 1.0; a_.update(arm=-40 + 200 * q, arm_l=-40, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=95, arm_l=-95, tilt=16 * math.sin(u * 3), laugh=True)
    if 9.4 < u < 13.4:
        for j in range(4):
            q = ((u - 9.4) * 0.5 + j * 0.25) % 1.0
            sc.over.append(lambda img, d, q=q, j=j: plane(d, -100 + 2100 * q, 420 + 120 * math.sin(q * 7 + j), 1.0, 0.3 * math.cos(q * 7 + j), PCOL[j + 1]))

def hats_x(u):
    if 4.0 < u < 7.0:
        q = u - 4.0; return [x + 130 * math.sin(q * 3.3 + i * 2.1) for i, x in enumerate(HATS)]
    return list(HATS)
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Hz = sc.A["hazel"]
    sc.A["papa"].update(x=520, look=(40, -20)); Hz.update(x=1700, look=(-30, 10), mirror=True); sc.A["kid"].update(x=200, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; hx_ = hats_x(u)
    def hts(img, d):
        for i, x in enumerate(hx_): paper_hat(d, x, FL + 10, 1.0, [RED, YEL, BLUE][i], lift if i == 1 else 0.0, 10 * math.sin(t * 25) if (wig and i == 2) else 0)
    sc.over.append(hts)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (HATS[1], FL - 60), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=HATS[1], feet=FL - 10 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", HATS[1], 340, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, HATS[1], 600, u - 11.6, 26, seed=4))
    if 4.0 < u < 7.0: sc.word("SHUFFLE, SHUFFLE!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which hat is Froggy under?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, HATS[i], 640, 90, [RED, ORANGE, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", HATS[2], 600, 90, PINK, u - 10.4)
    if u > 13.6: Hz.update(laugh=True)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: Hazel blows the whole stack of planes -> they all stick in Papa's fur = SPIKY PAPA (hook) ----------------
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=280); F.update(x=420); Hz.update(x=1700, mirror=True)
    badge_ui(sc, 3, "THE PLANE STORM!", RED, None if u < 20.0 else False)
    P.update(x=900, mirror=False, look=(40, 0))
    sc.stack = 2
    if u < BLOW3:
        sc.over.append(lambda img, d: [plane(d, 1500 - 60 + 30 * (j % 3), FL - 330 - 26 * j, 0.7, 0.0, PCOL[j % 6]) for j in range(8)])
        if u > STACK3: sc.word("A HUNDRED PLANES!", 1100, 280, 90, BLUE, u - STACK3)
        P.update(arm=150, arm_l=-150, laugh=True)
    elif u < SPIKY3:
        r = u - BLOW3; Hz.update(twirl=1.0, arm=150, arm_l=-150, mouth=0.7)
        sc.under.append(lambda img, d: LK.wind(d, 1650, FL - 300, 950, FL - 380, 1.0, t, 320, leaves=False))
        hy = B.head_y(PS, FL)
        for j in range(15):
            q = clamp((r - 0.08 * j) / (HIT3 - BLOW3)); ang, rr = SPIKES[j]
            tx, ty = 900 + 250 * rr * math.cos(ang), (hy + 140 if ang < 0 else hy + 300) + (230 if ang < 0 else 300) * rr * math.sin(ang)
            lx, ly = 1500 + (tx - 1500) * q, FL - 330 - 26 * (j % 8) + (ty - FL + 330 + 26 * (j % 8)) * q - 160 * math.sin(math.pi * q)
            if q < 1: sc.over.append(lambda img, d, lx=lx, ly=ly, j=j, q=q: plane(d, lx, ly, 0.8, math.pi + 0.3 * math.sin(q * 9 + j), PCOL[j % 6]))
        sc.spiky = clamp((r - (HIT3 - BLOW3)) / 0.8)
        P.update(arm=170, arm_l=-170, mouth=0.9, brows=1, tilt=-6 * math.sin(r * 9) if r > HIT3 - BLOW3 else 0)
        if r < 1.4: sc.word("TWIRLY-WHIRLY!", 1250, 330, 100, HZC, r)
        else: sc.word("POKE! POKE! POKE!", 900, 300, 110, RED, r - 1.4); sc.shake = 4
        Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
    else:
        r = u - SPIKY3; sc.spiky = 1.0 if u < 18.6 else max(0.0, 1 - (u - 18.6) / 1.4)
        P.update(arm=150 + 15 * math.sin(r * 5), arm_l=-150 - 15 * math.sin(r * 5), tilt=6 * math.sin(r * 4), mouth=0.8 if r < 1.6 else None, laugh=r > 4.0, blink=r < 0.4)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 0.4 < r < 4.2 and not sc.hook: sc.word("SPIKY PAPA!", 1250, 300, 130, BLUE, r - 0.4)
        if r > 1.2: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        Hz.update(arm=170, arm_l=-60, mouth=0.6, brows=1) if r < 8 else Hz.update(laugh=True, arm=170, arm_l=-170)
        if 12.0 < u:
            q = u - 12.0; hy = B.head_y(PS, P["feet"])
            fx, fy = arc((420, FL + 5), (900 + 30, hy - 230), clamp(q / 0.7), 300)
            F.update(x=fx if q < 0.7 else 930, feet=fy if q < 0.7 else hy - 225 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.7, mouth=0.8 if 0.7 < q < 1.3 else None)
            if F.get("mouth") is None: F.pop("mouth", None)
            if 0.7 < q < 2.2: sc.word("POKEY!", 1250, 220, 100, GREEN, q - 0.7)
        if 15.4 < u < 18.0: P.update(look=(-30, -10))
        if u > 18.4:
            Hz.update(twirl=1.0, arm=150, arm_l=-150, laugh=False, mouth=0.5)
            sc.under.append(lambda img, d: LK.wind(d, 1620, FL - 300, 1000, FL - 400, 0.9, t, 220, leaves=False))
            k = clamp((u - 18.6) / 1.4)
            sc.over.append(lambda img, d: [plane(d, 900 - 200 * k - 300 * k * k + 60 * j, 600 - 250 * k + 50 * j, 0.8, math.pi, PCOL[j % 6]) for j in range(5)] if 0 < k < 1 else None)
            if u > 19.6: P.update(laugh=True, arm=170, arm_l=-170)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: couch launch -> BOING -> into the toy basket = TEDDY PAPA ----------------
BASK = 1320
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=1060); Hz.update(x=1720, mirror=True)
    badge_ui(sc, 4, "THE COUCH LAUNCH!", TEAL, None if u < 17.0 else False)
    sc.basket = False; sc.table = False
    sc.under.append(lambda img, d: toy_basket(d, BASK, FL + 10, 1.3, u < LAND4))
    if u < CLIMB4: P.update(x=500, mirror=False, look=(40, -10), arm=150, arm_l=-40)
    elif u < JUMP4:
        q = clamp((u - CLIMB4) / 0.7); P.update(x=500 + 100 * q, feet=FL - 190 * q, mirror=False, arm=150, arm_l=-40, z=1)
        sc.over.append(lambda img, d: plane(d, 600 + 100 * q + 190, B.head_y(PS, FL - 190 * q) + 190, 1.0, -0.2, PCOL[3]))
        if u > 1.8: sc.word("READY... LAUNCH!", 1150, 360, 100, TEAL, u - 1.8)
    elif u < FLIP4:
        r = u - JUMP4; bh = abs(math.sin(r * math.pi / 0.5)) * (120 + 60 * r)
        P.update(x=600, feet=FL - 190 - bh, mirror=False, arm=170, arm_l=-170, laugh=True, noshadow=True)
        sc.word("BOING! BOING!", 1150, 330, 110, PURP, r % 1.0)
        Kd.update(arm=170, arm_l=-170, mouth=0.9)
    elif u < LAND4:
        r = (u - FLIP4) / (LAND4 - FLIP4); x_, f_ = arc((600, FL - 190), (BASK, FL - 40), r, 170)
        P.update(x=x_, feet=f_, rot=-360 * r, cy=f_ - 270, mouth=0.9, brows=1, arm=170, arm_l=-170, mirror=False, noshadow=True)
        sc.word("WHOOOA!", 960, 230, 120, RED, u - FLIP4)
    else:
        r = u - LAND4
        P.update(x=BASK, feet=FL - 40, mirror=False, arm=150 if r > 1.0 else 95, arm_l=-150 if r > 1.0 else -95, laugh=r > 2.0, blink=r < 0.5, z=1, noshadow=True,
                 mouth=0.8 if r < 1.6 else None, look=(-20, -30))
        if P.get("mouth") is None: P.pop("mouth", None)
        hy = B.head_y(PS, FL - 40)
        def front(img, d):
            basket_front(d, BASK, FL + 10, 1.3)
            teddy(d, BASK + 10, hy - 200 + 4 * math.sin(t * 5), 0.7)
            d.ellipse([BASK - 250, FL - 330, BASK - 160, FL - 240], fill=RED, outline=OUTL, width=4)
            d.rectangle([BASK + 170, FL - 360, BASK + 240, FL - 250], fill=YEL, outline=OUTL, width=4)
        sc.mid.append(front)
        if r < 0.5: sc.shake = 5; sc.over.append(lambda img, d: K.confetti(d, BASK, FL - 300, r, 20, seed=7))
        if 0.8 < r < 4.6 and not sc.hook: sc.word("TEDDY PAPA!", 900, 260, 120, (170, 110, 60), r - 0.8)
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        Hz.update(laugh=r > 1.0, arm=170, arm_l=-170)
        if u > 15.6: P.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["hazel"].update(x=1270, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)
    sc.over.append(lambda img, d: plane(d, 1000, FL - 10, 1.0, 0.2, PCOL[0]))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Hz = sc.A["hazel"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    Hz.update(x=1270, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=820); Kd.update(x=520); sc.A["frog"].update(x=650)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6:
        k = clamp((u - 1.0) / 2.0); sc.over.append(lambda img, d: d.polygon([(860 + 120 - 120 * k, 560), (860 + 120, 560 - 100 * k), (860 + 120 + 120 * k, 560)], fill=(255, 255, 255), outline=OUTL))
        P.update(arm=95, arm_l=-95); sc.word("NEAT!", 1450, 300, 90, ORANGE, u - 1.0)
    elif 3.6 <= u < 5.4:
        q = clamp((u - 3.6) / 1.6); sc.over.append(lambda img, d: plane(d, 960 + 500 * q, 560 - 60 * q, 1.0, -0.1, PCOL[2])); P.update(arm=120, arm_l=-30)
        sc.word("GENTLY...", 1450, 300, 90, BLUE, u - 3.6)
    elif 5.4 <= u < 7.4:
        q = clamp((u - 5.4) / 1.8); sc.over.append(lambda img, d: plane(d, 960 + 600 * q, 560 - 260 * q + 100 * q * q, 1.0, -0.3 + 0.4 * q, PCOL[1])); P.update(arm=150, arm_l=-30)
        sc.word("AIM UP!", 1450, 260, 90, GREEN, u - 5.4)
    elif 7.4 <= u < 10.6: Hz.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Hz.update(laugh=True, twirl=1.0, arm=150, arm_l=-150)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 520 + 110 * k, 120
            if k < n: q = pop(t - CL_T[k], 0.3); plane(d, x, y, 0.45 * (0.6 + 0.4 * q), -0.2, PCOL[k % 6] if k % 6 else PCOL[2])
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    for k in range(n):
        ang = t * 0.9 + k * 0.63; lx, ly = 960 + 780 * math.cos(ang), 300 + 60 * math.sin(ang * 2)
        sc.over.append(lambda img, d, lx=lx, ly=ly, ang=ang, k=k: plane(d, lx, ly, 0.8, -math.sin(ang) * 0.5 + (math.pi if math.sin(ang) > 0 else 0), PCOL[k % 6] if k % 6 else PCOL[2]))
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x, laugh=True, arm=95, arm_l=-95, tilt=12 * math.sin(ph * math.pi / 2))
    sc.A["hazel"].update(x=1150, laugh=True, twirl=1.0, arm=150, arm_l=-150, feet=FL - hover_y(t))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 520 + 110 * k, 290, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L
    sc.hzfly = True

# ---------------- TWIST: Froggy rides the best plane out of the playroom ----------------
BEST = (1580, 560)
def best_xy(u):
    if u < GO_U: return BEST[0], BEST[1] + 6 * math.sin(u * 3), 0.0
    q = u - GO_U
    return BEST[0] - 160 * q * q * 0.6 + 120 * q, BEST[1] - 70 * q + 50 * math.sin(q * 2.5), 0.25 * math.sin(q * 3)
def big_plane(d, x, y, rot=0.0, s=1.0): plane(d, x, y, 2.2 * s, rot, PCOL[3])
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Hz = sc.A["hazel"]
    P.update(x=760); Kd.update(x=420); Hz.update(x=1050, mirror=False); F.update(x=580)
    sc.table = True
    lx, ly, rot = best_xy(u)
    if u > GO_U: lx = BEST[0] + 700 * (u - GO_U) * 0.5 * (u - GO_U) * 0.4 + 60 * (u - GO_U)
    if lx < W + 300: sc.over.append(lambda img, d: big_plane(d, lx, ly, rot))
    if u < HOPON_U: cheer(sc, "kid", u)
    elif u < HOPON_U + 0.8: fx, fy = arc((580, FL + 5), (BEST[0] - 40, BEST[1] - 40), (u - HOPON_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif lx < W + 200: F.update(x=lx - 40, feet=ly - 40, z=9, noshadow=True, arm=150, arm_l=-150, laugh=u < GO_U + 1.5, mouth=0.9 if u > GO_U + 1.5 else None)
    else: F.update(nodraw=True)
    if F.get("mouth") is None: F.pop("mouth", None)
    if HOPON_U + 0.8 < u < GO_U: sc.word("CAPTAIN FROGGY!", 1300, 330, 90, GREEN, u - HOPON_U - 0.8)
    if GO_U - 1.0 < u < GO_U + 0.6:
        Hz.update(twirl=1.0, arm=150, arm_l=-150); sc.under.append(lambda img, d: LK.wind(d, 1080, FL - 300, 1450, 620, 0.9, t, 200, leaves=False))
    if u > GO_U:
        if u < GO_U + 1.8: sc.word("ZOOOOM!", 900, 260, 140, BLUE, u - GO_U)
        elif u < AWAY_U + 1: sc.word("BYE-BYE, FROGGY!", 1150, 300, 100, GREEN, u - GO_U - 1.8)
        P.update(arm=170, arm_l=-60, look=(40, -20), brows=1, tilt=-6); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -20), laugh=False)
        Hz.update(mouth=0.8, shock=True) if u < GO_U + 3 else None
    if 11.6 < u < 14.0: Hz.update(laugh=True, arm=170, arm_l=-60, shock=False)
    if u > 14.0:
        P.update(x=760 + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=420 + 1800 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        Hz.update(x=1050 + 1300 * ease(clamp((u - 14.6) / 1.6)), run=1.0, mirror=False, shock=False)

# ---------------- chase through the house ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def plane_ahead(sc, x, u, t, y=420):
    yy = y + 50 * math.sin(t * 1.3)
    sc.back.append(lambda img, d: big_plane(d, x, yy, 0.15 * math.sin(t * 2), 0.8))
    sc.actor("frog", "frog", x - 30, yy - 30, 0.4, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def truck(d, x):
    d.rounded_rectangle([x - 180, FL - 160, x + 60, FL - 40], radius=20, fill=RED, outline=OUTL, width=6)
    d.rounded_rectangle([x + 60, FL - 200, x + 190, FL - 40], radius=20, fill=YEL, outline=OUTL, width=6)
    d.rectangle([x + 90, FL - 180, x + 170, FL - 120], fill=(200, 235, 255), outline=OUTL, width=4)
    for wx in (x - 110, x + 120): d.ellipse([wx - 45, FL - 85, wx + 45, FL + 5], fill=(60, 60, 70), outline=OUTL, width=5); d.ellipse([wx - 16, FL - 56, wx + 16, FL - 24], fill=(200, 200, 210))
def shelf(d, x):
    d.rectangle([x - 320, FL - 560, x + 320, FL - 520], fill=WOOD, outline=OUTL, width=5)
    for xx in (x - 300, x + 270): d.rectangle([xx, FL - 520, xx + 30, FL - 470], fill=WOOD2, outline=OUTL, width=3)
    for k in range(5): d.rectangle([x - 280 + 120 * k, FL - 640 + 10 * (k % 2), x - 200 + 120 * k, FL - 560], fill=RC[k], outline=OUTL, width=4)
def sock_pile(d, x):
    for k in range(7):
        cx_, cy_ = x - 200 + 66 * k, FL + 6 * math.sin(k * 2)
        d.rounded_rectangle([cx_ - 40, cy_ - 14, cx_ + 40, cy_ + 14], radius=14, fill=RC[k % 6], outline=OUTL, width=3)
def laundry(d, x):
    d.rounded_rectangle([x - 180, FL - 230, x + 180, FL], radius=24, fill=(240, 240, 245), outline=OUTL, width=6)
    for k in range(5): d.line([(x - 160 + 80 * k, FL - 210), (x - 160 + 80 * k, FL - 20)], fill=(200, 200, 215), width=6)
    for k in range(5): d.rounded_rectangle([x - 170 + 70 * k, FL - 280 + 15 * (k % 2), x - 100 + 70 * k, FL - 220], radius=14, fill=RC[k], outline=OUTL, width=3)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    plane_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], truck, "back", "HOP!", PURP), ("duck", EV[1][1], shelf, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], sock_pile, "under", "SLIDE!", ORANGE), ("bump", EV[3][1], laundry, "mid", "SOCKS!", PINK)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.socks = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("SOCK PAPA!", 1450, 430, 110, PINK, u - su - 0.3)
    hz_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=False, run=1.0, arm=95, arm_l=-95, tilt=-8)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT PLANE!", u + 0.3, RED, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0: plane(d, cx, cy, 0.9 * s, -0.2, PCOL[2])
    elif i == 1:
        d.rectangle([cx - 50 * s, cy - 70 * s, cx + 50 * s, cy - 50 * s], fill=WOOD, outline=OUTL, width=3)
        d.rectangle([cx - 60 * s, cy - 10 * s, cx + 60 * s, cy + 10 * s], fill=WOOD, outline=OUTL, width=3)
        for xx in (-55, 45): d.rectangle([cx + xx * s, cy - 60 * s, cx + (xx + 10) * s, cy + 70 * s], fill=WOOD2, outline=OUTL, width=2)
    else:
        d.polygon([(cx - 70 * s, cy + 40 * s), (cx + 70 * s, cy + 40 * s), (cx + 60 * s, cy - 20 * s), (cx - 60 * s, cy - 20 * s)], fill=(250, 210, 230), outline=OUTL)
        d.rectangle([cx - 60 * s, cy - 40 * s, cx + 60 * s, cy - 20 * s], fill=(255, 255, 255), outline=OUTL, width=3)
        d.ellipse([cx - 14 * s, cy - 70 * s, cx + 14 * s, cy - 42 * s], fill=RED, outline=OUTL, width=3)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.socks = True
    plane_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Which one can FLY?", 90, BLUE, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "A plane"), ("B", "A chair"), ("C", "A cake")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A PLANE! Zoom, zoom!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.hzfly = u < HEAD_L; sc.socks = u < HEAD_L
    hy = B.head_y(PS, FL)
    # the plane zooms back in from the left with Froggy; Hazel twirls up, catches Froggy, the plane lands on Papa's nose
    if u < CATCH_L:
        q = u / CATCH_L; lx, ly = -200 + 1400 * q, 250 + 50 * math.sin(q * 5)
        sc.over.append(lambda img, d: big_plane(d, lx, ly, 0.2 * math.sin(t * 3)))
        sc.actor("frog", "frog", lx - 40, ly - 40, 0.42, z=7, noshadow=True, arm=150, arm_l=-150, mouth=0.8)
        if u > UP_L: q2 = clamp((u - UP_L) / (CATCH_L - UP_L)); hz_at(sc, 1500 - 300 * q2, FL - 420 * ease(q2), z=8, mirror=True, twirl=1.0, arm=150, arm_l=-150, look=(-30, -20))
        else: hz_at(sc, 1500, FL, z=8, mirror=True, arm=150, arm_l=-150, look=(-30, -20))
        if u < 2.0: sc.word("HERE IT COMES!", 960, 240, 100, RED, u)
    else:
        q = u - CATCH_L; dq = clamp(q / (HEAD_L - CATCH_L))
        hx_, hf = 1200 + 150 * dq, FL - 420 + 420 * ease(dq)
        hz_at(sc, hx_, hf, z=8, mirror=True, twirl=1.0 if dq < 1 else 0.0, arm=150, arm_l=-150, laugh=q > 1.0)
        if u < HEAD_L: sc.actor("frog", "frog", hx_ - 130, hf - 120, 0.42, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        else: sc.actor("frog", "frog", hx_ - 200, FL + 5 - abs(math.sin(u * 5)) * 60, 0.5, z=9, laugh=True)
        # the empty plane glides round the room and lands on Papa's nose
        pq = clamp((u - CATCH_L) / (HEAD_L - CATCH_L)); ang = pq * 2 * math.pi
        px_, py_ = 960 + 520 * math.cos(ang + 0.5) * (1 - pq) + (PX + 70 - 960) * pq, 400 + 160 * math.sin(ang + 0.5) * (1 - pq) + (hy + 30 - 400) * pq
        sc.over.append(lambda img, d: plane(d, px_, py_, 1.2, 0.15 * math.sin(t * 4) + (math.pi if pq < 1 and math.sin(ang + 0.5) > 0 else 0) * 0, PCOL[3]))
        if DOWN_TXT[0] < q < DOWN_TXT[1]: sc.word("SAFE AND SOUND!", 960, 230, 100, HZC, q - DOWN_TXT[0])
        if u > HEAD_L and u < HEAD_L + 2.4: sc.word("BOOP!", PX + 200, 330, 120, PINK, u - HEAD_L)
    sc.actor("papa", "papa", PX, hop(u, 6, 30) if HEAD_L + 0.8 < u < HEAD_L + 3 else FL, PS, z=4, mirror=False, arm=170 if u > CATCH_L else 30, arm_l=-170 if u > CATCH_L else -30,
             laugh=u > HEAD_L + 0.6, look=(40, -40), brows=1 if u < CATCH_L else 0)
    sc.actor("kid", "kid", 520, hop(u, 7, 40) if HEAD_L + 0.8 < u < HEAD_L + 4 else FL, KS, z=5, mirror=False, arm=150 if u > 1.0 else 40, arm_l=-150 if u > 1.0 else -30, laugh=u > HEAD_L + 0.6, look=(30, -40))
    sc.actor("star", "star", 700 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_L + 1.4: sc.over.append(lambda img, d: [heart(d, 600 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
DOWN_TXT = (3.0, 5.6)

# ---------------- FINAL: fold neat, throw gently together -> five planes fly together ----------------
@v
def V_final(sc):
    u, t = sc.u, sc.t; sc.sun = u > 7.0
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    P.update(x=760, mirror=False); Kd.update(x=420, mirror=False); Hz.update(x=1100, mirror=False); F.update(x=580)
    if u < 7.0:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=95 + 30 * math.sin(t * 6), arm_l=-95 + 30 * math.sin(t * 6), laugh=True)
        if u > 3.6: P.update(arm=150, arm_l=-40); Kd.update(arm=150, arm_l=-40)
    else:
        r = u - 7.0
        for nm in ("kid", "papa", "hazel"): sc.A[nm].update(arm=150, arm_l=-150, laugh=True, look=(30, -40))
        for j in range(5):
            q = clamp((r - 0.8 * j) / 7.0); ang = q * 2.6 * math.pi
            lx, ly = 600 + 300 * j * 0 + 1100 * q + 0 * j, 560 - 340 * math.sin(math.pi * q) + 60 * j - 30 * math.sin(ang)
            lx = 300 + 1400 * q + 40 * j
            if 0 < q < 1: sc.over.append(lambda img, d, lx=lx, ly=ly, j=j, q=q: plane(d, lx, ly - 60 * j, 1.0, -0.3 + 0.6 * q, PCOL[j + 1]))
        if r > 2.0: Hz.update(twirl=1.0, arm=150, arm_l=-150); sc.under.append(lambda img, d: LK.wind(d, 1100, FL - 300, 1700, 300, 0.6, t, 200, leaves=False))
        if 0.2 < r < 3.0: sc.word("ONE, TWO, THREE... GO!", 1150, 180, 100, RED, r - 0.2)
        if r > 4.0: cheer(sc, "kid", u)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; sc.sun = True; cast(sc)
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 780), ("hazel", 1120))):
        sw = math.sin(u * math.pi * 1.0 + i)
        sc.A[nm].update(x=x + 40 * math.sin(u * 1.5 + i), arm=95, arm_l=-95, laugh=True, tilt=20 * sw)
        sc.A[nm].update(feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    sc.A["hazel"].update(twirl=1.0 if (u % 4) < 2 else 0.0, arm=150 if (u % 4) < 2 else 95, arm_l=-150 if (u % 4) < 2 else -95)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    for j in range(3):
        ang = u * 1.2 + j * 2.1; lx, ly = 960 + 650 * math.cos(ang), 230 + 70 * math.sin(ang)
        sc.over.append(lambda img, d, lx=lx, ly=ly, ang=ang, j=j: plane(d, lx, ly, 0.9, ang + math.pi / 2, PCOL[j + 1]))
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "AIRPLANE DANCE!", u + 0.4, HZC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["WINGS OUT!", "TILT!", "ZOOM!"][j], 960, 200, 120, [GREEN, ORANGE, BLUE][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; sc.sun = True; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 420), ("papa", 780)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["hazel"].update(x=1120 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, twirl=1.0 if int(ph / 4) % 2 else 0.0, laugh=True, arm=150, arm_l=-150)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    for j in range(2):
        ang = t * 1.0 + j * 3.1; lx, ly = 960 + 700 * math.cos(ang), 240 + 70 * math.sin(ang)
        sc.over.append(lambda img, d, lx=lx, ly=ly, ang=ang, j=j: plane(d, lx, ly, 0.9, ang + math.pi / 2, PCOL[j + 2]))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PLANE PARTY!", u + 0.4, HZC, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; sc.sun = True; cast(sc)
    sc.A["papa"].update(x=780); sc.A["kid"].update(x=420); sc.A["frog"].update(x=600)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["hazel"].update(x=1120, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Fold neat, aim up... see you soon!", 64, HZC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _room_bg(cx, cy, blur=3):
    img = make_room(True); d = ImageDraw.Draw(img); couch(d, 330, 1010, FL - 110); table(d, 1500, FL - 60, 6)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def _flying_planes(d, n=8, seed=3):
    rnd = random.Random(seed)
    for j in range(n): plane(d, rnd.uniform(150, W - 150), rnd.uniform(220, 760), rnd.uniform(0.9, 1.3), rnd.uniform(-0.6, 0.6) + (math.pi if j % 2 else 0), PCOL[j % 6])
def thumb_a(path):
    """SPIKY PAPA?! - Papa full of paper planes like a porcupine, Hazel twirling more planes at him."""
    img = _room_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.85, mirror=True, mouth=0.9, arm=165, arm_l=-165, brows=1), 980, 1230, 12); d = ImageDraw.Draw(img)
    spiky_on(d, dict(x=980, s=0.85, feet=1230), 0.3, 1.0)
    LK.wind(d, 1650, 600, 1250, 560, 1.0, 0.3, 260, leaves=False)
    for j in range(4): plane(d, 1300 + 60 * j, 480 + 50 * j, 1.0, math.pi + 0.2, PCOL[j + 1])
    S.hazel_sticker(img, 0.55, 1730, 1080, 12, t=0.05, twirl=1.0, arm=150, arm_l=-150, mouth=0.6); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    _stick(img, B.frog_img(0.5, 0.0), 1240, 430, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SPIKY", "PAPA?!"], 360, 30, [170, 180], [BLUE, RED])
    B.bubble(d, 1640, 90, "POKE!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """UNICORN PAPA?! - a paper plane stuck on Papa's forehead like a horn."""
    img = _room_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.9, mirror=True, laugh=True, arm=170, arm_l=-170), 980, 1230, 12); d = ImageDraw.Draw(img)
    unicorn_on(d, dict(x=980, s=0.9, feet=1230), 0.3)
    _flying_planes(d, 6, 4)
    S.hazel_sticker(img, 0.55, 1730, 1080, 12, t=0.6, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["UNICORN", "PAPA?!"], 360, 30, [150, 180], [PINK, BLUE])
    B.bubble(d, 1640, 90, "BOINK!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """PLANE PAPA! - Papa folded into a giant paper plane, Froggy riding on his head, planes everywhere."""
    img = _room_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.82, mirror=False, laugh=True, arm=95, arm_l=-95), 960, 1230, 12, rot=-8); d = ImageDraw.Draw(img)
    giant_plane_on(d, dict(x=960, s=0.82, feet=1230), 0.3)
    _stick(img, B.frog_img(0.55, 0.0), 960, 470, 10); d = ImageDraw.Draw(img)
    _flying_planes(d, 6, 9)
    S.hazel_sticker(img, 0.55, 1730, 1080, 12, t=0.05, twirl=1.0, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PLANE", "PAPA!"], 360, 30, [170, 180], [BLUE, ORANGE])
    B.bubble(d, 1640, 90, "VROOM!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_paper_airplane_mix_up", (W, H))
