"""Papa's Leaf Raking Mix-Up! (Meet Hazel the Squirrel) - 16:9 story cartoon, ~8 min (2026-12-29, first long video of
the day: debut of HAZEL THE SQUIRREL, whose fluffy tail TWIRLS like a propeller and makes a big WIND).
Setting: OUTDOORS an autumn BACKYARD (blue house on the left, white picket fence, a big orange OAK on the right with a
round knothole door = Hazel's home, a lawn full of red / orange / yellow leaves), the neighbourhood sidewalk strip for
the chase (garden.strip_bg + autumn leaves).
Story: leaf day! PLAN rake / pile / bag / JUMP = LEAF DAY! -> Papa rakes a teeny-tiny pile... acorns BONK on his head
-> chit-chit! a squirrel slides down the oak: "Twirly-whirly... WHOOSH!" her tail spins and the wind sweeps the whole
yard into a GIANT pile: meet Hazel -> SONG 1 "Crunchy Leaves" -> Hazel blows 5 leaves, we count -> TRY 1 Papa steps on
the rake, BONK, wobbles into the leaf bag = BAG PAPA -> TRY 2 the leaf blower pushes Papa backwards round the yard =
WINDY PAPA -> call & response RAKE! CRUNCH! JUMP! -> which leaf pile is Froggy in? -> TRY 3 Papa JUMPS into the pile,
the leaves spin into a tornado and he comes out covered head to toe = LEAF PAPA (hook) -> sub BONK -> TRY 4 the
wheelbarrow hits a pumpkin, Papa flips and lands IN it = WHEELBARROW PAPA -> sad -> Hazel's tips: rake SLOW / WATCH
your step / BAG it / TOGETHER -> SONG 2 "Leaf Count" -> TWIST a real gust lifts Froggy away on a giant leaf -> CHASE
along the sidewalk (pumpkin HOP, branch DUCK, wet-leaf SLIDE, hay bale = HAY PAPA) -> QUIZ "Where do squirrels live?"
-> Hazel twirls UP like a helicopter, catches Froggy and floats him down onto Papa's head -> rake together, the
BIGGEST pile, everyone JUMPS in -> twirl dance -> reprise party -> outro.
Hook (first 5 s): LEAF PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
swish, twirl, whirr, chitter = LK.swish, LK.twirl, LK.whirr, LK.chitter
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
HZC = LK.HZC
LEAFC = LK.LEAFC
LAWN = (135, 195, 95)
BAG = (200, 160, 105); BAG_D = (160, 120, 75)
PUMPK = (245, 135, 35)

W, H = 1920, 1080
FL = 950
PX, PS = 860, 0.74
BX, KS = 300, 0.62
FX, FS = 470, 0.5
NX, NS = 1170, 0.42                 # Hazel
OAKX = 1690                         # the oak with Hazel's knothole door
HOLE = (OAKX - 20, 520)
SHADOW = (105, 160, 75)

mel = S.mel
SONG1 = [
    mel("Crun ~chy leaves are fall ~ing down,", "E5 G5 A5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Red and gold all o ~ver town!", "D5 E5 G5 A5 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Rake them up in one big pile,", "C5 E5 G5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Jump right in and make a smile!", "A5 G5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ha ~zel twirls her fluf ~fy tail,", "G5 A5 C6 A5 G5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Whoosh! The leaves fly like a sail!", "C6 B5 A5 G5 E5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Crunch, crunch, crunch, jump up and down,", "E5 E5 E5 G5 A5 B5 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Crun ~chy leaves are fall ~ing down!", "B5 A5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, leaves fall from the tree,", "E5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, twirl ~ing down to me!", "F5 A5 D6 D6 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, red and yel ~low too,", "G5 B5 E6 E6 D6 C6 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Ha ~zel blows them right to you!", "A5 A5 G5 F5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, a crun ~chy heap,", "C6 C6 D6 E6 D6 C6 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, now JUMP and leap!", "A5 B5 C6 A5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Count the leaves from one to ten,", "E5 G5 B5 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go rake them all a ~gain!", "D5 E5 F5 G5 A5 B5 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Crun ~chy leaves, let's all jump down!", "E5 G5 A5 C6 B5 G5 C6", "1 .5 1 .5 .5 .5 4")]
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
RUN3, JUMP3, POOF3, DROP3, OUT3 = 0.6, 1.8, 2.6, 5.0, 5.6        # try3 (the leaf tornado)
HOOK_BEAT, HOOK_U = "try3", 5.2
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "LEAF PAPA!", ORANGE, 1120, 600, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "It's leaf day!"), ("open", 3.8, "papa", "Let's rake the leaves!"), ("open", 7.0, "kid", "And JUMP in the pile!"),
    ("plan", 0.6, "papa", "A rake, a big pile..."), ("plan", 4.4, "kid", "...a leaf bag..."), ("plan", 8.4, "star", "And a JUMP!"),
    ("meet", 0.4, "papa", "Done! A tiny pile..."), ("meet", 2.8, "papa", "Ouch! Acorns!"), ("meet", 4.6, "hazel", "Twirly-whirly... WHOOSH!"),
    ("meet", 8.2, "kid", "Who's that?!"), ("meet", 10.2, "hazel", "I'm Hazel! My tail makes wind!"), ("meet", 13.4, "papa", "What a BIG pile!"),
    ("count", 0.6, "hazel", "Count my leaves!"), ("count", 9.0, "kid", "FIVE leaves!"),
    ("try1", 0.2, "papa", "Rake, rake, rake!"), ("try1", 4.6, "kid", "Oh no, the rake!"), ("try1", 8.4, "kid", "Papa is in the bag!"),
    ("try1", 11.0, "hazel", "A BAG PAPA!"), ("try1", 13.8, "frog", "Ribbit! Hop, hop!"), ("try1", 17.0, "papa", "Ha ha! Boing!"),
    ("try2", 0.2, "papa", "My leaf blower!"), ("try2", 3.0, "kid", "Papa, look out!"), ("try2", 7.6, "papa", "Whoa! So windy!"),
    ("try2", 10.4, "hazel", "Gently, Papa!"), ("try2", 14.0, "papa", "My fur is all fluffy!"), ("try2", 17.2, "kid", "Ha ha ha!"),
    ("callresp", 0.6, "hazel", "Say it with us!"), ("callresp", 4.6, "hazel", "Now CRUNCH!"), ("callresp", 8.6, "kid", "And... JUMP!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "hazel", "In a leaf pile!"), ("froggy", 7.0, "hazel", "Which pile?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "hazel", "Chit-chit!"),
    ("try3", 0.2, "papa", "Here I come!"), ("try3", 7.6, "kid", "Papa is all leaves!"),
    ("try3", 10.0, "hazel", "A LEAF PAPA!"), ("try3", 12.6, "frog", "Ribbit! Crunchy!"), ("try3", 15.4, "papa", "Where's my face?"),
    ("try3", 18.4, "hazel", "There it is!"),
    ("try4", 0.4, "papa", "Into the wheelbarrow!"), ("try4", 4.2, "kid", "A pumpkin!"), ("try4", 7.6, "kid", "Papa flipped in!"),
    ("try4", 10.0, "frog", "Ribbit! Push him!"), ("try4", 12.6, "hazel", "WHEELBARROW PAPA!"), ("try4", 15.6, "papa", "Beep beep!"),
    ("sad", 1.0, "papa", "Leaves are too tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "hazel", "Four easy tips!"), ("lesson", 3.6, "hazel", "Rake slow, watch your step..."), ("lesson", 7.2, "hazel", "...bag it, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "hazel", "Let's count leaves!"),
    ("twist", 0.6, "kid", "The biggest pile!"), ("twist", 2.6, "frog", "Ribbit! I'm the king!"), ("twist", 5.6, "kid", "A big wind!"),
    ("twist", 8.6, "papa", "Froggy, come back!"), ("twist", 11.6, "hazel", "Follow that leaf!"), ("twist", 13.8, "hazel", "Chit-chit... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "hazel", "A pumpkin! HOP!"), ("chase", 12.4, "kid", "A branch!"),
    ("chase", 16.6, "hazel", "DUCK!"), ("chase", 22.0, "kid", "Wet leaves!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "hazel", "Hay! Look out!"), ("chase", 36.6, "papa", "I'm all hay!"), ("chase", 40.4, "hazel", "I'll fly! WHOOSH!"),
    ("land", 0.8, "kid", "Hazel can FLY!"), ("land", 3.4, "hazel", "Got you, Froggy!"), ("land", 7.4, "kid", "Down, down, down!"),
    ("land", 10.4, "hazel", "Twirly-whirly!"), ("land", 14.2, "papa", "You saved him!"),
    ("final", 0.6, "hazel", "Rake slow!"), ("final", 3.6, "kid", "Watch your step!"), ("final", 7.0, "papa", "Bag it... TOGETHER!"),
    ("final", 11.0, "hazel", "Ready? JUMP!"), ("final", 15.4, "kid", "Best leaf day ever!"),
    ("dance", 1.8, "hazel", "Twirl dance!"), ("dance", 5.0, "kid", "Spin! Spin!"), ("dance", 9.2, "hazel", "Chit-chit!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def leaf(d, x, y, s=1.0, rot=0.0, col=LEAFC[0]):
    """an autumn leaf (pointy oval + vein), centre (x, y)."""
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    pts = [P(-34, 0), P(-14, -16), P(8, -18), P(34, 0), P(8, 18), P(-14, 16)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(4 * s)))
    d.line([P(-40, 0), P(28, 0)], fill=tuple(int(v * 0.7) for v in col), width=max(2, int(4 * s)))
def pile(d, x, base, k=1.0, t=0.0, wig=0.0, seed=3, w=380):
    """a crunchy leaf pile (mound + leaves on it); k = size 0..1+."""
    if k <= 0.02: return
    rw, rh = w * k, 210 * k; wg = wig * 10 * math.sin(t * 25)
    d.pieslice([x - rw + wg, base - rh, x + rw + wg, base + rh], 180, 360, fill=(220, 120, 40), outline=OUTL, width=5)
    rnd = random.Random(seed)
    for j in range(int(26 * k) + 4):
        a_ = rnd.uniform(math.pi * 1.05, math.pi * 1.95); rr = rnd.uniform(0.15, 0.95)
        lx, ly = x + wg + rw * rr * math.cos(a_), base + rh * rr * math.sin(a_)
        leaf(d, lx, ly, 0.7 * max(0.5, k) + 0.2, rnd.uniform(0, 6.3), LEAFC[j % 4])
    d.line([(x - rw - 10, base), (x + rw + 10, base)], fill=OUTL, width=4)
def leaf_bag(d, x, base, s=1.0, wig=0.0, full=1.0):
    w, h = 150 * s, 300 * s
    d.polygon([(x - w, base), (x + w, base), (x + w * 0.92, base - h), (x - w * 0.92, base - h)], fill=BAG, outline=OUTL)
    d.line([(x - w, base), (x + w, base), (x + w * 0.92, base - h), (x - w * 0.92, base - h), (x - w, base)], fill=OUTL, width=6)
    d.rectangle([x - w * 0.92, base - h, x + w * 0.92, base - h + 40 * s], fill=BAG_D, outline=OUTL, width=4)
    for k in range(3): leaf(d, x - w * 0.5 + w * 0.5 * k, base - h + 6 * s, 0.9 * s, 0.6 * k + wig, LEAFC[k]) if full > 0.5 else None
    d.ellipse([x - 40 * s, base - h * 0.55, x + 40 * s, base - h * 0.3], fill=(250, 220, 170), outline=OUTL, width=3)
    leaf(d, x, base - h * 0.43, 0.6 * s, 0.3, ORANGE)
def blower(d, x, y, s=1.0, ang=0.0, on=False, t=0.0):
    """a (cartoon) leaf blower: green body at (x, y), the tube pointing at angle ang (radians, 0 = right)."""
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    tube = [P(30, -22), P(300, -14), P(300, 14), P(30, 22)]
    d.polygon(tube, fill=(240, 200, 60), outline=OUTL); d.line(tube + tube[:1], fill=OUTL, width=5)
    d.rounded_rectangle([x - 80 * s, y - 70 * s, x + 60 * s, y + 60 * s], radius=int(30 * s), fill=(70, 175, 90), outline=OUTL, width=5)
    d.ellipse([x - 50 * s, y - 40 * s, x + 30 * s, y + 40 * s], fill=(50, 130, 70), outline=OUTL, width=3)
    if on:
        for k in range(3):
            a_ = t * 20 + k * 2.1; d.line([(x - 10 * s, y), (x - 10 * s + 34 * s * math.cos(a_), y + 34 * s * math.sin(a_))], fill=(220, 240, 220), width=4)
def pumpkin(d, x, base, s=1.0, face=False):
    r = 90 * s
    for dx in (-0.55, 0.55, 0.0):
        d.ellipse([x + dx * r - r * 0.7, base - 1.5 * r, x + dx * r + r * 0.7, base], fill=PUMPK, outline=OUTL, width=5)
    d.rectangle([x - 10 * s, base - 1.75 * r, x + 10 * s, base - 1.4 * r], fill=(110, 150, 60), outline=OUTL, width=3)
    GD.leaf(d, x + 40 * s, base - 1.65 * r, 0.7 * s, 0.4)
    if face:
        for sx in (-1, 1): d.ellipse([x + sx * 34 * s - 9 * s, base - 0.95 * r - 12 * s, x + sx * 34 * s + 9 * s, base - 0.95 * r + 12 * s], fill=OUTL)
        d.arc([x - 34 * s, base - 0.9 * r - 20 * s, x + 34 * s, base - 0.5 * r], 20, 160, fill=OUTL, width=5)
def barrow(d, x, base, tip=0.0, full=1.0, t=0.0, s=1.0):
    """a red wheelbarrow, wheel at the front (right). tip 0..1 = tipped forward."""
    a = 0.6 * tip; ca, sa = math.cos(a), math.sin(a)
    wx, wy = x + 150 * s, base - 45 * s
    def P(px, py): return (wx + (px * ca - py * sa) * s, wy + (px * sa + py * ca) * s)
    tub = [P(-330, -170), P(10, -150), P(-40, -40), P(-280, -40)]
    if full > 0.05 and tip < 0.5:
        rnd = random.Random(5)
        for j in range(12):
            lx, ly = P(-300 + 27 * j, -170 - 20 * full * abs(math.sin(j * 1.7)))
            leaf(d, lx, ly, 0.9 * s, rnd.uniform(0, 6.3), LEAFC[j % 4])
    d.polygon(tub, fill=RED, outline=OUTL); d.line(tub + tub[:1], fill=OUTL, width=6)
    d.line([P(-300, -150), P(-20, -140)], fill=(250, 120, 110), width=6)
    for sy in (-6, 6): d.line([P(-260, -60), P(-470, -130 + sy)], fill=OUTL, width=12)
    d.line([P(-250, -40), P(-260, 40)], fill=OUTL, width=10)
    d.ellipse([wx - 45 * s, wy - 45 * s, wx + 45 * s, wy + 45 * s], fill=(60, 60, 70), outline=OUTL, width=5)
    sp = t * 6; d.line([(wx - 30 * s * math.cos(sp), wy - 30 * s * math.sin(sp)), (wx + 30 * s * math.cos(sp), wy + 30 * s * math.sin(sp))], fill=(170, 170, 180), width=6)
def barrow_front(d, x, base, tip=0.0):
    """only the tub front (to draw over a sitter)."""
    wx, wy = x + 150, base - 45
    tub = [(wx - 330, wy - 120), (wx + 10, wy - 110), (wx - 40, wy), (wx - 280, wy)]
    d.polygon(tub, fill=RED, outline=OUTL); d.line(tub + tub[:1], fill=OUTL, width=6)
    d.line([(wx - 300, wy - 100), (wx - 20, wy - 92)], fill=(250, 120, 110), width=6)
    d.ellipse([wx - 45, wy - 45, wx + 45, wy + 45], fill=(60, 60, 70), outline=OUTL, width=5)
def acorn(d, x, y, s=1.0, rot=0.0):
    d.ellipse([x - 18 * s, y - 8 * s, x + 18 * s, y + 30 * s], fill=(200, 140, 70), outline=OUTL, width=3)
    d.ellipse([x - 22 * s, y - 20 * s, x + 22 * s, y + 4 * s], fill=S.HZ_A, outline=OUTL, width=3)
    d.line([(x, y - 20 * s), (x + 4 * s, y - 32 * s)], fill=OUTL, width=4)
def tornado(d, x, base, h, k=1.0, t=0.0, n=26):
    """a swirling column of leaves + white wind rings."""
    if k <= 0.02: return
    for j in range(5):
        y = base - h * (j + 0.5) / 5; r = (60 + 40 * j) * k
        d.arc([x - r, y - r * 0.25, x + r, y + r * 0.25], (t * 400 + 70 * j) % 360, (t * 400 + 70 * j + 200) % 360, fill=(255, 255, 255), width=6)
    for j in range(n):
        q = (j / n + t * 0.35) % 1.0; y = base - h * q; r = (40 + 220 * q) * k
        a_ = t * 7 + j * 2.4; leaf(d, x + r * math.cos(a_), y + 0.25 * r * math.sin(a_), 0.9, a_, LEAFC[j % 4])
def leaf_cover(d, a, t, k=1.0):
    """LEAF PAPA: leaves cover Papa from the neck to his toes + a leafy crown; the face stays clear."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    rnd = random.Random(7)
    top = hy + 115 * sc_
    d.ellipse([x - 215 * sc_, top, x + 215 * sc_, f + 20], fill=(215, 115, 40), outline=OUTL, width=5)
    for j in range(int(60 * k)):
        yy = rnd.uniform(top + 20 * sc_, f - 10); span = 195 * sc_ * math.sqrt(max(0.05, 1 - ((yy - (top + f) / 2) / ((f - top) / 2 + 1)) ** 2))
        leaf(d, x + rnd.uniform(-span, span), yy, 1.0 * sc_ + 0.15, rnd.uniform(0, 6.3) + 0.3 * math.sin(t * 3 + j), LEAFC[j % 4])
    for j in range(7):
        a_ = math.pi * (1.1 + 0.8 * j / 6); leaf(d, x + 140 * sc_ * math.cos(a_), hy - 120 * sc_ + 70 * sc_ * math.sin(a_), 1.1 * sc_, a_ + 1.5, LEAFC[(j + 1) % 4])
