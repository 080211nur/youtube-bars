"""Papa's Bike Ride Mix-Up! (Meet Rory the Raccoon) - 16:9 story cartoon, ~8:03 (2026-12-19, first long video of the day).
RORY THE RACCOON debuts (silvery-grey raccoon kid, black eye MASK, ringed bushy tail, ORANGE BACKPACK, little black hands;
the super sniffer who FINDS everything; catchphrase "Sniff, sniff... FOUND IT!").
Setting: a sunny American town PARK (bike path, autumn trees, pond, fountain, leaf piles, the town skyline) and a scrolling
chase down Main Street (shops with awnings).
Story: Barsy gets a shiny red bike -> PLAN: helmet, pedal, bell, ride = FUN -> the leaf pile goes "sniff, sniff!"... WHO'S
THAT?! Rory pops out holding Papa's lost bike key: "FOUND IT!" -> SONG 1 "Bike Ride Day" -> Rory sniffs out 5 acorns ->
TRY 1 Papa's BIG bike: round and round... CRASH into the bush = BUSH PAPA -> TRY 2 Barsy's TINY bike: knees up, a snail
passes him, the training wheel pops off -> call & response (RING-RING, PEDAL, STOP!) -> Froggy hides in the bike basket ->
TRY 3 the ramp: Papa FLIES over the path... SPLAT! = MUD PAPA (hook) -> Rory washes him with the hose -> sub BONK ->
TRY 4 the pump: the tire grows HUGE, BOING, Papa lands in the fountain = FOUNTAIN PAPA -> sad -> Rory: HELMET on / feet
on PEDALS / LOOK ahead / go SLOW -> SONG 2 "Ten Little Pedals" -> TWIST: Froggy sits on Barsy's bike and it rolls out of the
park by itself -> CHASE down Main Street (bunting DUCK, puddle SPLASH, pigeons FLUTTER, fruit stand BONK + apple hat; Rory
sniffs the trail) -> QUIZ "How many wheels does a bike have?" -> Rory grabs the basket, the bike stops in a leaf pile ->
Rory's backpack picnic ("Found it! Found it!") -> bike parade -> reprise party -> outro.
Hook (first 5 s): MUD PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
RX, RS = 1460, 0.4             # Rory
KB, PB = 0.95, 1.15            # bike sizes: Barsy's bike / Papa's bike
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
ROR = (230, 110, 20); MUD = (125, 85, 50); MUD2 = (95, 62, 36)
GRASS = (110, 195, 95); GRASS2 = (90, 170, 80); PATH = (235, 215, 175); PATH2 = (215, 190, 150)
LEAF = [(240, 120, 40), (250, 190, 40), (215, 70, 40), (190, 140, 50)]

mel = S.mel
SONG1 = [
    mel("Hel ~met on and off we ride,", "E5 E5 G5 C6 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Ring, ring, ring, the bell says hi!", "F5 F5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Ped ~al, ped ~al, round and round,", "C5 E5 G5 E5 F5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sniff, sniff, Ro ~ry, what you found?", "D5 D5 E5 F5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Up the hill and down we go,", "E5 E5 G5 C6 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Not too fast and not too slow!", "F5 F5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Wheels go whoosh, my friends are near,", "A5 A5 G5 F5 E5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Bike ride day, let's give a cheer!", "F5 E5 D5 G5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, ped ~al, nice and slow,", "C5 C5 F5 F5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Three and four, the wheels say go!", "E5 E5 G5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, look a ~head and see,", "D5 D5 G5 G5 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sniff like Ro ~ry, one, two, three!", "E5 G5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, hold on so tight,", "C5 C5 F5 F5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten now ring the bell!", "E5 E5 G5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Hel ~met on and feet down low,", "D5 F5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN ped ~als! Ring-ring, here we go!", "C6 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Bike ride day with Ro ~ry here!", "F5 E5 D5 G5 D5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 120, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 16.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 22.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 23.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 20.0), ("picnic", 16.0), ("parade", 15.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
RAMP_U, SPLAT_U, HOSE_U, CLEAN_U = 3.6, 5.4, 13.0, 16.0      # try3
HOOK_BEAT, HOOK_U = "try3", SPLAT_U + 0.7
SPEED = 450.0

DLG = [
    ("open", 1.0, "kid", "Papa, look! My new bike!"), ("open", 4.6, "papa", "Let's ride in the park!"), ("open", 8.4, "kid", "Ring, ring!"),
    ("plan", 0.6, "papa", "First, helmets on..."), ("plan", 4.4, "kid", "...then we pedal!"), ("plan", 8.4, "star", "And ring the bell!"),
    ("meet", 0.6, "kid", "The leaves are moving!"), ("meet", 2.8, "kid", "Who's that?!"), ("meet", 5.8, "rory", "Sniff, sniff... FOUND IT!"),
    ("meet", 9.0, "rory", "I'm Rory! I can find ANYTHING!"), ("meet", 13.0, "papa", "My lost bike key! Thank you!"),
    ("count", 0.6, "rory", "Sniff! Count the acorns!"), ("count", 9.0, "kid", "FIVE acorns!"),
    ("try1", 0.6, "papa", "My BIG bike! Watch me!"), ("try1", 3.4, "papa", "Whoa... round and round!"), ("try1", 7.4, "kid", "Papa, the bush!"),
    ("try1", 11.6, "rory", "A BUSH PAPA!"), ("try1", 14.6, "papa", "I meant to do that!"), ("try1", 18.0, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "I'll ride Barsy's bike!"), ("try2", 3.6, "kid", "Papa, it's too small!"), ("try2", 7.6, "kid", "A snail is faster!"),
    ("try2", 12.4, "rory", "Sniff, sniff... FOUND IT!"), ("try2", 15.6, "papa", "My knees..."), ("try2", 18.4, "kid", "Tiny bike Papa!"),
    ("callresp", 0.6, "rory", "Ring the bell with me!"), ("callresp", 4.6, "rory", "Now PEDAL fast!"), ("callresp", 8.6, "kid", "And STOP!"),
    ("froggy", 1.4, "kid", "Where is Froggy?"), ("froggy", 4.8, "papa", "Froggy? Froggy!"), ("froggy", 7.8, "rory", "Sniff, sniff... the basket!"),
    ("froggy", 12.0, "frog", "Ribbit! I'm a basket frog!"), ("froggy", 15.0, "kid", "Froggy was in the basket!"),
    ("try3", 0.6, "papa", "Now the BIG ramp!"), ("try3", 2.2, "kid", "Go, Papa, go!"), ("try3", 7.6, "kid", "Papa is all muddy!"),
    ("try3", 10.4, "rory", "I'll find the hose!"), ("try3", 16.8, "papa", "Clean again! Thank you!"), ("try3", 19.4, "kid", "Splashy Papa!"),
    ("try4", 0.6, "papa", "The tire needs air!"), ("try4", 3.4, "kid", "Papa, that's too much!"), ("try4", 9.8, "kid", "Papa is a fountain!"),
    ("try4", 12.6, "rory", "Sniff... a WET Papa!"), ("try4", 15.6, "papa", "Brrr! Wet, wet!"),
    ("sad", 1.0, "papa", "Bikes are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "rory", "I found the bike rules!"), ("lesson", 3.6, "rory", "Helmet on, feet on pedals..."), ("lesson", 7.4, "rory", "...look ahead, go SLOW!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 15.0, "papa", "Slow and steady!"), ("lesson", 18.6, "rory", "Let's ride! Sniff, sniff!"),
    ("twist", 0.6, "kid", "Yay! Papa can ride!"), ("twist", 3.0, "frog", "Ribbit! My turn!"), ("twist", 6.0, "kid", "Froggy! My bike!"),
    ("twist", 9.0, "papa", "It's rolling away!"), ("twist", 12.0, "rory", "I'll sniff the trail!"), ("twist", 14.4, "rory", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "rory", "Flags! DUCK!"), ("chase", 12.6, "kid", "A big puddle!"),
    ("chase", 16.6, "rory", "Splishy splashy!"), ("chase", 22.6, "kid", "Pigeons! HOP!"), ("chase", 27.6, "papa", "Coo, coo... whoa!"),
    ("chase", 32.4, "rory", "The fruit stand! Look out!"), ("chase", 37.6, "papa", "An apple hat!"), ("chase", 40.4, "rory", "Sniff... a shortcut!"),
    ("chase", 44.4, "kid", "There it is!"),
    ("land", 0.8, "kid", "Go, Rory, go!"), ("land", 2.4, "rory", "Got the basket!"), ("land", 6.0, "frog", "Ribbit! Leaf jump!"),
    ("land", 11.4, "papa", "Hooray for Rory!"), ("land", 15.6, "kid", "Thank you, Rory!"),
    ("picnic", 0.6, "rory", "Picnic time! Sniff, sniff..."), ("picnic", 4.0, "rory", "Found it! Found it!"), ("picnic", 9.4, "kid", "Sandwiches for everyone!"),
    ("picnic", 12.6, "papa", "Yum! Thank you, Rory!"),
    ("parade", 0.6, "papa", "Bike parade! Slow and steady!"), ("parade", 4.6, "kid", "Ring, ring!"), ("parade", 9.4, "rory", "I'm in the basket!"),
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

def wheel(d, x, y, R, ang, tire=(40, 40, 50), w=None):
    if R < 6: return
    w = min(w or max(4, int(R * 0.16)), int(R / 2) - 1)
    d.ellipse([x - R, y - R, x + R, y + R], outline=tire, width=w)
    d.ellipse([x - R + w, y - R + w, x + R - w, y + R - w], outline=(185, 190, 205), width=max(2, int(w * 0.35)))
    for k in range(6):
        a = ang + k * math.pi / 3; d.line([(x, y), (x + (R - w) * math.cos(a), y + (R - w) * math.sin(a))], fill=(170, 175, 190), width=max(2, int(R * 0.035)))
    d.ellipse([x - R * 0.12, y - R * 0.12, x + R * 0.12, y + R * 0.12], fill=(120, 125, 140), outline=OUTL, width=2)

def bike(d, x, base, s=1.0, ang=0.0, col=RED, basket=False, tw=False, tire=1.0, mirror=False, frog=False):
    """side-view bike facing RIGHT (mirror=True faces left); base = ground under the wheels.  Returns (seat, bar) points."""
    m = -1 if mirror else 1; R = 110 * s
    rw = (x - m * 190 * s, base - R * tire); fw = (x + m * 190 * s, base - R)
    crank = (x - m * 20 * s, base - R); seat = (x - m * 80 * s, base - R - 210 * s); bar = (x + m * 150 * s, base - R - 240 * s)
    if tw:
        for sx in (-1,):
            p = (rw[0] - m * 40 * s, base - 34 * s); d.line([rw, p], fill=(150, 155, 170), width=max(3, int(8 * s))); wheel(d, p[0], p[1], 34 * s, ang, (60, 60, 70))
    wheel(d, rw[0], rw[1], R * tire, ang); wheel(d, fw[0], fw[1], R, ang)
    fw2 = int(max(4, 22 * s))
    for (p0, p1) in ((rw, crank), (crank, seat), (seat, rw), (crank, (x + m * 120 * s, base - R - 190 * s)), (seat, (x + m * 120 * s, base - R - 190 * s)), ((x + m * 120 * s, base - R - 190 * s), fw)):
        d.line([p0, p1], fill=OUTL, width=fw2 + 6); d.line([p0, p1], fill=col, width=fw2)
    d.line([(x + m * 120 * s, base - R - 190 * s), bar], fill=OUTL, width=int(max(3, 14 * s)) + 4); d.line([(x + m * 120 * s, base - R - 190 * s), bar], fill=(170, 175, 190), width=int(max(3, 14 * s)))
    d.line([bar, (bar[0] - m * 50 * s, bar[1] - 6 * s)], fill=OUTL, width=int(max(4, 20 * s)))
    d.ellipse([seat[0] - 55 * s, seat[1] - 22 * s, seat[0] + 55 * s, seat[1] + 14 * s], fill=(50, 50, 60), outline=OUTL, width=3)
    d.ellipse([bar[0] - 14 * s, bar[1] - 30 * s, bar[0] + 14 * s, bar[1] - 4 * s], fill=YEL, outline=OUTL, width=2)   # bell
    for k in range(2):
        a = ang * 1.0 + k * math.pi; pp = (crank[0] + 40 * s * math.cos(a), crank[1] + 40 * s * math.sin(a))
        d.line([crank, pp], fill=(90, 95, 110), width=max(3, int(8 * s))); d.rectangle([pp[0] - 16 * s, pp[1] - 5 * s, pp[0] + 16 * s, pp[1] + 5 * s], fill=(60, 60, 70))
    if basket:
        bx0 = bar[0] + m * 10 * s
        box = [min(bx0, bx0 + m * 130 * s), bar[1] + 10 * s, max(bx0, bx0 + m * 130 * s), bar[1] + 100 * s]
        d.rounded_rectangle(box, radius=int(14 * s), fill=(220, 170, 100), outline=OUTL, width=4)
        for k in range(1, 4): d.line([(box[0] + (box[2] - box[0]) * k / 4, box[1] + 4), (box[0] + (box[2] - box[0]) * k / 4, box[3] - 4)], fill=(185, 135, 75), width=3)
        d.line([(box[0] + 4, (box[1] + box[3]) / 2), (box[2] - 4, (box[1] + box[3]) / 2)], fill=(185, 135, 75), width=3)
    return seat, bar

def basket_box(x, base, s=1.0, mirror=False):
    m = -1 if mirror else 1; R = 110 * s; bar = (x + m * 150 * s, base - R - 240 * s); bx0 = bar[0] + m * 10 * s
    return [min(bx0, bx0 + m * 130 * s), bar[1] + 10 * s, max(bx0, bx0 + m * 130 * s), bar[1] + 100 * s]

def helmet(d, a, col=BLUE):
    """a bike helmet on Papa / Barsy (drawn after the actor)."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); r = 240 * s
    d.chord([x - r, hy - r * 1.05, x + r, hy + r * 0.6], 180, 360, fill=col, outline=OUTL, width=5)
    for k in (-1, 0, 1): d.line([(x + k * r * 0.45, hy - r * 0.95), (x + k * r * 0.5, hy - r * 0.3)], fill=(255, 255, 255), width=max(3, int(10 * s)))

