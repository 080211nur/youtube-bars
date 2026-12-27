"""Papa's Ice Cream Truck Mix-Up! — 16:9 STORY cartoon, ~8.1 min (2026-12-16, third long video of the day). KIP THE KANGAROO returns.
Setting: a sunny TOWN STREET (pastel houses, a lamp post, a bench, a tree) with Papa's pastel ICE CREAM TRUCK (a giant cone on the
roof, striped awning, serving window), a scrolling downhill chase through town and a little park with a big soft bush.
Story: Papa: "Today I'm the ice cream man!" -> the menu: vanilla, strawberry, chocolate -> KIP hops up to help (a scoop out of
his pouch) -> SONG 1 "Ding-a-Ling Ice Cream" -> COUNT 5 scoops on one tall cone -> TRY 1 the stuck scoop: Papa pulls, it
catapults: STRAWBERRY HAT -> TRY 2 the sprinkle shaker lid pops off: SPRINKLE STORM, sprinkle Papa -> call & response
(LICK, lick! BRRR brain freeze! freeze!) -> FROGGY hides in the freezer and pops out frosty with an icicle crown -> TRY 3 the
swirl machine goes crazy: an ice cream mountain - ICE CREAM PAPA with a cherry on top (hook) -> sub BONK -> TRY 4 Papa juggles
three cones... they land on Kip's ears: CONE-EAR KIP -> sad (no ice cream left to give) -> Kip: "One at a time! SCOOP, CONE,
SMILE!" -> SONG 2 "One Scoop, Two Scoops" (count 1..5 cones for the friends) -> TWIST: Froggy hops on the brake lever, the
truck rolls down the hill -> CHASE through town (puddle SPLASH, flapping laundry line, bouncy ball BONK, Kip's big hop misses
into a hedge) -> QUIZ "Which cone has THREE scoops?" -> the truck bumps into a soft bush, scoops fly up, Kip's SUPER HOP catches
them in his pouch with Froggy -> SHARE cones with everyone -> Papa finally gets his own cone... PLOP! Kip's pouch has one more
-> reprise party -> outro.
Hook (first 5 s): ICE CREAM PAPA -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
WALK_Y = 860                 # sidewalk top
PX, PS = 760, 0.74
BX, KS = 220, 0.62
FX, FS = 400, 0.5
KX, KPS = 1680, 0.55
TRX = 1250                   # truck centre when parked
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (255, 120, 180)
VAN = (255, 245, 215); STRAW = (255, 150, 185); CHOC = (150, 95, 60); MINT = (160, 235, 200); LEMON = (255, 235, 130); BLUEB = (150, 190, 255)
FLAV = [STRAW, VAN, CHOC, MINT, BLUEB, LEMON]
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Ding ~a ~ling, the truck is here!", "G4 G4 E5 D5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Ice cream time, so give a cheer!", "A4 A4 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Pink and white and choc ~'late brown,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Best ice cream in all the town!", "D5 E5 F5 D5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Scoop it up and stack it high,", "G4 G4 E5 D5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Up, up, up, up to the sky!", "A4 B4 C5 D5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Lick it slow, it's cold and sweet,", "A5 G5 E5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ice cream is a yum ~my treat!", "D5 E5 F5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One scoop, two scoops, on my cone,", "C5 C5 D5 D5 E5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("One for Bar ~sy, all his own!", "D5 D5 E5 F5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three scoops, four scoops, one more try,", "E5 E5 F5 F5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Five big cones, oh me, oh my!", "A5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Scoop it, cone it, give a smile,", "C5 C5 D5 D5 E5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Take your turn and wait a while,", "D5 E5 F5 E5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Share with friends, it's so much fun,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Ice cream smiles for ev ~ery ~one!", "D5 E5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Thank you, Kip! Hop, hop, hoo ~ray!", "D5 E5 F5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 122, 112, 128
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 14.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 14.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 18.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 16.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 20.0), ("share", 16.0), ("papacone", 18.0), ("party", slen(SONG3, BPM3) + 12.5), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
MTN_U = 7.6                        # u in try3: Papa buried in the ice cream mountain
HOOK_BEAT, HOOK_U = "try3", MTN_U + 0.8
SPEED = 470.0

DLG = [
    ("open", 1.0, "papa", "Ta-daa! My ice cream truck!"), ("open", 4.6, "kid", "Papa is the ICE CREAM MAN!"), ("open", 8.4, "papa", "Ding-a-ling-a-ling!"),
    ("plan", 0.6, "papa", "Vanilla, strawberry, chocolate!"), ("plan", 4.6, "kid", "And sprinkles!"), ("plan", 8.0, "star", "Yummy!"),
    ("meet", 0.6, "kid", "Who's hopping here?"), ("meet", 4.4, "kip", "Hop, hop, HOORAY! It's Kip!"), ("meet", 8.2, "kip", "Can I help? I have a scoop!"),
    ("meet", 11.6, "papa", "Welcome, helper Kip!"),
    ("count", 0.6, "kip", "Count the scoops!"), ("count", 10.8, "kid", "FIVE scoops! So tall!"),
    ("try1", 0.6, "papa", "This scoop is stuck..."), ("try1", 3.8, "papa", "Pull... PULL..."), ("try1", 8.6, "kid", "Papa, your head!"),
    ("try1", 12.2, "kip", "A strawberry hat!"), ("try1", 16.0, "papa", "Cold, cold, COLD!"),
    ("try2", 0.6, "papa", "Now, sprinkles!"), ("try2", 3.8, "papa", "Shake, shake..."), ("try2", 8.6, "kid", "A sprinkle storm!"),
    ("try2", 12.4, "kip", "Papa is a cupcake!"), ("try2", 16.0, "papa", "I'm so... sparkly!"),
    ("callresp", 0.6, "kip", "LICK, lick, lick!"), ("callresp", 4.6, "kid", "BRRR! Brain freeze!"), ("callresp", 8.8, "kip", "And... FREEZE!"),
    ("froggy", 1.4, "kid", "Where is Froggy?"), ("froggy", 4.8, "papa", "Froggy? Froggy!"), ("froggy", 8.4, "kip", "The freezer is wiggling!"),
    ("froggy", 12.0, "frog", "Brrr-ibbit! So cold!"), ("froggy", 14.8, "kid", "Froggy has an ice crown!"),
    ("try3", 0.6, "papa", "The swirl machine! Faster!"), ("try3", 3.4, "papa", "More, more, MORE!"), ("try3", 5.6, "kid", "Papa, STOP!"),
    ("try3", 10.2, "kid", "ICE CREAM PAPA!"), ("try3", 13.6, "kip", "With a cherry on top!"), ("try3", 17.4, "papa", "I'm a sundae..."),
    ("try4", 0.6, "papa", "I can juggle cones!"), ("try4", 4.0, "papa", "One, two, three... oops!"), ("try4", 8.6, "kid", "Look at Kip's ears!"),
    ("try4", 11.8, "kip", "I'm a cone-ear kangaroo!"), ("try4", 15.0, "papa", "Sorry, Kip!"),
    ("sad", 1.0, "papa", "No ice cream for anyone..."), ("sad", 5.0, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "kip", "One at a time!"), ("lesson", 3.6, "kip", "First... SCOOP!"), ("lesson", 7.4, "kid", "Then... the CONE!"),
    ("lesson", 11.2, "papa", "And a big SMILE!"), ("lesson", 15.0, "kip", "Slow and happy!"), ("lesson", 18.6, "papa", "Let's try again!"),
    ("twist", 0.6, "papa", "Five happy cones!"), ("twist", 4.0, "frog", "Ribbit! What's this?"), ("twist", 6.6, "kid", "The brake! The truck is rolling!"),
    ("twist", 10.0, "papa", "Down the hill!"), ("twist", 12.6, "kip", "Hop on, Barsy! BOING-BOING!"),
    ("chase", 2.4, "papa", "Stop, truck!"), ("chase", 9.4, "kid", "Look out! A puddle!"), ("chase", 16.0, "papa", "Splish-splash!"),
    ("chase", 19.6, "kid", "The laundry!"), ("chase", 24.2, "papa", "Who turned off the lights?"), ("chase", 29.6, "kid", "A bouncy ball!"),
    ("chase", 33.6, "papa", "BONK! Boing!"), ("chase", 40.6, "kip", "I can hop to it!"), ("chase", 44.4, "kid", "Oh no, the hedge!"),
    ("land", 0.8, "kid", "The big soft bush!"), ("land", 3.4, "papa", "The scoops are flying!"), ("land", 5.4, "kip", "SUPER HOP!"),
    ("land", 9.4, "frog", "Ribbit! Pouch ride!"), ("land", 13.0, "papa", "Hop, hop, HOORAY!"), ("land", 16.4, "kid", "Thank you, Kip!"),
    ("share", 0.6, "kip", "Ice cream for everyone!"), ("share", 11.6, "kid", "One for each friend!"),
    ("papacone", 0.6, "papa", "And one for ME!"), ("papacone", 3.4, "papa", "Mmm... oh no!"), ("papacone", 6.6, "kid", "PLOP!"),
    ("papacone", 9.6, "kip", "Wait! My pouch!"), ("papacone", 13.0, "papa", "A giant cone! Thank you, Kip!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- small helpers ----------------
def arc(p0, p1, q, h=200):
    q = clamp(q); return p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q - h * math.sin(math.pi * q)
def kip_hop(u, period=0.6, amp=120):
    ph = (u / period) % 1.0
    if ph < 0.18: return 0.0, ph / 0.18 * 0.6
    if ph < 0.25: return 0.0, 0.6 * (1 - (ph - 0.18) / 0.07)
    q = (ph - 0.25) / 0.75; return amp * math.sin(math.pi * q), 0.0
def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
def papa_top(a): return a["x"], B.head_y(a["s"], a["feet"]) - 230 * a["s"]
def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2), (x, y + r)], fill=col)
def kid_on_back(sc, kx, kfeet, t, **kw):
    a = dict(z=1, mirror=True, arm=150, arm_l=-150, look=(30, -20), noshadow=True); a.update(kw)
    return sc.actor("kid", "kid", kx - 185, kfeet - 290, KS - 0.12, **a)
def kip_ears(a):
    s = a["s"]; f = a["feet"] - 70 * a.get("crouch", 0.0) * s * 0
    return [(a["x"] + sx * 115 * s, a["feet"] - 1180 * s) for sx in (-1, 1)]

# ---------------- ice cream props ----------------
def scoop(d, x, y, r, col, drips=True):
    d.ellipse([x - r, y - r, x + r, y + r * 0.9], fill=col, outline=OUTL, width=max(2, int(r / 9)))
    if drips:
        for k in range(4):
            dx = -r * 0.75 + k * r * 0.5; dy = r * (0.55 + 0.2 * (k % 2))
            d.ellipse([x + dx - r * 0.22, y + dy - r * 0.2, x + dx + r * 0.22, y + dy + r * 0.25], fill=col)
    d.ellipse([x - r * 0.5, y - r * 0.6, x - r * 0.15, y - r * 0.3], fill=tuple(min(255, v + 40) for v in col))
def cone(d, x, y, s=1.0, scoops=(), rot=0.0, cherry=False):
    """(x, y) = top centre of the cone (where the scoops sit)."""
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    pts = [T(-48, 0), T(48, 0), T(0, 150)]
    d.polygon(pts, fill=(230, 175, 95), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(5 * s)))
    for k in range(1, 4):
        d.line([T(-48 + 16 * k, 0), T(-12 + 8 * k, 110 - 20 * k)], fill=(195, 140, 70), width=max(1, int(3 * s)))
        d.line([T(48 - 16 * k, 0), T(12 - 8 * k, 110 - 20 * k)], fill=(195, 140, 70), width=max(1, int(3 * s)))
    for i, c in enumerate(scoops):
        p = T(0, -30 - 66 * i); scoop(d, p[0], p[1], 52 * s, c, drips=(i == 0))
    if cherry:
        p = T(0, -30 - 66 * len(scoops) - 18); d.ellipse([p[0] - 20 * s, p[1] - 20 * s, p[0] + 20 * s, p[1] + 20 * s], fill=RED, outline=OUTL, width=3)
        d.line([p, (p[0] + 14 * s, p[1] - 40 * s)], fill=(60, 140, 60), width=max(2, int(4 * s)))
def sprinkles(d, x0, y0, x1, y1, n, seed=1, k=1.0):
    rnd = random.Random(seed)
    for i in range(int(n * k)):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1); a = rnd.uniform(0, math.pi); L = 12
        d.line([(x - L * math.cos(a), y - L * math.sin(a)), (x + L * math.cos(a), y + L * math.sin(a))], fill=RC[i % 6], width=6)
def shaker(d, x, y, s=1.0, rot=0.0, lid=True):
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [T(-40, -60), T(40, -60), T(40, 70), T(-40, 70)]; d.polygon(body, fill=(255, 255, 255), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=4)
    for k in range(5): p = T(-24 + 12 * k, 10 + 10 * (k % 2)); d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=RC[k])
    if lid:
        lp = [T(-44, -60), T(44, -60), T(44, -90), T(-44, -90)]; d.polygon(lp, fill=PINK, outline=OUTL)
def scooper(d, x, y, ang, s=1.0, col=None):
    ca, sa = math.cos(ang), math.sin(ang)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.line([T(0, 0), T(0, 150)], fill=OUTL, width=int(20 * s)); d.line([T(0, 0), T(0, 150)], fill=(90, 160, 230), width=int(12 * s))
    c = T(0, -10); r = 34 * s; d.chord([c[0] - r, c[1] - r, c[0] + r, c[1] + r], 180 + math.degrees(ang), 360 + math.degrees(ang), fill=(200, 205, 215), outline=OUTL, width=4)
    if col is not None: q = T(0, -30); scoop(d, q[0], q[1], 32 * s, col, False)
def tub(d, x, base, col, s=1.0, label=None):
    d.rounded_rectangle([x - 70 * s, base - 110 * s, x + 70 * s, base], radius=int(14 * s), fill=(255, 255, 255), outline=OUTL, width=5)
    d.ellipse([x - 64 * s, base - 128 * s, x + 64 * s, base - 92 * s], fill=col, outline=OUTL, width=4)
    d.rectangle([x - 70 * s, base - 70 * s, x + 70 * s, base - 40 * s], fill=col)
def machine(d, x, base, s=1.0, on=0.0, t=0.0):
    d.rounded_rectangle([x - 110 * s, base - 330 * s, x + 110 * s, base], radius=int(24 * s), fill=(240, 240, 250), outline=OUTL, width=6)
    d.rounded_rectangle([x - 80 * s, base - 300 * s, x + 80 * s, base - 200 * s], radius=int(16 * s), fill=(170, 215, 250), outline=OUTL, width=4)
    for k in range(3): d.ellipse([x - 60 * s + k * 50 * s, base - 270 * s, x - 34 * s + k * 50 * s, base - 244 * s], fill=(RED, YEL, GREEN)[k] if on < 0.5 or (int(t * 8) + k) % 2 else (255, 255, 255), outline=OUTL, width=2)
    d.polygon([(x - 30 * s, base - 200 * s), (x + 30 * s, base - 200 * s), (x + 14 * s, base - 150 * s), (x - 14 * s, base - 150 * s)], fill=(200, 205, 215), outline=OUTL)
    d.line([(x + 110 * s, base - 260 * s), (x + 180 * s, base - 300 * s + 60 * s * on)], fill=OUTL, width=int(14 * s))
    d.ellipse([x + 164 * s, base - 318 * s + 60 * s * on, x + 200 * s, base - 282 * s + 60 * s * on], fill=RED, outline=OUTL, width=3)
    if on > 0: d.line([(x + 120 * s, base - 350 * s), (x + 150 * s, base - 380 * s)], fill=OUTL, width=4)
def freezer(d, x, base, s=1.0, lid=0.0, shake=0.0):
    jx = shake * 6 * math.sin(shake * 40)
    d.rounded_rectangle([x - 150 * s + jx, base - 220 * s, x + 150 * s + jx, base], radius=int(18 * s), fill=(220, 240, 255), outline=OUTL, width=6)
    d.rectangle([x - 120 * s + jx, base - 160 * s, x + 120 * s + jx, base - 40 * s], outline=(170, 200, 230), width=4)
    for k in range(5): B.star(d, x - 90 * s + 45 * k * s + jx, base - 100 * s, 14 * s, (255, 255, 255))
    ly = base - 220 * s - 60 * s * lid
    d.rounded_rectangle([x - 160 * s + jx, ly - 30 * s, x + 160 * s + jx, ly + 6 * s], radius=int(12 * s), fill=(150, 200, 245), outline=OUTL, width=5)
def ball(d, x, y, r, rot=0.0):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=OUTL, width=5)
    for k, c in enumerate((RED, BLUE, YEL)):
        a0 = math.degrees(rot) + k * 120; d.pieslice([x - r, y - r, x + r, y + r], a0, a0 + 60, fill=c)
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=5)
def hedge(d, x, base, s=1.0, col=(70, 170, 75)):
    for (dx, dy, r) in ((-200, -80, 110), (-70, -130, 130), (80, -130, 130), (210, -80, 110), (0, -60, 140)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=col, outline=OUTL, width=5)
    for (dx, dy) in ((-120, -170), (60, -200), (180, -110), (-210, -90)):
        d.ellipse([x + dx * s - 12, base + dy * s - 12, x + dx * s + 12, base + dy * s + 12], fill=(255, 200, 220))
def puddle(d, x, base, s=1.0):
    d.ellipse([x - 200 * s, base - 24 * s, x + 200 * s, base + 30 * s], fill=(120, 185, 240), outline=OUTL, width=4)
    d.arc([x - 120 * s, base - 12 * s, x + 40 * s, base + 14 * s], 200, 320, fill=(255, 255, 255), width=5)
def laundry_line(d, x, t):
    d.line([(x - 400, 380), (x + 400, 380)], fill=OUTL, width=5)
    for k, c in enumerate((PINK, BLUEB, YEL, MINT)):
        cx = x - 300 + 200 * k; sw = 8 * math.sin(t * 5 + k)
        d.polygon([(cx - 60, 380), (cx + 60, 380), (cx + 70 + sw, 560), (cx - 50 + sw, 560)], fill=c, outline=OUTL)
def sheet_on_head(d, a, t):
    hx, hy = papa_top(a)
    pts = [(hx - 150, hy + 40), (hx + 150, hy + 40), (hx + 190 + 10 * math.sin(t * 7), hy + 380), (hx - 170 + 10 * math.sin(t * 7 + 1), hy + 380)]
    d.polygon(pts, fill=BLUEB, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    for dx in (-50, 50): d.ellipse([hx + dx - 18, hy + 170, hx + dx + 18, hy + 210], fill=OUTL)

# ---------------- the truck ----------------
def truck(d, x, base, s=1.0, t=0.0, roll=0.0, win=True, ding=0.0):
    w = 860 * s; hh = 520 * s
    x0, x1 = x - w / 2, x + w / 2
    # body
    d.rounded_rectangle([x0, base - hh, x1 - 200 * s, base - 60 * s], radius=int(40 * s), fill=(255, 225, 240), outline=OUTL, width=7)
    d.rounded_rectangle([x1 - 230 * s, base - hh * 0.72, x1, base - 60 * s], radius=int(50 * s), fill=(255, 225, 240), outline=OUTL, width=7)
    d.polygon([(x1 - 200 * s, base - hh * 0.68), (x1 - 40 * s, base - hh * 0.68), (x1 - 20 * s, base - hh * 0.42), (x1 - 200 * s, base - hh * 0.42)], fill=(170, 215, 250), outline=OUTL)
    d.rectangle([x0 + 10 * s, base - 160 * s, x1 - 10 * s, base - 110 * s], fill=MINT)
    for k in range(int(w / (60 * s))):
        xx = x0 + 30 * s + k * 60 * s
        if xx < x1 - 240 * s: d.ellipse([xx - 10 * s, base - 145 * s, xx + 10 * s, base - 125 * s], fill=(255, 255, 255))
    # serving window + awning
    wx0, wx1, wy0, wy1 = x0 + 120 * s, x0 + 520 * s, base - hh + 110 * s, base - 240 * s
    d.rectangle([wx0, wy0, wx1, wy1], fill=(110, 80, 80) if win else (170, 215, 250), outline=OUTL, width=6)
    d.rectangle([wx0 - 20 * s, wy1, wx1 + 20 * s, wy1 + 26 * s], fill=(240, 240, 250), outline=OUTL, width=5)
    for k in range(8):
        ax = wx0 - 40 * s + k * (wx1 - wx0 + 80 * s) / 8
        d.polygon([(ax, wy0 - 60 * s), (ax + (wx1 - wx0 + 80 * s) / 8, wy0 - 60 * s), (ax + (wx1 - wx0 + 80 * s) / 8, wy0 - 10 * s), (ax, wy0 - 10 * s)], fill=(PINK if k % 2 else (255, 255, 255)), outline=OUTL)
        d.chord([ax, wy0 - 30 * s, ax + (wx1 - wx0 + 80 * s) / 8, wy0 + 10 * s], 0, 180, fill=(PINK if k % 2 else (255, 255, 255)), outline=OUTL)
    # menu: three scoop pictures
    mx = x0 + 580 * s
    d.rounded_rectangle([mx, base - hh + 80 * s, mx + 160 * s, base - 260 * s], radius=int(14 * s), fill=(255, 255, 255), outline=OUTL, width=4)
    for k, c in enumerate((VAN, STRAW, CHOC)): scoop(d, mx + 80 * s, base - hh + 130 * s + k * 62 * s, 22 * s, c, False)
    # giant cone on the roof
    cone(d, x0 + 330 * s, base - hh - 120 * s, 1.15 * s, (STRAW, VAN), 0.0, True) if s > 0.3 else None
    d.rectangle([x0 + 300 * s, base - hh - 10 * s, x0 + 360 * s, base - hh], fill=OUTL)
    # bell
    bx, by = x0 + 60 * s, base - hh + 40 * s; sw = 0.4 * math.sin(t * 20) * ding
    d.polygon([(bx - 26 * s + 30 * s * sw, by), (bx + 26 * s + 30 * s * sw, by), (bx + 34 * s + 30 * s * sw, by + 44 * s), (bx - 34 * s + 30 * s * sw, by + 44 * s)], fill=YEL, outline=OUTL)
    # wheels
    for wxx in (x0 + 160 * s, x1 - 160 * s):
        r = 70 * s; d.ellipse([wxx - r, base - 2 * r + 10 * s, wxx + r, base + 10 * s], fill=(60, 60, 70), outline=OUTL, width=5)
        c = (wxx, base - r + 10 * s); d.ellipse([c[0] - r * 0.45, c[1] - r * 0.45, c[0] + r * 0.45, c[1] + r * 0.45], fill=(210, 210, 220), outline=OUTL, width=3)
        for k in range(3):
            a = roll + k * 2.09; d.line([c, (c[0] + r * 0.45 * math.cos(a), c[1] + r * 0.45 * math.sin(a))], fill=OUTL, width=4)
    return (wx0, wy0, wx1, wy1)
def win_rect(x=TRX, base=FL, s=1.0):
    w = 860 * s; hh = 520 * s; x0 = x - w / 2
    return (x0 + 120 * s, base - hh + 110 * s, x0 + 520 * s, base - 240 * s)

# ---------------- backgrounds ----------------
def house(d, x, base, w, h, col, roof, door_col=(255, 255, 255)):
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=col, outline=OUTL, width=5)
    d.polygon([(x - w / 2 - 30, base - h), (x + w / 2 + 30, base - h), (x, base - h - w * 0.45)], fill=roof, outline=OUTL)
    d.line([(x - w / 2 - 30, base - h), (x + w / 2 + 30, base - h), (x, base - h - w * 0.45), (x - w / 2 - 30, base - h)], fill=OUTL, width=5)
    d.rounded_rectangle([x - 40, base - 150, x + 40, base], radius=30, fill=door_col, outline=OUTL, width=4)
    for sx in (-1, 1):
        wx = x + sx * w * 0.28; d.rectangle([wx - 45, base - h + 60, wx + 45, base - h + 150], fill=(170, 215, 250), outline=OUTL, width=4)
        d.line([(wx, base - h + 60), (wx, base - h + 150)], fill=(255, 255, 255), width=5)
def lamp_post(d, x, base):
    d.line([(x, base), (x, base - 520)], fill=OUTL, width=18); d.line([(x, base), (x, base - 520)], fill=(80, 90, 110), width=10)
    d.rounded_rectangle([x - 34, base - 590, x + 34, base - 510], radius=10, fill=(255, 235, 150), outline=OUTL, width=5)
def tree(d, x, base, s=1.0):
    d.rectangle([x - 22 * s, base - 260 * s, x + 22 * s, base], fill=(140, 90, 50), outline=OUTL, width=4)
    for (dx, dy, r) in ((-80, -300, 100), (60, -320, 110), (0, -400, 110)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=(90, 180, 85), outline=OUTL, width=5)
def bench(d, x, base):
    d.rectangle([x - 150, base - 110, x + 150, base - 90], fill=(190, 130, 80), outline=OUTL, width=4)
    d.rectangle([x - 150, base - 200, x + 150, base - 170], fill=(190, 130, 80), outline=OUTL, width=4)
    for sx in (-1, 1): d.line([(x + sx * 130, base - 90), (x + sx * 130, base)], fill=OUTL, width=10)
def street_base(img, d):
    for (x, y, s) in [(300, 110, 0.7), (1100, 80, 0.6), (1650, 140, 0.5)]: K.cloud(d, x, y, s)
    d.ellipse([1720, 30, 1870, 180], fill=(255, 225, 90))
def ground(d):
    d.rectangle([0, WALK_Y, W, H], fill=(225, 220, 215)); d.line([(0, WALK_Y), (W, WALK_Y)], fill=OUTL, width=5)
    for x in range(0, W, 160): d.line([(x, WALK_Y), (x - 40, 1000)], fill=(200, 195, 190), width=4)
    d.rectangle([0, 1000, W, H], fill=(110, 110, 120)); d.line([(0, 1000), (W, 1000)], fill=OUTL, width=5)
    for x in range(40, W, 260): d.rectangle([x, 1036, x + 120, 1048], fill=(255, 255, 255))
def make_street():
    img = B.gradient(W, H, (120, 195, 255), (220, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img); street_base(img, d)
    house(d, 260, WALK_Y, 420, 330, (255, 220, 170), (230, 110, 90))
    house(d, 760, WALK_Y, 380, 300, (190, 230, 200), (90, 130, 200))
    house(d, 1260, WALK_Y, 440, 340, (220, 205, 250), (240, 150, 60))
    house(d, 1740, WALK_Y, 380, 310, (255, 245, 180), (200, 90, 140))
    tree(d, 1000, WALK_Y + 10, 1.0); lamp_post(d, 520, WALK_Y + 20)
    ground(d)
    return img
STREET = make_street()
TILE_KIND = ["houses", "park", "houses", "shops", "houses", "park"]
def make_tile(kind, i):
    img = B.gradient(W, H, (120, 195, 255), (220, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    K.cloud(d, 300 + 400 * (i % 3), 120, 0.6)
    if kind == "houses":
        cols = [((255, 220, 170), (230, 110, 90)), ((190, 230, 200), (90, 130, 200)), ((220, 205, 250), (240, 150, 60)), ((255, 245, 180), (200, 90, 140))]
        for k, x in enumerate((260, 760, 1260, 1740)): c = cols[(k + i) % 4]; house(d, x, WALK_Y, 400, 300 + 20 * (k % 2), c[0], c[1])
        lamp_post(d, 1000, WALK_Y + 20)
    elif kind == "park":
        d.ellipse([-300, 600, 1100, 960], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([800, 620, 2300, 960], fill=(150, 212, 118), outline=OUTL, width=4)
        for k, x in enumerate((250, 900, 1550)): tree(d, x, WALK_Y, 1.0 + 0.15 * (k % 2))
        bench(d, 600, WALK_Y + 10)
    else:
        for k, x in enumerate((320, 960, 1600)):
            c = [(255, 200, 200), (200, 225, 255), (255, 235, 180)][k]
            d.rectangle([x - 290, WALK_Y - 380, x + 290, WALK_Y], fill=c, outline=OUTL, width=5)
            for j in range(6): d.polygon([(x - 290 + j * 97, WALK_Y - 300), (x - 193 + j * 97, WALK_Y - 300), (x - 193 + j * 97, WALK_Y - 250), (x - 290 + j * 97, WALK_Y - 250)], fill=RC[(j + k) % 6] if j % 2 else (255, 255, 255), outline=OUTL)
            d.rectangle([x - 230, WALK_Y - 220, x + 60, WALK_Y - 40], fill=(170, 215, 250), outline=OUTL, width=4)
            d.rectangle([x + 110, WALK_Y - 220, x + 220, WALK_Y], fill=(255, 255, 255), outline=OUTL, width=4)
    ground(d)
    return img
_TILES = {}
def tile(i):
    key = i % len(TILE_KIND)
    if key not in _TILES: _TILES[key] = make_tile(TILE_KIND[key], key)
    return _TILES[key]
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    img = Image.new("RGB", (W, H)); img.paste(tile(i0), (int(-off), 0)); img.paste(tile(i0 + 1), (int(W - off), 0))
    return img
PARK = make_tile("park", 1)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def ding(mix, st, n=3, amp=0.16):
    for k in range(n): mix.tone(st + k * 0.16, 1568.0, 0.25, amp, "bell")
def plop(mix, st, amp=0.3): mix.add(st, S.whistle_slide(600, 200, 0.15, amp * 0.4)); mix.add(st + 0.1, S.splat(0.2, seed=int(st * 7) % 77))
def shake_s(mix, st, dur, amp=0.06):
    for k in range(int(dur / 0.12)): mix.add(st + k * 0.12, S.whoosh(0.08, amp, seed=k % 9))
def brr(mix, st, amp=0.1):
    for k in range(8): mix.tone(st + k * 0.05, 200 + 30 * (k % 2), 0.05, amp, "wood")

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
    ST.bed(mix, T, T + 12, "happy", 0.34, 118); mix.chime(T + 0.4, (523.25, 659.25, 783.99, 1046.5), 0.12)
    ding(mix, T + 8.4, 4); mix.add(T + 5.8, B.word_wow(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 106)
    for k, st in enumerate((0.8, 2.0, 3.2)): mix.pop(T + st, 0.3); mix.tone(T + st, NOTE[["C5", "E5", "G5"][k]], 0.25, 0.12, "glock")
    shake_s(mix, T + 5.0, 1.0)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 3.0, "sneaky", 0.36)
    for k in range(4): mix.add(T + 1.0 + k * 0.55, S.kip_boing(0.16))
    S.kip_boing_sfx(mix, T + 3.4, 0.3, 2); mix.chime(T + 4.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 4.0, T + 14, "happy", 0.34, 118); mix.pop(T + 9.4, 0.5); mix.add(T + 6.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["papa"] * 2 + ["kid"] * 2 + ["kip"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    ding(mix, L1[0]["t0"], 3, 0.1)
    for L in L1:
        if L["li"] == 5:
            for k in range(4): mix.tone(L["t0"] + k * 0.25, NOTE[["C5", "E5", "G5", "C6"][k]], 0.15, 0.08, "glock")
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.32, 112)
    for k, st in enumerate(SC_T): plop(mix, T + st, 0.3); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    mix.chime(T + 10.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 11.6, B.word_wow(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + FLING_U, "sneaky", 0.34, 118); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(6): mix.add(T + 3.6 + k * 0.4, S.whistle_slide(300 + 40 * k, 340 + 40 * k, 0.3, 0.06))
    mix.boing(T + FLING_U, 0.6); mix.add(T + FLING_U + 0.05, S.whistle_slide(400, 1500, 0.8, 0.12)); plop(mix, T + HAT_U, 0.6); S.hit(mix, T + HAT_U, 0.5)
    ST.bed(mix, T + HAT_U + 0.4, T + 22, "happy", 0.3, 120); mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); brr(mix, T + 16.4, 0.1)
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 6.4, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    shake_s(mix, T + 3.6, 2.6, 0.06); mix.pop(T + LID_U, 0.7); mix.add(T + LID_U, S.whistle_slide(700, 1600, 0.4, 0.1))
    for k in range(30): mix.tone(T + LID_U + 0.1 + k * 0.08, 1800 + 300 * (k % 4), 0.05, 0.04, "glock")
    ST.bed(mix, T + 7.0, T + 20, "party", 0.3, 120); mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 16.4 + k * 0.2, 1500 + 200 * k, 0.08, 0.06, "bell")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): mix.add(T + 1.4 + k * 0.6, S.whistle_slide(900, 1200, 0.2, 0.08))
    brr(mix, T + 5.4, 0.14); brr(mix, T + 6.0, 0.14)
    mix.tone(T + 10.0, 880, 0.12, 0.15, "toy"); mix.gong(T + 10.0, 0.15)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104)
    mix.boing(T + 0.8, 0.4); mix.thud(T + 1.6, 0.3)
    for k in range(8): mix.thud(T + 8.6 + k * 0.4, 0.12)
    mix.pop(T + 11.6, 0.6); brr(mix, T + 12.0, 0.12); mix.chime(T + 12.2, (1318.5, 1568.0, 2093.0, 2637.0), 0.12); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + MTN_U, "chase", 0.36); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(int((MTN_U - 2.4) / 0.3)): plop(mix, T + 2.4 + k * 0.3, 0.12 + 0.02 * k)
    mix.riser(T + MTN_U - 2.0, 2.0, 0.12); S.hit(mix, T + MTN_U, 0.8); mix.add(T + MTN_U, S.whoosh(0.8, 0.4))
    mix.pop(T + MTN_U + 1.0, 0.6); mix.chime(T + MTN_U + 1.1, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    ST.bed(mix, T + MTN_U + 0.6, T + 22, "party", 0.3, 120); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(9): mix.add(T + 2.4 + k * 0.33, S.whoosh(0.2, 0.06, seed=k))
    for k in range(3): mix.add(T + EAR_U[k] - 0.3, S.whistle_slide(500, 1300, 0.3, 0.08)); plop(mix, T + EAR_U[k], 0.4)
    mix.add(T + 9.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.kip_boing_sfx(mix, T + 12.4, 0.2, 2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100)
    for (lab, st, ok) in STEPS: mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    S.kip_boing_sfx(mix, T + 19.6, 0.2, 2)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["kip"] * 2 + ["kid"] * 2 + ["papa"] * 2 + ["all"] * 2, chords=("C", "G", "F", "C"))
    for k, ct in enumerate(CONE_T): plop(mix, ct, 0.2); mix.tone(ct, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.2, 0.08, "glock")
    mix.chime(CONE_T[-1] + 0.3, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 3.6, "happy", 0.32, 120)
    mix.boing(T + 3.8, 0.5); mix.tone(T + 4.6, 300, 0.1, 0.2, "wood"); mix.tone(T + 4.7, 200, 0.2, 0.2, "wood"); ST.bed(mix, T + 4.4, T + 7.0, "sneaky", 0.36)
    ding(mix, T + 6.0, 6, 0.12)
    ST.bed(mix, T + 7.0, T + 16, "chase", 0.4); S.kip_boing_sfx(mix, T + 12.6, 0.25, 2)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    for k in range(int(48 / 0.55)): mix.add(T + k * 0.55, S.kip_boing(0.05))
    for k in range(int(48 / 2.4)): ding(mix, T + 1.0 + k * 2.4, 2, 0.05)
    mix.add(T + PUD_U + PAPA_LAG, S.splash(1.0, 0.4, seed=12))
    mix.add(T + LINE_U + PAPA_LAG, S.whoosh(0.5, 0.25)); mix.add(T + LINE_U + PAPA_LAG + 0.3, whoa(), 0.7, mouth="papa")
    S.hit(mix, T + BALL_U + PAPA_LAG, 0.6); mix.boing(T + BALL_U + PAPA_LAG + 0.05, 0.7)
    S.kip_boing_sfx(mix, T + 41.0, 0.3, 1); mix.add(T + 41.3, S.whistle_slide(400, 1400, 0.6, 0.12)); mix.add(T + 42.4, S.whoosh(0.5, 0.3)); mix.thud(T + 42.4, 0.4)
    mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.chime(T + 11.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(T + 11.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_land(mix, T):
    ST.bed(mix, T, T + BUMP_U, "chase", 0.4); ding(mix, T + 0.4, 6, 0.1)
    mix.thud(T + BUMP_U, 0.6); mix.boing(T + BUMP_U, 0.7)
    for k in range(5): mix.add(T + BUMP_U + 0.1 + k * 0.1, S.whistle_slide(500 + 100 * k, 1400, 0.4, 0.06))
    S.kip_boing_sfx(mix, T + LHOP_U, 0.35, 1); mix.add(T + LHOP_U + 0.1, S.whistle_slide(300, 1500, 0.8, 0.12))
    for k in range(4): plop(mix, T + LHOP_U + 1.0 + k * 0.25, 0.25)
    mix.chime(T + LHOP_U + 2.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    ST.bed(mix, T + LHOP_U + 2.0, T + 20, "happy", 0.34, 120)
    mix.add(T + 13.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 16.4, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_share(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.34, 116)
    for k, st in enumerate(SHARE_T): mix.pop(T + st, 0.4); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    mix.add(T + 13.0, B.word_yay(), 1.0, mouth="kid")
@a
def A_papacone(mix, T):
    ST.bed(mix, T, T + 4.4, "happy", 0.32, 116); mix.add(T + 4.0, S.whistle_slide(900, 300, 0.6, 0.12)); plop(mix, T + 4.8, 0.8)
    ST.bed(mix, T + 5.0, T + 9.0, "sad", 0.3, 80); mix.add(T + 7.0, B.load_clip("ha_ha_ha"), 0.8, mouth="kid")
    S.kip_boing_sfx(mix, T + 9.6, 0.25, 2); mix.add(T + 11.0, S.whistle_slide(400, 1400, 0.5, 0.1)); mix.chime(T + 11.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.16)
    ST.bed(mix, T + 11.0, T + 18, "party", 0.34, 120); mix.add(T + 15.6, B.word_yay(), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    for k in range(int(TL.dur["party"] / 1.6)): mix.add(T + 2.0 + k * 1.6, S.kip_boing(0.06))
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); S.kip_boing_sfx(mix, e + 3.0, 0.25, 2); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    S.kip_boing_sfx(mix, T + 9.0, 0.25, 3)

MOUTH = {}

# ---------------- scene helpers ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, kip=None):
    t = sc.t; br = math.sin(t * 2.2)
    if kip is None: kip = sc.te >= TL["meet"] + 3.4
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 560 + 30 * math.sin(t * 0.9), 260 + 20 * math.sin(t * 1.7), 50, z=4, rot=0.2 * math.sin(t * 2))
    if kip: sc.actor("kip", "kip", KX, FL, KPS, z=2, mirror=True, arm=30 + 10 * br, arm_l=-30, look=(-10, 4))
def hand(a, left=False):
    ang = math.radians(a.get("arm_l" if left else "arm", -28 if left else 25)); sh = (245, 625) if left else (455, 625)
    ln = 130 if left else 140
    lx, ly = sh[0] + ln * math.sin(ang), sh[1] + ln * math.cos(ang)
    if a.get("mirror"): lx = 700 - lx
    return a["x"] - 350 * a["s"] + lx * a["s"], a["feet"] - 900 * a["s"] + ly * a["s"]
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)
def pouch_fly(sc, u0, u, K_, draw, to=None):
    if u < u0: return
    px, py = S.kip_pouch(K_["x"], K_["feet"], K_["s"], K_.get("crouch", 0.0))
    q = u - u0; side = 190 if K_.get("mirror") else -190; hx, hy = px - side, py - 150
    if q < 0.5: x, y = arc((px, py), (hx, hy), q / 0.5, 200)
    elif to is None: x, y = hx, hy + 14 * math.sin((q - 0.5) * 3)
    else: x, y = arc((hx, hy), to, (q - 0.5) / 0.6, 160)
    sc.over.append(lambda img, d: draw(d, x, y, q))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False); P = sc.A["papa"]
    dk = 2.2 - u if u < 2.2 else 0.0
    sc.truck_x = TRX + 1500 * ease(clamp(dk / 2.2)); sc.truck_roll = -sc.truck_x / 70
    if u < 2.4: P.update(x=PX, look=(40, 0))
    else: P.update(arm=170, arm_l=-60, laugh=u < 4.4, look=(10, -10))
    if 4.4 < u < 8.0: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u, 7, 40), laugh=True)
    if 8.4 < u: sc.ding = 1.0; sc.word("DING-A-LING!", TRX - 300, 150, 90, PINK, u - 8.4) if u < 10.4 else None
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "The Ice Cream Truck!", 120, pop(u - 2.4, 0.4) * (1 - clamp((u - 4.6) / 0.4))) if 2.4 < u < 5.0 else None)

@v
def V_sub(sc):
    cast(sc, kip=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

TUBS = [(1000, VAN), (1170, STRAW), (1340, CHOC)]
def counter(sc, skip=()):
    def f(img, d):
        d.rounded_rectangle([880, FL - 140, 1480, FL - 100], radius=10, fill=(255, 255, 255), outline=OUTL, width=5)
        for sx in (900, 1460): d.rectangle([sx - 12, FL - 100, sx + 12, FL + 10], fill=(200, 205, 215), outline=OUTL, width=3)
        for k, (x, c) in enumerate(TUBS):
            if k not in skip: tub(d, x, FL - 140, c, 0.9)
    sc.under.append(f)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False); counter(sc)
    for k, (x, c) in enumerate(TUBS):
        if 0.8 + k * 1.2 < u < 2.2 + k * 1.2: sc.word(["VANILLA", "STRAWBERRY", "CHOCOLATE"][k], x, 640, 60, (CHOC if k != 1 else PINK) if k else (200, 160, 90), u - 0.8 - k * 1.2)
    sc.A["papa"].update(arm=120, look=(30, 20))
    if 4.6 < u < 8.0:
        sc.A["kid"].update(arm=170, arm_l=-40, laugh=True)
        sc.over.append(lambda img, d: sprinkles(d, 900, 500, 1400, 760, 50, 3, clamp((u - 4.6) / 0.6)))

KHIDE = 1680
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False); counter(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1 if u < 3.6 else 0)
    if u < 3.4:
        q = u / 3.4; kx = 2100 - (2100 - KX) * q; lift, cr = kip_hop(u, 0.55, 120)
        K_ = sc.actor("kip", "kip", kx, FL - lift, KPS, z=2, mirror=True, crouch=cr, arm=60, arm_l=-60, look=(-14, 4), noshadow=lift > 30)
        if 0.6 < u < 3.0: sc.word("BOING!", kx, 200, 80, TEAL, (u - 0.6) % 0.55)
    else:
        K_ = sc.actor("kip", "kip", KX, FL, KPS, z=2, mirror=True, arm=150 if 4.2 < u < 7.4 else 30, arm_l=-150 if 4.2 < u < 7.4 else -30, look=(-14, 4), laugh=4.2 < u < 5.4 or u > 11.4)
        if u > 8.6:
            K_.update(pouch=1.0 if u < 9.4 else 0.3, arm=60 + 100 * clamp((u - 9.4) / 0.4))
            pouch_fly(sc, 8.8, u, K_, lambda d, x, y, q: scooper(d, x, y, 0.3 * math.sin(q * 3), 1.0))
        if 6.2 < u < 8.6: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)
    if 4.4 < u < 7.6: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "KIP", "is back!", u - 4.4, TEAL))

@v
def V_song1(sc):
    t = sc.t; cast(sc); counter(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, tilt=6 * sw * (1 if nm == "kid" else -1))
    lift, cr = kip_hop(t, 2 * b, 80); sc.A["kip"].update(feet=FL - lift, crouch=cr, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    sc.ding = 1.0 if li in (0, 1) else 0.0
    if L is not None:
        q = t - L["t0"]
        if li in (2, 3): sc.over.append(lambda img, d: [cone(d, 980 + 180 * k, 380 + 20 * math.sin(q * 4 + k), 1.0, (FLAV[[1, 0, 2][k]],)) for k in range(3)])
        if li in (4, 5):
            n = 1 + min(4, int(q / 0.6)) if li == 4 else 5
            sc.over.append(lambda img, d: cone(d, 1160, 560 if li == 4 else 560 - 30 * math.sin(q * 3), 1.0, FLAV[:n], 0.05 * math.sin(q * 4)))
        if li in (6, 7): sc.over.append(lambda img, d: [heart(d, 950 + 160 * k, 360 - 30 * math.sin(q * 3 + k), 44, (RED, PINK, ORANGE)[k]) for k in range(3)])
        sc.karaoke = L
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

SC_T = (2.0, 3.6, 5.2, 6.8, 8.4)
CONE_POS = (1170, 690)
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); counter(sc); K_ = sc.A["kip"]
    K_.update(x=1520, arm=150, arm_l=-60, look=(-20, -20))
    n = sum(1 for st in SC_T if u >= st)
    wob = 0.04 * math.sin(u * 3) * n / 5
    def f(img, d):
        cone(d, CONE_POS[0], CONE_POS[1], 0.9, FLAV[:n], wob)
        for k, st in enumerate(SC_T):
            if st - 0.6 < u < st:
                q = (u - st + 0.6) / 0.6; x, y = arc((1460, 520), (CONE_POS[0], CONE_POS[1] - 30 - 66 * 0.9 * k), q, 140); scoop(d, x, y, 46, FLAV[k], False)
    sc.over.append(f)
    for k, st in enumerate(SC_T):
        if st < u < st + 1.2: sc.word(str(k + 1), CONE_POS[0] + 200, CONE_POS[1] - 60 * k - 40, 90, RC[k], u - st)
    def ui(img, d):
        for k in range(5):
            c = FLAV[k] if k < n else (225, 225, 225); d.ellipse([W / 2 - 250 + k * 110, 80, W / 2 - 170 + k * 110, 160], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (W / 2 - 210 + k * 110, 120), str(k + 1), 50, (255, 255, 255), 1.0)
        if u > 10.4: B.big_text(d, (W / 2, 240), "5 scoops!", 110, PINK, pop(u - 10.4, 0.3))
    sc.ui.append(ui)
    if u > 10.6:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the stuck scoop -> STRAWBERRY HAT ----------------
FLING_U, HAT_U = 6.4, 7.4
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; counter(sc)
    if not sc.hook: badge_ui(sc, 1, "BIG SCOOP!")
    P.update(x=1170 - 260, arm=30, arm_l=-120, look=(30, 20))
    hx, hy = hand(P, left=True)
    if u < FLING_U:
        pull = 0.0 if u < 3.4 else clamp((u - 3.4) / 3.0)
        P.update(tilt=-14 * pull + 3 * math.sin(u * 20) * pull, brows=1 if u > 3.4 else 0, mouth=0.8 if u > 3.6 else None)
        sc.over.append(lambda img, d: scooper(d, 1170 - 30 * pull, FL - 200, -1.1 - 0.4 * pull, 1.0))
        if u > 4.0: sc.word("PULL!", 1000, 300, 90, ORANGE, (u - 4.0) % 1.0)
    else:
        q = u - FLING_U
        hx2, hy2 = papa_top(P)
        if u < HAT_U:
            x, y = arc((1170, FL - 260), (hx2, hy2 + 40), q / (HAT_U - FLING_U), 600)
            sc.over.append(lambda img, d: scoop(d, x, y, 90, STRAW))
            P.update(look=(10, -40), brows=1, mouth=0.9)
        else: sc.strawhat = True
        sc.over.append(lambda img, d: scooper(d, hx + 30, hy + 40, -0.4, 1.0))
        if FLING_U < u < FLING_U + 1.0: sc.word("BOING!", 1170, 500, 100, TEAL, q)
        if HAT_U < u < HAT_U + 1.2: sc.word("PLOP!", hx2 + 260, hy2 - 40, 120, PINK, u - HAT_U); sc.shake = 10 * max(0, 1 - (u - HAT_U) / 0.4)
    if P.get("mouth") is None: P.pop("mouth", None)
    if u > 8.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 11.6 else FL)
    if 12.2 < u < 15.0: sc.A["kip"].update(laugh=True, arm=150, arm_l=-150)
    if u > 16.0: P.update(brows=1, tilt=4 * math.sin(u * 30), mouth=0.6)

# ---------------- TRY 2: sprinkle storm ----------------
LID_U = 6.2
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; counter(sc)
    if not sc.hook: badge_ui(sc, 2, "SPRINKLES!")
    sc.strawhat = u < 1.0
    P.update(x=900, arm=125, arm_l=-40, look=(20, -40))
    hx, hy = hand(P)
    shk = math.sin(u * 22) * (3.6 < u < LID_U)
    if u < LID_U: sc.over.append(lambda img, d: shaker(d, hx, hy - 40 + 20 * shk, 1.1, 3.1 + 0.3 * shk))
    else:
        q = u - LID_U
        sc.over.append(lambda img, d: shaker(d, hx, hy - 40, 1.1, 3.1, lid=False))
        lx, ly = arc((hx, hy + 60), (hx + 300, FL - 10), min(1, q / 0.8), 200)
        sc.over.append(lambda img, d: d.rectangle([lx - 44, ly - 16, lx + 44, ly + 16], fill=PINK, outline=OUTL, width=4))
        sc.sprinkle = clamp(q / 2.0)
        if q < 3.0: sc.over.append(lambda img, d: sprinkles(d, hx - 300, hy - 100 + 200 * (q % 1), hx + 300, hy + 500, 70, int(q * 10)))
        if q < 1.2: sc.word("WHOOSH!", hx + 280, 200, 110, PURP, q)
        P.update(brows=1, mouth=0.8 if q < 2 else None, look=(0, 0))
    if 3.6 < u < LID_U: sc.word("SHAKE!", hx - 330, 470, 90, PINK, (u - 3.6) % 1.0)
    if P.get("mouth") is None: P.pop("mouth", None)
    if u > 8.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 11.6 else FL)
    if u > 12.4: sc.A["kip"].update(laugh=True, arm=150, arm_l=-150)
    if u > 16.0: P.update(laugh=True, arm=170, arm_l=-170)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); counter(sc)
    def f(img, d):
        if 1.0 < u < 4.4: B.big_text(d, (W / 2, 150), "LICK, lick, lick!", 120, PINK, pop(u - 1.0, 0.3))
        if 4.8 < u < 8.4: B.big_text(d, (W / 2, 150), "BRRR! Brain freeze!", 110, BLUE, pop(u - 4.8, 0.3))
        if 9.4 < u < 13.4: B.big_text(d, (W / 2, 150), "FREEZE!", 140, TEAL, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    nms = ("kid", "papa", "kip")
    if 1.0 < u < 4.4:
        for nm in nms:
            A_ = sc.A[nm]; A_.update(arm=110, arm_l=-30, mouth=0.4 + 0.4 * abs(math.sin(u * 8)), look=(0, -10))
            hx, hy = hand(A_) if nm != "kip" else (A_["x"] - 120, A_["feet"] - 560)
            sc.over.append(lambda img, d, hx=hx, hy=hy: cone(d, hx, hy - 30, 0.6, (STRAW,)))
    if 4.8 < u < 8.4:
        for nm in nms: sc.A[nm].update(tilt=4 * math.sin(u * 40), brows=1, arm=60, arm_l=-60, mouth=0.6)
        sc.over.append(lambda img, d: [d.line([(sc.A[nm]["x"] - 160, 400 + 20 * k), (sc.A[nm]["x"] - 120, 400 + 20 * k)], fill=(150, 200, 255), width=6) for nm in nms for k in range(3)])
    if 9.6 < u < 13.4:
        for nm, (a1, a2) in (("kid", (170, -40)), ("papa", (60, -160)), ("kip", (150, -150))): sc.A[nm].update(arm=a1, arm_l=a2, blink=False, mouth=0.0, look=(0, 0))
        sc.A["papa"].update(tilt=10)
        if 12.0 < u: sc.A["papa"].update(tilt=10 + 30 * clamp((u - 12.0) / 0.8), brows=1)
        if 12.6 < u: sc.word("WOBBLE!", PX + 200, 300, 90, ORANGE, u - 12.6)

# ---------------- Froggy in the freezer ----------------
FRZ = 520
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); counter(sc); F = sc.A["frog"]
    sc.A["kid"].update(x=160); sc.A["papa"].update(x=860)
    lid = 0.0
    if u < 0.6: pass
    elif u < 1.4:
        lid = 1.0; fx, fy = arc((FX, FL + 5), (FRZ, FL - 150), (u - 0.6) / 0.8, 260); F.update(x=fx, feet=fy, z=0, noshadow=True)
    else: F.update(nodraw=True)
    shake = (u - 8.4) if 8.4 < u < 11.6 else 0.0
    if 11.6 < u: lid = clamp((u - 11.6) / 0.3)
    sc.back.append(lambda img, d: None)
    sc.under.append(lambda img, d: freezer(d, FRZ, FL + 10, 1.0, lid, shake))
    if 4.0 < u < 8.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 5.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 5.0, 0.3)))
    if 8.4 < u < 11.6: sc.over.append(lambda img, d: S.ring(d, FRZ, FL - 110, 180 + 8 * math.sin(u * 8), YEL, 10))
    if u > 11.6:
        q = u - 11.6; F.update(nodraw=False, x=FRZ, feet=FL - 230 - 60 * ease(clamp(q / 0.3)) + 60 * ease(clamp((q - 0.4) / 0.3)), z=6, noshadow=True, brows=1 if q < 1.5 else 0)
        sc.frosty = True
        if q < 1.2: sc.word("BRRR!", FRZ, 420, 100, BLUE, q)
        if u > 14.4: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)

# ---------------- TRY 3: the crazy swirl machine -> ICE CREAM PAPA ----------------
MACH = 1180
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; counter(sc, skip=(1,))
    if not sc.hook: badge_ui(sc, 3, "SWIRL MACHINE!")
    on = clamp((u - 1.6) / 0.4) if u < MTN_U + 3 else 0.0
    sc.under.append(lambda img, d: machine(d, MACH, FL - 140, 1.0, on, t))
    P.update(x=900, arm=150, arm_l=-60, look=(30, -10))
    if u < MTN_U:
        q = clamp((u - 2.0) / (MTN_U - 2.0))
        P.update(brows=1 if u > 3.0 else 0, mouth=0.8 if u > 3.2 else None, arm=150 + 10 * math.sin(u * 10))
        def swirl(img, d, q=q):
            hgt = 60 + 520 * q
            for k in range(int(hgt / 40)):
                y = FL - 290 - 40 * k; w = 70 + 16 * math.sin(k * 0.8 + u * 4)
                d.ellipse([MACH - w + 14 * math.sin(k + u * 3), y - 30, MACH + w + 14 * math.sin(k + u * 3), y + 20], fill=VAN if k % 3 else STRAW, outline=OUTL, width=4)
        if u > 2.0: sc.over.append(swirl)
        if u > 5.0: sc.shake = 3
        if 4.6 < u < 6.0 and not sc.hook: sc.word("MORE!", MACH + 300, 220, 110, PINK, u - 4.6)
    else:
        q = u - MTN_U; sc.mountain = 1.0
        P.update(brows=1, mouth=0.6 if q < 2.0 else None, look=(0, -10), laugh=u > 17.0)
        if q < 0.6: sc.shake = 16 * (1 - q / 0.6)
        if q < 1.0 and not sc.hook: sc.word("SPLOOSH!", 1300, 220, 130, PINK, q)
        if q > 1.0: sc.cherry = True
        if 1.0 < q < 2.4 and not sc.hook: sc.word("CHERRY!", 600, 260, 90, RED, q - 1.0)
        if u > 10.0: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13.0 else FL)
        if u > 13.4: sc.A["kip"].update(laugh=True, arm=150, arm_l=-150)
    if P.get("mouth") is None: P.pop("mouth", None)

def mountain(d, P, t, cherry):
    x, f = P["x"], P["feet"]; hy = B.head_y(P["s"], f)
    cols = [VAN, STRAW, CHOC, MINT, BLUEB, LEMON]
    for row, (yy, n, r) in enumerate(((f + 40, 7, 110), (hy + 330, 6, 100), (hy + 220, 5, 90))):
        for k in range(n):
            xx = x - (n - 1) * r * 0.8 / 2 * 1.1 + k * r * 0.88
            scoop(d, xx, yy - 60, r, cols[(k + row * 2) % 6], drips=(row == 2))
    sprinkles(d, x - 300, hy + 160, x + 300, f, 40, 9)
    tx, ty = papa_top(P)
    scoop(d, tx, ty + 60, 70, STRAW, True)
    if cherry:
        d.ellipse([tx - 30, ty - 40, tx + 30, ty + 20], fill=RED, outline=OUTL, width=4); d.line([(tx, ty - 30), (tx + 20, ty - 90)], fill=(60, 140, 60), width=6)

@v
def V_bonk(sc):
    cast(sc); counter(sc); P = sc.A["papa"]; sc.sprinkle = 0.5
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: juggling cones -> CONE-EAR KIP ----------------
EAR_U = (6.0, 6.5, 7.2)
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]; counter(sc)
    if not sc.hook: badge_ui(sc, 4, "JUGGLE!")
    P.update(x=860, arm=150 + 20 * math.sin(u * 9), arm_l=-150 - 20 * math.sin(u * 9), look=(0, -40)); K_.update(x=1520, look=(-20, -10))
    ears = kip_ears(dict(K_))
    cols = [(STRAW,), (CHOC,), (MINT,)]
    def jug(img, d):
        for k in range(3):
            if u < 2.0: continue
            if u < 5.4:
                ph = (u * 1.6 + k / 3) % 1.0; x = 860 + 160 * math.cos(ph * 2 * math.pi); y = 330 - 220 * math.sin(ph * math.pi)
                cone(d, x, y, 0.6, cols[k], 0.3 * math.sin(u * 6 + k))
            elif u < EAR_U[k] + 0.0:
                q = (u - 5.4) / (EAR_U[k] - 5.4); ex, ey = ears[[0, 1, 0][k]] if k < 2 else (K_["x"], K_["feet"] - 1090 * K_["s"])
                x, y = arc((860, 200), (ex, ey), q, 260); cone(d, x, y, 0.6, cols[k], math.pi * q)
    sc.over.append(jug)
    for k in range(3):
        if u >= EAR_U[k]: sc.conee[k] = True
        if EAR_U[k] < u < EAR_U[k] + 1.0: sc.word("PLOP!", K_["x"] + (-200, 200, 0)[k], 260 - 40 * k, 90, PINK, u - EAR_U[k])
    if 5.0 < u < 8.0: P.update(brows=1, mouth=0.8)
    else: P.pop("mouth", None)
    if u > 8.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160)
    if 11.6 < u: K_.update(laugh=True, arm=150, arm_l=-150, feet=FL - kip_hop(u, 0.6, 60)[0] if u < 14 else FL)
    if u > 15.0: P.update(brows=2, arm=30, arm_l=-30)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); counter(sc, skip=(0, 1, 2))
    sc.A["papa"].update(brows=2, look=(30, 20), arm=10, arm_l=-10)
    sc.A["kip"].update(look=(-10, 20), ears=0.8, brows=2)
    sc.A["kid"].update(brows=2, look=(20, -10), arm=120, arm_l=-30)
    sc.over.append(lambda img, d: [d.ellipse([1000 + 170 * k - 50, FL - 260, 1000 + 170 * k + 50, FL - 230], fill=(200, 205, 215)) for k in range(3)])

STEPS = [("SCOOP", 3.6, 6.6), ("CONE", 7.4, 10.4), ("SMILE", 11.2, 14.2)]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); counter(sc); K_ = sc.A["kip"]
    K_.update(arm=150, arm_l=-40, look=(-20, -10))
    def steps(img, d):
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            x = 560 + 400 * k; y = 300; kk = pop(u - st, 0.3)
            d.rounded_rectangle([x - 170 * kk, y - 150, x + 170 * kk, y + 130], radius=30, fill=(255, 255, 255), outline=OUTL, width=6)
            if kk < 0.9: continue
            B.big_text(d, (x - 120, y - 110), str(k + 1), 56, ORANGE, 1.0)
            if k == 0: scooper(d, x, y - 20, 0.5, 0.9, STRAW)
            elif k == 1: cone(d, x, y - 70, 0.8, (STRAW,))
            else: d.ellipse([x - 70, y - 100, x + 70, y + 40], fill=YEL, outline=OUTL, width=5); d.arc([x - 40, y - 50, x + 40, y + 10], 20, 160, fill=OUTL, width=8); d.ellipse([x - 30, y - 70, x - 14, y - 50], fill=OUTL); d.ellipse([x + 14, y - 70, x + 30, y - 50], fill=OUTL)
            B.big_text(d, (x, y + 90), lab + "!", 54, BLUE, 1.0)
            if u > ok: c = pop(u - ok, 0.25); d.line([(x + 100, y - 110), (x + 118, y - 90 * c), (x + 150, y - 140 * c)], fill=GREEN, width=12)
    sc.over.append(steps)
    if 7.4 < u < 11.0: sc.A["kid"].update(arm=150, arm_l=-150, laugh=True)
    if 11.2 < u < 15.0: sc.A["papa"].update(laugh=True, arm=150, arm_l=-150)
    if u > 18.6:
        lift, cr = kip_hop(u - 18.6, 0.6, 90); K_.update(feet=FL - lift, crouch=cr, arm=160, arm_l=-160, laugh=True)

CONE_T = []
for li, offs in ((0, (0.0, 1.0)), (2, (0.0, 1.0)), (3, (1.0,))):
    for o in offs: CONE_T.append(L2[li]["t0"] + o * 60 / BPM2)
CONE_T.sort()
WHO5 = ["kid", "kip", "papa", "frog", "star"]
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); counter(sc); P = sc.A["papa"]; b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for x in CONE_T if t >= x)
    P.update(x=1170 - 250, arm=150 if n < 5 else 165, arm_l=-60 if n < 5 else -165, laugh=True)
    for nm, base in (("kid", 0),):
        sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi + base)) * 22)
    lift, cr = kip_hop(t, 2 * b, 60); sc.A["kip"].update(feet=FL - lift, crouch=cr, laugh=True)
    def cones(img, d):
        for k, ct in enumerate(CONE_T):
            if t < ct: continue
            who = sc.A.get(WHO5[k])
            if who is None: continue
            if who["kind"] == "star": tx, ty = who["x"], who["feet"] + 80
            elif who["kind"] == "frog": tx, ty = who["x"] + 60, who["feet"] - 150
            elif who["kind"] == "kip": tx, ty = who["x"] - 120, who["feet"] - 560
            else: tx, ty = hand(who) if who["kind"] != "papa" else hand(who, True)
            q = (t - ct) / 0.6
            x, y = arc((1170, FL - 260), (tx, ty - 40), q, 200) if q < 1 else (tx, ty - 40)
            cone(d, x, y, 0.55, (FLAV[k], FLAV[(k + 2) % 6]))
    sc.over.append(cones)
    if n >= 1: sc.A["kid"].update(arm=120, arm_l=-120 - 30 * sw)
    if n >= 2: sc.A["kip"].update(arm=60, arm_l=-140 - 20 * sw)
    def ui(img, d):
        for k in range(5):
            c = FLAV[k] if k < n else (225, 225, 225); x = W / 2 - 220 + k * 110
            d.ellipse([x - 40, 70, x + 40, 150], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 110), str(k + 1), 46, OUTL if FLAV[k] in (VAN, LEMON, MINT) else (255, 255, 255), 1.0)
    sc.ui.append(ui)
    for i, ct in enumerate(CONE_T):
        if ct < t < ct + 1.0: sc.word(str(i + 1), 1170, 420, 100, RC[i], t - ct)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT THE CONES!", u + 0.5, PINK, y=380))

# ---------------- twist: the truck rolls away ----------------
def twist_truck(u):
    if u < 4.8: return TRX
    q = u - 4.8; return TRX + 120 * q + 90 * q * q
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; K_ = sc.A["kip"]; F = sc.A["frog"]
    sc.truck_x = twist_truck(u); sc.truck_roll = (sc.truck_x - TRX) / 70; sc.ding = 1.0 if u > 6.0 else 0.0
    sc.cones_all = u < 6.0
    if u < 3.6:
        for nm in ("kid", "papa", "kip"): sc.A[nm].update(laugh=True, arm=150, arm_l=-150, look=(20, -10))
    bx, by = TRX + 330, FL - 400
    if u < 12.0: K_.update(x=KX + 190 * ease(clamp(u / 1.2)))
    if 3.0 < u < 3.8: fx, fy = arc((FX, FL + 5), (bx, by), (u - 3.0) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u >= 3.8: F.update(x=sc.truck_x + 330, feet=by, z=6, noshadow=True, laugh=u > 6.0)
    if 4.4 < u < 5.4: sc.word("CLICK!", bx, 300, 100, ORANGE, u - 4.4)
    if 6.0 < u < 8.0: sc.word("ROLL!", min(sc.truck_x, 1700), 250, 110, BLUE, u - 6.0)
    if sc.truck_x + 330 > W + 120: F.update(nodraw=True)
    if 6.0 < u < 12.0: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, laugh=False, feet=FL)
    if 8.4 < u < 10.0: sc.ui.append(lambda img, d: S.banner(d, W, "DOWN THE HILL!", u - 8.4 + 0.3, RED, y=300))
    if 12.0 < u:
        kx = KX + 190 + (2300 - KX - 190) * ease(clamp((u - 13.6) / 2.0)); lift, cr = kip_hop(u, 0.55, 100) if u > 13.6 else (0.0, 0.3)
        K_.update(x=kx, feet=FL - lift, crouch=cr, arm=60, arm_l=-60, mirror=False)
        if u < 12.8: kx2, ky2 = arc((BX, FL), (kx - 70, FL - 230), (u - 12.0) / 0.8, 260); Kd.update(x=kx2, feet=ky2, z=1, arm=150, arm_l=-150, noshadow=True)
        else: Kd.update(nodraw=True); kid_on_back(sc, kx, FL - lift, t)
    if u > 13.2: P.update(x=PX + 1600 * ease(clamp((u - 13.2) / 2.4)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
    if u > 13.4: sc.A["star"].update(x=560 + 1600 * ease(clamp((u - 13.6) / 2.0)))

# ---------------- chase down the hill ----------------
WX = 1500
PXC = 760
PUD_U, LINE_U, BALL_U = 9.0, 21.0, 30.0
PAPA_LAG = (WX - 300 - PXC) / SPEED
TS = 0.62
def chase_truck(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x
def kip_runner(sc, x, u, t, **kw):
    lift, cr = kip_hop(u, 0.55, 110)
    k = dict(z=2, mirror=False, arm=60, arm_l=-60, look=(20, -6), crouch=cr); k.update(kw)
    K_ = sc.actor("kip", "kip", x, FL - lift, KPS, noshadow=lift > 30, **k)
    kid_on_back(sc, x, FL - lift, t)
    return K_
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -6), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def truck_rider(sc, x, u, t):
    sc.back.append(lambda img, d: truck(d, x, FL + 10, TS, t, u * 6, True, 1.0))
    sc.actor("frog", "frog", x - 860 * TS / 2 + 320 * TS, FL + 10 - 520 * TS + 110 * TS + 150, FS * 0.8, z=0, noshadow=True, laugh=True)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    x = chase_truck(u); truck_rider(sc, x, u, t)
    P = papa_runner(sc, u, mouth=0.9 if u < 4 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    pu = PUD_U + PAPA_LAG; xp = PXC + SPEED * pu - sc.scroll
    if -400 < xp < W + 400: sc.back.append(lambda img, d: puddle(d, xp, FL + 20, 1.0))
    if pu < u < pu + 1.6:
        q = (u - pu) / 1.6; sc.over.append(lambda img, d: [d.ellipse([PXC + 300 * math.cos(-0.3 - 2.5 * k / 9) * q - 14, FL - 400 * math.sin(0.3 + 2.5 * k / 9) * q + 900 * q * q - 14, PXC + 300 * math.cos(-0.3 - 2.5 * k / 9) * q + 14, FL - 400 * math.sin(0.3 + 2.5 * k / 9) * q + 900 * q * q + 14], fill=(120, 185, 240), outline=(60, 130, 210), width=2) for k in range(10)])
        sc.word("SPLASH!", PXC + 100, 240, 120, BLUE, u - pu); P.update(brows=1, mouth=0.9)
    if u > pu + 0.4: sc.wet = True
    lu = LINE_U + PAPA_LAG; xl = PXC + SPEED * lu - sc.scroll
    if -500 < xl < W + 500 and u < lu: sc.mid.append(lambda img, d: laundry_line(d, xl, t))
    if lu <= u < lu + 3.6: sc.sheet = True
    bu = BALL_U + PAPA_LAG; xb = PXC + 150 + SPEED * bu - sc.scroll
    if u < bu and -200 < xb < W + 200: sc.back.append(lambda img, d: ball(d, xb, FL - 50, 60, -xb / 60))
    if bu <= u < bu + 2.0:
        q = (u - bu) / 2.0; hx, hy = papa_top(P)
        bx_, by_ = arc((hx, hy), (PXC - 500, FL - 50), q, 400); sc.over.append(lambda img, d: ball(d, bx_, by_, 60, q * 10))
        if q < 0.5: sc.word("BONK!", PXC, 230, 130, RED, u - bu); sc.shake = 10 * max(0, 1 - q / 0.3)
        sc.over.append(lambda img, d: ST.dizzy(d, hx, hy - 40, t, 120, 4) if q < 0.8 else None)
    hb = WX - 450
    if 40.8 < u < 44.6:
        q = u - 40.8
        sc.back.append(lambda img, d: hedge(d, hb, FL + 20, 1.0))
        if q < 1.6:
            hx, hy = arc((420, FL), (hb, FL - 60), q / 1.6, 260)
            sc.actor("kip", "kip", hx, hy, KPS, z=0, mirror=False, arm=170, arm_l=-170, look=(30, 20), noshadow=True); kid_on_back(sc, hx, hy, t)
        else:
            q2 = q - 1.6
            if q2 < 1.4:
                sc.actor("kip", "kip", hb, FL + 60, KPS, z=0, mirror=False, brows=1, mouth=0.8, arm=170, arm_l=-170, noshadow=True); kid_on_back(sc, hb, FL + 60, t)
                sc.front.append(lambda img, d: hedge(d, hb, FL + 20, 1.0))
                if q2 < 1.2: sc.word("RUSTLE!", hb, 300, 120, GREEN, q2)
                sc.over.append(lambda img, d: [d.ellipse([hb - 200 + 90 * k - 14, FL - 340 - 140 * math.sin(q2 * 3 + k) - 8, hb - 200 + 90 * k + 14, FL - 340 - 140 * math.sin(q2 * 3 + k) + 8], fill=(90, 180, 80), outline=OUTL, width=2) for k in range(5)])
            else:
                hx, hy = arc((hb, FL - 60), (420, FL), (q2 - 1.4) / 0.8, 200)
                sc.actor("kip", "kip", hx, hy, KPS, z=0, mirror=True, arm=170, arm_l=-170, noshadow=True); kid_on_back(sc, hx, hy, t)
                sc.leafy = True
    else:
        kip_runner(sc, 420 + (200 * clamp((u - 44.6) / 3) if u > 44.6 else 0), u, t)
        if u > 44.6: sc.leafy = True
    sc.actor("star", "star", 900 + 30 * math.sin(u * 2), 170 + 30 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 600, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "STOP THAT TRUCK!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    x = chase_truck(u + 2.0); truck_rider(sc, min(x, WX + 200), u, t)
    papa_runner(sc, u); sc.wet = True; kip_runner(sc, 420, u, t); sc.leafy = True
    sc.veil = 0.55; sc.bubbles = False
    pick = 1 if u > 11.0 else None
    def icon(d, i, cx, cy, s): cone(d, cx, cy + 10 * s, 0.7 * s, FLAV[:[2, 3, 1][i]])
    def q(img, d):
        B.big_text(d, (W / 2, 110), "Which cone has THREE scoops?", 90, PINK, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 490, [("A", "Two"), ("B", "Three"), ("C", "One")], u - 1.0, pick, icon, cw=380, ch=380)
    sc.ui.append(q)
    if 8.0 < u < 11.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))), 120, GREEN, pop((u - 8.0) % 1, 0.25)))
    if u > 11.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), "B! One, two, THREE!", 110, GREEN, pop(u - 11.0, 0.3)))

# ---------------- land: the soft bush stops the truck ----------------
BUSH_X = 1700
BUMP_U, LHOP_U = 2.8, 4.6
KCX, KCY = 1060, 700
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "park"; sc.wet = u < 12.0; sc.leafy = u < 12.0
    tx = -300 + (BUSH_X - 330 + 300) * ease(clamp(u / BUMP_U)) if u < BUMP_U else BUSH_X - 330 - 20 * math.sin(clamp((u - BUMP_U) / 0.5) * math.pi)
    sc.back.append(lambda img, d: hedge(d, BUSH_X, FL + 20, 1.2 + 0.08 * max(0, 1 - abs(u - BUMP_U) / 0.4)))
    sc.back.append(lambda img, d: truck(d, tx, FL + 10, TS, t, tx / 40, True, 1.0 if u < BUMP_U + 1 else 0.0))
    fx0, fy0 = tx - 860 * TS / 2 + 320 * TS, FL + 10 - 520 * TS + 110 * TS + 150
    # the scoops + Froggy fly up at the bump
    if u < BUMP_U: sc.actor("frog", "frog", fx0, fy0, FS * 0.8, z=0, noshadow=True, laugh=True)
    elif u < LHOP_U + 1.0:
        q = (u - BUMP_U) / (LHOP_U + 1.0 - BUMP_U)
        fx, fy = arc((fx0, fy0), (KCX + 40, KCY - 380 * 0.55 + 40), q, 420)
        sc.actor("frog", "frog", fx, fy, FS * 0.8, z=5, noshadow=True, laugh=True, rot=q * 720)
        def sc_fly(img, d, q=q):
            for k in range(4):
                x, y = arc((fx0 + 60 * k, fy0 - 60), (KCX - 40 + 30 * k, KCY - 300), clamp(q * 1.1 - 0.05 * k), 380 + 50 * k)
                scoop(d, x, y, 40, FLAV[k], False)
        sc.over.append(sc_fly)
        if q < 0.4: sc.word("BOING!", BUSH_X - 150, 300, 120, GREEN, u - BUMP_U)
    if u < LHOP_U: K_ = sc.actor("kip", "kip", 600, FL, KPS, z=2, mirror=False, crouch=clamp((u - 3.4) / 1.0), arm=60, arm_l=-60, look=(30, -30), brows=1)
    elif u < LHOP_U + 1.0:
        q = (u - LHOP_U) / 1.0; kx, kf = arc((600, FL), (KCX, KCY), q, 180)
        K_ = sc.actor("kip", "kip", kx, kf, KPS, z=2, mirror=False, arm=170, arm_l=-170, look=(30, -30), noshadow=True, pouch=q)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, kx - 200, kf - 300, 1, 2, 80))
    else:
        q = u - LHOP_U - 1.0
        if q < 0.8: kx, kf = arc((KCX, KCY), (1100, FL), q / 0.8, 60); K_ = sc.actor("kip", "kip", kx, kf, KPS, z=2, mirror=False, arm=120, arm_l=-120, noshadow=True, pouch=1.0)
        else: K_ = sc.actor("kip", "kip", 1100, FL - (kip_hop(u, 0.6, 60)[0] if 12.0 < u < 15.0 else 0), KPS, z=2, mirror=True, arm=160, arm_l=-160, laugh=True, pouch=0.6)
        px, py = S.kip_pouch(K_["x"], K_["feet"], K_["s"], K_.get("crouch", 0.0), K_.get("mirror", False))
        sc.actor("frog", "frog", px, py + 20, FS * 0.7, z=5, noshadow=True, laugh=True)
        sc.over.append(lambda img, d: [scoop(d, px - 60 + 40 * k, py - 10, 24, FLAV[k], False) for k in range(4)])
        if q < 1.2: sc.word("GOT THEM ALL!", 1100, 140, 110, GREEN, q)
        if 3.0 < q < 4.4: sc.word("POUCH RIDE!", 1100, 300, 90, GREEN, q - 3.0)
    if LHOP_U - 0.1 < u < LHOP_U + 1.2: sc.word("SUPER HOP!", 700, 200, 120, TEAL, u - LHOP_U)
    sc.actor("papa", "papa", 350, hop(u, 6, 30) if 12.4 < u < 15 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170 if u > LHOP_U else -40,
             brows=1 if u < LHOP_U + 1.5 else 0, laugh=u > 12.0, look=(30, -30))
    sc.actor("kid", "kid", 170, hop(u, 7, 40) if 12.0 < u < 15.0 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170 if u > LHOP_U else -40, laugh=u > 12.0, look=(30, -20))
    sc.actor("star", "star", 700 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 15.0: sc.over.append(lambda img, d: [heart(d, 900 + 90 * k, 200 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, KIP, GO!", u + 0.4, TEAL, y=300))

SHARE_T = (2.0, 3.8, 5.6, 7.4, 9.2)
@v
def V_share(sc):
    u, t = sc.u, sc.t; sc.bg = "park"
    sc.back.append(lambda img, d: hedge(d, BUSH_X, FL + 20, 1.2)); sc.back.append(lambda img, d: truck(d, BUSH_X - 330, FL + 10, TS, t, 0, True, 0))
    K_ = sc.actor("kip", "kip", 1060, FL, KPS, z=2, mirror=True, arm=120, arm_l=-40, laugh=u > 10, pouch=0.4 + 0.5 * abs(math.sin(u * 5)) if u < 10 else 0.2)
    P = sc.actor("papa", "papa", 640, FL, PS, z=1, mirror=True, arm=30, arm_l=-30, look=(20, -10))
    Kd = sc.actor("kid", "kid", 220, FL, KS, z=2, mirror=True, arm=40, arm_l=-30, look=(20, -10))
    F = sc.actor("frog", "frog", 400, FL + 5 - abs(math.sin(t * 2)) ** 8 * 40, FS, z=3)
    S_ = sc.actor("star", "star", 820 + 30 * math.sin(t * 0.9), 260 + 20 * math.sin(t * 1.7), 50, z=4)
    targets = [("kid", lambda: hand(Kd)), ("frog", lambda: (F["x"] + 60, F["feet"] - 150)), ("star", lambda: (S_["x"], S_["feet"] + 80)),
               ("kip", lambda: (1060 - 120, FL - 560)), ("bird", lambda: (1500, 300))]
    def f(img, d):
        for k, st in enumerate(SHARE_T):
            if u < st: continue
            px, py = S.kip_pouch(1060, FL, KPS, 0.0, True)
            tx, ty = targets[k][1](); q = (u - st) / 0.6
            x, y = arc((px, py), (tx, ty - 40), q, 220) if q < 1 else (tx, ty - 40)
            cone(d, x, y, 0.5 if k != 4 else 0.4, (FLAV[k], FLAV[(k + 3) % 6]))
    sc.over.append(f)
    # a little bluebird neighbor gets one too
    sc.over.append(lambda img, d: bird(d, 1500, 330 + 10 * math.sin(t * 6), t))
    for k, st in enumerate(SHARE_T):
        if st < u < st + 1.2: sc.word(str(k + 1), targets[k][1]()[0], 200, 90, RC[k], u - st)
    if u > SHARE_T[0] + 0.6: Kd.update(arm=120, laugh=True)
    def ui(img, d):
        n = sum(1 for st in SHARE_T if u >= st)
        for k in range(5):
            c = FLAV[k] if k < n else (225, 225, 225); d.ellipse([W / 2 - 250 + k * 110, 80, W / 2 - 170 + k * 110, 160], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (W / 2 - 210 + k * 110, 120), str(k + 1), 50, OUTL if FLAV[k] in (VAN, LEMON, MINT) else (255, 255, 255), 1.0)
    sc.ui.append(ui)
def bird(d, x, y, t):
    d.ellipse([x - 40, y - 30, x + 40, y + 30], fill=(110, 170, 250), outline=OUTL, width=4)
    d.ellipse([x + 20, y - 50, x + 60, y - 10], fill=(110, 170, 250), outline=OUTL, width=4)
    d.polygon([(x + 58, y - 34), (x + 80, y - 28), (x + 58, y - 22)], fill=ORANGE, outline=OUTL)
    d.ellipse([x + 40, y - 40, x + 48, y - 32], fill=OUTL)
    wa = 20 * math.sin(t * 14); d.polygon([(x - 10, y - 10), (x - 70, y - 40 - wa), (x - 40, y + 10)], fill=(80, 140, 230), outline=OUTL)

GIANT_U = 11.0
@v
def V_papacone(sc):
    u, t = sc.u, sc.t; sc.bg = "park"
    sc.back.append(lambda img, d: hedge(d, BUSH_X, FL + 20, 1.2)); sc.back.append(lambda img, d: truck(d, BUSH_X - 330, FL + 10, TS, t, 0, True, 0))
    K_ = sc.actor("kip", "kip", 1160, FL, KPS, z=2, mirror=True, arm=30, arm_l=-30, look=(-20, 0))
    P = sc.actor("papa", "papa", 760, FL, PS, z=1, mirror=True, arm=120, arm_l=-30, look=(20, -20))
    Kd = sc.actor("kid", "kid", 300, FL, KS, z=2, mirror=True, arm=120, arm_l=-30, look=(20, -10), laugh=True)
    sc.actor("frog", "frog", 480, FL + 5, FS, z=3)
    hx, hy = hand(P)
    if u < 4.2: sc.over.append(lambda img, d: cone(d, hx, hy - 40, 0.6, (CHOC,)))
    elif u < 4.8:
        q = (u - 4.2) / 0.6; sc.over.append(lambda img, d: (cone(d, hx, hy - 40, 0.6, ()), scoop(d, hx + 20 * q, hy - 70 + (FL - hy + 50) * q * q, 34, CHOC, False)))
    elif u < GIANT_U:
        sc.over.append(lambda img, d: (cone(d, hx, hy - 40, 0.6, ()), d.ellipse([hx - 60, FL - 10, hx + 60, FL + 30], fill=CHOC, outline=OUTL, width=4)))
        P.update(brows=2, look=(0, 40), mouth=0.5 if u < 7 else None)
        if 4.8 < u < 6.2: sc.word("PLOP!", hx, FL - 200, 120, CHOC, u - 4.8)
        if u > 6.6: Kd.update(arm=170, arm_l=-40)
    if P.get("mouth") is None: P.pop("mouth", None)
    if 9.4 < u < GIANT_U + 1.0:
        K_.update(pouch=0.6 + 0.4 * abs(math.sin(u * 8)), arm=110, look=(0, 30), brows=1)
    if u >= GIANT_U:
        q = u - GIANT_U; px, py = S.kip_pouch(1160, FL, KPS, 0.0, True)
        x, y = arc((px, py), (hx + 20, hy - 60), min(1, q / 0.8), 300)
        sc.over.append(lambda img, d: cone(d, x, y, 0.9, (VAN, STRAW, CHOC, MINT), 0.0, True))
        P.update(arm=150, laugh=q > 0.8, look=(10, -30)); K_.update(laugh=True, arm=150, arm_l=-150)
        if 0.6 < q < 2.0: sc.word("GIANT CONE!", 960, 200, 110, PINK, q - 0.6)
        if q > 3.6: Kd.update(arm=170, arm_l=-170, feet=hop(u, 7, 40))

@v
def V_party(sc):
    t, u = sc.t, sc.u; sc.bg = "park"
    sc.back.append(lambda img, d: truck(d, 1500, FL + 10, TS, t, 0, True, 1.0 if (int(t) % 4 == 0) else 0.0))
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 220), ("papa", 560)):
        sc.actor(nm, nm, x, FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, KS if nm == "kid" else PS, z=2 if nm == "kid" else 1, mirror=True, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, tilt=8 * sw)
    lift, cr = kip_hop(t, 2 * b, 120); sc.actor("kip", "kip", 1000, FL - lift, KPS, z=2, mirror=True, crouch=cr, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, noshadow=lift > 30)
    sc.actor("frog", "frog", 760, FL + 5 - abs(math.sin(ph * math.pi)) * 140, FS, z=3, rot=20 * math.sin(ph * math.pi))
    sc.actor("star", "star", W / 2 + 300 * math.sin(t * 0.8), 200, 50, z=4, rot=ph)
    sc.over.append(lambda img, d: [scoop(d, 200 + 220 * k, (t * 300 + k * 260) % 1300 - 200, 30, FLAV[k % 6], False) for k in range(8)])
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "ICE CREAM PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; sc.bg = "park"
    sc.back.append(lambda img, d: truck(d, 1500, FL + 10, TS, t, 0, True, 0))
    for nm, x in (("kid", 220), ("papa", 560)):
        sc.actor(nm, nm, x, FL, KS if nm == "kid" else PS, z=2 if nm == "kid" else 1, mirror=True, arm=150 + 25 * math.sin(t * 6), arm_l=-60, laugh=True)
    sc.actor("kip", "kip", 1000, FL - (kip_hop(u, 0.6, 120)[0] if 9 < u < 12 else 0), KPS, z=2, mirror=True, arm=150, arm_l=-150, laugh=True)
    sc.actor("frog", "frog", 760, FL + 5 - abs(math.sin(t * 5)) * 80, FS, z=3)
    sc.actor("star", "star", 1200, 230, 50, z=4)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Kip will be back! Hop, hop, HOORAY!", 76, TEAL, pop(u - 9.0, 0.3)))

# ---------------- render ----------------
def straw_hat(d, a, t):
    hx, hy = papa_top(a); scoop(d, hx, hy + 30, 110, STRAW, True)
    for k, dx in enumerate((-80, -20, 50, 95)): d.rectangle([hx + dx - 8, hy + 80, hx + dx + 8, hy + 140 + 20 * k % 50], fill=STRAW)
def sprinkle_papa(d, a, k):
    hx, hy = papa_top(a); s = a["s"] / 0.74
    sprinkles(d, hx - 200 * s, hy + 20 * s, hx + 200 * s, hy + 620 * s, 60, 4, k)
def frosty(d, a):
    x, f = a["x"], a["feet"]; s = a["s"] / FS
    top = f - 170 * s
    for k in range(5): d.polygon([(x - 60 * s + 30 * k * s, top), (x - 46 * s + 30 * k * s, top - 50 * s - 14 * (k % 2) * s), (x - 32 * s + 30 * k * s, top)], fill=(200, 240, 255), outline=OUTL)
def cone_ears(d, a, flags):
    ears = kip_ears(a); cols = [(STRAW,), (CHOC,), (MINT,)]
    pos = [ears[0], ears[1], (a["x"], a["feet"] - 1090 * a["s"])]
    for k in range(3):
        if flags[k]: x, y = pos[k]; cone(d, x, y + 20, 0.55, cols[k], math.pi)
def leafy(d, a):
    x, y = ST.head_top(a)
    for k in range(5): d.ellipse([x - 80 + 40 * k - 14, y + 20 + 10 * (k % 2) - 8, x - 80 + 40 * k + 14, y + 20 + 10 * (k % 2) + 8], fill=(90, 180, 80), outline=OUTL, width=2)
def wet_drops(d, a, t):
    hx, hy = papa_top(a)
    for k in range(4):
        y = hy + 100 + ((t * 300 + k * 90) % 400); x = hx - 150 + k * 100
        d.ellipse([x - 8, y - 12, x + 8, y + 8], fill=(120, 185, 240))

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "street"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.front = []; sc.veil = 0.0
    sc.truck_x = TRX; sc.truck_roll = 0.0; sc.ding = 0.0; sc.cones_all = False
    sc.strawhat = False; sc.sprinkle = 0.0; sc.frosty = False; sc.mountain = 0.0; sc.cherry = False; sc.conee = [False] * 3
    sc.wet = False; sc.sheet = False; sc.leafy = False
    V[beat](sc)
    if sc.bg == "street": img = STREET.copy()
    elif sc.bg == "park": img = PARK.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    if sc.bg == "street" and sc.truck_x < W + 600: truck(d, sc.truck_x, FL + 10 - 30, 1.0, t, sc.truck_roll, True, sc.ding)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (170, 165, 160))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 25:
            if sc.sprinkle > 0: sprinkle_papa(d, a, sc.sprinkle)
            if sc.strawhat: straw_hat(d, a, t)
            if sc.mountain > 0: mountain(d, a, t, sc.cherry)
            if sc.wet: wet_drops(d, a, t)
            if sc.sheet: sheet_on_head(d, a, t)
        if a["kind"] == "kip":
            if any(sc.conee) and beat in ("try4", "sad"): cone_ears(d, a, sc.conee if beat == "try4" else [True] * 3)
            if sc.leafy: leafy(d, a)
        if a["kind"] == "frog" and sc.frosty: frosty(d, a)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.front: f(img, d); d = ImageDraw.Draw(img)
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
                if who == "papa" and (sc.strawhat or sc.mountain or sc.sheet): hy -= 110
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 900, 560
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "ICE CREAM PAPA!", PINK)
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
def _glow_bg(c0, c1, cx, cy, ray=(255, 245, 210)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 255, 255), ray, 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 1100, cy - 900, cx + 1100, cy + 900], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(160))); return img

def thumb_a(path):
    """ICE CREAM PAPA - Papa buried in a huge ice cream mountain with a cherry on top, scoops flying, Kip + Barsy laughing."""
    img = _glow_bg((255, 210, 235), (255, 245, 250), 900, 420); d = ImageDraw.Draw(img)
    d.rectangle([0, 940, W, H], fill=(225, 220, 215)); d.line([(0, 940), (W, 940)], fill=OUTL, width=6)
    P = dict(x=900, feet=1250, s=1.0)
    _stick(img, B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 900, 1250, 14); d = ImageDraw.Draw(img)
    hy = B.head_y(1.0, 1250)
    for row, (yy, n, r) in enumerate(((1150, 8, 150), (1000, 7, 128))):
        for k in range(n): scoop(d, 900 - (n - 1) * r * 0.88 / 2 + k * r * 0.88, yy - 80, r, FLAV[(k + row * 2) % 6], drips=(row == 1))
    tx, ty = papa_top(P); scoop(d, tx, ty + 60, 90, STRAW, True)
    d.ellipse([tx - 40, ty - 50, tx + 40, ty + 30], fill=RED, outline=OUTL, width=5); d.line([(tx, ty - 40), (tx + 26, ty - 120)], fill=(60, 140, 60), width=8)
    sprinkles(d, 400, 600, 1400, 1080, 70, 2)
    for k in range(8):
        a = -math.pi * (0.1 + 0.8 * k / 7); r = 620
        scoop(d, 900 + r * math.cos(a), 600 + r * math.sin(a) * 0.75, 46, FLAV[k % 6], False)
    S.kip_sticker(img, 0.78, 1650, 1140, 14, mirror=True, laugh=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.55, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 450, 1030, 0.5, -10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["ICE CREAM", "PAPA?!"], 400, 30, [130, 175], [(255, 255, 255), PINK])
    B.bubble(d, 1690, 90, "SPLOOSH!", BLUE, 1.15)
    return S.thumb_save(img, path)

def thumb_b(path):
    """RUNAWAY TRUCK - the ice cream truck racing downhill with Froggy at the wheel, scoops flying, Papa + Kip chasing."""
    img = make_tile("houses", 0); d = ImageDraw.Draw(img)
    img = img.filter(ImageFilter.GaussianBlur(3)); d = ImageDraw.Draw(img)
    truck(d, 1250, 1000, 1.05, 0.0, 1.0, True, 1.0)
    S.frog_sticker(img, 1250 - 430 * 1.05 + 320 * 1.05, 1000 - 520 * 1.05 + 260, 0.6, 10); d = ImageDraw.Draw(img)
    for k in range(7): scoop(d, 900 + 120 * k, 220 + 60 * math.sin(k), 44, FLAV[k % 6], False)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 520, 1150, 14, rot=-8); d = ImageDraw.Draw(img)
    S.kip_sticker(img, 0.6, 200, 1100, 12, mirror=False, arm=60, arm_l=-60, crouch=0.4); d = ImageDraw.Draw(img)
    for k in range(4): d.line([(40, 600 + 60 * k), (180, 600 + 60 * k)], fill=(255, 255, 255), width=10)
    S.thumb_words(d, ["STOP", "THAT TRUCK!"], 400, 30, [160, 120], [(255, 255, 255), RED])
    B.bubble(d, 1700, 90, "DING!", PINK, 1.3)
    return S.thumb_save(img, path)

def thumb_c(path):
    """CONE EARS! - Kip huge with ice cream cones stuck on his ears, Papa juggling, Barsy laughing."""
    img = _glow_bg((200, 240, 255), (255, 250, 245), 1100, 420); d = ImageDraw.Draw(img)
    d.rectangle([0, 940, W, H], fill=(225, 220, 215)); d.line([(0, 940), (W, 940)], fill=OUTL, width=6)
    S.kip_sticker(img, 0.82, 1250, 1170, 16, mirror=True, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    a_ = dict(x=1250, feet=1170, s=0.82); ex = kip_ears(a_)
    for k, (x, y) in enumerate(ex + [(1250, 1170 - 1090 * 0.82)]): cone(d, x, y + 30, 0.9, ([STRAW, CHOC, MINT][k],), math.pi)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 560, 1150, 14); d = ImageDraw.Draw(img)
    for k in range(3): cone(d, 420 + 140 * k, 330 - 60 * (k % 2), 0.7, (FLAV[k],), 0.5 * k)
    _stick(img, B.char_layer("kid", 0.55, mirror=True, laugh=True, arm=170, arm_l=-170), 200, 1110, 12); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["CONE", "EARS?!"], 400, 30, [160, 185], [(255, 255, 255), TEAL])
    B.bubble(d, 1700, 90, "PLOP!", PINK, 1.3)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_ice_cream_truck", (W, H))