def bag_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    sb = (f + 10 - (hy + 165 * sc_)) / 300.0
    leaf_bag(d, x, f + 10, sb, 0.3 * math.sin(t * 6), 0.0)
def windy_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (dx, dy, r) in enumerate(((-175, -110, 0.5), (170, -90, -0.4), (-140, 260, 1.2), (120, 320, 2.0), (0, -205, 0.2), (190, 150, 1.0))):
        leaf(d, x + dx * sc_, hy + dy * sc_, 1.0 * sc_, r + 0.2 * math.sin(t * 8 + j), LEAFC[j % 4])
    for j in range(4):
        y = hy - 60 * sc_ + 120 * sc_ * j; ph = (t * 3 + j * 0.3) % 1.0
        d.arc([x - 330 * sc_ + 80 * ph, y - 20, x - 120 * sc_ + 80 * ph, y + 20], 200, 340, fill=(255, 255, 255), width=6)
def hay_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    rnd = random.Random(9)
    for j in range(40):
        cx_, cy_ = x + rnd.uniform(-170, 170) * sc_, hy + rnd.uniform(-200, 480) * sc_
        if abs(cx_ - x) < 120 * sc_ and hy - 40 * sc_ < cy_ < hy + 170 * sc_: continue
        a_ = rnd.uniform(0, 3.14); L_ = 50 * sc_
        d.line([(cx_ - L_ * math.cos(a_), cy_ - L_ * math.sin(a_)), (cx_ + L_ * math.cos(a_), cy_ + L_ * math.sin(a_))], fill=(240, 205, 90), width=6)
def hay_bale(d, x):
    d.rounded_rectangle([x - 200, FL - 240, x + 200, FL], radius=30, fill=(240, 205, 90), outline=OUTL, width=6)
    for k in range(6): d.line([(x - 180, FL - 220 + 40 * k), (x + 180, FL - 210 + 40 * k)], fill=(205, 165, 60), width=4)
    for sx in (-1, 1): d.line([(x + sx * 90, FL - 240), (x + sx * 90, FL)], fill=(160, 90, 50), width=8)
def stars_round(d, x, y, t, n=3, col=YEL):
    for j in range(n): B.star(d, x + 110 * math.cos(t * 5 + j * 2.1), y + 30 * math.sin(t * 5 + j * 2.1), 18, col)