def acorn(d, x, y, s=1.0):
    d.ellipse([x - 22 * s, y - 20 * s, x + 22 * s, y + 30 * s], fill=(190, 120, 60), outline=OUTL, width=3)
    d.chord([x - 28 * s, y - 34 * s, x + 28 * s, y + 6 * s], 180, 360, fill=(120, 80, 45), outline=OUTL, width=3)
    d.line([(x, y - 30 * s), (x + 6 * s, y - 44 * s)], fill=(100, 65, 35), width=max(2, int(5 * s)))

def leaf_pile(d, x, base, w=360, h=150, seed=3, wob=0.0, t=0.0):
    rnd = random.Random(seed)
    d.chord([x - w / 2, base - h, x + w / 2, base + h * 0.4], 180, 360, fill=(225, 130, 45), outline=OUTL, width=5)
    for k in range(int(w / 9)):
        a = rnd.uniform(math.pi * 1.05, math.pi * 1.95); rr = rnd.uniform(0.2, 0.95)
        lx, ly = x + w / 2 * rr * math.cos(a), base + h * rr * math.sin(a) * 0.95
        lx += wob * 8 * math.sin(t * 25 + k)
        d.ellipse([lx - 16, ly - 9, lx + 16, ly + 9], fill=LEAF[k % 4], outline=(150, 80, 30), width=2)

def bush(d, x, base, s=1.0, shake=0.0, t=0.0):
    sx = 10 * shake * math.sin(t * 30)
    for (dx, dy, r) in ((-130, -110, 120), (0, -170, 150), (130, -110, 120), (-60, -60, 110), (70, -60, 110)):
        d.ellipse([x + sx + dx * s - r * s, base + dy * s - r * s, x + sx + dx * s + r * s, base + dy * s + r * s], fill=(70, 160, 80), outline=OUTL, width=5)
    for k in range(6):
        a = k * 1.1; d.ellipse([x + sx + 120 * s * math.cos(a) - 10, base - 140 * s + 70 * s * math.sin(a) - 10, x + sx + 120 * s * math.cos(a) + 10, base - 140 * s + 70 * s * math.sin(a) + 10], fill=(240, 90, 110))

def leaves_on(d, a, n=7, seed=5):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); rnd = random.Random(seed)
    for k in range(n):
        lx, ly = x + rnd.uniform(-200, 200) * s, hy - rnd.uniform(120, 260) * s
        d.ellipse([lx - 26 * s, ly - 14 * s, lx + 26 * s, ly + 14 * s], fill=(70, 160, 80) if k % 2 else LEAF[k % 4], outline=OUTL, width=2)
    d.line([(x - 60 * s, hy - 250 * s), (x - 110 * s, hy - 360 * s)], fill=(120, 80, 45), width=max(3, int(10 * s)))
    d.line([(x + 60 * s, hy - 250 * s), (x + 120 * s, hy - 350 * s)], fill=(120, 80, 45), width=max(3, int(10 * s)))

def mud_puddle(d, x, base, w=420, k=1.0):
    d.ellipse([x - w / 2 * k, base - 40 * k, x + w / 2 * k, base + 40 * k], fill=MUD, outline=OUTL, width=4)
    d.ellipse([x - w / 3 * k, base - 22 * k, x + w / 6 * k, base + 10 * k], fill=(150, 105, 65))

def mud_splash(d, x, y, q, n=10):
    if q < 0 or q > 1: return
    for k in range(n):
        a = math.pi * (0.05 + 0.9 * k / (n - 1)); r = 60 + 320 * q
        px, py = x + r * math.cos(a), y - r * math.sin(a) * 0.9 + 260 * q * q; rr = 26 * (1 - q) + 6
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=MUD, outline=MUD2, width=2)

def mud_spots(d, a, seed=4):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); rnd = random.Random(seed)
    for k in range(9):
        px, py = x + rnd.uniform(-220, 220) * s, hy + rnd.uniform(-150, 520) * s; r = rnd.uniform(20, 42) * s
        d.ellipse([px - r, py - r * 0.8, px + r, py + r * 0.8], fill=MUD2)

def ramp(d, x, base, w=320, h=110):
    d.polygon([(x - w / 2, base), (x + w / 2, base), (x + w / 2, base - h)], fill=(190, 140, 90), outline=OUTL)
    for k in range(1, 4): d.line([(x - w / 2 + w * k / 4, base), (x - w / 2 + w * k / 4, base - h * k / 4)], fill=(160, 110, 70), width=4)

def snail(d, x, base, s=1.0, t=0.0):
    d.ellipse([x - 60 * s, base - 30 * s, x + 70 * s, base], fill=(250, 220, 150), outline=OUTL, width=3)
    d.ellipse([x - 50 * s, base - 110 * s, x + 40 * s, base - 20 * s], fill=(240, 130, 160), outline=OUTL, width=4)
    d.arc([x - 30 * s, base - 90 * s, x + 20 * s, base - 40 * s], 0, 300, fill=(200, 80, 120), width=4)
    for sx in (40, 60): d.line([(x + sx * s, base - 26 * s), (x + (sx + 10) * s, base - 70 * s)], fill=OUTL, width=3); d.ellipse([x + (sx + 4) * s, base - 80 * s, x + (sx + 16) * s, base - 66 * s], fill=OUTL)

def pump(d, x, base, k=0.0):
    d.rectangle([x - 50, base - 14, x + 50, base], fill=(60, 120, 220), outline=OUTL, width=3)
    d.rectangle([x - 16, base - 170, x + 16, base - 14], fill=(60, 120, 220), outline=OUTL, width=3)
    hy = base - 190 - 70 * k
    d.line([(x, hy), (x, base - 170)], fill=(150, 155, 170), width=8); d.rounded_rectangle([x - 60, hy - 16, x + 60, hy + 4], radius=8, fill=(40, 40, 50))

def fountain(d, x, base, t, spout=1.0):
    d.ellipse([x - 200, base - 70, x + 200, base + 30], fill=(190, 200, 215), outline=OUTL, width=5)
    d.ellipse([x - 175, base - 60, x + 175, base + 8], fill=(120, 190, 245))
    d.rectangle([x - 30, base - 190, x + 30, base - 40], fill=(190, 200, 215), outline=OUTL, width=4)
    d.ellipse([x - 90, base - 215, x + 90, base - 170], fill=(190, 200, 215), outline=OUTL, width=4)
    if spout > 0:
        for k in range(5):
            a = math.pi * (0.2 + 0.15 * k); r = 120 * spout
            pts = [(x + r * q * math.cos(a) * 1.4 - 60 + 30 * k, base - 230 - 140 * spout * math.sin(math.pi * q)) for q in np.linspace(0, 1, 8)]
            d.line(pts, fill=(150, 210, 255), width=8)
        for k in range(6): q = (t * 1.5 + k / 6) % 1.0; d.ellipse([x - 140 + 50 * k - 6, base - 70 - 30 * q - 6, x - 140 + 50 * k + 6, base - 70 - 30 * q + 6], fill=(255, 255, 255))
def fountain_front(d, x, base):
    d.chord([x - 200, base - 70, x + 200, base + 30], 0, 180, fill=(190, 200, 215), outline=OUTL, width=5)

def water_spout(d, x, y, t, h=160):
    for k in range(3):
        pts = [(x + (k - 1) * 30 * q * 3, y - h * math.sin(math.pi * q * 0.5) + h * 0.6 * q * q) for q in np.linspace(0, 1, 10)]
        d.line(pts, fill=(150, 210, 255), width=10)
    for k in range(5): q = (t * 2 + k / 5) % 1.0; d.ellipse([x - 80 + 40 * k - 7, y - h * 0.5 + 120 * q - 7, x - 80 + 40 * k + 7, y - h * 0.5 + 120 * q + 7], fill=(255, 255, 255), outline=(150, 210, 255), width=2)