# ---------------- backgrounds ----------------
def oak_autumn(d, x, base, s=1.0, hole=True):
    d.polygon([(x - 90 * s, base), (x - 60 * s, base - 560 * s), (x + 60 * s, base - 560 * s), (x + 90 * s, base)], fill=(140, 90, 50), outline=OUTL)
    d.line([(x - 90 * s, base), (x - 60 * s, base - 560 * s)], fill=OUTL, width=5); d.line([(x + 90 * s, base), (x + 60 * s, base - 560 * s)], fill=OUTL, width=5)
    for (dx, dy, r, c) in ((-180, -640, 170, (235, 130, 40)), (10, -760, 200, (245, 170, 50)), (190, -640, 170, (225, 95, 45)),
                           (-80, -560, 150, (250, 190, 60)), (110, -540, 150, (235, 130, 40))):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=c, outline=OUTL, width=5)
    for (dx, dy, r) in ((-100, -720, 60), (90, -820, 70), (200, -600, 50)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=(255, 215, 110))
    if hole:
        hx, hy = x - 20 * s, base - 430 * s
        d.ellipse([hx - 50 * s, hy - 60 * s, hx + 50 * s, hy + 60 * s], fill=(70, 40, 20), outline=OUTL, width=5)
        d.arc([hx - 50 * s, hy - 60 * s, hx + 50 * s, hy + 60 * s], 200, 340, fill=(180, 120, 70), width=8)
    for (dx, dy) in ((-60, -260), (40, -150), (-30, -360)): d.arc([x + (dx - 20) * s, base + (dy - 14) * s, x + (dx + 20) * s, base + (dy + 14) * s], 20, 160, fill=(100, 60, 30), width=4)
def make_yard(leaves=True, sun=False):
    img = B.gradient(W, H, (120, 195, 255), (225, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img); GD.sky(img, d)
    d.ellipse([-300, 560, 1100, 900], fill=(165, 200, 110), outline=OUTL, width=4); d.ellipse([800, 580, 2300, 900], fill=(175, 205, 115), outline=OUTL, width=4)
    for k in range(6):         # little autumn trees behind the fence
        tx = 470 + 210 * k; d.rectangle([tx - 10, 560, tx + 10, 640], fill=(130, 90, 60))
        d.ellipse([tx - 70, 450, tx + 70, 600], fill=[(235, 140, 50), (225, 95, 45), (250, 190, 60)][k % 3], outline=OUTL, width=3)
    GD.picket(d, 340, W + 40, 640, 820)
    d.rectangle([-30, 360, 330, 820], fill=(120, 170, 225), outline=OUTL, width=6)
    for k in range(1, 14): d.line([(-26, 360 + 34 * k), (326, 360 + 34 * k)], fill=(105, 155, 210), width=2)
    d.polygon([(-60, 360), (370, 360), (150, 200)], fill=(90, 90, 110), outline=OUTL)
    d.rectangle([90, 440, 230, 580], fill=(200, 230, 255), outline=(255, 255, 255), width=10)
    d.line([(160, 444), (160, 576)], fill=(255, 255, 255), width=6); d.line([(94, 510), (226, 510)], fill=(255, 255, 255), width=6)
    for k in range(3): pumpkin(d, 60 + 90 * k, 820, 0.42 + 0.08 * (k == 1))
    d.rectangle([0, 820, W, H], fill=LAWN); d.line([(0, 820), (W, 820)], fill=OUTL, width=5)
    oak_autumn(d, OAKX, FL + 10, 1.0)
    rnd = random.Random(12)
    if leaves:
        for j in range(70):
            x, y = rnd.uniform(20, W - 20), rnd.uniform(850, 1070); leaf(d, x, y, 0.75, rnd.uniform(0, 6.3), LEAFC[j % 4])
    else:
        for j in range(10):
            x, y = rnd.uniform(20, W - 20), rnd.uniform(870, 1070); leaf(d, x, y, 0.6, rnd.uniform(0, 6.3), LEAFC[j % 4])
    if sun:
        for k in range(16):
            a_ = k * math.pi / 8; d.line([(1780 + 100 * math.cos(a_), 120 + 100 * math.sin(a_)), (1780 + 140 * math.cos(a_), 120 + 140 * math.sin(a_))], fill=(255, 210, 80), width=6)
    return img
YARD = make_yard(True); CLEAN = make_yard(False)
_SUN = {}
def strip_bg(scroll):
    img = GD.strip_bg(scroll); d = ImageDraw.Draw(img); rnd = random.Random(int(scroll // 400))
    for j in range(10):
        x = (j * 211 - scroll * 1.0) % (W + 200) - 100; y = 880 + 60 * ((j * 37) % 5) / 5
        leaf(d, x, y, 0.7, j * 1.3, LEAFC[j % 4])
    return img

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def crunch(mix, st, amp=0.12, n=3):
    for k in range(n): mix.add(st + 0.09 * k, S.whoosh(0.08, amp, False, seed=int(st * 13 + k) % 40 + 3))
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.3); mix.chime(T + 1.0, (1318.5, 1568.0, 2093.0), 0.08)
    crunch(mix, T + 2.0, 0.1, 4); mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
DROP_M, PEEK_M, SLIDE_M, TW_M = 2.2, 3.4, 4.2, 4.8
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + DROP_M, "calm", 0.3, 104)
    for k in range(6): swish(mix, T + 0.3 + 0.3 * k, 0.06); crunch(mix, T + 0.4 + 0.3 * k, 0.06, 1)
    for k in range(3): mix.tone(T + DROP_M + 0.18 * k, 520 - 40 * k, 0.12, 0.12, "wood")
    mix.add(T + DROP_M + 0.4, whoa(2), 0.6, mouth="papa"); chitter(mix, T + PEEK_M, 0.1, 4)
    ST.bed(mix, T + PEEK_M, T + 17, "happy", 0.34, 116); mix.add(T + SLIDE_M - 0.2, S.whistle_slide(1500, 500, 0.6, 0.08))
    twirl(mix, T + TW_M, 0.22); whirr(mix, T + TW_M + 1.6, 2.0, 0.06)
    for k in range(8): crunch(mix, T + TW_M + 0.8 + 0.25 * k, 0.05, 2)
    chitter(mix, T + 10.2, 0.08, 3); mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["hazel"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (0, 6): crunch(mix, L["t0"], 0.06, 3)
        if L["li"] == 5: mix.add(L["t0"], S.whoosh(0.5, 0.1, True, seed=8))
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104); whirr(mix, T + 1.0, 7.0, 0.04)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); swish(mix, T + st - 0.4, 0.06)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
RAKE1, STEP1, BONK1, FALL1, BAG1, FROG1 = 0.3, 3.6, 4.0, 5.6, 6.2, 12.8
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + STEP1, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(6): crunch(mix, T + RAKE1 + 0.5 * k, 0.08, 2)
    mix.tone(T + STEP1, 300, 0.1, 0.1, "wood"); bonk(mix, T + BONK1, 0.5)
    ST.bed(mix, T + BONK1, T + FALL1, "sneaky", 0.28, 96); mix.chime(T + BONK1 + 0.3, (1568.0, 2093.0, 2637.0), 0.06)
    mix.add(T + FALL1 - 0.2, whoa(3), 0.8, mouth="papa"); crunch(mix, T + FALL1 + 0.3, 0.2, 5)
    ST.bed(mix, T + BAG1, T + 21, "happy", 0.3, 116); mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(10): mix.boing(T + BAG1 + 1.0 + 0.6 * k, 0.1)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
BLOW2, SPIN2, OFF2 = 1.6, 4.4, 9.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + BLOW2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    whirr(mix, T + BLOW2, OFF2 - BLOW2, 0.12); ST.bed(mix, T + BLOW2, T + OFF2, "chase", 0.3)
    for k in range(int((OFF2 - BLOW2) / 0.4)): mix.add(T + BLOW2 + 0.4 * k, S.whoosh(0.3, 0.08, True, seed=k + 3))
    mix.add(T + SPIN2 + 3.0, whoa(4), 0.6, mouth="papa"); mix.tone(T + OFF2, 220, 0.2, 0.1, "wood")
    ST.bed(mix, T + OFF2, T + 21, "happy", 0.3, 112); chitter(mix, T + 10.4, 0.1, 3)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); chimes(mix, T + 16.8, 0.12)
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): crunch(mix, T + 1.6 + 0.6 * k, 0.1, 2)
    for k in range(3): crunch(mix, T + 5.6 + 0.8 * k, 0.16, 4)
    for k in range(3): mix.boing(T + 9.6 + 0.9 * k, 0.2)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
PILES = [700, 980, 1260]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); crunch(mix, T + 2.0, 0.2, 4)
    twirl(mix, T + 3.6, 0.12); whirr(mix, T + 4.0, 3.0, 0.05)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.1)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); crunch(mix, T + 11.8, 0.2, 4); chimes(mix, T + 12.0, 0.12); chitter(mix, T + 14.4, 0.1, 4)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + JUMP3, "chase", 0.32); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): mix.tone(T + RUN3 + 0.28 * k, 300 + 40 * (k % 2), 0.06, 0.06, "wood")
    mix.add(T + JUMP3, whoa(6), 0.8, mouth="papa"); mix.add(T + JUMP3, S.whistle_slide(600, 1400, 0.6, 0.1))
    crunch(mix, T + POOF3, 0.3, 6); mix.thud(T + POOF3, 0.3); twirl(mix, T + POOF3 + 0.1, 0.16); whirr(mix, T + POOF3 + 0.4, DROP3 - POOF3, 0.12)
    ST.bed(mix, T + POOF3, T + DROP3, "sneaky", 0.3, 104)
    mix.add(T + DROP3, S.whistle_slide(1600, 400, 0.6, 0.1)); mix.thud(T + OUT3, 0.3); crunch(mix, T + OUT3, 0.2, 5)
    ST.bed(mix, T + OUT3, T + 22, "happy", 0.3, 112); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): crunch(mix, T + 8.4 + 0.6 * k, 0.06, 2)
    mix.boing(T + 12.4, 0.4); chimes(mix, T + 18.6, 0.12)
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
PUSH4, BUMP4, LAND4 = 2.6, 5.4, 6.8
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + BUMP4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(int((BUMP4 - PUSH4) / 0.3)): mix.tone(T + PUSH4 + 0.3 * k, 250 + 30 * (k % 2), 0.05, 0.05, "wood")
    mix.thud(T + BUMP4, 0.35); mix.add(T + BUMP4 + 0.1, whoa(5), 0.8, mouth="papa"); mix.add(T + BUMP4 + 0.1, S.whistle_slide(500, 1500, 0.6, 0.1))
    crunch(mix, T + BUMP4 + 0.2, 0.2, 5); mix.thud(T + LAND4, 0.3); mix.boing(T + LAND4 + 0.1, 0.3)
    ST.bed(mix, T + LAND4 + 0.4, T + 19, "happy", 0.3, 112)
    mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(10): mix.tone(T + 11.0 + 0.35 * k, 260 + 30 * (k % 2), 0.05, 0.05, "wood")
    for k, n in enumerate(["C6", "C6"]): mix.tone(T + 15.6 + 0.3 * k, NOTE[n], 0.2, 0.1, "toy")
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("RAKE nice and slow", 1.0, 3.0), ("WATCH your step", 3.6, 5.0), ("BAG the leaves", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T): LK.steps_audio(mix, T, STEPS); chitter(mix, T + 1.2, 0.08, 3); twirl(mix, T + 18.4, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["hazel"] * 2 + ["all"] * 6, chords=("C", "F", "G", "C"))
    for k, ht in enumerate(CL_T): crunch(mix, ht, 0.06, 1); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPON_U, GUST_U, AWAY_U = 2.0, 4.6, 8.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + GUST_U, "happy", 0.32, 112); mix.boing(T + HOPON_U, 0.5); crunch(mix, T + HOPON_U + 0.8, 0.1, 3)
    mix.add(T + GUST_U, S.whoosh(1.2, 0.3, True, seed=21)); mix.add(T + GUST_U + 0.4, S.whistle_slide(700, 1700, 1.0, 0.08))
    ST.bed(mix, T + GUST_U, T + AWAY_U, "sneaky", 0.3, 104)
    for k in range(4): mix.add(T + GUST_U + 1.2 + 0.7 * k, S.whoosh(0.5, 0.1, True, seed=k + 30))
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
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.whistle_slide(600, 1400, 0.8, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa"); crunch(mix, T + tu, 0.15, 5)
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su + 0.1, S.whoosh(0.5, 0.15, False, seed=17))
    twirl(mix, T + 40.4, 0.18); whirr(mix, T + 41.6, 5.0, 0.08); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
UP_U, GRAB_U, DOWN_U, HEAD_U = 0.0, 3.0, 4.6, 12.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.3); whirr(mix, T, 12.0, 0.08)
    mix.pop(T + GRAB_U, 0.4); chitter(mix, T + GRAB_U + 0.2, 0.1, 3)
    ST.bed(mix, T + GRAB_U, T + HEAD_U, "calm", 0.3, 100)
    for k in range(8): mix.tone(T + DOWN_U + 0.9 * k, NOTE[["G6", "F6", "E6", "D6", "C6", "B5", "A5", "G5"][k]], 0.25, 0.06, "glock")
    twirl(mix, T + 10.2, 0.14); mix.boing(T + HEAD_U, 0.4); chimes(mix, T + HEAD_U + 0.2, 0.14)
    ST.bed(mix, T + HEAD_U, T + 18, "happy", 0.3, 116); mix.add(T + HEAD_U + 1.0, B.word_yay(), 1.0, mouth="kid")
JUMP_F = 11.6
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108)
    for k in range(8): crunch(mix, T + 0.6 + 0.5 * k, 0.07, 2)
    for k in range(3): mix.pop(T + 7.0 + 0.4 * k, 0.3)
    mix.add(T + JUMP_F - 0.4, S.whistle_slide(600, 1400, 0.5, 0.08)); crunch(mix, T + JUMP_F + 0.2, 0.3, 8); mix.thud(T + JUMP_F + 0.2, 0.3)
    mix.chime(T + JUMP_F + 0.4, (1318.5, 1568.0, 2093.0, 2637.0), 0.12)
    mix.add(T + 15.8, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 16.4 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): crunch(mix, T + 0.5 + k, 0.06, 1)
    twirl(mix, T + 2.0, 0.12); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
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
    sc.leaves = True; sc.sun = False; sc.bag = False; sc.windy = False; sc.leafy = 0.0; sc.hay = False; sc.hzfly = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    if sc.sun:
        if "s" not in _SUN: _SUN["s"] = make_yard(False, True)
        return _SUN["s"].copy()
    return (YARD if sc.leaves else CLEAN).copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5 or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.leafy > 0: leaf_cover(d, a, t, sc.leafy)
    if sc.windy: windy_on(d, a, t)
    if sc.hay: hay_on(d, a, t)
    if sc.bag: bag_on(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "hazel" and (sc.hzfly or a.get("twirl", 0) > 0.5):
        hx = hx - 420 if hx > 700 else hx + 420; hy = max(hy, 330)
    if who == "papa" and sc.leafy > 0: hy -= 120
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    sc.over.append(lambda img, d: GD.rake(d, PX + 120, FL - 20, 70, 330, 1.0))
    sc.over.append(lambda img, d: leaf_bag(d, 1180, FL + 10, 0.9, 0.0, 0.0))
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("LEAF DAY!", 1000, 300, 110, ORANGE, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    sc.over.append(lambda img, d: [leaf(d, 200 + 330 * j + 60 * math.sin(t + j), (t * 120 + 170 * j) % 700 + 80, 1.0, t * 2 + j, LEAFC[j % 4]) for j in range(5)])
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Leaf Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: GD.rake(d, cx - 30, cy + 40, 60, 110, 0.45)
    elif k == 1: pile(d, cx, cy + 40, 0.22, 0.0, 0.0, 4, 380)
    elif k == 2: leaf_bag(d, cx, cy + 55, 0.33, 0.0, 1.0)
    elif k == 3:
        for j in range(3): leaf(d, cx - 40 + 40 * j, cy - 10 - 20 * (j % 2), 0.8, j, LEAFC[j])
        d.line([(cx - 30, cy + 50), (cx, cy + 20), (cx + 30, cy + 50)], fill=OUTL, width=6)
    else: pile(d, cx - 10, cy + 40, 0.2, 0.0, 0.0, 5, 380); heart(d, cx + 50, cy - 40, 18)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["RAKE", "PILE", "BAG", "JUMP!", "LEAF DAY!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= LEAF DAY!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

def sweep_k(u):
    return clamp((u - TW_M - 0.6) / 3.0)
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, hazel=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=330, look=(40, 0)); P.update(x=760, look=(40, 0), mirror=False); sc.A["frog"].update(x=470)
    sk = sweep_k(u); sc.leaves = sk < 0.5
    sc.under.append(lambda img, d: pile(d, 1000, FL + 10, 0.18 + 0.85 * ease(sk), t, 0.0, 6))
    if u < DROP_M:
        sw = math.sin(u * 6); P.update(arm=60 + 30 * sw, arm_l=-60)
        sc.over.append(lambda img, d: GD.rake(d, 900 + 60 * sw, FL - 10, 60 + 10 * sw, 300, 0.9))
        if u > 1.2: sc.word("TEENY-TINY PILE!", 1000, 330, 80, ORANGE, u - 1.2)
    else:
        sc.over.append(lambda img, d: GD.rake(d, 1060, FL - 4, 5, 300, 0.9))
    # acorns bonk Papa's head
    hy = B.head_y(PS, FL)
    if DROP_M - 0.5 < u < DROP_M + 1.4:
        for k in range(3):
            q = clamp((u - DROP_M + 0.5 - 0.18 * k) / 0.5); yy = 200 + (hy - 230 - 200) * q
            if q < 1: sc.over.append(lambda img, d, yy=yy, k=k: acorn(d, 760 - 40 + 40 * k, yy, 1.2))
            else: sc.over.append(lambda img, d, k=k, q=u - DROP_M - 0.18 * k: acorn(d, 760 - 40 + 40 * k + 200 * q, hy - 230 - 200 * q + 500 * q * q, 1.2, q))
        if u > DROP_M: P.update(brows=1, mouth=0.9, arm=170, arm_l=-170); sc.word("BONK! BONK!", 760, 250, 100, RED, u - DROP_M)
        if u > DROP_M: sc.over.append(lambda img, d: stars_round(d, 760, hy - 240, t))
    # Hazel peeks out of the knothole, slides down the trunk, twirls her tail
    hx, hy0 = HOLE
    if PEEK_M < u < SLIDE_M:
        q = clamp((u - PEEK_M) / 0.4); hz_at(sc, hx, hy0 + 90 - 0 * q, s=NS * 0.8, z=0, look=(-30, 10), mirror=True, shock=True)
        sc.word("CHIT-CHIT!", 1500, 300, 90, HZC, u - PEEK_M)
    elif u >= SLIDE_M:
        q = u - SLIDE_M
        if q < 0.6: x_, f_ = hx - 40 * q, hy0 + 90 + (FL - hy0 - 90) * ease(q / 0.6)
        else: x_, f_ = hx - 24 - 260 * ease(clamp((q - 0.6) / 0.5)), FL
        tw = 1.0 if TW_M < u < TW_M + 3.2 else 0.0
        hz_at(sc, x_, f_, z=5, mirror=True, twirl=tw, laugh=0.6 < q < 4.0 and tw < 0.5, look=(-30, 0), arm=150 if tw else 30, arm_l=-150 if tw else -30)
        if tw:
            sc.under.append(lambda img, d: LK.wind(d, x_ - 80, FL - 200, 1050, FL - 60, 1.0, t, 260))
            sc.word("TWIRLY-WHIRLY...", 1250, 250, 90, HZC, u - TW_M) if u < TW_M + 1.6 else sc.word("WHOOSH!", 1250, 250, 130, ORANGE, u - TW_M - 1.6)
            Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1); P.update(arm=150, arm_l=-150, mouth=0.8, brows=1, tilt=-6)
        if 8.2 < u < 10.2: sc.word("WHO'S THAT?!", 640, 260, 100, RED, u - 8.2)
        if 10.0 < u < 13.0: sc.word("HAZEL THE SQUIRREL!", 1150, 300, 84, HZC, u - 10.0)
    if 13.0 < u < 15.0: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    if u > 14.4: Kd.update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)