def hose_spray(d, x0, y0, x1, y1, t):
    for k in range(4):
        pts = [(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 120 * math.sin(math.pi * q) + 10 * (k - 1.5) * q) for q in np.linspace(0, 1, 10)]
        d.line(pts, fill=(150, 210, 255), width=10 - k)
    for k in range(6): q = (t * 3 + k / 6) % 1.0; d.ellipse([x1 - 60 + 120 * q - 8, y1 - 40 + 30 * math.sin(k) - 8, x1 - 60 + 120 * q + 8, y1 - 40 + 30 * math.sin(k) + 8], fill=(255, 255, 255))

def sandwich(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y + 30 * s), (x + 50 * s, y + 30 * s), (x, y - 40 * s)], fill=(250, 225, 170), outline=OUTL)
    d.line([(x - 44 * s, y + 18 * s), (x + 44 * s, y + 18 * s)], fill=GREEN, width=max(3, int(8 * s))); d.line([(x - 40 * s, y + 8 * s), (x + 40 * s, y + 8 * s)], fill=(240, 80, 80), width=max(3, int(6 * s)))

def puffs(d, x, y, q, n=9, R=200, col=(255, 255, 255)):
    for k in range(n):
        a = k * 2 * math.pi / n + 0.3; rr = R * (0.3 + q); px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.6; r = 50 * (1 - 0.5 * q) + 16
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=(215, 220, 235), width=3)

# ---------------- the park ----------------
FOUNTX, FOUNTB = 1700, 800
def tree(d, x, base, s=1.0, col=(240, 150, 50)):
    d.rectangle([x - 18 * s, base - 160 * s, x + 18 * s, base], fill=(130, 85, 50), outline=OUTL, width=3)
    for (dx, dy, r) in ((-60, -190, 90), (60, -190, 90), (0, -260, 110)):
        d.ellipse([x + dx * s - r * s, base + dy * s - r * s, x + dx * s + r * s, base + dy * s + r * s], fill=col, outline=OUTL, width=4)
def skyline(d, y, seed=2):
    rnd = random.Random(seed); x = 0
    while x < W:
        w = rnd.uniform(90, 180); h = rnd.uniform(120, 280)
        d.rectangle([x, y - h, x + w, y], fill=(185, 205, 235), outline=(160, 180, 215), width=3)
        for j in range(int(h / 50)):
            for i in range(int(w / 45)): d.rectangle([x + 14 + 45 * i, y - h + 18 + 50 * j, x + 30 + 45 * i, y - h + 38 + 50 * j], fill=(220, 232, 250))
        x += w + rnd.uniform(10, 40)
def make_park(fountain_on=True):
    img = B.gradient(W, H, (110, 185, 250), (215, 238, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([1580, 60, 1720, 200], fill=(255, 240, 150)); d.ellipse([1595, 75, 1705, 185], fill=(255, 250, 200))
    for (cx, cy, s) in ((300, 130, 0.8), (900, 90, 0.6), (1300, 170, 0.7)): K.cloud(d, cx, cy, s)
    skyline(d, 600)
    d.rectangle([0, 600, W, H], fill=GRASS); d.line([(0, 600), (W, 600)], fill=OUTL, width=4)
    for k, (x, col) in enumerate(((120, (240, 150, 50)), (380, (250, 200, 60)), (620, (220, 90, 50)), (1100, (240, 150, 50)), (1350, (250, 200, 60)), (1880, (220, 90, 50)))):
        tree(d, x, 640 + 10 * (k % 2), 0.9 + 0.1 * (k % 3), col)
    # pond (left back)
    d.ellipse([140, 690, 620, 790], fill=(110, 180, 240), outline=OUTL, width=4); d.ellipse([200, 705, 440, 740], fill=(170, 215, 250))
    # lamp posts + bench
    for x in (900, 1500):
        d.rectangle([x - 8, 520, x + 8, 790], fill=(50, 60, 70)); d.ellipse([x - 26, 490, x + 26, 540], fill=(255, 240, 170), outline=OUTL, width=4)
    d.rounded_rectangle([1020, 720, 1260, 745], radius=6, fill=(190, 130, 75), outline=OUTL, width=3)
    d.rounded_rectangle([1020, 680, 1260, 705], radius=6, fill=(190, 130, 75), outline=OUTL, width=3)
    for x in (1040, 1240): d.rectangle([x - 6, 745, x + 6, 790], fill=(70, 70, 80))
    fountain(d, FOUNTX, FOUNTB, 0.0, 1.0 if fountain_on else 0.0)
    # the bike path
    d.rectangle([0, 830, W, H], fill=PATH); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    for x in range(40, W, 220): d.rectangle([x, 1000, x + 110, 1014], fill=(255, 255, 255))
    rnd = random.Random(8)
    for k in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(612, 820); c = LEAF[k % 4]
        d.ellipse([x - 12, y - 6, x + 12, y + 6], fill=c)
    for k in range(16):
        x, y = rnd.uniform(0, W), rnd.uniform(850, 1070); d.ellipse([x - 10, y - 5, x + 10, y + 5], fill=LEAF[k % 4])
    return img
PARK = make_park()

# ---------------- Main Street strip for the chase ----------------
SHOPS = [("BAKERY", (250, 180, 200)), ("TOYS", (150, 200, 255)), ("FLOWERS", (190, 230, 160)), ("BOOKS", (255, 215, 140)), ("PET SHOP", (210, 190, 250)), ("CAFE", (255, 190, 150))]
def make_tile(i):
    img = B.gradient(W, H, (120, 190, 250), (220, 240, 255)).convert("RGB"); d = ImageDraw.Draw(img); rnd = random.Random(i * 7 + 3)
    K.cloud(d, 400 + 300 * i, 120, 0.6); K.cloud(d, 1500 - 200 * i, 90, 0.5)
    for k in range(3):
        nm, col = SHOPS[(i * 3 + k) % len(SHOPS)]; x0 = k * 640 + 30; x1 = x0 + 580
        d.rectangle([x0, 250, x1, 800], fill=col, outline=OUTL, width=5)
        d.rectangle([x0 + 40, 470, x1 - 40, 760], fill=(225, 240, 255), outline=OUTL, width=5)
        d.line([((x0 + x1) / 2, 470), ((x0 + x1) / 2, 760)], fill=OUTL, width=4)
        for j in range(8):
            c = RED if j % 2 == 0 else (255, 255, 255)
            d.polygon([(x0 + 10 + j * 70, 380), (x0 + 80 + j * 70, 380), (x0 + 80 + j * 70, 440), (x0 + 10 + j * 70, 440)], fill=c)
        d.line([(x0 + 10, 440), (x1 - 10, 440)], fill=OUTL, width=4)
        d.rounded_rectangle([x0 + 110, 280, x1 - 110, 360], radius=20, fill=(255, 252, 240), outline=OUTL, width=4)
        B.big_text(d, ((x0 + x1) / 2, 320), nm, 52, BLUE, 1.0)
    d.rectangle([0, 800, W, 860], fill=(200, 200, 210), outline=OUTL, width=4)
    d.rectangle([0, 860, W, H], fill=(150, 150, 165)); d.line([(0, 860), (W, 860)], fill=OUTL, width=4)
    for x in range(60, W, 300): d.rectangle([x, 990, x + 140, 1004], fill=(255, 230, 90))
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

def bunting(d, x, y):
    d.line([(x - 400, y - 40), (x + 400, y - 40)], fill=OUTL, width=4)
    for k in range(10):
        px = x - 380 + 84 * k; c = [RED, YEL, BLUE, GREEN][k % 4]
        d.polygon([(px, y - 40), (px + 60, y - 40), (px + 30, y + 30)], fill=c, outline=OUTL)
    for sx in (-1, 1): d.rectangle([x + sx * 410 - 8, y - 60, x + sx * 410 + 8, FL], fill=(80, 80, 90))
def puddle(d, x, base, w=460):
    d.ellipse([x - w / 2, base - 36, x + w / 2, base + 36], fill=(120, 180, 240), outline=OUTL, width=4); d.ellipse([x - w / 4, base - 20, x + w / 8, base + 4], fill=(190, 225, 255))
def pigeon(d, x, y, s=1.0, t=0.0, fly=0.0):
    d.ellipse([x - 40 * s, y - 30 * s, x + 40 * s, y + 20 * s], fill=(160, 165, 185), outline=OUTL, width=3)
    d.ellipse([x + 20 * s, y - 60 * s, x + 60 * s, y - 20 * s], fill=(130, 135, 160), outline=OUTL, width=3)
    d.ellipse([x + 40 * s, y - 50 * s, x + 48 * s, y - 42 * s], fill=OUTL); d.polygon([(x + 58 * s, y - 42 * s), (x + 74 * s, y - 38 * s), (x + 58 * s, y - 32 * s)], fill=ORANGE)
    wa = (math.sin(t * 20) * 40 if fly else 0) * s
    d.polygon([(x - 20 * s, y - 10 * s), (x + 20 * s, y - 10 * s), (x - 10 * s, y - 50 * s - wa)], fill=(140, 145, 170), outline=OUTL)
def pigeons(d, x, base, t, fly=0.0):
    for k in range(4): pigeon(d, x - 140 * k, base - 30 - fly * (80 + 40 * k) * abs(math.sin(t * 3 + k)), 1.6, t + k, fly)
def fruit_stand(d, x, base):
    d.rectangle([x - 200, base - 160, x + 200, base], fill=(190, 130, 75), outline=OUTL, width=5)
    for sx in (-1, 1): d.rectangle([x + sx * 190 - 8, base - 330, x + sx * 190 + 8, base - 160], fill=(150, 98, 55))
    for j in range(6):
        c = RED if j % 2 == 0 else (255, 255, 255); d.polygon([(x - 220 + 74 * j, base - 340), (x - 146 + 74 * j, base - 340), (x - 146 + 74 * j, base - 300), (x - 220 + 74 * j, base - 300)], fill=c, outline=OUTL)
    for k in range(9): ax = x - 160 + 40 * k; d.ellipse([ax - 20, base - 200, ax + 20, base - 160], fill=[RED, GREEN, ORANGE][k % 3], outline=OUTL, width=2)
def apple_hat(d, a):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]) - 230 * s
    d.ellipse([x - 44, hy - 70, x + 44, hy + 10], fill=RED, outline=OUTL, width=4); d.line([(x, hy - 70), (x + 8, hy - 96)], fill=(100, 65, 35), width=6)
    d.ellipse([x + 8, hy - 100, x + 44, hy - 80], fill=GREEN, outline=OUTL, width=2)

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def sniff(mix, st, amp=0.18, n=3, found=True): S.rory_sniff_sfx(mix, st, amp, n, found)
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def swish(mix, st, amp=0.12, up=True): mix.add(st, S.whoosh(0.35, amp, False, seed=int(st * 13) % 97)); mix.add(st, S.whistle_slide(900 if up else 1300, 1300 if up else 900, 0.3, amp * 0.3))
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def ring(mix, st, amp=0.12, n=2):
    for k in range(n): mix.tone(st + k * 0.18, 2350, 0.16, amp, "bell"); mix.tone(st + k * 0.18, 3100, 0.12, amp * 0.5, "bell")