@v
def V_song1(sc):
    t = sc.t; sc.leaves = False; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    sc.under.append(lambda img, d: pile(d, 1450, FL + 10, 0.75, t, 0.0, 6))
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Hz = sc.A["hazel"]; Hz.update(x=1080 + 30 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5):
        Hz.update(twirl=1.0, laugh=False, mouth=0.6, arm=150, arm_l=-150)
        sc.under.append(lambda img, d: LK.wind(d, 1000, FL - 280, 400, FL - 380, 0.8, t, 240))
    if li in (6, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi)) * 60, arm=170, arm_l=-170)
    sc.over.append(lambda img, d: [leaf(d, 150 + 420 * j + 50 * math.sin(t + j), (t * 110 + 230 * j) % 650 + 60, 1.0, t * 2 + j, LEAFC[j % 4]) for j in range(4)])

LEAF_ROW = [560, 700, 840, 980, 1120]
@v
def V_count(sc):
    u, t = sc.u, sc.t; sc.leaves = False; cast(sc); Hz = sc.A["hazel"]
    sc.A["kid"].update(look=(30, -10), x=260); sc.A["papa"].update(look=(-30, -10), x=1600, mirror=True); sc.A["frog"].update(x=400)
    n = sum(1 for st in COUNT_C if u >= st)
    Hz.update(x=1250, twirl=1.0 if 1.0 < u < 7.6 else 0.0, laugh=n == 5, mirror=True, look=(-30, 0), arm=150 if 1.0 < u < 7.6 else 30, arm_l=-150 if 1.0 < u < 7.6 else -30)
    for k, st in enumerate(COUNT_C):
        if u >= st - 0.6:
            q = clamp((u - st + 0.6) / 0.6); ex, ey = arc((1250, FL - 300), (LEAF_ROW[k], 560), q, 160)
            sc.over.append(lambda img, d, ex=ex, ey=ey, k=k, q=q: leaf(d, ex, ey + 6 * math.sin(t * 3 + k), 2.2, 0.3 + (1 - q) * 6 + 0.1 * math.sin(t * 2 + k), LEAFC[k % 4]))
        if st < u < st + 1.4: sc.word(str(k + 1), LEAF_ROW[k], 430, 110, RC[k], u - st)
    if 1.0 < u < 7.6: sc.under.append(lambda img, d: LK.wind(d, 1220, FL - 330, 600, 600, 0.6, t, 180, leaves=False))
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: leaf(d, x, cy, 0.9, 0.4, LEAFC[0])))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 300), "5 leaves!", 100, ORANGE, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the rake BONK -> the leaf bag = BAG PAPA ----------------
BAGX = 560
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=260); F.update(x=380); Hz.update(x=1450, mirror=True)
    badge_ui(sc, 1, "THE RAKE!", ORANGE, None if u < 19.0 else False)
    hy = B.head_y(PS, FL)
    if u < STEP1:
        sw = math.sin(u * 5); P.update(x=1000 - 60 * u, mirror=False, arm=60 + 30 * sw, arm_l=-60, look=(30, 20))
        sc.over.append(lambda img, d: GD.rake(d, P["x"] + 160 + 60 * sw, FL - 10, 60 + 10 * sw, 300, 0.9))
        sc.under.append(lambda img, d: pile(d, 1250, FL + 10, 0.3 + 0.08 * u, t, 0.0, 9))
        if u > 0.4: sc.word("RAKE, RAKE!", 1100, 300, 100, ORANGE, (u - 0.4) % 1.5)
        rx = None
    else:
        sc.under.append(lambda img, d: pile(d, 1250, FL + 10, 0.58, t, 0.0, 9))
        px_ = 1000 - 60 * STEP1
        if u < BONK1:
            q = (u - STEP1) / (BONK1 - STEP1); sc.over.append(lambda img, d: GD.rake(d, px_ - 110, FL - 10, 160 - 70 * q, 300, 0.9))
            P.update(x=px_, mirror=False, arm=40, arm_l=-40)
        elif u < FALL1:
            r = u - BONK1; sc.over.append(lambda img, d: GD.rake(d, px_ - 110, FL - 10, 92, 300, 0.9))
            P.update(x=px_ + 10 * math.sin(r * 6), mirror=False, tilt=10 * math.sin(r * 5), blink=True, brows=1, arm=95 + 30 * math.sin(r * 7), arm_l=-95 - 30 * math.sin(r * 7))
            sc.over.append(lambda img, d: stars_round(d, px_, hy - 240, t))
            if r < 1.2: sc.word("BONK!", px_ + 200, 280, 140, RED, r); sc.shake = 6 * max(0.0, 1 - r * 2)
            if r > 0.4: sc.word("WOBBLE...", 1150, 360, 90, PURP, r - 0.4)
            sc.over.append(lambda img, d: leaf_bag(d, BAGX, FL + 10, 1.0, 0.0, 0.0))
        else:
            r = u - FALL1; sc.over.append(lambda img, d: GD.rake(d, px_ - 110, FL - 4, 5, 300, 0.9))
            if r < 0.6:
                x_, f_ = arc((px_, FL), (BAGX, FL - 40), r / 0.6, 160); P.update(x=x_, feet=f_, tilt=30 * r / 0.6, arm=170, arm_l=-170, mouth=0.9, mirror=False)
                sc.over.append(lambda img, d: leaf_bag(d, BAGX, FL + 10, 1.0, 0.0, 0.0))
            else:
                bx_ = BAGX + 60 * min(r - 0.6, 8.0) * (1 if int((r - 0.6) / 2) % 2 == 0 else -1) * 0 + 140 * math.sin((r - 0.6) * 0.8)
                f_ = FL - abs(math.sin((r - 0.6) * math.pi / 0.6)) * 70
                sc.bag = True
                P.update(x=bx_, feet=f_, mirror=False, arm=170, arm_l=-170, laugh=r > 2.0, mouth=0.8 if r < 1.6 else None, blink=r < 0.9, noshadow=False)
                if P.get("mouth") is None: P.pop("mouth", None)
                if r < 1.0: sc.over.append(lambda img, d: [leaf(d, BAGX + 200 * math.cos(j * 1.2), FL - 300 - 200 * r + 300 * r * r, 1.0, j + r * 4, LEAFC[j % 4]) for j in range(6)])
                if 1.0 < r < 4.6 and not sc.hook: sc.word("BAG PAPA!", 1100, 300, 120, ORANGE, r - 1.0)
                if 1.0 < r < 3.0: sc.word("BOING! BOING!", 700, 220, 80, PURP, r - 1.0)
                if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
                if r > 2.0: Hz.update(laugh=True, arm=170, arm_l=-170)
                if u > FROG1:
                    q = u - FROG1; hy2 = B.head_y(PS, f_)
                    fx, fy = arc((380, FL + 5), (bx_, hy2 - 175), clamp(q / 0.8), 300)
                    F.update(x=fx if q < 0.8 else bx_, feet=fy if q < 0.8 else hy2 - 175 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.8)
                    if 1.0 < q < 3.0: sc.word("RIBBIT! HOP!", 1450, 260, 90, GREEN, q - 1.0)

# ---------------- TRY 2: the leaf blower pushes Papa round the yard = WINDY PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=260); F.update(x=380); Hz.update(x=1450, mirror=True)
    badge_ui(sc, 2, "THE BLOWER!", GREEN, None if u < 19.0 else False)
    sc.under.append(lambda img, d: pile(d, 1250, FL + 10, 0.4, t, 0.0, 9))
    hy = B.head_y(PS, FL)
    if u < BLOW2:
        P.update(x=900, mirror=False, arm=70, arm_l=-40, look=(40, 10))
        sc.over.append(lambda img, d: blower(d, 1000, hy + 330, 0.9, 0.3, False, t))
    elif u < OFF2:
        r = u - BLOW2
        if r < SPIN2 - BLOW2:      # pushed backwards
            x_ = 900 - 340 * ease(clamp(r / 2.6)); mir = False; ang = 0.3
        else:                       # spins round and round, zig-zagging across the yard
            q = r - (SPIN2 - BLOW2); x_ = 560 + 420 * math.sin(q * 0.9); mir = math.sin(q * 6) < 0; ang = 0.3 + q * 6
        P.update(x=x_, mirror=mir, arm=70, arm_l=-40, mouth=0.9, brows=1, tilt=-12 if not mir else 12, feet=FL - 8 * abs(math.sin(r * 9)))
        bxx = x_ + (100 if not mir else -100)
        sc.over.append(lambda img, d: blower(d, bxx, hy + 330, 0.9, 0.3 if not mir else math.pi - 0.3, True, t))
        tx = bxx + (300 if not mir else -300)
        sc.over.append(lambda img, d: LK.wind(d, tx, hy + 400, tx + (600 if not mir else -600), hy + 300, 1.0, t, 200))
        sc.windy = r > 1.5
        if r < 2.2: sc.word("WHOOOSH!", 1200, 280, 120, GREEN, r)
        elif r < 5.6: sc.word("ROUND AND ROUND!", 960, 260, 100, ORANGE, r - 2.2)
        if r > 0.8: Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
    else:
        r = u - OFF2; sc.windy = True
        P.update(x=760, mirror=False, arm=150 if r > 4 else 40, arm_l=-150 if r > 4 else -40, blink=r < 1.0, brows=1 if r < 2.6 else 0, laugh=r > 4.4, tilt=6 * math.sin(r * 4) * max(0, 1 - r / 3))
        sc.over.append(lambda img, d: blower(d, 860, FL - 70, 0.9, 0.0, False, t))
        if r < 3.2 and not sc.hook: sc.word("WINDY PAPA!", 1100, 300, 120, PURP, r)
        Hz.update(arm=170, arm_l=-60, mouth=0.7) if r < 3.0 else Hz.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.6: cheer(sc, "kid", u)
        if r > 6.0: F.update(feet=FL + 5 - abs(math.sin(u * 5)) * 60, laugh=True)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; sc.leaves = False; cast(sc)
    sc.under.append(lambda img, d: pile(d, 1500, FL + 10, 0.6, t, 0.0, 9))
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "RAKE!", 170, ORANGE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "CRUNCH!", 170, RED, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "JUMP!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, HZC, y=300))
    for nm in ("kid", "papa", "hazel"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 5); a_.update(arm=95 + 50 * sw, arm_l=-95 + 50 * sw, tilt=10 * sw, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=60, arm_l=-60, feet=FL - 20 * abs(math.sin(u * 8)), laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=FL - 120 * abs(math.sin(u * 3.1)), laugh=True)
    if 5.4 < u < 8.4: sc.over.append(lambda img, d: [leaf(d, 960 + 500 * math.cos(j * 1.3 + u), FL - 60 - 200 * abs(math.sin(u * 3 + j)), 1.2, u * 5 + j, LEAFC[j % 4]) for j in range(8)])

def piles_x(u):
    if 4.0 < u < 7.0:
        q = u - 4.0; return [x + 130 * math.sin(q * 3.3 + i * 2.1) for i, x in enumerate(PILES)]
    return list(PILES)
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; sc.leaves = False; cast(sc); F = sc.A["frog"]; Hz = sc.A["hazel"]
    sc.A["papa"].update(x=390, look=(40, -20)); Hz.update(x=1600, look=(-30, 10), mirror=True); sc.A["kid"].update(x=150, look=(40, -20)); sc.A["frog"].update(x=270)
    wig = 10.4 < u < 11.0; px_ = piles_x(u)
    def pls(img, d):
        for i, x in enumerate(px_): pile(d, x, FL + 10, 0.6 + (0.05 * abs(math.sin(u * 20)) if (wig and i == 2) else 0), t, 1.0 if (wig and i == 2) else 0.0, 20 + i, 380)
    sc.over.append(pls)
    if 3.6 < u < 7.0: Hz.update(twirl=1.0, arm=150, arm_l=-150); sc.under.append(lambda img, d: LK.wind(d, 1500, FL - 200, 600, FL - 120, 0.8, t, 200))
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (PILES[1], FL - 60), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=px_[1], feet=FL - 40 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", PILES[1], 340, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: [leaf(d, PILES[1] + 220 * math.cos(j * 1.05), FL - 120 - 300 * (u - 11.6) * abs(math.sin(j * 1.05)) + 260 * (u - 11.6) ** 2, 1.1, j + u * 5, LEAFC[j % 4]) for j in range(6)])
    if 4.0 < u < 7.0: sc.word("SWIRL, SWIRL!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which pile is Froggy in?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, PILES[i], 740, 90, [RED, ORANGE, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", PILES[2], 600, 90, PINK, u - 10.4)
    if u > 13.6: Hz.update(laugh=True)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: Papa JUMPS into the pile -> leaf tornado -> LEAF PAPA (hook) ----------------
PILEX = 1250
@v
def V_try3(sc):
    u, t = sc.u, sc.t; sc.leaves = False; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=300); F.update(x=430); Hz.update(x=1650, mirror=True)
    badge_ui(sc, 3, "THE BIG JUMP!", RED, None if u < 20.0 else False)
    if u < POOF3: sc.under.append(lambda img, d: pile(d, PILEX, FL + 10, 0.85, t, 0.0, 11))
    if u < JUMP3:
        q = clamp((u - RUN3) / (JUMP3 - RUN3)); P.update(x=640 + 360 * ease(q), mirror=False, run=1.0 if u > RUN3 else 0.0, tilt=8, arm=95, arm_l=-95, look=(40, 0))
        if u > RUN3: sc.word("HERE I COME!", 900, 300, 100, ORANGE, u - RUN3)
    elif u < POOF3:
        q = (u - JUMP3) / (POOF3 - JUMP3); x_, f_ = arc((1000, FL), (PILEX, FL - 60), q, 260)
        P.update(x=x_, feet=f_, mirror=False, arm=170, arm_l=-170, laugh=True, tilt=-10, noshadow=True)
        sc.word("JUMP!", 1000, 240, 140, PURP, u - JUMP3)
    elif u < DROP3:
        r = u - POOF3; hh = 360 * ease(clamp(r / 0.8))
        sc.under.append(lambda img, d: tornado(d, PILEX, FL, 700, 1.0, t, 30))
        P.update(x=PILEX + 40 * math.sin(r * 5), feet=FL - hh, rot=(r * 540) % 360, cy=FL - hh - 260, mirror=False, mouth=0.9, brows=1, arm=170, arm_l=-170)
        sc.over.append(lambda img, d: tornado(d, PILEX, FL, 700, 0.8, t + 0.5, 14))
        if r < 0.6: sc.shake = 6
        sc.word("WHOOSH!", 760, 260, 130, ORANGE, r) if r < 1.4 else sc.word("SPIN, SPIN!", 760, 260, 110, RED, r - 1.4)
        Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1); Hz.update(arm=170, arm_l=-60, mouth=0.8, shock=True)
    elif u < OUT3:
        r = (u - DROP3) / (OUT3 - DROP3); P.update(x=PILEX, feet=FL - 360 * (1 - r) ** 2, mirror=False, arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.leafy = 1.0
        sc.over.append(lambda img, d: [leaf(d, PILEX + 300 * math.cos(j), FL - 500 + 400 * r + 80 * math.sin(j * 3), 1.1, j + r * 6, LEAFC[j % 4]) for j in range(10)])
    else:
        r = u - OUT3; sc.leafy = 1.0
        x_ = PILEX - 420 * ease(clamp(r / 2.0)); walk = r < 2.0
        P.update(x=x_, feet=FL - (12 * abs(math.sin(r * 7)) if walk else 0), mirror=True, arm=150 + 15 * math.sin(r * 5), arm_l=-150 - 15 * math.sin(r * 5), tilt=6 * math.sin(r * 4),
                 mouth=0.8 if r < 1.4 else None, laugh=r > 6.0, blink=r < 0.4)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.4: sc.shake = 5; sc.over.append(lambda img, d: [leaf(d, PILEX + 260 * math.cos(j * 0.9), FL - 100 - 300 * r, 1.1, j, LEAFC[j % 4]) for j in range(7)])
        if 0.4 < r < 4.2 and not sc.hook: sc.word("LEAF PAPA!", 1250, 300, 130, ORANGE, r - 0.4)
        if r > 1.2: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if 10.0 - OUT3 < r: Hz.update(laugh=True, arm=170, arm_l=-170)
        if 12.0 < u:
            q = u - 12.0; hy = B.head_y(PS, P["feet"])
            fx, fy = arc((430, FL + 5), (x_ + 30, hy - 185), clamp(q / 0.7), 300)
            F.update(x=fx if q < 0.7 else x_ + 30, feet=fy if q < 0.7 else hy - 180 - 10 * abs(math.sin(q * 6)), z=9, noshadow=True, laugh=q > 0.7)
            if 0.7 < q < 2.4: sc.word("CRUNCH! CRUNCH!", 1250, 220, 90, GREEN, q - 0.7)
        if 15.4 < u < 18.0: P.update(brows=1, look=(-30, -10))
        if u > 18.0:
            Hz.update(twirl=1.0, arm=150, arm_l=-150, laugh=False, mouth=0.5)
            sc.under.append(lambda img, d: LK.wind(d, 1560, FL - 250, x_ + 60, FL - 380, 1.0, t, 200))
            sc.leafy = max(0.0, 1.0 - (u - 18.4) / 1.6)
            if u > 19.4: P.update(laugh=True, arm=170, arm_l=-170)

@v
def V_bonk(sc):
    sc.leaves = False; cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the wheelbarrow hits a pumpkin -> WHEELBARROW PAPA ----------------
PUMPX = 1340
@v
def V_try4(sc):
    u, t = sc.u, sc.t; sc.leaves = False; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    Kd.update(x=140); F.update(x=40); Hz.update(x=1720, mirror=True)
    badge_ui(sc, 4, "THE WHEELBARROW!", TEAL, None if u < 17.0 else False)
    sc.under.append(lambda img, d: pumpkin(d, PUMPX, FL + 10, 0.8, True))
    if u < BUMP4:
        q = clamp((u - PUSH4) / (BUMP4 - PUSH4)); bx = 760 + (PUMPX - 330 - 760) * q
        P.update(x=bx - 330, mirror=False, arm=70, arm_l=-60, run=1.0 if u > PUSH4 else 0.0, look=(40, 10), laugh=u > PUSH4)
        sc.over.append(lambda img, d: barrow(d, bx, FL + 10, 0.0, 1.0, t if u > PUSH4 else 0))
        if u > PUSH4: sc.word("PUSH, PUSH!", 960, 300, 100, TEAL, u - PUSH4)
        if u > 3.6: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
    elif u < LAND4:
        r = (u - BUMP4) / (LAND4 - BUMP4); bx = PUMPX - 330
        sc.over.append(lambda img, d: barrow(d, bx, FL + 10, min(1.0, r * 2), 0.0, t))
        x_, f_ = arc((bx - 330, FL), (bx, FL - 120), r, 360)
        P.update(x=x_, feet=f_, rot=-360 * r, cy=f_ - 270, mouth=0.9, brows=1, arm=170, arm_l=-170, mirror=False, noshadow=True)
        sc.over.append(lambda img, d: [leaf(d, bx + 200 * math.cos(j * 1.1), FL - 300 - 400 * r + 300 * r * r, 1.2, j + r * 9, LEAFC[j % 4]) for j in range(9)])
        sc.word("BUMP!", PUMPX, 330, 130, RED, u - BUMP4); sc.shake = 6 * (1 - r)
    else:
        r = u - LAND4; bx = PUMPX - 330 - (0 if r < 4.0 else 160 * min(r - 4.0, 3.0))
        # Papa sits IN the wheelbarrow: only his head + arms + two shoes poke out
        # Papa stands IN the big wheelbarrow (tub in front of his legs), leaves all round him
        P.update(x=bx - 20, feet=FL - 100, mirror=False, arm=150 if r > 1.0 else 95, arm_l=-150 if r > 1.0 else -95, laugh=r > 2.0, blink=r < 0.5, z=1, noshadow=True,
                 mouth=0.8 if r < 1.6 else None, tilt=4 * math.sin(t * 5) if r > 4 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        def front(img, d, bx=bx):
            barrow(d, bx - 120, FL + 10, 0.0, 0.6, t if r > 4 else 0, 1.5)
        sc.mid.append(front)
        if r < 0.5: sc.shake = 5
        if 0.8 < r < 4.6 and not sc.hook: sc.word("WHEELBARROW PAPA!", 960, 260, 100, RED, r - 0.8)
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        Hz.update(laugh=r > 1.0, arm=170, arm_l=-170)
        if r > 3.2:
            F.update(x=bx - 640 + 10 * math.sin(t * 6), feet=FL, run=1.0, arm=150, arm_l=-150, laugh=True)
            if 4.8 < r < 7.4: sc.word("BEEP BEEP!", 640, 380, 100, GREEN, r - 4.8)
        if u > 15.6: P.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; sc.leaves = True; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["hazel"].update(x=1100, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)
    sc.over.append(lambda img, d: GD.rake(d, 1300, FL - 4, 5, 300, 0.9))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; sc.leaves = u < 7.4; cast(sc); Hz = sc.A["hazel"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    Hz.update(x=1100, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=820); Kd.update(x=520); sc.A["frog"].update(x=650)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6:
        sw = math.sin(u * 2.5); P.update(arm=60 + 20 * sw, arm_l=-60); sc.word("SLOW...", 1450, 300, 90, ORANGE, u - 1.0)
        sc.over.append(lambda img, d: GD.rake(d, 980 + 40 * sw, FL - 10, 60 + 6 * sw, 300, 0.9))
    elif 3.6 <= u < 5.4:
        sc.over.append(lambda img, d: GD.rake(d, 1300, FL - 4, 5, 300, 0.9)); P.update(feet=FL - 60 * math.sin(math.pi * clamp((u - 3.8) / 0.8)))
        sc.word("STEP AROUND!", 1450, 300, 90, BLUE, u - 3.6)
    elif 5.4 <= u < 7.4:
        sc.over.append(lambda img, d: leaf_bag(d, 1400, FL + 10, 0.9, 0.0, 1.0)); sc.word("BAG IT!", 1450, 260, 90, GREEN, u - 5.4)
    elif 7.4 <= u < 10.6: Hz.update(laugh=True, arm=170, arm_l=-170); sc.word("TOGETHER!", 1100, 300, 90, PURP, u - 7.4)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Hz.update(laugh=True, twirl=1.0, arm=150, arm_l=-150)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; sc.leaves = False; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 520 + 110 * k, 120
            if k < n: q = pop(t - CL_T[k], 0.3); leaf(d, x, y, 1.3 * (0.6 + 0.4 * q), 0.4 + k, LEAFC[k % 4])
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    sc.under.append(lambda img, d: pile(d, 1500, FL + 10, 0.3 + 0.06 * n, t, 0.0, 13))
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x, laugh=True, arm=95 + 60 * math.sin(ph * math.pi), arm_l=-95 + 60 * math.sin(ph * math.pi), tilt=8 * math.sin(ph * math.pi), feet=FL - (40 if jump else 0))
    sc.A["hazel"].update(x=1120, laugh=True, twirl=1.0, arm=150, arm_l=-150, feet=FL - 30 - hover_y(t))
    sc.under.append(lambda img, d: LK.wind(d, 1060, FL - 300, 1450, FL - 120, 0.7, t, 200))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 520 + 110 * k, 290, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L
    sc.hzfly = True
def hover_y(t): return 40 + LK.hover(t, 14, 2.6)

# ---------------- TWIST: a real gust lifts Froggy away on a giant leaf ----------------
BIGP = 1250
def maple(d, x, y, R=60, rot=0.0, col=(245, 140, 40)):
    """a maple leaf (5 pointy lobes + stem + veins), centre (x, y), pointing up when rot = 0."""
    pts = []
    for k in range(15):
        a_ = rot - math.pi / 2 + k * 2 * math.pi / 15 + math.pi / 15 * 0
        r = R if k % 3 == 0 else (R * 0.72 if k % 3 == 1 else R * 0.45)
        if k in (6, 9): r *= 0.8
        pts.append((x + r * math.cos(a_ + (0.12 if k % 3 == 1 else 0)), y + r * math.sin(a_ + (0.12 if k % 3 == 1 else 0))))
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(R / 14)))
    dk = tuple(int(v * 0.75) for v in col)
    for k in (0, 3, 6, 9, 12):
        d.line([(x, y), pts[k]], fill=dk, width=max(2, int(R / 22)))
    sa = rot + math.pi / 2; d.line([(x, y), (x + R * 0.6 * math.cos(sa), y + R * 0.6 * math.sin(sa))], fill=OUTL, width=max(3, int(R / 12)))