def squeak(mix, st, amp=0.06): mix.add(st, S.whistle_slide(1500, 1900, 0.1, amp))
def splash(mix, st, amp=0.5): mix.add(st, S.whoosh(0.6, amp, False, seed=21)); mix.thud(st, amp * 0.6); mix.pop(st + 0.05, amp * 0.5)
def splat(mix, st, amp=0.7): mix.thud(st, amp); S.hit(mix, st, amp * 0.6); mix.add(st, S.whoosh(0.3, amp * 0.5, False, seed=31))
def coo(mix, st, amp=0.08):
    for k in range(2): mix.add(st + k * 0.3, S.whistle_slide(420, 380, 0.22, amp))
def rustle(mix, st, dur=0.8, amp=0.2):
    for k in range(int(dur / 0.08)): mix.add(st + k * 0.08, S.whoosh(0.08, amp * (0.5 + 0.5 * math.sin(k)), False, seed=k + 40))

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
    ST.bed(mix, T, T + 12, "happy", 0.34, 120); ring(mix, T + 2.0, 0.1); ring(mix, T + 8.4, 0.14, 3)
    chimes(mix, T + 6.0, 0.1); mix.add(T + 9.4, B.word_yay(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    ring(mix, T + 8.8, 0.1); chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 4.4, "sneaky", 0.36); rustle(mix, T + 0.4, 1.0, 0.15); rustle(mix, T + 2.4, 1.0, 0.18)
    mix.boing(T + 4.4, 0.5); mix.pop(T + 4.5, 0.4); sniff(mix, T + 5.0, 0.2, 3, True)
    ST.bed(mix, T + 4.6, T + 16, "happy", 0.34, 118); mix.add(T + 7.2, B.word_yay(), 0.9, mouth="kid"); chimes(mix, T + 13.4, 0.12)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["rory"] * 2 + ["all"] * 4, chords=("C", "Am", "F", "G"))
    for L in L1:
        if L["li"] == 1: ring(mix, L["t0"] + 0.1, 0.06, 3)
        if L["li"] == 3: sniff(mix, L["t0"] + 3.0, 0.1, 2, False)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
CNT_X = [880, 1040, 1200, 1360, 1520]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): sniff(mix, T + st - 0.6, 0.1, 2, False); plop(mix, T + st, 0.25); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
CIRC_U, CRASH_U, OUT_U = 3.0, 8.4, 10.4
BUSHX = 1640
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + CIRC_U, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5); ring(mix, T + 1.6, 0.1)
    mix.add(T + CIRC_U, S.whistle_slide(500, 900, 1.0, 0.06)); ST.bed(mix, T + CIRC_U, T + CRASH_U, "chase", 0.32)
    for k in range(9): swish(mix, T + CIRC_U + k * 0.55, 0.06, k % 2 == 0)
    mix.add(T + 3.6, whoa(), 0.8, mouth="papa")
    rustle(mix, T + CRASH_U, 1.4, 0.3); S.hit(mix, T + CRASH_U, 0.6); mix.thud(T + CRASH_U, 0.5)
    mix.boing(T + OUT_U, 0.5); ST.bed(mix, T + OUT_U, T + 22, "happy", 0.3, 120)
    chimes(mix, T + 11.6, 0.12); sniff(mix, T + 12.8, 0.1, 2, False); mix.add(T + 13.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
TINY_U, SNAIL_U, POP_U = 4.6, 6.6, 11.0
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + TINY_U, "happy", 0.32, 116); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(int((POP_U - TINY_U) / 0.22)): squeak(mix, T + TINY_U + k * 0.22, 0.05)
    ST.bed(mix, T + TINY_U, T + POP_U, "sneaky", 0.3, 96)
    mix.tone(T + SNAIL_U + 0.4, 600, 0.3, 0.05, "flute"); mix.tone(T + SNAIL_U + 0.8, 500, 0.3, 0.05, "flute")
    mix.pop(T + POP_U, 0.7); mix.boing(T + POP_U + 0.05, 0.5); mix.thud(T + POP_U + 0.6, 0.6); S.hit(mix, T + POP_U + 0.6, 0.4)
    sniff(mix, T + 12.0, 0.18, 3, True)
    ST.bed(mix, T + POP_U + 1.0, T + 21, "happy", 0.3, 118); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): ring(mix, T + 1.6 + k * 0.8, 0.1)
    for k in range(10): mix.tone(T + 5.6 + k * 0.28, 300 + 80 * (k % 2), 0.1, 0.08, "wood")
    mix.add(T + 9.4, S.whistle_slide(1200, 400, 0.4, 0.1)); mix.thud(T + 9.8, 0.3); mix.add(T + 12.8, B.word_yay(), 1.0, mouth="kid")
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104); mix.boing(T + 0.8, 0.4); plop(mix, T + 1.6, 0.3)
    for k in range(4): mix.tone(T + 3.0 + k * 0.4, 500 + 80 * k, 0.08, 0.06, "wood")
    sniff(mix, T + 7.4, 0.18, 4, False)
    for k in range(6): mix.tone(T + 8.6 + k * 0.4, 300 + 30 * k, 0.08, 0.12, "wood"); mix.thud(T + 8.6 + k * 0.4, 0.12)
    mix.pop(T + 11.6, 0.6); chimes(mix, T + 11.8, 0.12); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + RAMP_U, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): swish(mix, T + 1.0 + k * 0.5, 0.06)
    mix.boing(T + RAMP_U, 0.6); mix.add(T + RAMP_U, S.whistle_slide(500, 1600, SPLAT_U - RAMP_U, 0.12)); mix.add(T + RAMP_U + 0.2, whoa(), 0.8, mouth="papa")
    splat(mix, T + SPLAT_U, 0.8); mix.add(T + SPLAT_U + 0.1, S.whistle_slide(1200, 400, 0.6, 0.08))
    ST.bed(mix, T + SPLAT_U + 0.6, T + 22, "happy", 0.3, 112); mix.add(T + 8.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    sniff(mix, T + 11.4, 0.18, 3, True)
    for k in range(int((CLEAN_U - HOSE_U) / 0.1)): mix.add(T + HOSE_U + k * 0.1, S.whoosh(0.1, 0.12, False, seed=k + 70))
    chimes(mix, T + CLEAN_U, 0.12); mix.add(T + 19.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
PUMP0, BIG_U, BOING_U, FOUNT_U = 1.6, 5.6, 6.4, 8.2
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + BIG_U, "happy", 0.32, 120); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(int((BIG_U - PUMP0) / 0.5)): mix.add(T + PUMP0 + k * 0.5, S.whistle_slide(300, 700 + 60 * k, 0.3, 0.08))
    mix.riser(T + BIG_U - 0.6, 0.8, 0.1); mix.boing(T + BOING_U, 0.8); mix.add(T + BOING_U, S.whistle_slide(400, 1500, FOUNT_U - BOING_U, 0.12))
    splash(mix, T + FOUNT_U, 0.7)
    ST.bed(mix, T + FOUNT_U + 0.6, T + 19, "happy", 0.3, 118); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); sniff(mix, T + 12.0, 0.1, 2, False)
    for k in range(4): mix.tone(T + 15.8 + k * 0.12, 1200 - 100 * k, 0.08, 0.06, "glock")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("HELMET on", 1.0, 3.0), ("Feet on PEDALS", 3.6, 5.0), ("LOOK ahead", 5.4, 7.0), ("Go SLOW!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); sniff(mix, T + 0.2, 0.12, 2, True)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(3): mix.pop(T + 11.6 + k * 0.5, 0.2)
    sniff(mix, T + 19.6, 0.12, 2, False); ring(mix, T + 21.0, 0.1)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["rory"] * 2 + ["all"] * 6, chords=("F", "C", "G", "C"))
    for k, ht in enumerate(GL_T): ring(mix, ht, 0.04, 1); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOP_U, ROLL_U = 3.0, 4.4
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 120)
    mix.boing(T + HOP_U, 0.5); plop(mix, T + HOP_U + 0.7, 0.3); mix.tone(T + ROLL_U - 0.2, 900, 0.06, 0.1, "wood")
    mix.add(T + ROLL_U, S.whistle_slide(900, 500, 2.4, 0.1)); ring(mix, T + 5.6, 0.1, 3)
    ST.bed(mix, T + ROLL_U + 0.4, T + 18, "chase", 0.36); sniff(mix, T + 12.6, 0.18, 3, False)
BUNT_U, PUD_U, PIG_U, STAND_U = 8.0, 18.0, 27.0, 33.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.6)): mix.tone(T + k * 0.6, 200 + 30 * (k % 2), 0.05, 0.04, "wood")
    for k in range(int(48 / 4.0)): ring(mix, T + 1.0 + k * 4.0, 0.05)
    bu = BUNT_U + PAPA_LAG; mix.add(T + bu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + bu + 0.1, 700, 0.1, 0.1, "wood")
    pu = PUD_U + PAPA_LAG; splash(mix, T + pu, 0.5)
    du = PIG_U + PAPA_LAG; coo(mix, T + du - 1.0, 0.1); mix.boing(T + du + 0.2, 0.6); S.ollie_flap_sfx(mix, T + du + 0.3, 4, 0.15)
    nu = STAND_U + PAPA_LAG; bonk(mix, T + nu, 0.7); mix.pop(T + nu + 0.5, 0.3)
    sniff(mix, T + 40.4, 0.2, 3, True); mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.6
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    mix.boing(T + JUMP_U, 0.5); mix.add(T + JUMP_U, S.whistle_slide(400, 1400, 1.0, 0.12)); mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    mix.add(T + GRAB_U + 0.3, S.whistle_slide(900, 400, STOP_U - GRAB_U, 0.06))
    rustle(mix, T + STOP_U, 1.2, 0.3); mix.thud(T + STOP_U, 0.4); mix.boing(T + STOP_U + 0.6, 0.4)
    ST.bed(mix, T + STOP_U + 1.0, T + 20, "happy", 0.3, 120); mix.add(T + 12.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 17.0, (1318.5, 1568.0, 2093.0), 0.1)
SAND_T = [4.0, 5.0, 6.0, 7.0, 8.0]
@a
def A_picnic(mix, T):
    ST.bed(mix, T, T + 16, "happy", 0.32, 112); sniff(mix, T + 1.4, 0.16, 3, False)
    for k, st in enumerate(SAND_T): mix.pop(T + st, 0.3); mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6", "E6"][k]], 0.2, 0.1, "glock")
    mix.add(T + 9.6, B.word_yay(), 1.0, mouth="kid"); chimes(mix, T + 12.6, 0.12)
@a
def A_parade(mix, T):
    ST.bed(mix, T, T + 15, "party", 0.36, 124)
    for k in range(6): ring(mix, T + 1.0 + k * 2.2, 0.08)
    mix.add(T + 11.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "Am", "F", "G"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); sniff(mix, e + 3.0, 0.16, 3, True); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    sniff(mix, T + 9.0, 0.16, 3, True)

MOUTH = {}

# ---------------- scene helpers ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, rory=None):
    t = sc.t; br = math.sin(t * 2.2)
    if rory is None: rory = sc.te >= TL["meet"] + 4.6
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 560 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if rory: sc.actor("rory", "rory", RX, FL, RS, z=3, arm=30 + 8 * br, arm_l=-30, look=(-12, 4), mirror=True)

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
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

def rory_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("rory", "rory", x, feet, RS, **k)

def ride(sc, name, x, base, s, ang, col, mirror=False, basket=False, tw=False, tire=1.0, kw=None, bike_z="mid"):
    """put an actor on a bike: the bike is drawn over the rider's legs."""
    a = sc.A[name]; m = -1 if mirror else 1; R = 110 * s
    seat = (x - m * 80 * s, base - R - 210 * s)
    a.update(x=seat[0] + m * 30 * s, feet=seat[1] + (128 if a["kind"] == "papa" else 147) * s, arm=95, arm_l=-95, noshadow=True,
                          mirror=not mirror if a["kind"] in ("papa", "kid") else mirror)
    if kw: a.update(kw)
    f = lambda img, d: bike(d, x, base, s, ang, col, basket, tw, tire, mirror)
    (sc.mid if bike_z == "mid" else sc.under).append(f)
    return a

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    P.update(x=820, look=(-20, 10))
    bx = 320 + 220 * math.sin(u * 0.8)
    ride(sc, "kid", bx, FL + 10, KB, -u * 6, RED, mirror=math.cos(u * 0.8) < 0, basket=True, tw=True)
    Kd.update(arm=95 if u < 8.4 else 150, laugh=u > 8.4)
    if u > 4.6: P.update(arm=150, arm_l=-150 if u > 8.4 else -30, laugh=u > 8.6)
    sc.helmets = True
    if 8.4 < u < 10.4: sc.word("RING! RING!", 1250, 420, 100, BLUE, u - 8.4)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 330, "Bike Ride Day!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, rory=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: d.chord([cx - 40, cy - 34, cx + 40, cy + 30], 180, 360, fill=BLUE, outline=OUTL, width=3)
        elif k == 1: wheel(d, cx, cy, 36, u * 3)
        elif k == 2: d.ellipse([cx - 24, cy - 24, cx + 24, cy + 20], fill=YEL, outline=OUTL, width=4); d.rectangle([cx - 30, cy + 16, cx + 30, cy + 24], fill=YEL, outline=OUTL)
        elif k == 3: bike(d, cx, cy + 40, 0.22, u * 3, RED)
        else: heart(d, cx, cy + 6, 34, PINK)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["HELMET", "PEDAL", "BELL", "RIDE", "FUN!"][k]
        B.big_text(d, (cx, cy + 100), lab, 44, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 360, 1000, 340, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    sc.helmets = u > 3.0
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1360, 640), "= FUN!", 110, ORANGE, pop(u - 10.0, 0.3)))
        sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)

PILEX = 1300
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False); P = sc.A["papa"]; Kd = sc.A["kid"]; sc.helmets = True
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1 if u < 4.6 else 0)
    wob = 1.0 if (0.4 < u < 1.4 or 2.4 < u < 3.4) else 0.0
    if u < 4.4:
        sc.under.append(lambda img, d: leaf_pile(d, PILEX, FL + 10, 420, 190, 3, wob, t))
        for st in (0.4, 2.4):
            if st < u < st + 1.2: sc.word("SNIFF? SNIFF?", PILEX, 620, 80, ROR, u - st)
        Kd.update(arm=150 if u > 0.6 else 30, arm_l=-40)
        if 2.8 < u: P.update(arm=150, arm_l=-40)
    else:
        q = u - 4.4
        sc.under.append(lambda img, d: leaf_pile(d, PILEX, FL + 10, 420, 120 * (1 - 0.4 * clamp(q / 0.5)), 3, 0.0, t))
        if q < 1.0:
            x, f = arc((PILEX, FL + 60), (PILEX, FL), q, 300); R_ = rory_at(sc, x, f, arm=160, arm_l=-160, shock=True, z=5)
            sc.over.append(lambda img, d: [d.ellipse([PILEX - 200 + 50 * k - 14, FL - 120 - 300 * q * abs(math.sin(k)) - 8, PILEX - 200 + 50 * k + 14, FL - 120 - 300 * q * abs(math.sin(k)) + 8], fill=LEAF[k % 4], outline=OUTL, width=2) for k in range(9)])
            sc.word("BOING!", PILEX + 300, 480, 100, ROR, q)
        else:
            kw = dict(laugh=5.4 < u < 5.8 or 7.0 < u < 8.6, arm=160 if 5.4 < u < 8.0 else 30, arm_l=-60, sniff=1.0 if 4.9 < u < 5.8 else 0.0)
            if u > 13.0: kw.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)
            R_ = rory_at(sc, PILEX, FL, **kw)
            if 5.8 < u < 13.4:
                hx, hy = R_["x"] - 150, FL - 260
                def key(img, d, hx=hx, hy=hy):
                    d.ellipse([hx - 30, hy - 30, hx + 30, hy + 30], outline=GOLD, width=12); d.line([(hx + 20, hy + 20), (hx + 80, hy + 80)], fill=GOLD, width=12)
                    d.line([(hx + 60, hy + 60), (hx + 80, hy + 40)], fill=GOLD, width=10)
                sc.over.append(key)
            if 5.8 < u < 7.0: sc.word("FOUND IT!", PILEX + 330, 300, 100, ROR, u - 5.8)
        if 6.0 < u < 9.4: sc.ui.append(lambda img, d: ST.name_card(d, 640, 190, "RORY", "the Raccoon!", u - 6.0, ROR))
        if 7.0 < u < 8.6: Kd.update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 7.2)
        if u > 13.0: P.update(laugh=u > 13.6, arm=150, arm_l=-150); Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2); sc.helmets = True
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    bx = 470 + 190 * math.sin(ph * math.pi / 8); mir = math.cos(ph * math.pi / 8) < 0
    ride(sc, "kid", bx, FL + 10, KB, -t * 6, RED, mirror=mir, basket=True, tw=True, kw=dict(laugh=True))
    sc.A["frog"].update(x=1380, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    P = sc.A["papa"]; P.update(x=1150, arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    R_ = sc.A["rory"]; R_.update(x=1620, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, tailup=1.0)
    if li == 3: R_.update(sniff=1.0, laugh=False)
    def deco(img, d):
        if li in (0, 1, 7):
            for k in range(8): d.ellipse([240 + 210 * k - 14, 160 + 30 * math.sin(t * 3 + k) - 8, 240 + 210 * k + 14, 160 + 30 * math.sin(t * 3 + k) + 8], fill=LEAF[k % 4], outline=OUTL, width=2)
        if li in (2, 3, 6):
            for k in range(6): wheel(d, 300 + 260 * k, 180 + 20 * math.sin(t * 4 + k), 30, t * 4)
        if li == 7:
            for k in range(5): heart(d, 500 + 230 * k, 300 - 30 * math.sin(t * 3 + k), 28)
    sc.over.append(deco)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]; sc.helmets = True
    sc.A["papa"].update(x=560, look=(30, 10)); sc.A["kid"].update(x=240, look=(30, 10))
    ts = [0.0, 1.0]; xs = [RX, CNT_X[0] - 120]
    for k, st in enumerate(COUNT_C): ts += [st - 0.7, st - 0.1]; xs += [CNT_X[k] - 120, CNT_X[k] - 120]
    ts += [8.0, 9.0]; xs += [RX, RX]
    rx = float(np.interp(u, ts, xs))
    R_.update(x=rx, run=1.0 if u < 9.0 and any(st - 0.7 < u < st - 0.1 for st in [1.0] + COUNT_C) else 0.0, sniff=1.0 if any(st - 0.6 < u < st for st in COUNT_C) else 0.0, mirror=False if u < 8.0 else True)
    def acorns(img, d):
        for k, st in enumerate(COUNT_C):
            if u >= st: acorn(d, CNT_X[k], FL - 30 - (20 * pop(u - st, 0.3) if u < st + 0.3 else 0), 1.4)
    sc.under.append(acorns)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CNT_X[k] + 30, 800, 90, ROR, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: acorn(d, x, 104, 1.0)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 acorns!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)

# ---------------- TRY 1: the BIG bike -> round and round -> BUSH PAPA ----------------
def circ_pos(u):
    q = u - CIRC_U; a = q * 1.4
    x = 1000 + 380 * math.cos(a); return x, -math.sin(a) < 0
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]; sc.helmets = True
    badge_ui(sc, 1, "THE BIG BIKE!", ORANGE, None if u < 19.0 else False)
    Kd.update(x=170); R_.update(x=420); sc.A["frog"].update(x=600)
    sc.under.append(lambda img, d: bush(d, BUSHX, FL - 40, 1.0, 1.0 if CRASH_U < u < CRASH_U + 1.4 else 0.0, t))
    if u < CIRC_U:
        bx = 900 + 120 * clamp((u - 1.6) / 1.4)
        ride(sc, "papa", bx, FL + 10, PB, -u * 3, BLUE, kw=dict(laugh=0.6 < u < 2.4, look=(20, -10)))
    elif u < CRASH_U - 0.8:
        x, mir = circ_pos(u)
        ride(sc, "papa", x, FL + 10, PB, -u * 8, BLUE, mirror=mir, kw=dict(mouth=0.8, brows=1, tilt=8 * math.sin(u * 6), arm=120, arm_l=-120))
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x + (300 if mir else -300), FL - 200, -1 if mir else 1, 3, 130))
        if 0.4 < u - CIRC_U < 2.8: sc.word("ROUND AND ROUND!", 960, 1010, 90, PURP, u - CIRC_U - 0.4)
        Kd.update(look=(40 if x > 240 else -40, -10), brows=1)
    elif u < CRASH_U:
        q = (u - (CRASH_U - 0.8)) / 0.8; x = circ_pos(CRASH_U - 0.8)[0] + (BUSHX - 60 - circ_pos(CRASH_U - 0.8)[0]) * q
        ride(sc, "papa", x, FL + 10, PB, -u * 10, BLUE, kw=dict(mouth=0.9, brows=1, arm=170, arm_l=-170))
    else:
        q = u - CRASH_U
        if q < 1.0: sc.word("CRASH!", BUSHX - 300, 360, 140, RED, q); sc.shake = 10 * (1 - q)
        if u < OUT_U:
            P.update(nodraw=True)
            sc.mid.append(lambda img, d: bush(d, BUSHX, FL - 40, 1.0, 1.0, t))
            sc.mid.append(lambda img, d: [d.ellipse([BUSHX - 200 + 50 * k - 14, 600 - 200 * q * abs(math.sin(k + 1)) - 8, BUSHX - 200 + 50 * k + 14, 600 - 200 * q * abs(math.sin(k + 1)) + 8], fill=(70, 160, 80), outline=OUTL, width=2) for k in range(8)])
        else:
            qq = u - OUT_U
            P.update(x=BUSHX - 320 * ease(clamp(qq / 0.6)), feet=FL - 200 * math.sin(math.pi * clamp(qq / 0.6)), arm=150, arm_l=-150, brows=1 if qq < 3 else 0, laugh=qq > 4.0, look=(0, 0))
            sc.leaves = True
            sc.under.append(lambda img, d: bike(d, BUSHX + 160, FL + 10, PB, 0.0, BLUE))
            if 1.0 < qq < 4.0: sc.word("BUSH PAPA!", 760, 220, 120, GREEN, qq - 1.0)
            if qq > 1.2: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if qq < 3.4 else FL)
            if qq > 1.2: R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)