def bigleaf(d, x, y, rot=0.0, s=1.0): maple(d, x, y, 150 * s, rot, (245, 140, 40))
def leaf_xy(u):
    if u < GUST_U: return BIGP, FL - 230
    q = u - GUST_U
    return BIGP + 90 * q + 30 * q * q, FL - 230 - 130 * q - 10 * q * q + 40 * math.sin(q * 3)
@v
def V_twist(sc):
    u, t = sc.u, sc.t; sc.leaves = False
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Hz = sc.A["hazel"]
    P.update(x=700); Kd.update(x=400); Hz.update(x=920, mirror=False); F.update(x=560)
    sc.under.append(lambda img, d: pile(d, BIGP, FL + 10, 1.0, t, 0.0, 15))
    lx, ly = leaf_xy(u); rot = 0.1 * math.sin(t * 3) + (0.3 * math.sin(t * 5) if u > GUST_U else 0)
    if lx < W + 300: sc.over.append(lambda img, d: bigleaf(d, lx, ly, rot))
    if u < HOPON_U: cheer(sc, "kid", u)
    elif u < HOPON_U + 0.8: fx, fy = arc((560, FL + 5), (BIGP, FL - 240), (u - HOPON_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif lx < W + 200: F.update(x=lx, feet=ly - 10, z=9, noshadow=True, arm=150, arm_l=-150, laugh=u < GUST_U + 1.5, mouth=0.9 if u > GUST_U + 1.5 else None)
    else: F.update(nodraw=True)
    if F.get("mouth") is None: F.pop("mouth", None)
    if HOPON_U + 0.8 < u < GUST_U: sc.word("KING FROGGY!", BIGP, 330, 90, GREEN, u - HOPON_U - 0.8)
    if u > GUST_U:
        sc.under.append(lambda img, d: LK.wind(d, -100, 500, W + 100, 300, 1.0, t, 420))
        if u < GUST_U + 1.8: sc.word("WHOOOSH!", 900, 260, 140, BLUE, u - GUST_U)
        elif u < AWAY_U + 1: sc.word("BYE-BYE, FROGGY!", 1150, 300, 100, GREEN, u - GUST_U - 1.8)
        P.update(arm=170, arm_l=-60, look=(40, -20), brows=1, tilt=-6); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -20), laugh=False)
    if 11.6 < u < 14.0: Hz.update(laugh=True, arm=170, arm_l=-60)
    if u > 14.0:
        P.update(x=700 + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=400 + 1800 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        Hz.update(x=920 + 1300 * ease(clamp((u - 14.6) / 1.6)), run=1.0, mirror=False)

# ---------------- chase along the sidewalk ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def leaf_ahead(sc, x, u, t, y=330):
    yy = y + 40 * math.sin(t * 1.3)
    sc.back.append(lambda img, d: bigleaf(d, x, yy, 0.2 * math.sin(t * 2), 0.8))
    sc.actor("frog", "frog", x, yy - 10, 0.4, z=0, noshadow=True, arm=150, arm_l=-150, laugh=True)
def branch(d, x):
    d.rectangle([x + 240, 200, x + 300, FL - 80], fill=(130, 90, 60), outline=OUTL, width=5)
    d.line([(x + 270, FL - 560), (x - 320, FL - 520)], fill=OUTL, width=40); d.line([(x + 270, FL - 560), (x - 320, FL - 520)], fill=(130, 90, 60), width=28)
    for k in range(6): d.ellipse([x - 320 + 100 * k - 60, FL - 640, x - 320 + 100 * k + 60, FL - 520], fill=LEAFC[k % 3], outline=OUTL, width=3)
    d.ellipse([x + 120, 60, x + 420, 330], fill=(235, 140, 50), outline=OUTL, width=4)
def wet_leaves(d, x):
    d.ellipse([x - 260, FL - 30, x + 260, FL + 40], fill=(120, 170, 220), outline=OUTL, width=5)
    for k in range(7): leaf(d, x - 200 + 66 * k, FL + 4 + 10 * math.sin(k), 1.0, k, LEAFC[k % 4])
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    leaf_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], lambda d, x: pumpkin(d, x, FL, 1.0, True), "back", "HOP!", ORANGE), ("duck", EV[1][1], branch, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], wet_leaves, "under", "SLIDE!", BLUE), ("bump", EV[3][1], hay_bale, "mid", "HAY!", (200, 160, 50))]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.hay = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("HAY PAPA!", 1450, 430, 110, (200, 140, 30), u - su - 0.3)
    if u < 40.4: hz_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=False, run=1.0, arm=95, arm_l=-95, tilt=-8)
    else:
        q = u - 40.4; hx_ = PXC + 330 + 500 * ease(clamp(q / 4.0)); hf = FL - 500 * ease(clamp(q / 2.5))
        hz_at(sc, hx_, hf, z=5, mirror=False, twirl=1.0, arm=150, arm_l=-150, laugh=q > 1.0); sc.hzfly = True
        if q < 2.4: sc.word("TWIRLY-WHIRLY!", 1100, 230, 100, HZC, q)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT LEAF!", u + 0.3, RED, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0: oak_autumn(d, cx, cy + 75 * s, 0.17 * s)
    elif i == 1:
        d.rounded_rectangle([cx - 80 * s, cy - 30 * s, cx + 80 * s, cy + 30 * s], radius=int(20 * s), fill=RED, outline=OUTL, width=4)
        d.polygon([(cx - 50 * s, cy - 30 * s), (cx + 30 * s, cy - 30 * s), (cx + 10 * s, cy - 70 * s), (cx - 40 * s, cy - 70 * s)], fill=(200, 235, 255), outline=OUTL)
        for wx in (-45, 45): d.ellipse([cx + wx * s - 22 * s, cy + 12 * s, cx + wx * s + 22 * s, cy + 56 * s], fill=(60, 60, 70), outline=OUTL, width=3)
    else:
        d.polygon([(cx - 70 * s, cy + 40 * s), (cx + 70 * s, cy + 40 * s), (cx + 60 * s, cy - 20 * s), (cx - 60 * s, cy - 20 * s)], fill=(250, 210, 230), outline=OUTL)
        d.rectangle([cx - 60 * s, cy - 40 * s, cx + 60 * s, cy - 20 * s], fill=(255, 255, 255), outline=OUTL, width=3)
        d.ellipse([cx - 14 * s, cy - 70 * s, cx + 14 * s, cy - 42 * s], fill=RED, outline=OUTL, width=3)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.hay = True
    leaf_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Where do squirrels live?", 90, HZC, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "In a tree"), ("B", "In a car"), ("C", "In a cake")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "IN A TREE! Chit-chit!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.leaves = False; sc.hzfly = u < HEAD_U
    hy = B.head_y(PS, FL)
    # Froggy on the big leaf drifting high over the yard; Hazel twirls up, grabs him, and they float down in a spiral
    if u < GRAB_U:
        q = u / GRAB_U; lx, ly = 1500 - 300 * q, 260 + 20 * math.sin(t * 2)
        hx_, hf = 1900 - 360 * ease(q), FL - 100 - 380 * ease(q)
        sc.over.append(lambda img, d: bigleaf(d, lx, ly + 40, 0.2 * math.sin(t * 3), 0.9))
        sc.actor("frog", "frog", lx, ly + 20, 0.42, z=7, noshadow=True, arm=150, arm_l=-150, mouth=0.8)
        hz_at(sc, hx_, hf, z=8, mirror=True, twirl=1.0, arm=150, arm_l=-150, look=(-30, -20))
    else:
        q = u - GRAB_U; dq = clamp((q - (DOWN_U - GRAB_U)) / (HEAD_U - DOWN_U))
        cx_ = 1250 - 80 * dq + 160 * math.sin(q * 1.6) * (1 - dq); hf = FL - 480 + 380 * ease(dq)
        lx, ly = 1200 + 300 * q, 300 + 260 * q
        if lx < W + 300: sc.over.append(lambda img, d: bigleaf(d, lx, ly, q * 2, 0.9))
        hz_at(sc, cx_, hf, z=8, mirror=True, twirl=1.0, arm=150, arm_l=-150, laugh=q > 1.0)
        if u < HEAD_U:
            hty = S.hazel_head_top(cx_, hf, NS)[1]
            sc.actor("frog", "frog", cx_ - 120, hf - 120, 0.42, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
            if DOWN_U < u < DOWN_U + 3.0: sc.word("DOWN, DOWN, DOWN...", 960, 220, 90, HZC, u - DOWN_U)
        else:
            r = u - HEAD_U; fx, fy = arc((cx_ - 120, hf - 120), (PX, hy - 240), clamp(r / 0.8), 200)
            sc.actor("frog", "frog", fx, fy if r < 0.8 else hy - 240 - 20 * abs(math.sin(r * 5)) * max(0, 1 - r / 3), 0.5, z=8, noshadow=True, laugh=True)
    sc.actor("papa", "papa", PX, hop(u, 6, 30) if HEAD_U + 0.8 < u < HEAD_U + 3 else FL, PS, z=4, mirror=False, arm=170 if u > GRAB_U else 30, arm_l=-170 if u > GRAB_U else -30,
             laugh=u > HEAD_U + 0.6, look=(40, -40), brows=1 if u < GRAB_U else 0)
    sc.actor("kid", "kid", 520, hop(u, 7, 40) if HEAD_U + 0.8 < u < HEAD_U + 4 else FL, KS, z=5, mirror=False, arm=150 if u > 1.0 else 40, arm_l=-150 if u > 1.0 else -30, laugh=u > HEAD_U + 0.6, look=(30, -40))
    sc.actor("star", "star", 700 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_U + 1.4: sc.over.append(lambda img, d: [heart(d, 600 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: rake together, the BIGGEST pile, everyone JUMPS in ----------------
@v
def V_final(sc):
    u, t = sc.u, sc.t; sc.leaves = u < 4.0; sc.sun = u > 4.0
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Hz = sc.A["hazel"]; F = sc.A["frog"]
    big = 0.3 + 0.8 * ease(clamp((u - 0.6) / 9.0))
    if u < JUMP_F + 0.2: sc.under.append(lambda img, d: pile(d, 1250, FL + 10, big, t, 0.0, 17, 420))
    if u < 10.0:
        sw = math.sin(t * 2.5)
        for nm, x in (("kid", 380), ("papa", 720)):
            sc.A[nm].update(x=x, mirror=False, laugh=True, arm=60 + 20 * sw, arm_l=-60)
            sc.over.append(lambda img, d, x=x: GD.rake(d, x + 150 + 40 * sw, FL - 10, 60 + 6 * sw, 280, 0.8))
        Hz.update(x=1600, mirror=True, twirl=1.0, arm=150, arm_l=-150, laugh=True)
        sc.under.append(lambda img, d: LK.wind(d, 1540, FL - 250, 1300, FL - 120, 0.6, t, 160, leaves=False))
        F.update(x=560)
    else:
        r = u - 10.0
        if r < 1.6:
            for nm, x in (("kid", 380), ("papa", 720)): sc.A[nm].update(x=x, mirror=False, arm=170, arm_l=-170, laugh=True, feet=FL - 20 * abs(math.sin(r * 8)))
            sc.word("READY? 1, 2, 3...", 960, 260, 100, RED, r)
        else:
            q = clamp((r - 1.6) / 0.8)
            for nm, x0, xx in (("kid", 380, 1080), ("papa", 720, 1300), ("hazel", 1600, 1450), ("frog", 560, 1200)):
                x_, f_ = arc((x0, FL), (xx, FL - 60), q, 300)
                sc.A[nm].update(x=x_, feet=f_ if q < 1 else FL - 60 - 20 * abs(math.sin(r * 5)), arm=170, arm_l=-170, laugh=True, noshadow=True, twirl=0.0, mirror=False)
            if q > 0.9:
                k = clamp((r - 2.4) / 3.0)
                sc.over.append(lambda img, d: [leaf(d, 1250 + 600 * math.cos(j * 0.5) * k, FL - 100 - 500 * math.sin(math.pi * k) * abs(math.sin(j * 0.7)) + 200 * k, 1.3, j + r * 4, LEAFC[j % 4]) for j in range(16)])
                sc.under.append(lambda img, d: pile(d, 1250, FL + 10, 0.9, t, 1.0, 17, 420))
                sc.word("JUMP!", 1250, 230, 150, PURP, r - 2.3) if r < 4.4 else None

@v
def V_dance(sc):
    u, t = sc.u, sc.t; sc.sun = True; cast(sc)
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 780), ("hazel", 1120))):
        sw = math.sin(u * math.pi * 1.0 + i)
        sc.A[nm].update(x=x, arm=95 + 60 * sw, arm_l=-95 + 60 * sw, laugh=True, tilt=14 * sw, mirror=int(u * 2 + i) % 2 == 0)
        sc.A[nm].update(feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    sc.A["hazel"].update(twirl=1.0 if (u % 4) < 2 else 0.0)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    sc.over.append(lambda img, d: [leaf(d, 100 + 250 * j + 50 * math.sin(u + j), (u * 160 + 190 * j) % 800 + 40, 1.1, u * 3 + j, LEAFC[j % 4]) for j in range(8)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "TWIRL DANCE!", u + 0.4, HZC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["SPIN!", "TWIRL!", "CRUNCH!"][j], 960, 200, 120, [GREEN, ORANGE, RED][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; sc.sun = True; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    sc.under.append(lambda img, d: pile(d, 1500, FL + 10, 0.6, t, 0.0, 18))
    for nm, x in (("kid", 420), ("papa", 780)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["hazel"].update(x=1120 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, twirl=1.0 if int(ph / 4) % 2 else 0.0, laugh=True, arm=150, arm_l=-150)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    sc.over.append(lambda img, d: [leaf(d, 150 + 330 * j, (t * 130 + 210 * j) % 760 + 40, 1.0, t * 3 + j, LEAFC[j % 4]) for j in range(6)])
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "LEAF PARTY!", u + 0.4, HZC, y=300))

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
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Rake slow, jump high... see you soon!", 64, HZC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _yard_bg(cx, cy, blur=3):
    img = make_yard(False, True).filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def _flying_leaves(d, n=14, seed=3):
    rnd = random.Random(seed)
    for j in range(n): leaf(d, rnd.uniform(80, W - 80), rnd.uniform(200, 900), rnd.uniform(1.3, 2.0), rnd.uniform(0, 6.3), LEAFC[j % 4])
def thumb_a(path):
    """LEAF PAPA?! - Papa covered head to toe in leaves inside a leaf tornado, Hazel twirling."""
    img = _yard_bg(1000, 420); d = ImageDraw.Draw(img)
    tornado(d, 1000, 1160, 900, 1.2, 0.3, 30)
    _stick(img, B.char_layer("papa", 0.82, mirror=True, mouth=0.9, arm=165, arm_l=-165, brows=1), 1000, 1230, 12); d = ImageDraw.Draw(img)
    leaf_cover(d, dict(x=1000, s=0.82, feet=1230), 0.3)
    _flying_leaves(d, 12, 5)
    S.hazel_sticker(img, 0.55, 1720, 1080, 12, t=0.05, twirl=1.0, arm=150, arm_l=-150, mouth=0.6); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    _stick(img, B.frog_img(0.5, 0.0), 1240, 470, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["LEAF", "PAPA?!"], 360, 30, [170, 180], [ORANGE, RED])
    B.bubble(d, 1640, 90, "WHOOSH!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """WHEELBARROW PAPA - Papa upside down flying into the wheelbarrow, leaves everywhere."""
    img = _yard_bg(1000, 420); d = ImageDraw.Draw(img)
    pumpkin(d, 1500, 1060, 1.1, True)
    barrow(d, 1040, 1060, 0.0, 0.0, 0.0)
    L = B.char_layer("papa", 0.8, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1).rotate(-150, expand=True, resample=Image.BICUBIC)
    _stick(img, L, 900, 820, 12); d = ImageDraw.Draw(img)
    _flying_leaves(d, 16, 7)
    S.hazel_sticker(img, 0.55, 1720, 1060, 12, t=0.6, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLIP", "PAPA?!"], 360, 30, [170, 180], [RED, BLUE])
    B.bubble(d, 1640, 90, "BUMP!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """MEET HAZEL! - Hazel's tail spins like a propeller, a giant leaf pile, Papa + Barsy blown back, Froggy flying."""
    img = _yard_bg(1000, 420); d = ImageDraw.Draw(img)
    pile(d, 1450, 1090, 1.1, 0.0, 0.0, 6, 420)
    LK.wind(d, 1000, 650, 300, 560, 1.0, 0.3, 300)
    S.hazel_sticker(img, 0.82, 1050, 1110, 14, t=0.05, twirl=1.0, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.72, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1), 470, 1150, 12, rot=10); d = ImageDraw.Draw(img)
    windy_on(d, dict(x=470, s=0.72, feet=1150), 0.3)
    _stick(img, B.frog_img(0.5, 0.3), 1600, 330, 10); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 1760, 1100, 12, rot=-6); d = ImageDraw.Draw(img)
    _flying_leaves(d, 10, 9)
    S.thumb_words(d, ["MEET", "HAZEL!"], 360, 30, [170, 180], [BLUE, HZC])
    B.bubble(d, 1640, 90, "WHOOSH!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_leaf_raking_mix_up", (W, H))