# ---------------- TRY 2: Barsy's TINY bike ----------------
def tiny_x(u): return 420 + 34 * max(0.0, min(u, POP_U) - TINY_U)
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]; sc.helmets = True
    badge_ui(sc, 2, "THE TINY BIKE!", TEAL, None if u < 19.0 else False)
    Kd.update(x=1000); R_.update(x=1450)
    if u < TINY_U:
        sc.under.append(lambda img, d: bike(d, 520, FL + 10, KB, 0.0, RED, True, True))
        P.update(x=300 + 120 * clamp((u - 1.6) / 1.4), look=(30, 20), arm=60, arm_l=-60)
        if 3.6 < u < TINY_U: sc.word("TOO SMALL!", 900, 420, 80, PINK, u - 3.6)
    elif u < POP_U:
        x = tiny_x(u)
        ride(sc, "papa", x, FL + 10, KB, -u * 30, RED, basket=True, tw=True, kw=dict(brows=1, mouth=0.4 + 0.3 * abs(math.sin(u * 20)), arm=80, arm_l=-80, tilt=4 * math.sin(u * 20)))
        sc.over.append(lambda img, d: [d.line([(x - 140, FL - 260 + 20 * k), (x - 220, FL - 260 + 20 * k)], fill=(255, 255, 255), width=5) for k in range(3)])
        if u - TINY_U < 1.6: sc.word("SQUEAK! SQUEAK!", x + 120, 180, 80, TEAL, u - TINY_U)
        sx = 300 + 80 * (u - SNAIL_U) if u > SNAIL_U else -200
        if u > SNAIL_U - 0.5: sc.mid.append(lambda img, d: snail(d, min(sx + 200 * (u - SNAIL_U), 1800), FL + 40, 1.5, t))
        if u > SNAIL_U + 2.0: Kd.update(laugh=True, arm=170, arm_l=-170)
    else:
        q = u - POP_U; x = tiny_x(POP_U)
        wx = x + 160 + 600 * q; wy = FL - 40 * abs(math.sin(q * 8)) * (1 - clamp(q / 2.0))
        caught = u > 12.4
        if not caught: sc.mid.append(lambda img, d: wheel(d, wx, wy, 34, -q * 12, (60, 60, 70)))
        else: sc.over.append(lambda img, d: wheel(d, R_["x"] - 70, FL - 230, 34, 0.0, (60, 60, 70)))
        if q < 0.6:
            ride(sc, "papa", x, FL + 10, KB, 0, RED, basket=True, kw=dict(mouth=0.9, brows=1))
            sc.word("POP!", x + 160, 640, 120, ORANGE, q)
        else:
            sc.under.append(lambda img, d: bike(d, x + 40, FL + 10, KB, 0, RED, True))
            P.update(x=x + 20, rot=80, cy=FL - 140, noshadow=True, arm=150, arm_l=-150, brows=1, mouth=0.9 if q < 1.6 else None)
            if P.get("mouth") is None: P.pop("mouth")
            if q < 1.6: sc.word("OOPS!", x, 520, 120, RED, q - 0.6); sc.shake = 6 * (1 - clamp(q - 0.6))
        if 0.6 < q < 1.6: R_.update(run=1.0, x=1450 - 200 * (q - 0.6), mirror=True)
        if caught: R_.update(x=1250, arm=160, arm_l=-60, laugh=u > 13.6, sniff=1.0 if u < 13.0 else 0.0)
        if u > 15.0: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if u < 17 else FL)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]; R_.update(x=1300); sc.helmets = True
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "RING-RING!", 140, YEL, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 150), "PEDAL! PEDAL!", 140, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 150, "STOP!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 4.4:
        for nm in ("kid", "papa", "rory"): sc.A[nm].update(arm=160 if int(u * 4) % 2 else 120, arm_l=-30, laugh=True)
    if 5.4 < u < 8.4:
        ph = (u - 5.4) * 12
        for nm in ("kid", "papa", "rory"): sc.A[nm].update(feet=FL - abs(math.sin(ph)) * 30, arm=95, arm_l=-95, run=1.0, laugh=True)
    if 9.6 < u < 13.4:
        for nm in ("kid", "papa", "rory"): sc.A[nm].update(arm=150, arm_l=-60, blink=False, mouth=0.0, look=(0, 0), run=0.0)

# ---------------- Froggy hides in the bike basket ----------------
BKX = 1060
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; R_ = sc.A["rory"]; sc.helmets = True
    sc.A["kid"].update(x=200); sc.A["papa"].update(x=560); R_.update(x=1620)
    box = basket_box(BKX, FL + 10, KB)
    wob = 1.0 if 8.4 < u < 11.6 else 0.0
    bxc, byc = (box[0] + box[2]) / 2, box[1]
    sc.under.append(lambda img, d: bike(d, BKX + 6 * wob * math.sin(t * 30), FL + 10, KB, 0, RED, True, True))
    if u < 0.8: pass
    elif u < 1.6: fx, fy = arc((FX, FL + 5), (bxc, byc + 20), (u - 0.8) / 0.8, 420); F.update(x=fx, feet=fy, z=5, noshadow=True)
    else: F.update(nodraw=True)
    if 1.6 < u < 2.2: sc.word("PLOP!", bxc, byc - 160, 80, GREEN, u - 1.6)
    if 4.0 < u < 8.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=560 - 60 * math.sin((u - 4.0) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 5.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 5.0, 0.3)))
    if 7.0 < u < 8.2: R_.update(x=1620 + (BKX + 400 - 1620) * (u - 7.0) / 1.2, run=1.0, sniff=1.0)
    elif u >= 8.2: R_.update(x=BKX + 400, sniff=1.0 if u < 11.6 else 0.0, laugh=u > 12.4, arm=150 if u > 12.4 else 30, arm_l=-150 if u > 12.4 else -30, tailup=1.0 if u > 12.4 else 0.0)
    if 8.4 < u < 11.6: sc.over.append(lambda img, d: S.ring(d, bxc, byc + 40, 110 + 8 * math.sin(u * 8), YEL, 10))
    if u > 11.6:
        q = u - 11.6; F.update(nodraw=False, x=bxc, feet=byc + 60 - 60 * ease(clamp(q / 0.3)), z=0, noshadow=True, s=0.36)
        sc.mid.append(lambda img, d: bike(d, BKX, FL + 10, KB, 0, RED, True, True))
        if q < 1.2: sc.word("PEEK-A-BOO!", 700, 220, 100, GREEN, q)
        if u > 15.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)

# ---------------- TRY 3: the ramp -> SPLAT -> MUD PAPA (hook) ----------------
RAMPX, MUDX = 700, 1180
def t3_pos(u):
    if u < 1.0: return 250, FL + 10
    if u < RAMP_U: q = (u - 1.0) / (RAMP_U - 1.0); return 250 + (RAMPX - 250) * q, FL + 10 - (70 * clamp((q - 0.8) / 0.2))
    return RAMPX, FL + 10
def t3_fly(u):
    q = clamp((u - RAMP_U) / (SPLAT_U - RAMP_U)); x, cy = arc((RAMPX + 60, FL - 470), (MUDX, FL - 330), q, 170)
    return x, cy, q
def t3_bike(u):
    q = clamp((u - RAMP_U) / 1.2); return RAMPX - 300 * (1 - (1 - q) ** 2)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]; sc.helmets = True
    badge_ui(sc, 3, "THE BIG RAMP!", BROWN, None if u < 19.6 else False)
    Kd.update(x=1600, look=(-30, -10)); R_.update(x=1800); sc.A["frog"].update(x=1420)
    sc.under.append(lambda img, d: ramp(d, RAMPX, FL + 10, 320, 80))
    sc.under.append(lambda img, d: mud_puddle(d, MUDX, FL + 10, 460, 1.0))
    if u < RAMP_U:
        x, base = t3_pos(u)
        ride(sc, "papa", x, base, PB, -u * 9, BLUE, kw=dict(laugh=True, arm=95, arm_l=-95))
        if u > 1.0: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 380, base - 200, 1, 3, 140))
        if u > 2.2: Kd.update(arm=170, arm_l=-170, laugh=True)
    elif u < SPLAT_U:
        x, cy, q = t3_fly(u); bx = t3_bike(u)
        sc.under.append(lambda img, d: bike(d, bx, FL + 10, PB, -u * 9, BLUE))
        P.update(x=x, rot=-360 * q, cy=cy, feet=cy + 300, noshadow=True, arm=170, arm_l=-170, mouth=0.9, brows=1)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 330, cy, 1, 3, 120))
        if not sc.hook: sc.word("WHEEE!", x + 60, 150, 110, BLUE, u - RAMP_U)
        Kd.update(arm=170, arm_l=-170, brows=1, mouth=0.9)
    else:
        q = u - SPLAT_U; bx = t3_bike(u)
        sc.under.append(lambda img, d: bike(d, bx, FL + 10, PB, 0, BLUE))
        clean = clamp((u - HOSE_U) / (CLEAN_U - HOSE_U))
        P.update(x=MUDX, feet=FL + 20, arm=150 if q > 1.0 else 170, arm_l=-150 if q > 1.0 else -170, brows=1 if q < 3.0 else 0, laugh=(3.4 < q < 6.0) or u > CLEAN_U + 0.4,
                 look=(0, 0), tint=(MUD, 0.55 * (1 - clean)) if clean < 1 else None)
        if P.get("tint") is None: P.pop("tint")
        if clean < 1: sc.mudspots = 1 - clean
        if q < 1.0: sc.over.append(lambda img, d: mud_splash(d, MUDX, FL - 40, q, 12)); sc.word("SPLAT!", MUDX - 420, 330, 140, BROWN, q); sc.shake = 10 * (1 - q)
        if 1.0 < q < 4.0 and not sc.hook: sc.word("MUD PAPA!", 520, 200, 120, BROWN, q - 1.0)
        if q > 1.2 and u < HOSE_U: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if q < 3.4 else FL)
        if 10.4 < u < HOSE_U: R_.update(sniff=1.0 if u < 11.4 else 0.0, run=1.0 if u > 11.4 else 0.0, x=1800 - (1800 - 840) * ease(clamp((u - 11.4) / 1.4)), mirror=u < 11.4, z=5)
        if u >= HOSE_U:
            R_.update(x=840, mirror=False, arm=95, arm_l=-95, laugh=True, z=5)
            if u < CLEAN_U + 1.0:
                sc.over.append(lambda img, d: hose_spray(d, 910, FL - 200, MUDX - 40, B.head_y(PS, FL + 20) - 60, t))
                if u - HOSE_U < 1.4: sc.word("SPLISH SPLASH!", 520, 200, 90, BLUE, u - HOSE_U)
            sc.mid.append(lambda img, d: d.line([(850, FL - 170), (700, FL - 30), (-10, FL - 20)], fill=GREEN, width=14))
        if CLEAN_U < u < CLEAN_U + 2.4: sc.word("CLEAN PAPA!", 520, 200, 110, BLUE, u - CLEAN_U)

# ---------------- TRY 4: the pump -> giant tire -> BOING -> FOUNTAIN PAPA ----------------
P4BX = 880
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]; sc.helmets = True
    badge_ui(sc, 4, "THE PUMP!", BLUE, None if u < 17.0 else False)
    Kd.update(x=1330); R_.update(x=1530); sc.A["frog"].update(x=150)
    grow = 1.0 + 1.4 * ease(clamp((u - PUMP0) / (BIG_U - PUMP0)))
    if u < BOING_U:
        sc.under.append(lambda img, d: bike(d, P4BX, FL + 10, PB, 0, BLUE, tire=grow))
        pk = abs(math.sin((u - PUMP0) * math.pi * 2)) if PUMP0 < u < BIG_U else 0.0
        sc.under.append(lambda img, d: pump(d, P4BX - 400, FL + 10, pk))
        P.update(x=P4BX - 560, feet=FL + 20 * pk, arm=120 - 40 * pk, arm_l=-120 + 40 * pk, look=(20, 20), brows=1 if u > 4.0 else 0, mouth=0.6 if u > 4.4 else None)
        if P.get("mouth") is None: P.pop("mouth")
        if 2.0 < u < BIG_U: sc.word("PUMP! PUMP!", P4BX - 400, 1010, 80, BLUE, (u - 2.0) % 1.0)
        if u > 4.0: Kd.update(arm=170, arm_l=-170, brows=1, mouth=0.9)
        if BIG_U < u: sc.word("HUGE!", P4BX - 100, 300, 120, ORANGE, u - BIG_U)
    else:
        q = u - BOING_U
        sc.under.append(lambda img, d: bike(d, P4BX, FL + 10, PB, 0, BLUE, tire=1.0))
        if u < FOUNT_U:
            qq = q / (FOUNT_U - BOING_U); x, f = arc((P4BX - 560, FL), (FOUNTX, FOUNTB - 30), qq, 380)
            P.update(x=x, rot=-360 * qq, cy=f - 300 * (1 - 0.3 * qq), feet=f, s=PS + (0.55 - PS) * qq, noshadow=True, arm=170, arm_l=-170, mouth=0.9)
            sc.mid.append(lambda img, d: wheel(d, P4BX - 190 * PB - 200 * qq, FL + 10 - 2.4 * 110 * PB - 600 * math.sin(math.pi * qq), 2.4 * 110 * PB, -q * 10))
            if q < 1.0: sc.word("BOING!", P4BX + 200, 300, 140, ORANGE, q)
        else:
            qq = u - FOUNT_U
            P.update(x=FOUNTX, feet=FOUNTB + 10, s=0.55, arm=170, arm_l=-170, brows=1 if qq < 3.0 else 0, laugh=qq > 6.0, z=0, noshadow=True)
            sc.fountpapa = True
            if qq < 1.0: sc.over.append(lambda img, d: puffs(d, FOUNTX, FOUNTB - 120, qq, 10, 260, (190, 225, 255))); sc.word("SPLASH!", FOUNTX - 420, 260, 140, BLUE, qq); sc.shake = 8 * (1 - qq)
            if 1.0 < qq < 4.0: sc.word("FOUNTAIN PAPA!", 760, 200, 110, BLUE, qq - 1.0)
            if qq > 1.2: Kd.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if qq < 3.0 else FL)
            if qq > 3.6: R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.helmets = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); sc.helmets = True
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["rory"].update(look=(-10, 20), brows=2, x=1250)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30)
    sc.A["frog"].update(x=230)
    sc.under.append(lambda img, d: bike(d, 1640, FL + 10, PB, 0, BLUE))

# ---------------- lesson ----------------
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]; P = sc.A["papa"]; Kd = sc.A["kid"]; sc.helmets = True
    R_.update(x=1250, arm=150, arm_l=-40, look=(-10, 10))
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
    if u < 1.0: R_.update(sniff=1.0)
    if 1.0 < u < 3.6: R_.update(arm=60, arm_l=-170)
    elif 3.6 <= u < 5.4: R_.update(feet=FL - abs(math.sin(u * 8)) * 16, run=1.0)
    elif 5.4 <= u < 7.4: R_.update(arm=95, arm_l=-60, look=(-30, -10))
    elif 7.4 <= u < 10.6: R_.update(x=1250 - 80 * (u - 7.4) / 3.2, run=0.3, laugh=True)
    if u > 11.0:
        Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30) if u < 14.0 else FL)
        P.update(arm=150, arm_l=-150, laugh=u > 15.6)
    if u > 18.6: R_.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30), tailup=1.0)

# ---------------- song 2: Ten Little Pedals ----------------
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sc.helmets = True
    L = K.line_at(L2, t)
    n = sum(1 for x in GL_T if t >= x)
    bx = 1250 + 160 * math.sin(ph * math.pi / 16); mir = math.cos(ph * math.pi / 16) < 0
    ride(sc, "papa", bx, FL + 10, PB, -t * 4, BLUE, mirror=mir, kw=dict(laugh=True))
    ride(sc, "kid", bx - 700, FL + 10, KB, -t * 6, RED, mirror=mir, basket=True, kw=dict(laugh=True))
    sc.A["rory"].update(x=1760, feet=FL - 170, s=0.32, z=0, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, tailup=1.0)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 1.2: sc.word(str(k + 1), 960, 360, 110, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 220, 120) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: wheel(d, x, 94, 22, t * 3)
    sc.ui.append(ui)
    sc.A["frog"].update(x=170, feet=FL - 170 - abs(math.sin(ph * math.pi)) * 60, s=0.4, z=0)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides away on Barsy's bike ----------------
TBX = 1000
def roll_x(u): return TBX + (0 if u < ROLL_U else 60 * (u - ROLL_U) ** 2 + 80 * (u - ROLL_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; R_ = sc.A["rory"]; sc.helmets = True
    x = roll_x(u)
    seat = (x - 80 * KB, FL + 10 - 110 * KB - 210 * KB)
    if u < HOP_U: Kd.update(arm=170, arm_l=-170, laugh=u < 2.0, feet=hop(u, 6, 30) if u < 2.0 else FL)
    elif u < HOP_U + 0.9:
        fx, fy = arc((FX, FL + 5), seat, (u - HOP_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 400:
        sc.mid.append(lambda img, d: bike(d, x, FL + 10, KB, -(max(0, u - ROLL_U)) * 10, RED, True, True))
        if u > HOP_U + 0.9: F.update(x=seat[0], feet=seat[1] + 10, z=6, noshadow=True, s=0.42)
        if u > ROLL_U: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 260, FL - 120, 1, 2, 100))
    else: F.update(nodraw=True)
    if ROLL_U < u < ROLL_U + 1.6: sc.word("WHEEE!", x - 60, 440, 110, GREEN, u - ROLL_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: R_.update(sniff=1.0, look=(30, 0))
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=560 + 1700 * ease(clamp((u - 15.4) / 2.0)))
        R_.update(x=RX + 700 * ease(clamp((u - 14.6) / 1.6)), run=1.0, mirror=False)

# ---------------- chase down Main Street ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_bike(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL, KS, **k)
def frog_bike(sc, x, t):
    sc.mid.append(lambda img, d: bike(d, x, FL + 10, KB, -t * 12, RED, True, True))
    sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 260, FL - 120, 1, 2, 100))
    seat = (x - 80 * KB, FL + 10 - 110 * KB - 210 * KB)
    return sc.actor("frog", "frog", seat[0], seat[1] + 10 + 4 * math.sin(t * 10), 0.42, z=6, noshadow=True)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED; sc.helmets = True
    sx = chase_bike(u); frog_bike(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(BUNT_U); bu = BUNT_U + PAPA_LAG
    if -600 < xb < W + 600: sc.mid.append(lambda img, d: bunting(d, xb, 430))
    if bu - 0.5 < u < bu + 0.6:
        P.update(feet=FL + 40, tilt=30, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 300, 120, RED, u - bu + 0.5)
    xm = at(PUD_U); mu = PUD_U + PAPA_LAG
    if -500 < xm < W + 500: sc.back.append(lambda img, d: puddle(d, xm, FL + 10))
    if mu < u < mu + 2.2:
        q = u - mu; P.update(brows=1, mouth=0.7)
        if q < 1.0: sc.over.append(lambda img, d: puffs(d, PXC, FL - 60, q, 9, 200, (170, 215, 255)))
        sc.word("SPLASH!", PXC + 200, 400, 110, BLUE, q)
    xd = at(PIG_U); du = PIG_U + PAPA_LAG
    flyk = clamp((u - du + 0.4) / 0.6)
    if -500 < xd < W + 500: sc.mid.append(lambda img, d: pigeons(d, xd + 160, FL + 10, t, flyk))
    if du < u < du + 1.2:
        q = (u - du) / 1.2; P.update(feet=FL - 340 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("HOP!", PXC, 200, 120, TEAL, u - du)
    kq = u - du - 0.25
    if 0 < kq < 1.2: Kd.update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xn = at(STAND_U); nu = STAND_U + PAPA_LAG
    if -500 < xn < W + 500: sc.back.append(lambda img, d: fruit_stand(d, xn + 220, FL + 10))
    if nu < u < nu + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - nu)
    if u > nu + 0.5: sc.applehat = True
    rx = PXC + 330 + 20 * math.sin(u * 2); rkw = dict(run=1.0, mirror=False, look=(20, 0), z=3)
    if 40.4 < u < 44.4:
        rkw.update(sniff=1.0 if u < 41.6 else 0.0); rx = PXC + 300 + 500 * ease(clamp((u - 41.6) / 1.6))
        if u < 42.0: sc.word("SNIFF, SNIFF!", 1450, 560, 90, ROR, u - 40.4)
    rory_at(sc, rx, FL, **rkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT BIKE!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.helmets = True
    sx = min(chase_bike(u + 2.0), WX + 300); frog_bike(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.applehat = True
    rory_at(sc, PXC + 300, FL, run=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        n = i + 1
        for k in range(n): wheel(d, cx - (n - 1) * 50 * s + k * 100 * s, cy + 30 * s, 44 * s, 0.0)
        B.big_text(d, (cx, cy - 70 * s), str(n), 70, BLUE, 1.0)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "How many wheels on a bike?", 92, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "One"), ("B", "Two"), ("C", "Three")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "TWO wheels!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Rory grabs the basket -> leaf pile stop ----------------
LPX = 1450
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "park"; sc.helmets = True
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (LPX - 260 - 1100) * (1 - (1 - q) ** 2)
    else: bx = LPX - 260
    sc.under.append(lambda img, d: leaf_pile(d, LPX, FL + 10, 460, 200 if u < STOP_U else 160, 5, 1.0 if STOP_U < u < STOP_U + 1.0 else 0.0, t))
    sc.mid.append(lambda img, d: bike(d, bx, FL + 10, KB, -u * 8 if u < STOP_U else 0, RED, True, True))
    seat = (bx - 80 * KB, FL + 10 - 110 * KB - 210 * KB)
    if u < STOP_U: F = sc.actor("frog", "frog", seat[0], seat[1] + 10, 0.42, z=6, noshadow=True)
    else:
        q = u - STOP_U; fx, fy = arc(seat, (LPX + 40, FL - 150), clamp(q / 0.8), 260)
        F = sc.actor("frog", "frog", fx, fy, 0.42 if q < 0.8 else FS, z=6, noshadow=True)
        if q < 1.2: sc.word("FLOP!", LPX, 520, 110, ORANGE, q)
        if 1.2 < q < 3.2: sc.word("SOFT LANDING!", 960, 300, 100, GREEN, q - 1.2)
    if u < JUMP_U: rx, rf = 300 + 300 * u, FL
    elif u < GRAB_U: rx, rf = arc((600, FL), (bx + 120, FL - 120), (u - JUMP_U) / (GRAB_U - JUMP_U), 200)
    elif u < STOP_U: rx, rf = bx + 120, FL - 40
    else: rx, rf = arc((bx + 200, FL), (LPX + 300, FL), clamp((u - STOP_U - 1.4) / 0.8), 150)
    rory_at(sc, rx, rf, mirror=False, arm=95 if GRAB_U <= u < STOP_U else 150, arm_l=-150, run=1.0 if u < GRAB_U else 0.0, laugh=u > STOP_U + 1.0, tilt=-15 if GRAB_U <= u < STOP_U else 0, z=7, tailup=1.0 if u > STOP_U else 0.0)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1300, 420, 100, ROR, u - GRAB_U)
    px = -300 + 840 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.applehat = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1100 + 90 * k, 220 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, RORY, GO!", u + 0.6, ROR, y=300))

# ---------------- Rory's backpack picnic ----------------
@v
def V_picnic(sc):
    u, t = sc.u, sc.t; cast(sc); sc.helmets = False
    R_ = sc.A["rory"]; R_.update(x=1240, sniff=1.0 if 1.0 < u < 3.4 else 0.0, arm=150 if 4.0 < u < 8.6 else 30, arm_l=-30, laugh=u > 9.0, tailup=1.0 if u > 9.0 else 0.0)
    sc.A["papa"].update(x=760); sc.A["kid"].update(x=360); sc.A["frog"].update(x=560)
    def blanket(img, d):
        d.polygon([(200, FL + 30), (1500, FL + 30), (1400, FL - 60), (300, FL - 60)], fill=(240, 90, 90), outline=OUTL)
        for k in range(1, 6): d.line([(200 + 260 * k, FL + 30), (300 + 220 * k, FL - 60)], fill=(255, 255, 255), width=8)
    sc.under.append(blanket)
    who = [(360, "kid"), (760, "papa"), (560, "frog"), (1240, "rory"), (960, None)]
    def sand(img, d):
        for k, st in enumerate(SAND_T):
            if u < st: continue
            q = clamp((u - st) / 0.6); x0, y0 = 1240 + 60, FL - 320
            x1, y1 = who[k][0] + (80 if who[k][1] else 0), FL - 60 if who[k][1] != "frog" else FL - 40
            x, y = arc((x0, y0), (x1, y1), q, 160); sandwich(d, x, y, 1.5)
    sc.over.append(sand)
    for k, st in enumerate(SAND_T):
        if st < u < st + 1.0: sc.word("FOUND IT!", 1240, 250, 80, ROR, u - st)
    if u > 9.4:
        sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 200, "PICNIC TIME!", 130, pop(u - 9.4, 0.3)))
        for nm in ("kid", "papa"): sc.A[nm].update(laugh=True, arm=170, arm_l=-170)

# ---------------- bike parade ----------------
@v
def V_parade(sc):
    u, t = sc.u, sc.t; cast(sc); sc.helmets = True
    base = -250 + 120 * u
    ride(sc, "papa", base + 520, FL + 10, PB, -t * 4, BLUE, basket=True, kw=dict(laugh=True))
    ride(sc, "kid", base + 60, FL + 10, KB, -t * 6, RED, tw=True, kw=dict(laugh=True))
    box = basket_box(base + 520, FL + 10, PB)
    sc.A["rory"].update(x=(box[0] + box[2]) / 2, feet=box[1] + 70, z=9, laugh=True, arm=160, arm_l=-160, tailup=1.0, noshadow=True)
    sc.mid.append(lambda img, d: d.rounded_rectangle([box[0], box[1] + 20, box[2], box[3]], radius=12, fill=(220, 170, 100), outline=OUTL, width=4))
    sc.A["rory"]["z"] = 0
    sc.A["frog"].update(x=base - 160, feet=FL + 5 - abs(math.sin(u * 6)) * 60)
    sc.over.append(lambda img, d: [d.ellipse([200 + 220 * k - 14, 160 + 20 * math.sin(t * 3 + k) - 8, 200 + 220 * k + 14, 160 + 20 * math.sin(t * 3 + k) + 8], fill=LEAF[k % 4], outline=OUTL, width=2) for k in range(8)])
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BIKE PARADE!", u + 0.4, PINK, y=300))
    if 4.6 < u < 6.6: sc.word("RING! RING!", 1500, 220, 100, BLUE, u - 4.6)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); sc.helmets = False
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        a_ = sc.A[nm]; a_.update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["rory"].update(x=1150 + 80 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, tailup=1.0)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.under.append(lambda img, d: [bike(d, x_, FL - 160, s_, 0, c_) for x_, s_, c_ in ((1520, 0.75, BLUE), (1780, 0.6, RED))])
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PARK PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.helmets = False
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["rory"].update(x=1150, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, tailup=1.0)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Rory will be back! Sniff, sniff... FOUND IT!", 70, ROR, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["rory"].update(sniff=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "park"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.helmets = False; sc.leaves = False; sc.mudspots = 0.0; sc.fountpapa = False; sc.applehat = False
    V[beat](sc)
    if sc.bg == "park": img = PARK.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (150, 140, 110) if sc.bg != "park" else (200, 180, 140))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] in ("papa", "kid") and abs(a.get("rot", 0.0)) < 0.5:
            if sc.helmets: helmet(d, a, BLUE if a["kind"] == "papa" else RED)
            if a["kind"] == "papa":
                if sc.leaves: leaves_on(d, a)
                if sc.mudspots > 0.05: mud_spots(d, a)
                if sc.applehat and not sc.helmets: apple_hat(d, a)
                if sc.applehat and sc.helmets: apple_hat(d, dict(a, feet=a["feet"] - 60 * a["s"]))
        if a["kind"] == "papa" and sc.fountpapa:
            fountain_front(d, FOUNTX, FOUNTB); hx, hy = papa_top(a); water_spout(d, hx, hy - 20, t, 170)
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
                if a_.get("nodraw") and who == "frog": hx, hy = (basket_box(BKX, FL + 10, KB)[0] + 40, FL - 360)
                elif a_.get("nodraw") and who == "papa": hx, hy = BUSHX, FL - 420
                elif who == "papa" and abs(a_.get("rot", 0.0)) > 30: hx, hy = a_["x"], a_.get("cy", FL - 300) - 200
                else: hx, hy = ST.head_top(a_)
                hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook: hx = min(hx, W - 530)
                if who == "papa" and (sc.helmets or sc.leaves or sc.applehat): hy -= 60
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1180, 600
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "MUD PAPA!", BROWN, rw_txt="Earlier that morning...")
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
def _park_bg(cx, cy):
    img = PARK.copy().filter(ImageFilter.GaussianBlur(3))
    rays = B.rays(W, H, (255, 250, 220), (255, 215, 120), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=150)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def _tinted(L, col, k):
    a = np.array(L).astype(np.float32); m = a[:, :, 3] > 0
    for c in range(3): a[:, :, c][m] = a[:, :, c][m] * (1 - k) + col[c] * k
    return Image.fromarray(a.astype(np.uint8))

def thumb_a(path):
    """MUD PAPA?! - Papa mid-air off his bike over a huge mud SPLAT, mud flying, Barsy shocked, Rory laughing."""
    img = _park_bg(980, 560); d = ImageDraw.Draw(img)
    mud_puddle(d, 1000, 1040, 900, 1.6)
    bike(d, 1480, 900, 0.9, 0.6, BLUE)
    L = _tinted(B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175), MUD, 0.42)
    _stick(img, L, 960, 1150, 14, rot=-12); d = ImageDraw.Draw(img)
    mud_spots(d, dict(x=960, feet=1100, s=1.0))
    for k in range(14):
        a = math.pi * (0.05 + 0.9 * k / 13); r = 470
        px, py = 980 + r * math.cos(a), 780 - r * 0.8 * math.sin(a); rr = 26 + 10 * (k % 3)
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=MUD, outline=MUD2, width=3)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(30, -20)), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 470, 1070, 0.48, 10, 12); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 0.52, 1680, 1080, 14, t=0.2, laugh=True, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MUD", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), (170, 110, 60)])
    B.bubble(d, 1700, 90, "SPLAT!", BROWN, 1.25)
    return S.thumb_save(img, path)

def thumb_b(path):
    """BUSH PAPA?! - Papa popping out of a bush with leaves and twigs on his head, his bike stuck, Rory pointing."""
    img = _park_bg(980, 520); d = ImageDraw.Draw(img)
    bike(d, 1420, 1000, 0.9, 0.3, BLUE)
    bush(d, 960, 1180, 2.0)
    _stick(img, B.char_layer("papa", 0.95, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(0, -10)), 960, 1200, 14); d = ImageDraw.Draw(img)
    leaves_on(d, dict(x=960, feet=1200, s=0.95), 10)
    bush(d, 960, 1280, 1.6)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 0.52, 1660, 1080, 14, t=0.2, mouth=1.0, shock=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BUSH", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), GREEN])
    B.bubble(d, 1700, 90, "CRASH!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """WHO'S THAT?! - Rory HUGE bursting out of a leaf pile with the gold key, leaves flying, Papa + Barsy amazed."""
    img = _park_bg(980, 600); d = ImageDraw.Draw(img)
    leaf_pile(d, 980, 1120, 900, 340, 4)
    for k in range(18):
        a = k * 0.37; r = 380 + 60 * (k % 3); px, py = 980 + r * math.cos(a) * 1.3, 620 - r * 0.7 * abs(math.sin(a))
        d.ellipse([px - 26, py - 14, px + 26, py + 14], fill=LEAF[k % 4], outline=OUTL, width=2)
    S.rory_sticker(img, 0.95, 980, 1060, 16, t=0.2, laugh=True, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    d.ellipse([1260 - 40, 330 - 40, 1260 + 40, 330 + 40], outline=GOLD, width=16); d.line([(1290, 360), (1370, 440)], fill=GOLD, width=16)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.62, mouth=1.0, brows=1, arm=170, arm_l=-60), 1700, 1120, 12, rot=-6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHO'S", "THAT?!"], 330, 30, [170, 190], [(255, 255, 255), ROR])
    B.bubble(d, 1700, 90, "FOUND IT!", ROR, 1.05)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_bike_ride_mix_up", (W, H))
