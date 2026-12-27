"""Papa's Treasure Hunt! (Meet Kip the Kangaroo) — 16:9 STORY cartoon, ~8.1 min (2026-12-16, first long video of the day).
KIP THE KANGAROO debuts (caramel kangaroo kid, teal sweatband with a star, a POUCH full of surprises, super hops
"BOING-BOING!", catchphrase "Hop, hop, HOORAY!").
Setting: a sunny PARK by a stream (big oak tree, bushes, the X spot on a sandy patch), the STREAM crossing (left bank, water,
stepping stones, right bank with a rope-swing tree) and a scrolling chase along the river.
Story: Barsy finds a MAP in a BOTTLE -> PLAN: big rock, stream, X under the oak = TREASURE -> the bush goes BOING-BOING...
"Who's that?!" KIP hops out and pulls a magnifying glass from his pouch -> SONG 1 "Treasure Hunt" -> COUNT 5 stepping stones
with Kip's hops -> TRY 1 Papa hops the stones like Kip: SPLASH, a fish on his head -> TRY 2 the rope swing: back and forth,
BONK into the tree, leaf hair -> call & response (HOP like Kip, say HOORAY, freeze!) -> FROGGY hides in Kip's POUCH ->
TRY 3 dig, dig, DIG super fast: the sand fountain buries Papa - SAND PAPA (hook) -> sub BONK -> TRY 4 the metal detector:
BEEP BEEP... a spoon, a can, Papa's own belt buckle -> sad -> Kip: "Read the map! TEN big hops from the tree!" -> SONG 2
"Ten Big Hops" (count 1..10, land on the real X) -> dig, CLUNK, the TREASURE CHEST! -> TWIST: Froggy jumps on it, the chest
slides down the bank and FLOATS AWAY on the stream -> CHASE (mud SPLAT, low branch BONK, duck family, Kip's big hop misses
SPLASH) -> QUIZ "Who can catch the chest?" -> Kip's SUPER HOP onto the rock, grabs the chest, Froggy lands in the pouch ->
open the chest: shiny MEDALS for every friend -> PICNIC out of Kip's pouch (sandwich, lemonade, ball, umbrella... a rubber
duck!) -> reprise party -> outro.
Hook (first 5 s): SAND PAPA -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
FX, FS = 480, 0.5
KX, KPS = 1640, 0.55          # Kip
XSPOT = 1040                  # the real X (under the oak)
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); SAND = (240, 210, 150); SAND2 = (215, 180, 115)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Map in my hand, here we go!", "G4 C5 C5 E5 D5 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Find the trea ~sure, high and low!", "A4 C5 D5 E5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Ov ~er rocks and ov ~er streams,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Hop, hop, hop, hoo ~ray, a ~way!", "C5 C5 C5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("X marks the spot, dig, dig, dig!", "G4 C5 C5 E5 D5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Trea ~sure box so big, so big!", "A4 C5 D5 E5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Gold and jew ~els, shi ~ny bright,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Trea ~sure hunt is pure de ~light!", "G5 E5 D5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One hop, two hops, off we go,", "C5 D5 E5 C5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Count a ~long with Kip, let's go!", "D5 E5 F5 D5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Three hops, four hops, on the ground,", "E5 F5 G5 E5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, sev ~en, hop a ~round!", "G5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Eight hops, nine hops, al ~most there,", "C5 D5 E5 C5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN big hops! The X is there!", "D5 E5 F5 D5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Read the map and count each step,", "E5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("We found the X! Hip, hoo ~ray!", "G5 E5 G5 E5 D5 E5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Thank you, Kip, for help ~ing me!", "G5 E5 D5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 118, 112, 126
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 14.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 14.0), ("try1", 22.0), ("try2", 20.0), ("callresp", 14.0), ("froggy", 18.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 18.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 18.0), ("chase", 48.0),
         ("quiz", 15.0), ("land", 22.0), ("chest", 14.0), ("picnic", 20.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
SAND_U = 7.0                      # u in try3 when the sand fountain lands on Papa
HOOK_BEAT, HOOK_U = "try3", SAND_U + 1.6
SPEED = 450.0

DLG = [
    ("open", 1.0, "kid", "Papa! A bottle in the grass!"), ("open", 5.0, "papa", "There's a paper inside..."), ("open", 8.6, "kid", "A TREASURE MAP!"),
    ("plan", 0.6, "papa", "The big rock... the stream..."), ("plan", 4.6, "kid", "...and X under the big tree!"), ("plan", 8.4, "star", "A treasure hunt!"),
    ("meet", 0.6, "kid", "The bush is bouncing!"), ("meet", 2.6, "kid", "Who's that?!"), ("meet", 5.4, "kip", "Hop, hop, HOORAY! I'm Kip!"),
    ("meet", 9.0, "kip", "I can help! Look in my pouch!"), ("meet", 11.8, "papa", "A magnifying glass!"),
    ("count", 0.6, "kip", "Count my hops!"), ("count", 10.6, "kid", "FIVE stones!"),
    ("try1", 0.6, "papa", "I can hop like Kip!"), ("try1", 4.0, "papa", "One... two... WHOA!"), ("try1", 9.0, "kid", "Papa, a FISH!"),
    ("try1", 12.6, "kip", "Hop, hop... oops!"), ("try1", 16.4, "papa", "Blub, blub..."),
    ("try2", 0.6, "papa", "I'll use the rope swing!"), ("try2", 4.4, "papa", "Wheeee!"), ("try2", 8.6, "kid", "Papa, the TREE!"),
    ("try2", 13.0, "kip", "Papa has LEAF hair!"), ("try2", 16.4, "papa", "I'm a tree now..."),
    ("callresp", 0.6, "kip", "Can you HOP like me?"), ("callresp", 4.6, "kip", "Now say HOORAY!"), ("callresp", 8.6, "kid", "And FREEZE!"),
    ("froggy", 1.4, "kid", "Where is Froggy?"), ("froggy", 4.8, "papa", "Froggy? Froggy!"), ("froggy", 8.4, "kip", "My pouch is wiggling!"),
    ("froggy", 12.0, "frog", "Ribbit! Peek-a-boo!"), ("froggy", 14.6, "kid", "He was in Kip's POUCH!"),
    ("try3", 0.6, "papa", "No more hopping. DIG!"), ("try3", 3.0, "papa", "Dig, dig, DIG, DIG!"), ("try3", 5.6, "kid", "Papa, too fast!"),
    ("try3", 10.4, "kid", "Papa is a SAND MOUNTAIN!"), ("try3", 13.6, "kip", "I'll pull you out! BOING!"), ("try3", 17.8, "papa", "Sand in my ears..."),
    ("try4", 0.6, "papa", "My metal finder!"), ("try4", 3.6, "papa", "Beep beep... a SPOON!"), ("try4", 7.2, "kid", "Beep beep... a CAN!"),
    ("try4", 11.0, "kip", "It beeps at YOU, Papa!"), ("try4", 14.6, "papa", "My belt buckle!"),
    ("sad", 1.0, "papa", "We can't find the treasure..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "kip", "Let's READ the map!"), ("lesson", 3.6, "kip", "Start at the big tree..."), ("lesson", 7.4, "kip", "...then TEN big hops!"),
    ("lesson", 11.4, "kid", "We can count them!"), ("lesson", 15.0, "papa", "Slow and careful!"), ("lesson", 18.6, "kip", "Ready? HOP!"),
    ("twist", 0.6, "papa", "CLUNK! A treasure chest!"), ("twist", 4.4, "frog", "Ribbit! Mine!"), ("twist", 6.4, "kid", "It's sliding!"),
    ("twist", 9.4, "papa", "It's floating away!"), ("twist", 13.0, "kip", "Hop on, Barsy! BOING-BOING!"),
    ("chase", 2.4, "papa", "Come back, chest!"), ("chase", 9.4, "kid", "Look out! MUD!"), ("chase", 16.0, "papa", "Splat!"),
    ("chase", 19.6, "kid", "The branch!"), ("chase", 23.8, "papa", "BONK! Ow!"), ("chase", 29.6, "kid", "Ducks crossing!"),
    ("chase", 34.0, "papa", "Excuse me, ducks!"), ("chase", 40.6, "kip", "I can hop to it!"), ("chase", 44.4, "kid", "Oh no, Kip!"),
    ("land", 0.8, "kid", "The big rock!"), ("land", 2.4, "kip", "SUPER HOP!"), ("land", 6.4, "kip", "Got it!"),
    ("land", 9.6, "frog", "Ribbit! Pouch ride!"), ("land", 14.0, "papa", "Hop, hop, HOORAY!"), ("land", 18.0, "kid", "Thank you, Kip!"),
    ("chest", 0.6, "kid", "Let's open it!"), ("chest", 4.6, "papa", "Shiny medals!"), ("chest", 8.6, "kip", "One for every friend!"),
    ("picnic", 0.6, "kip", "Picnic time! From my pouch!"), ("picnic", 4.0, "kid", "Sandwiches!"), ("picnic", 7.4, "papa", "Lemonade!"),
    ("picnic", 10.8, "kid", "An umbrella?!"), ("picnic", 14.4, "kip", "And... a rubber duck!"), ("picnic", 17.0, "frog", "Ribbit!"),
]
DLGT = ST.dialogue_times(TL, DLG)

# ---------------- props ----------------
def star_pts(x, y, r, rot=0.0, k=0.45):
    return [(x + (r if i % 2 == 0 else r * k) * math.cos(-math.pi / 2 + i * math.pi / 5 + rot), y + (r if i % 2 == 0 else r * k) * math.sin(-math.pi / 2 + i * math.pi / 5 + rot)) for i in range(10)]

def bottle(d, x, y, s=1.0, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [T(-60, -26), T(40, -26), T(60, -12), T(95, -12), T(95, 12), T(60, 12), T(40, 26), T(-60, 26)]
    d.polygon(body, fill=(170, 225, 215), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(5 * s)))
    d.polygon([T(-40, -14), T(20, -14), T(20, 14), T(-40, 14)], fill=(250, 235, 190))
    d.polygon([T(95, -10), T(115, -10), T(115, 10), T(95, 10)], fill=(170, 120, 80), outline=OUTL)

def tmap(d, x, y, w, h, k=1.0, step=99):
    """the treasure map: parchment, dotted path: tree start -> rock -> stream -> X. k = unroll 0..1, step = highlight."""
    w2 = w * k
    d.rectangle([x - w2 / 2, y - h / 2, x + w2 / 2, y + h / 2], fill=(250, 232, 185), outline=OUTL, width=5)
    for sx in (-1, 1): d.ellipse([x + sx * w2 / 2 - 18, y - h / 2 - 8, x + sx * w2 / 2 + 18, y + h / 2 + 8], fill=(225, 195, 140), outline=OUTL, width=4)
    if k < 0.85: return
    sc = w / 600
    pts = [(-220, 60), (-110, -50), (0, 40), (120, -40), (220, 30)]
    P = [(x + px * sc, y + py * sc) for px, py in pts]
    for i in range(len(P) - 1):
        for j in range(6):
            q = j / 6; d.ellipse([P[i][0] + (P[i + 1][0] - P[i][0]) * q - 4, P[i][1] + (P[i + 1][1] - P[i][1]) * q - 4,
                                  P[i][0] + (P[i + 1][0] - P[i][0]) * q + 4, P[i][1] + (P[i + 1][1] - P[i][1]) * q + 4], fill=(200, 70, 50))
    tx, ty = P[0]; d.ellipse([tx - 30 * sc, ty - 70 * sc, tx + 30 * sc, ty - 10 * sc], fill=(90, 170, 80), outline=OUTL); d.rectangle([tx - 6 * sc, ty - 12 * sc, tx + 6 * sc, ty + 10 * sc], fill=(140, 90, 50))
    rx, ry = P[1]; d.ellipse([rx - 36 * sc, ry - 22 * sc, rx + 36 * sc, ry + 20 * sc], fill=(160, 160, 170), outline=OUTL, width=3)
    sx_, sy_ = P[2]
    for j in range(3): d.arc([sx_ - 50 * sc, sy_ - 20 * sc + j * 12 * sc, sx_ + 50 * sc, sy_ + 10 * sc + j * 12 * sc], 200, 340, fill=(60, 140, 230), width=max(2, int(5 * sc)))
    xx, xy = P[4]; r = 26 * sc
    d.line([(xx - r, xy - r), (xx + r, xy + r)], fill=(220, 40, 40), width=max(3, int(10 * sc))); d.line([(xx - r, xy + r), (xx + r, xy - r)], fill=(220, 40, 40), width=max(3, int(10 * sc)))
    if step < len(P):
        hx, hy = P[step]; d.ellipse([hx - 50 * sc, hy - 50 * sc, hx + 50 * sc, hy + 50 * sc], outline=(255, 200, 0), width=max(3, int(8 * sc)))

def bush(d, x, base, s=1.0, shake=0.0, col=(70, 170, 75)):
    for (dx, dy, r) in ((-110, -80, 90), (0, -130, 110), (110, -80, 90), (-50, -50, 90), (60, -50, 90)):
        jx = shake * 10 * math.sin(dx + shake * 30)
        d.ellipse([x + (dx - r) * s + jx, base + (dy - r) * s, x + (dx + r) * s + jx, base + (dy + r) * s], fill=col, outline=OUTL, width=5)
    for (dx, dy) in ((-60, -120), (50, -150), (100, -70), (-110, -60)):
        d.ellipse([x + dx * s - 10, base + dy * s - 10, x + dx * s + 10, base + dy * s + 10], fill=(235, 70, 70))

def oak(d, x, base, s=1.0, swing=False):
    d.polygon([(x - 70 * s, base), (x - 50 * s, base - 420 * s), (x + 50 * s, base - 420 * s), (x + 70 * s, base)], fill=(140, 90, 50), outline=OUTL)
    d.line([(x - 70 * s, base), (x - 50 * s, base - 420 * s)], fill=OUTL, width=5); d.line([(x + 70 * s, base), (x + 50 * s, base - 420 * s)], fill=OUTL, width=5)
    d.line([(x + 30 * s, base - 380 * s), (x + 260 * s, base - 470 * s)], fill=OUTL, width=int(36 * s)); d.line([(x + 30 * s, base - 380 * s), (x + 260 * s, base - 470 * s)], fill=(140, 90, 50), width=int(26 * s))
    for (dx, dy, r) in ((-150, -520, 150), (0, -620, 180), (150, -520, 150), (-60, -460, 140), (90, -440, 140), (240, -560, 120)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=(80, 175, 80), outline=OUTL, width=5)
    for (dx, dy, r) in ((-90, -600, 60), (80, -680, 70), (180, -540, 50)):
        d.ellipse([x + (dx - r) * s, base + (dy - r) * s, x + (dx + r) * s, base + (dy + r) * s], fill=(110, 200, 100))

def rock(d, x, base, s=1.0, col=(165, 165, 175)):
    d.chord([x - 170 * s, base - 200 * s, x + 170 * s, base + 40 * s], 180, 360, fill=col, outline=OUTL, width=6)
    d.line([(x - 170 * s, base - 80 * s), (x + 170 * s, base - 80 * s)], fill=col, width=1)
    d.arc([x - 110 * s, base - 160 * s, x - 10 * s, base - 90 * s], 200, 300, fill=(215, 215, 225), width=8)

def xmark(d, x, y, s=1.0, col=(220, 40, 40)):
    r = 40 * s
    for a, b in (((x - r, y - r * 0.4), (x + r, y + r * 0.4)), ((x - r, y + r * 0.4), (x + r, y - r * 0.4))):
        d.line([a, b], fill=OUTL, width=int(22 * s)); d.line([a, b], fill=col, width=int(14 * s))

def sand_patch(d, x, base, w=420):
    d.ellipse([x - w / 2, base - 30, x + w / 2, base + 40], fill=SAND, outline=SAND2, width=4)

def sand_pile(d, x, base, h, w=None):
    if h < 4: return
    w = w or h * 1.6
    d.chord([x - w / 2, base - h, x + w / 2, base + h], 180, 360, fill=SAND, outline=OUTL, width=5)
    for k in range(5): d.ellipse([x - w / 3 + k * w / 6 - 4, base - h * 0.45 - (k % 2) * 14 - 4, x - w / 3 + k * w / 6 + 4, base - h * 0.45 - (k % 2) * 14 + 4], fill=SAND2)

def hole(d, x, base, w=220):
    d.ellipse([x - w / 2, base - 22, x + w / 2, base + 30], fill=(110, 75, 40), outline=OUTL, width=5)

def shovel(d, x, y, ang, s=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.line([T(0, 0), T(0, -220)], fill=OUTL, width=int(18 * s)); d.line([T(0, 0), T(0, -220)], fill=(170, 110, 60), width=int(10 * s))
    d.line([T(-26, -220), T(26, -220)], fill=OUTL, width=int(16 * s))
    blade = [T(-38, 0), T(38, 0), T(30, 70), T(0, 96), T(-30, 70)]
    d.polygon(blade, fill=(200, 205, 215), outline=OUTL); d.line(blade + blade[:1], fill=OUTL, width=max(2, int(5 * s)))

def detector(d, x, y, ang, s=1.0, beep=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.line([T(0, 0), T(0, 260)], fill=OUTL, width=int(14 * s)); d.line([T(0, 0), T(0, 260)], fill=(150, 150, 160), width=int(8 * s))
    c = T(0, 280); r = 50 * s
    d.ellipse([c[0] - r, c[1] - r * 0.45, c[0] + r, c[1] + r * 0.45], fill=(60, 60, 70), outline=OUTL, width=4)
    bx = T(0, 60); d.rectangle([bx[0] - 22 * s, bx[1] - 18 * s, bx[0] + 22 * s, bx[1] + 18 * s], fill=(255, 205, 60), outline=OUTL, width=3)
    d.ellipse([bx[0] - 8 * s, bx[1] - 8 * s, bx[0] + 8 * s, bx[1] + 8 * s], fill=(255, 60, 60) if beep > 0.5 else (120, 40, 40))
    if beep > 0:
        for k in range(3):
            rr = r * (1.2 + 0.5 * k) * (0.6 + 0.4 * beep)
            d.arc([c[0] - rr, c[1] - rr * 0.6, c[0] + rr, c[1] + rr * 0.6], 200, 340, fill=(255, 220, 60), width=5)
    return c

def chest(d, x, base, s=1.0, lid=0.0, glow=0.0, rot=0.0):
    """treasure chest; lid 0 closed .. 1 open."""
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    box = [T(-130, -150), T(130, -150), T(130, 0), T(-130, 0)]
    if glow > 0:
        r = (170 + 30 * math.sin(glow * 9)) * s; c = T(0, -170)
        d.ellipse([c[0] - r, c[1] - r * 0.8, c[0] + r, c[1] + r * 0.8], fill=(255, 240, 150))
        for k in range(8):
            a = k * math.pi / 4 + glow; d.line([c, (c[0] + 1.6 * r * math.cos(a), c[1] + 1.6 * r * math.sin(a))], fill=(255, 225, 90), width=max(3, int(10 * s)))
    d.polygon(box, fill=(170, 100, 45), outline=OUTL); d.line(box + box[:1], fill=OUTL, width=max(3, int(6 * s)))
    for px in (-90, 90):
        a, b = T(px - 12, -150), T(px + 12, 0); d.polygon([T(px - 12, -150), T(px + 12, -150), T(px + 12, 0), T(px - 12, 0)], fill=(240, 190, 60), outline=OUTL)
    if lid < 0.1:
        lidp = [T(-140, -150)] + [T(140 * math.cos(a), -150 - 80 * math.sin(a)) for a in np.linspace(math.pi, 0, 14)] + [T(140, -150)]
        d.polygon(lidp, fill=(190, 115, 50), outline=OUTL); d.line(lidp + lidp[:1], fill=OUTL, width=max(3, int(6 * s)))
        lk = T(0, -150); d.rectangle([lk[0] - 22 * s, lk[1] - 26 * s, lk[0] + 22 * s, lk[1] + 18 * s], fill=(255, 205, 60), outline=OUTL, width=4)
    else:
        hgt = 190 * lid
        lidp = [T(-140, -150), T(140, -150), T(122, -150 - hgt)] + [T(122 * math.cos(a), -150 - hgt - 40 * lid * math.sin(a)) for a in np.linspace(0, math.pi, 12)] + [T(-122, -150 - hgt)]
        d.polygon(lidp, fill=(125, 72, 32), outline=OUTL); d.line(lidp + lidp[:1], fill=OUTL, width=max(3, int(6 * s)))
        inner = [T(-110, -160), T(110, -160), T(96, -140 - hgt), T(-96, -140 - hgt)]
        d.polygon(inner, fill=(95, 52, 22))
        for px in (-80, 80): d.polygon([T(px - 11, -150), T(px + 11, -150), T(px * 0.87 + 10, -150 - hgt), T(px * 0.87 - 10, -150 - hgt)], fill=(240, 190, 60), outline=OUTL)
        d.rectangle([min(T(-120, -160)[0], T(120, -160)[0]), T(0, -175)[1], max(T(-120, -160)[0], T(120, -160)[0]), T(0, -150)[1]], fill=(255, 215, 70))
        for k in range(7): c = T(-100 + k * 33, -165 - 8 * (k % 2)); d.ellipse([c[0] - 16 * s, c[1] - 16 * s, c[0] + 16 * s, c[1] + 16 * s], fill=(255, 200, 40), outline=OUTL, width=2)

def medal(d, x, y, s=1.0, col=YEL, ribbon=RED, rot=0.0):
    d.polygon([(x - 26 * s, y - 90 * s), (x - 6 * s, y - 90 * s), (x + 6 * s, y - 20 * s), (x - 10 * s, y - 20 * s)], fill=ribbon, outline=OUTL)
    d.polygon([(x + 26 * s, y - 90 * s), (x + 6 * s, y - 90 * s), (x - 6 * s, y - 20 * s), (x + 10 * s, y - 20 * s)], fill=tuple(int(v * 0.8) for v in ribbon), outline=OUTL)
    r = 36 * s; d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=max(2, int(5 * s)))
    d.polygon(star_pts(x, y, r * 0.6, rot), fill=(255, 250, 220))

def fish(d, x, y, s=1.0, rot=0.0, col=(255, 150, 60)):
    ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [T(60 * math.cos(a), 30 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 18)]
    d.polygon(body, fill=col, outline=OUTL)
    d.polygon([T(-50, 0), T(-95, -30), T(-95, 30)], fill=col, outline=OUTL)
    e = T(30, -6); d.ellipse([e[0] - 8 * s, e[1] - 8 * s, e[0] + 8 * s, e[1] + 8 * s], fill=(255, 255, 255), outline=OUTL); d.ellipse([e[0] - 3 * s, e[1] - 3 * s, e[0] + 3 * s, e[1] + 3 * s], fill=OUTL)

def leaf(d, x, y, s=1.0, rot=0.0, col=(90, 180, 70)):
    ca, sa = math.cos(rot), math.sin(rot)
    pts = [(x + (24 * math.cos(a) * ca - 12 * math.sin(a) * sa) * s, y + (24 * math.cos(a) * sa + 12 * math.sin(a) * ca) * s) for a in np.linspace(0, 2 * math.pi, 12)]
    d.polygon(pts, fill=col, outline=OUTL)

def splash_drops(d, x, y, tt, n=12, col=(90, 170, 240), spread=500):
    rnd = random.Random(5)
    for k in range(n):
        a = rnd.uniform(-2.8, -0.3); sp = rnd.uniform(0.5, 1.0) * spread; px = x + sp * math.cos(a) * tt; py = y + sp * math.sin(a) * tt + 900 * tt * tt
        r = rnd.uniform(8, 16); d.ellipse([px - r, py - r * 1.3, px + r, py + r], fill=col, outline=(40, 110, 200), width=2)

def pouch_item(d, kind, x, y, s=1.0, rot=0.0):
    if kind == "glass":
        ca, sa = math.cos(rot), math.sin(rot)
        d.line([(x, y), (x - 70 * s * sa + 0, y + 70 * s * ca)], fill=OUTL, width=int(16 * s)); d.line([(x, y), (x - 70 * s * sa, y + 70 * s * ca)], fill=(170, 110, 60), width=int(9 * s))
        r = 44 * s; d.ellipse([x - r, y - r - 30 * s, x + r, y + r - 30 * s], fill=(200, 235, 255), outline=OUTL, width=int(10 * s))
        d.arc([x - r * 0.6, y - r * 0.6 - 30 * s, x + r * 0.2, y + r * 0.2 - 30 * s], 190, 260, fill=(255, 255, 255), width=int(6 * s))
    elif kind == "sandwich":
        d.polygon([(x - 50 * s, y + 30 * s), (x + 50 * s, y + 30 * s), (x, y - 50 * s)], fill=(250, 220, 150), outline=OUTL)
        d.line([(x - 40 * s, y + 14 * s), (x + 40 * s, y + 14 * s)], fill=(90, 190, 80), width=int(10 * s))
    elif kind == "lemonade":
        d.polygon([(x - 30 * s, y - 50 * s), (x + 30 * s, y - 50 * s), (x + 24 * s, y + 40 * s), (x - 24 * s, y + 40 * s)], fill=(255, 235, 120), outline=OUTL)
        d.line([(x + 10 * s, y - 50 * s), (x + 24 * s, y - 80 * s)], fill=RED, width=int(6 * s)); d.ellipse([x - 40 * s, y - 70 * s, x - 10 * s, y - 40 * s], fill=(255, 220, 60), outline=OUTL)
    elif kind == "ball":
        r = 40 * s; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=OUTL, width=4)
        d.chord([x - r, y - r, x + r, y + r], 200, 340, fill=RED); d.chord([x - r, y - r, x + r, y + r], 20, 160, fill=BLUE); d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=4)
    elif kind == "umbrella":
        d.line([(x, y - 60 * s), (x, y + 60 * s)], fill=OUTL, width=int(8 * s)); d.arc([x - 4 * s, y + 40 * s, x + 30 * s, y + 80 * s], 0, 180, fill=OUTL, width=int(8 * s))
        d.pieslice([x - 110 * s, y - 130 * s, x + 110 * s, y + 10 * s], 180, 360, fill=PURP, outline=OUTL, width=5)
        for k in range(3): d.pieslice([x - 110 * s, y - 130 * s, x + 110 * s, y + 10 * s], 180 + k * 60 + 20, 180 + k * 60 + 40, fill=YEL)
    elif kind == "duck":
        d.ellipse([x - 44 * s, y - 20 * s, x + 44 * s, y + 26 * s], fill=YEL, outline=OUTL, width=4)
        d.ellipse([x + 4 * s, y - 64 * s, x + 50 * s, y - 14 * s], fill=YEL, outline=OUTL, width=4)
        d.polygon([(x + 46 * s, y - 42 * s), (x + 74 * s, y - 36 * s), (x + 46 * s, y - 28 * s)], fill=ORANGE, outline=OUTL)
        d.ellipse([x + 26 * s, y - 50 * s, x + 36 * s, y - 40 * s], fill=OUTL)
    elif kind == "spoon":
        d.line([(x - 40 * s, y + 30 * s), (x + 20 * s, y - 20 * s)], fill=OUTL, width=int(12 * s)); d.line([(x - 40 * s, y + 30 * s), (x + 20 * s, y - 20 * s)], fill=(200, 205, 215), width=int(6 * s))
        d.ellipse([x + 10 * s, y - 50 * s, x + 50 * s, y - 10 * s], fill=(200, 205, 215), outline=OUTL, width=4)
    elif kind == "can":
        d.rectangle([x - 26 * s, y - 40 * s, x + 26 * s, y + 40 * s], fill=(220, 225, 235), outline=OUTL, width=4); d.rectangle([x - 26 * s, y - 14 * s, x + 26 * s, y + 14 * s], fill=RED)

def kid_on_back(sc, kx, kfeet, t, **kw):
    a = dict(z=1, mirror=True, arm=150, arm_l=-150, look=(30, -20), noshadow=True); a.update(kw)
    return sc.actor("kid", "kid", kx - 185, kfeet - 290, KS - 0.12, **a)

# ---------------- backgrounds ----------------
GROUND = 820
def sky(img, d, i=0):
    for (x, y, s) in [(300 + 200 * i, 110, 0.7), (1150 - 100 * i, 80, 0.6), (1700, 150, 0.5)]: K.cloud(d, x, y, s)
    d.ellipse([1700, 40, 1860, 200], fill=(255, 225, 90)); d.ellipse([1720, 60, 1840, 180], fill=(255, 240, 140))
def make_park():
    img = B.gradient(W, H, (120, 195, 255), (220, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img); sky(img, d)
    d.ellipse([-300, 560, 1100, 900], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([800, 580, 2300, 900], fill=(150, 212, 118), outline=OUTL, width=4)
    for x in (140, 520, 1500, 1860): d.ellipse([x - 70, 520, x + 70, 660], fill=(90, 170, 90), outline=OUTL, width=3); d.rectangle([x - 8, 640, x + 8, 700], fill=(140, 90, 50))
    oak(d, 1300, GROUND + 20, 0.95)
    rock(d, 120, GROUND + 30, 0.7)
    d.rectangle([0, GROUND, W, H], fill=(115, 200, 90)); d.line([(0, GROUND), (W, GROUND)], fill=OUTL, width=5)
    K.flowers(d, W, 1000, H - 10, seed=3, n=16)
    sand_patch(d, XSPOT, 925, 520)
    return img
def make_stream():
    img = B.gradient(W, H, (120, 195, 255), (220, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img); sky(img, d, 1)
    d.ellipse([-300, 560, 1100, 900], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([800, 580, 2300, 900], fill=(150, 212, 118), outline=OUTL, width=4)
    d.rectangle([0, GROUND, W, H], fill=(115, 200, 90)); d.line([(0, GROUND), (W, GROUND)], fill=OUTL, width=5)
    # the stream (a gap between the banks)
    d.rectangle([760, GROUND + 40, 1260, H], fill=(80, 165, 235)); d.rectangle([760, GROUND, 1260, GROUND + 40], fill=(110, 185, 240))
    for k in range(6): d.arc([780 + k * 80, 900 + 30 * (k % 2), 850 + k * 80, 930 + 30 * (k % 2)], 200, 340, fill=(255, 255, 255), width=4)
    for x0, x1 in ((0, 760), (1260, W)):
        d.rectangle([x0, GROUND + 60, x1, H], fill=(110, 195, 88))
    for xe in (760, 1260): d.line([(xe, GROUND), (xe, H)], fill=OUTL, width=5)
    d.rectangle([700, FL + 6, 760, H], fill=(150, 110, 70)); d.rectangle([1260, FL + 6, 1320, H], fill=(150, 110, 70))
    oak(d, 1560, GROUND + 20, 0.9)
    K.flowers(d, 700, 1000, H - 10, seed=5, n=8)
    return img
PARK = make_park(); STREAM = make_stream()
STONES = [1200, 1110, 1010, 910, 820]          # Kip hops from the right bank to the left: 1..5
def stones(d, t, sink=None):
    for i, x in enumerate(STONES):
        dy = 0
        if sink is not None and sink[0] == i: dy = sink[1]
        d.ellipse([x - 52, FL - 14 + dy, x + 52, FL + 26 + dy], fill=(150, 150, 160), outline=OUTL, width=4)
        d.arc([x - 34, FL - 10 + dy, x + 10, FL + 6 + dy], 190, 300, fill=(205, 205, 215), width=5)

TILE_KIND = ["trees", "reeds", "trees", "rocks", "reeds", "trees"]
def make_tile(kind, i):
    img = B.gradient(W, H, (120, 195, 255), (220, 245, 255)).convert("RGB"); d = ImageDraw.Draw(img)
    K.cloud(d, 300 + 400 * (i % 3), 120, 0.6)
    d.ellipse([-300, 520, 1200, 800], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([900, 540, 2300, 800], fill=(150, 212, 118), outline=OUTL, width=4)
    if kind == "trees":
        for k, x in enumerate((300, 960, 1600)): oak(d, x, 720, 0.55 + 0.1 * (k % 2))
    elif kind == "reeds":
        for k in range(30):
            x = 40 + k * 64; d.line([(x, 760), (x + 10 * math.sin(k), 600 - 40 * (k % 3))], fill=(70, 150, 70), width=8)
            d.ellipse([x + 10 * math.sin(k) - 8, 590 - 40 * (k % 3), x + 10 * math.sin(k) + 8, 640 - 40 * (k % 3)], fill=(150, 100, 60))
    else:
        for k, x in enumerate((250, 900, 1500)): rock(d, x, 730, 0.6 + 0.2 * (k % 2))
    # the river (behind the path)
    d.rectangle([0, 740, W, 860], fill=(80, 165, 235)); d.line([(0, 740), (W, 740)], fill=OUTL, width=4)
    for k in range(10): d.arc([60 + k * 190, 770 + 30 * (k % 2), 160 + k * 190, 800 + 30 * (k % 2)], 200, 340, fill=(255, 255, 255), width=4)
    d.rectangle([0, 860, W, H], fill=(115, 200, 90)); d.line([(0, 860), (W, 860)], fill=OUTL, width=5)
    d.rectangle([0, 905, W, H], fill=(215, 185, 130)); d.line([(0, 905), (W, 905)], fill=OUTL, width=4)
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
RIVER_Y = 815

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def clink(mix, st, amp=0.2): mix.tone(st, 1568.0, 0.25, amp * 0.6, "bell"); mix.tone(st + 0.03, 2093.0, 0.2, amp * 0.4, "bell")
def beep(mix, st, amp=0.12, n=2):
    for k in range(n): mix.tone(st + k * 0.18, 1320.0, 0.1, amp, "toy")
def quack(mix, st, amp=0.15): mix.add(st, S.whistle_slide(700, 500, 0.12, amp)); mix.add(st + 0.14, S.whistle_slide(700, 480, 0.12, amp))
def dig(mix, st, amp=0.15): mix.add(st, S.whoosh(0.18, amp, seed=int(st * 13) % 91)); mix.thud(st + 0.05, amp * 0.6)
def splashx(mix, st, big=1.0): mix.add(st, S.splash(0.9 + 0.6 * big, 0.35 + 0.2 * big, seed=int(st * 7) % 83))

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
    ST.bed(mix, T, T + 12, "happy", 0.34, 116); mix.chime(T + 0.4, (523.25, 659.25, 783.99, 1046.5), 0.1)
    mix.pop(T + 4.4, 0.4); mix.add(T + 6.8, S.whoosh(0.4, 0.15)); mix.chime(T + 8.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    mix.add(T + 9.2, B.word_wow(), 0.9, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "sneaky", 0.34, 104)
    for k, st in enumerate((1.0, 3.0, 5.0, 7.2)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock")
    mix.chime(T + 7.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 3.0, "sneaky", 0.4)
    for k in range(4): mix.add(T + 0.4 + k * 0.6, S.kip_boing(0.18)); mix.add(T + 0.4 + k * 0.6, S.whoosh(0.2, 0.08, seed=k))
    S.kip_boing_sfx(mix, T + 3.4, 0.3, 2); mix.chime(T + 4.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + 4.0, T + 14, "happy", 0.34, 118); mix.pop(T + 10.0, 0.5); mix.chime(T + 10.2, (1318.5, 1568.0, 2093.0), 0.1)
    mix.add(T + 7.0, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["kip"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 3: S.kip_boing_sfx(mix, L["t0"], 0.14, 3)
        if L["li"] == 4:
            for k in range(3): dig(mix, L["t0"] + 1.4 + k * 0.5, 0.1)
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.32, 112)
    for k, st in enumerate(HOP_C): mix.add(T + st - 0.3, S.kip_boing(0.2)); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock"); mix.thud(T + st, 0.15)
    mix.chime(T + 10.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 11.2, B.word_yay(), 0.9, mouth="kid")
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + 5.6, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(2): mix.boing(T + 2.4 + k * 1.2, 0.4); mix.thud(T + 2.9 + k * 1.2, 0.2)
    mix.add(T + 5.2, whoa(), 0.8, mouth="papa"); mix.add(T + 5.2, S.whistle_slide(900, 300, 0.6, 0.12)); splashx(mix, T + SPL1_U, 1.2)
    ST.bed(mix, T + 6.4, T + 22, "happy", 0.28, 120); mix.add(T + FISH_U, S.whistle_slide(500, 1400, 0.4, 0.1)); mix.pop(T + FISH_U + 0.7, 0.5)
    mix.add(T + 9.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.pop(T + 16.4 + k * 0.3, 0.2)
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + 9.0, "happy", 0.34, 124); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): mix.add(T + 3.0 + k * 1.6, S.whoosh(0.7, 0.2, seed=k + 3))
    mix.add(T + BONK2_U - 0.4, S.whistle_slide(400, 1200, 0.4, 0.1)); S.hit(mix, T + BONK2_U, 0.8); mix.thud(T + BONK2_U, 0.6)
    for k in range(8): mix.tone(T + BONK2_U + 0.4 + k * 0.15, 1800 - 100 * k, 0.08, 0.05, "glock")
    ST.bed(mix, T + 10.0, T + 20, "happy", 0.3, 120); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.36, 120); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): S.kip_boing_sfx(mix, T + 1.6 + k * 0.7, 0.14, 1)
    mix.add(T + 5.6, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 6.6, B.word_yay(), 1.0, mouth="kip")
    mix.tone(T + 9.6, 880, 0.12, 0.15, "toy"); mix.gong(T + 9.6, 0.15)
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 104)
    mix.boing(T + 0.8, 0.4)
    for k in range(6): mix.add(T + 8.6 + k * 0.4, S.whistle_slide(400 + 60 * k, 520 + 60 * k, 0.1, 0.06))
    mix.pop(T + 11.6, 0.6); mix.chime(T + 11.8, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + SAND_U, "chase", 0.36); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(int((SAND_U - 2.6) / 0.22)): dig(mix, T + 2.6 + k * 0.22, 0.12)
    mix.add(T + SAND_U - 0.6, S.whistle_slide(300, 1300, 0.6, 0.12)); S.hit(mix, T + SAND_U, 0.8); mix.add(T + SAND_U, S.whoosh(0.8, 0.4))
    for k in range(10): mix.add(T + SAND_U + 0.05 + k * 0.08, S.whoosh(0.15, 0.08, seed=20 + k))
    ST.bed(mix, T + SAND_U + 0.6, T + 22, "party", 0.3, 120); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    S.kip_boing_sfx(mix, T + PULL_U - 0.5, 0.25, 2); mix.add(T + PULL_U, S.whistle_slide(300, 1200, 0.5, 0.15)); mix.pop(T + PULL_U + 0.1, 0.7)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + 18, "sneaky", 0.34, 110); S.banner_sfx(mix, T + 0.2, 0.5)
    for (st, n) in BEEPS: beep(mix, T + st, 0.12, n)
    for st in (3.6, 7.2): mix.pop(T + st + 0.3, 0.4); mix.chime(T + st + 0.3, (523.25, 659.25), 0.08)
    for k in range(12): beep(mix, T + 11.0 + k * 0.25, 0.1, 1)
    mix.add(T + 15.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    S.kip_boing_sfx(mix, T + 19.2, 0.2, 2)
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["kip"] * 2 + ["all"] * 6, chords=("C", "G", "Am", "F"))
    for k, ht in enumerate(HOP_T): mix.add(ht - 0.25, S.kip_boing(0.12)); mix.thud(ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    mix.chime(HOP_T[-1] + 0.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + 4.0, "party", 0.32, 120)
    for k in range(3): dig(mix, T + 0.0 + k * 0.25, 0.12)
    mix.thud(T + 0.5, 0.6); mix.tone(T + 0.5, 180, 0.3, 0.2, "wood"); mix.chime(T + 1.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
    mix.boing(T + 4.2, 0.5); ST.bed(mix, T + 4.4, T + 7.0, "sneaky", 0.36)
    mix.add(T + 5.6, S.whistle_slide(900, 300, 1.0, 0.12)); splashx(mix, T + 7.0, 0.8); ST.bed(mix, T + 7.0, T + 18, "chase", 0.4)
    S.kip_boing_sfx(mix, T + 13.4, 0.25, 2)
    for k in range(10): mix.thud(T + 15.0 + k * 0.3, 0.08)
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 48, "chase", 0.42)
    for k in range(int(48 / 0.3)): mix.thud(T + k * 0.3, 0.04)
    for k in range(int(48 / 0.55)): mix.add(T + k * 0.55, S.kip_boing(0.05))
    mix.add(T + MUD_U + PAPA_LAG, S.splat(0.4, seed=31)); mix.add(T + MUD_U + PAPA_LAG + 0.1, S.whistle_slide(900, 300, 0.5, 0.1))
    S.hit(mix, T + BRANCH_U + PAPA_LAG, 0.6); mix.thud(T + BRANCH_U + PAPA_LAG, 0.5)
    for k in range(5): quack(mix, T + DUCK_U + k * 0.5, 0.12)
    mix.boing(T + DUCK_U + PAPA_LAG + 0.6, 0.7)
    S.kip_boing_sfx(mix, T + 41.0, 0.3, 1); mix.add(T + 41.3, S.whistle_slide(400, 1400, 0.6, 0.12)); splashx(mix, T + 42.4, 1.0)
    mix.riser(T + 44.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    mix.add(T + HOP_U - 0.4, S.whistle_slide(200, 500, 0.4, 0.1)); S.kip_boing_sfx(mix, T + HOP_U, 0.35, 1); mix.add(T + HOP_U + 0.1, S.whistle_slide(400, 1600, 0.9, 0.14))
    mix.thud(T + GRAB_U, 0.5); mix.boing(T + GRAB_U, 0.6); mix.chime(T + GRAB_U + 0.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.12)
    ST.bed(mix, T + GRAB_U + 0.6, T + 22, "happy", 0.34, 120)
    mix.add(T + POUCH_U, S.whistle_slide(1200, 600, 0.4, 0.1)); mix.pop(T + POUCH_U + 0.4, 0.5)
    S.kip_boing_sfx(mix, T + BACK_U, 0.3, 2); mix.thud(T + BACK_U + 1.0, 0.4)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 18.4, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_chest(mix, T):
    ST.bed(mix, T, T + 14, "calm", 0.34, 100); mix.tone(T + 2.0, 300, 0.4, 0.15, "wood"); mix.add(T + 2.2, S.whistle_slide(600, 1600, 0.5, 0.08))
    mix.chime(T + 2.8, (1046.5, 1318.5, 1568.0, 2093.0), 0.16); mix.add(T + 3.4, B.word_wow(), 0.9, mouth="kid")
    for k in range(5): clink(mix, T + 8.8 + k * 0.6, 0.16)
@a
def A_picnic(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.34, 120)
    for k, st in enumerate(PICNIC_T): mix.pop(T + st, 0.4); mix.add(T + st - 0.2, S.whistle_slide(500, 1000, 0.25, 0.08))
    mix.add(T + 14.6, S.whistle_slide(700, 500, 0.12, 0.15)); mix.add(T + 14.8, S.whistle_slide(700, 480, 0.12, 0.15)); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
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
KBACK = 0
def cast(sc, papa=True, kid=True, frog=True, star=True, kip=None):
    t = sc.t; br = math.sin(t * 2.2)
    if kip is None: kip = sc.te >= TL["meet"] + 5.0
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 620 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if kip: sc.actor("kip", "kip", KX, FL, KPS, z=2, mirror=True, arm=30 + 10 * br, arm_l=-30, look=(-10, 4))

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
def kip_hop(u, period=0.6, amp=120):
    """big kangaroo hop: returns (lift, crouch)."""
    ph = (u / period) % 1.0
    if ph < 0.18: return 0.0, ph / 0.18 * 0.6
    if ph < 0.25: return 0.0, 0.6 * (1 - (ph - 0.18) / 0.07)
    q = (ph - 0.25) / 0.75; return amp * math.sin(math.pi * q), 0.0
V = {}
def v(f): V[f.__name__[2:]] = f; return f

def badge_ui(sc, n, label, col=ORANGE, ok=None):
    u = sc.u
    def f(img, d):
        ST.try_badge(d, n, u - 0.2, W - 150, 150, ok)
        if u < 3.2: B.big_text(d, (W / 2, 100), label, 100, col, pop(u - 0.3, 0.3) * (1 - clamp((u - 2.8) / 0.4)))
    sc.ui.append(f)
def heart(d, x, y, r, col=RED):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2), (x, y + r)], fill=col)
def pop_out(sc, kind, u0, u, K_, s=1.0, hold=None, to=None):
    """an item flies up out of Kip's pouch at u0 (and optionally lands at `to`)."""
    if u < u0: return
    px, py = S.kip_pouch(K_["x"], K_["feet"], K_["s"], K_.get("crouch", 0.0))
    q = u - u0
    side = 190 if K_.get("mirror") else -190
    hx, hy = px - side, py - 150
    if q < 0.5: x, y = arc((px, py), (hx, hy), q / 0.5, 200)
    elif to is None: x, y = hx, hy + 14 * math.sin((q - 0.5) * 3)
    else: x, y = arc((hx, hy), to, (q - 0.5) / 0.6, 160)
    if hold is not None and u > hold: return
    sc.over.append(lambda img, d: pouch_item(d, kind, x, y, s, 0.2 * math.sin(q * 3)))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 4.4:
        Kd.update(x=BX + 250 * ease(clamp((u - 0.4) / 1.4)), arm=150 if u > 2.0 else 40, look=(20, 40))
        sc.under.append(lambda img, d: bottle(d, 620, FL - 10, 1.0, 0.2 * math.sin(t * 2)) if u < 2.6 else None)
        if 2.6 <= u: hx, hy = hand(dict(Kd, arm=150)); sc.over.append(lambda img, d: bottle(d, hx + 20, hy - 30, 0.9, -0.6))
    else:
        Kd.update(x=550, arm=150, arm_l=-150 if u > 8.4 else -30, look=(20, -10), laugh=u > 8.6, feet=hop(u, 7, 40) if u > 8.6 else FL)
        P.update(x=820, arm=150, arm_l=-150, look=(-20, 10))
        hx, hy = (P["x"] - 20, 520)
        k = ease(clamp((u - 6.6) / 0.8))
        if u < 6.6: sc.over.append(lambda img, d: bottle(d, 1000, 520, 0.9, -0.4 + 0.1 * math.sin(u * 8)))
        sc.over.append(lambda img, d: tmap(d, 1130, 400, 480, 280, k) if u > 6.4 else None)
        if 6.6 < u < 8.0: sc.word("POP!", 1130, 210, 100, ORANGE, u - 6.6)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 300, "The Treasure Map!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, kip=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False)
    step = 0 if u < 3.6 else (1 if u < 4.6 else (2 if u < 6.0 else 4))
    sc.ui.append(lambda img, d: tmap(d, 1250, 330, 760, 420, 1.0, step if u > 0.4 else 99))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(0, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40)
    if u > 6.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1250, 620), "X = TREASURE!", 110, RED, pop(u - 6.0, 0.3)))
    if u > 8.4: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=True)

KHID = 1640
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, kip=False)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1 if u < 4.0 else 0)
    if 0.6 < u < 3.4: sc.A["kid"].update(arm=150, arm_l=-40)
    shake = 1.0 if u < 3.2 else 0.0
    if u < 3.4:
        # ears pop up behind the bouncing bush
        lift = abs(math.sin(u * 5.2)) * 120
        sc.back.append(lambda img, d: (S.kip(img, KHID, FL - lift, KPS, t, mirror=True, ears=0.0, look=(-10, -6)), None)[1] if u > 1.0 else None)
        sc.back.append(lambda img, d: bush(d, KHID, FL + 20, 1.3, shake))
        if 1.0 < u < 3.0: sc.word("BOING!", KHID, 250, 90, TEAL, (u - 1.0) % 0.6)
    else:
        q = u - 3.4
        if q < 0.9: kx, kf = arc((KHID, FL - 100), (KX - 120, FL), q / 0.9, 360)
        else: kx, kf = KX - 120, FL
        K_ = sc.actor("kip", "kip", kx, kf, KPS, z=2, mirror=True, arm=150 if 4.6 < u < 8 else 30, arm_l=-150 if 4.6 < u < 8 else -30,
                      look=(-14, 4), laugh=4.4 < u < 5.4 or u > 12.6, noshadow=q < 0.9)
        sc.back.append(lambda img, d: bush(d, KHID + 120, FL + 20, 1.3, 0))
        if q < 1.2: sc.word("BOING-BOING!", 1250, 200, 110, TEAL, q)
        if u > 9.6:
            K_.update(pouch=1.0 if u < 10.4 else 0.3, arm=60 + 100 * clamp((u - 10.4) / 0.4), look=(-10, 10))
            pop_out(sc, "glass", 10.0, u, K_, 1.0)
        if 6.4 < u < 9.4: sc.A["kid"].update(arm=170, arm_l=-170, feet=hop(u), laugh=u > 7.0)
    if 4.4 < u < 7.6: sc.ui.append(lambda img, d: ST.name_card(d, 960, 190, "KIP", "the Kangaroo!", u - 4.4, TEAL))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, base in (("kid", 0), ("papa", 1)):
        A_ = sc.A[nm]; A_.update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi + base)) * 26, tilt=6 * sw * (1 if nm == "kid" else -1))
    lift, cr = kip_hop(t, 2 * b, 90); sc.A["kip"].update(feet=FL - lift, crouch=cr, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, laugh=True)
    if li == 3:
        for nm in ("kid", "papa"): sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi)) * 70, arm=170, arm_l=-170)
    if li in (4, 5): sc.under.append(lambda img, d: xmark(d, XSPOT, 925, 1.3))
    if li in (6,):
        q = t - L["t0"]; sc.over.append(lambda img, d: [B.star(d, 300 + 260 * k + 30 * math.sin(q * 3 + k), 220 + 60 * math.sin(q * 2 + k), 18 + 8 * abs(math.sin(q * 5 + k)), YEL) for k in range(6)])
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    sc.A["star"].update(rot=ph * 0.8)
    if L is not None: sc.karaoke = L
    if sc.u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "SING ALONG!", sc.u + 0.5, RED, y=300))

HOP_C = (2.0, 3.4, 4.8, 6.2, 7.6)                  # Kip lands on stone 1..5
@v
def V_count(sc):
    u, t = sc.u, sc.t; sc.bg = "stream"; cast(sc); K_ = sc.A["kip"]
    sc.A["kid"].update(x=200); sc.A["papa"].update(x=440); sc.A["frog"].update(x=80); sc.A["star"].update(x=330)
    xs = [1420] + STONES + [650]
    for i, st in enumerate(HOP_C + (9.0,)):
        t0 = st - 1.1 if i > 0 else st - 1.2
        if t0 <= u < st: kx, kf = arc((xs[i], FL - 8), (xs[i + 1], FL - 8 if i < 5 else FL), (u - t0) / (st - t0), 200); K_.update(x=kx, feet=kf, noshadow=True); break
    else:
        n = sum(1 for st in HOP_C + (9.0,) if u >= st); K_.update(x=xs[min(n, 6)], feet=FL - 8 if 0 < n < 6 else FL, crouch=0.4 if n < 6 else 0.0)
    for k, st in enumerate(HOP_C):
        if st < u: sc.word(str(k + 1), STONES[k], 760, 90, RC[k], u - st) if u < st + 1.4 else None
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in HOP_C if u >= st)
        for k in range(5):
            c = RC[k] if k < n else (220, 220, 220); d.ellipse([W / 2 - 250 + k * 110, 80, W / 2 - 170 + k * 110, 160], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (W / 2 - 210 + k * 110, 120), str(k + 1), 50, (255, 255, 255), 1.0)
        if u > 10.2: B.big_text(d, (W / 2, 240), "5 stepping stones!", 100, ORANGE, pop(u - 10.2, 0.3))
    sc.ui.append(ui)
    if u > 10.4:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        K_.update(laugh=True, arm=160, arm_l=-160, x=650)

# ---------------- TRY 1: hop the stones like Kip -> SPLASH + fish ----------------
SPL1_U = 5.8
FISH_U = 7.4
@v
def V_try1(sc):
    u, t = sc.u, sc.t; sc.bg = "stream"; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]
    if not sc.hook: badge_ui(sc, 1, "HOP LIKE KIP!")
    sc.A["kid"].update(x=250); sc.A["frog"].update(x=110); sc.A["star"].update(x=420)
    K_.update(x=1450, look=(-20, 4))
    xs = [640, STONES[4], STONES[3], STONES[2]]
    sink = None
    if u < 2.0: P.update(x=640, crouch=0, arm=150, arm_l=-150, look=(20, 10), brows=1)
    elif u < 4.4:
        i = int((u - 2.0) / 1.2); q = ((u - 2.0) % 1.2) / 1.2
        x, f = arc((xs[i], FL - (8 if i > 0 else 0)), (xs[i + 1], FL - 8), q, 160); P.update(x=x, feet=f, arm=170, arm_l=-170, noshadow=True, mouth=0.6)
    elif u < SPL1_U:
        q = (u - 4.4) / (SPL1_U - 4.4); P.update(x=xs[2] + 60 * math.sin(u * 14) * (1 - q), feet=FL - 8 + 40 * q * q, arm=170 + 10 * math.sin(u * 20), arm_l=-170, rot=20 * math.sin(u * 12), brows=1, mouth=0.9, noshadow=True)
        sink = (3, 30 * q)
        if u > 4.8: sc.word("WOBBLE!", xs[2], 300, 90, ORANGE, u - 4.8)
    else:
        q = u - SPL1_U; sc.inwater = True; P.update(x=xs[2] + 50, feet=FL + 290, mouth=0.8 if q < 3 else None, brows=1, arm=170, arm_l=-170, noshadow=True)
        sink = (3, 30)
        if q < 1.6: sc.over.append(lambda img, d: splash_drops(d, xs[2] + 50, FL + 20, q, 16)); sc.word("SPLASH!", xs[2], 260, 140, BLUE, q)
        if q < 0.4: sc.shake = 12
    if P.get("mouth") is None: P.pop("mouth", None)
    sc.stone_sink = sink
    if u > FISH_U:
        q = u - FISH_U; hx, hy = papa_top(dict(P, rot=0))
        if q < 0.7: fx, fy = arc((xs[2] + 100, FL + 60), (hx, hy + 40), q / 0.7, 400); sc.over.append(lambda img, d: fish(d, fx, fy, 1.0, q * 8))
        else: sc.fishhat = True
        if 0.7 < q < 2.0: sc.word("FISH HAT!", hx + 220, hy - 60, 90, ORANGE, q - 0.7)
    if u > 9.0: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 12 else FL)
    if 12.6 < u < 15.0: K_.update(laugh=True, arm=150, arm_l=-150)
    if u > 16.0: P.update(feet=FL + 290 - 300 * ease(clamp((u - 16.0) / 1.4)), x=xs[2] + 50 - 490 * ease(clamp((u - 16.0) / 1.4)))
    if u > 18.6: P.update(feet=FL, x=560, brows=2)
    if u > 16.0 and u < 18.6: sc.over.append(lambda img, d: splash_drops(d, P["x"], FL, (u - 16.0) * 0.5, 6, spread=200))

# ---------------- TRY 2: rope swing -> BONK into the tree, leaf hair ----------------
PIV = (1010, 150); ROPE = 300
BONK2_U = 8.2
@v
def V_try2(sc):
    u, t = sc.u, sc.t; sc.bg = "stream"; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]
    if not sc.hook: badge_ui(sc, 2, "ROPE SWING!")
    sc.A["kid"].update(x=250); sc.A["frog"].update(x=110); sc.A["star"].update(x=420); K_.update(x=1760)
    sc.fishhat = u < 1.2
    if u < 2.4:
        ang = -0.62; P.update(x=600, arm=170, arm_l=-170, look=(20, -20))
    elif u < BONK2_U:
        q = u - 2.4; amp = 0.62 + 0.25 * q / 5.8; ang = -amp * math.cos(q * math.pi / 1.6)
    elif u < BONK2_U + 0.2: ang = 0.95
    else: ang = None
    sc.under.append(lambda img, d: tree_branch(d))
    if ang is not None:
        sx_, sy_ = PIV[0] + ROPE * math.sin(ang), PIV[1] + ROPE * math.cos(ang)
        sc.under.append(lambda img, d: (d.line([PIV, (sx_, sy_)], fill=OUTL, width=12), d.line([PIV, (sx_, sy_)], fill=(200, 160, 100), width=6)))
        if u >= 2.4: P.update(x=sx_, feet=sy_ + TOPOFF, arm=175, arm_l=-175, mouth=0.7, laugh=False, rot=-math.degrees(ang) * 0.6, noshadow=True)
        else: P.update(arm=170, arm_l=-170)
        if 3.0 < u < 4.6: sc.word("WHEEE!", 1010, 640, 100, PURP, u - 3.0)
    else:
        q = u - BONK2_U
        if q < 1.4: P.update(x=1480, feet=FL - 120 + 120 * ease(clamp(q / 0.8)), rot=-14, arm=170, arm_l=-170, brows=1, mouth=0.9, noshadow=True)
        else: P.update(x=1460, feet=FL, rot=0, brows=1, arm=30, look=(0, -30))
        sc.under.append(lambda img, d: (d.line([PIV, (PIV[0] + ROPE * math.sin(0.3 * math.sin(q * 4) * math.exp(-q)), PIV[1] + ROPE)], fill=OUTL, width=12)))
        if q < 1.0: sc.word("BONK!", 1600, 260, 150, RED, q); sc.shake = 14 * max(0, 1 - q / 0.5)
        if q < 3.0:
            sc.over.append(lambda img, d: [leaf(d, 1400 + 90 * math.sin(k * 2.3) * 3, 260 + (FL - 300) * clamp(q / (1.5 + 0.15 * k)), 1.2, q * 3 + k) for k in range(10)])
        if q > 1.2: sc.leafhair = True
        if 1.2 < q < 3.2: hx, hy = papa_top(P); sc.over.append(lambda img, d: ST.dizzy(d, hx, hy - 40, t, 120, 4))
    if P.get("mouth") is None: P.pop("mouth", None)
    if u > 12.6:
        sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 15 else FL)
        K_.update(laugh=True, arm=150, arm_l=-150)
    if u > 16.0: P.update(arm=150, arm_l=-150, laugh=u > 17.4)

def tree_branch(d):
    pass
TOPOFF = FL - B.head_y(PS, FL) + 230 * PS - 20
def tree_branch(d):
    d.line([(1520, 380), (960, 130)], fill=OUTL, width=44); d.line([(1520, 380), (960, 130)], fill=(140, 90, 50), width=32)
    for k in range(5): leaf(d, 1450 - 120 * k, 330 - 55 * k - 26, 1.5, 0.5 + 0.3 * k)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 150), "HOP! HOP!", 130, TEAL, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.rainbow_text(d, W / 2, 150, "HOORAY!", 140, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.big_text(d, (W / 2, 150), "FREEZE!", 140, BLUE, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 4.4:
        lift, cr = kip_hop(u - 1.4, 0.7, 130); sc.A["kip"].update(feet=FL - lift, crouch=cr, arm=140, arm_l=-140, laugh=True)
        for k, nm in enumerate(("kid", "papa")): sc.A[nm].update(feet=FL - abs(math.sin((u - 1.4) * math.pi / 0.7 + k)) * 60, arm=150, arm_l=-150)
        sc.A["frog"].update(feet=FL + 5 - abs(math.sin((u - 1.4) * math.pi / 0.7)) * 100)
    if 5.4 < u < 8.4:
        for nm in ("kid", "papa", "kip"): sc.A[nm].update(arm=175, arm_l=-175, laugh=True)
    if 9.6 < u < 13.4:
        fz = 9.6
        for nm, (a1, a2) in (("kid", (170, -40)), ("papa", (60, -160)), ("kip", (150, -150))): sc.A[nm].update(arm=a1, arm_l=a2, blink=False, mouth=0.0, look=(0, 0))
        sc.A["papa"].update(feet=FL, tilt=12); sc.A["kip"].update(feet=FL - 60, crouch=0.0)
        if 12.0 < u: sc.A["papa"].update(tilt=12 + 30 * clamp((u - 12.0) / 0.8), brows=1)
        if 12.6 < u: sc.word("WOBBLE!", 760, 300, 90, ORANGE, u - 12.6)

# ---------------- Froggy hides in Kip's pouch ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); K_ = sc.A["kip"]; F = sc.A["frog"]; K_.update(x=1450)
    px, py = S.kip_pouch(1450, FL, KPS)
    if u < 0.8: pass
    elif u < 1.6: fx, fy = arc((FX, FL + 5), (px, py + 30), (u - 0.8) / 0.8, 420); F.update(x=fx, feet=fy, z=5, noshadow=True)
    else: F.update(nodraw=True, x=px, feet=py)
    if 1.6 < u < 11.6: sc.pouchwiggle = 0.0 if u < 8.4 else 1.0
    if 1.6 < u < 2.2: sc.word("PLOP!", px, py - 200, 80, GREEN, u - 1.6)
    if 4.0 < u < 8.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=PX - 60 * math.sin((u - 4.0) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 5.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 5.0, 0.3)))
    if 8.4 < u < 11.6:
        K_.update(pouch=0.3 + 0.3 * abs(math.sin(u * 12)), look=(0, 30), brows=1, tilt=4 * math.sin(u * 14))
        sc.ui.append(lambda img, d: S.ring(d, px, py, 90 + 8 * math.sin(u * 8), YEL, 10))
    if u > 11.6:
        q = u - 11.6; K_.update(pouch=1.0, laugh=u > 12.6)
        F.update(nodraw=False, x=px, feet=py + 70 - 45 * ease(clamp(q / 0.3)), z=5, noshadow=True, s=FS * 0.75)
        if q < 1.2: sc.word("PEEK-A-BOO!", px, py - 300, 90, GREEN, q)
        if u > 14.0: sc.A["kid"].update(laugh=True, feet=hop(u, 6, 30), arm=170, arm_l=-170)
    if 1.6 <= u < 11.6:
        def pw(img, d):
            if u > 8.4:
                for k in range(3): d.arc([px - 60 - 20 * k, py - 50 - 16 * k, px + 60 + 20 * k, py + 30 + 10 * k], 200 + 20 * math.sin(u * 9), 340 + 20 * math.sin(u * 9), fill=(255, 255, 255), width=4)
        sc.over.append(pw)

# ---------------- TRY 3: dig super fast -> SAND PAPA ----------------
PULL_U = 15.0
DIGX = 760
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]
    if not sc.hook: badge_ui(sc, 3, "DIG, DIG!")
    P.update(x=DIGX + 40)
    pile = 0.0
    if u < 2.4:
        P.update(arm=150, arm_l=-40, look=(10, 30)); sc.over.append(lambda img, d: shovel(d, P["x"] + 70, FL - 120, 0.2, 1.0))
    elif u < SAND_U:
        ph = (u - 2.4) * 9; P.update(arm=110 + 60 * math.sin(ph), arm_l=-110 - 60 * math.sin(ph), feet=FL + 40 * clamp((u - 2.4) / 4.0), brows=1, mouth=0.8, tilt=6 * math.sin(ph))
        sc.over.append(lambda img, d: shovel(d, P["x"] + 60, FL - 80 + 40 * math.sin(ph), 0.6 + 0.8 * math.sin(ph), 1.0))
        pile = 180 * clamp((u - 2.4) / (SAND_U - 2.4))
        sc.over.append(lambda img, d: [sand_ball(d, P["x"] + 60 + (300 + 40 * k) * ((ph / 6.28 + k * 0.2) % 1.0), FL - 100 - 300 * math.sin(math.pi * ((ph / 6.28 + k * 0.2) % 1.0)), 18) for k in range(5)])
        sc.shake = 2 * clamp(u - 4.0)
        sc.under.append(lambda img, d: hole(d, DIGX, FL, 200 + 60 * clamp((u - 2.4) / 4.0)))
        if 5.2 < u < 6.4: sc.word("FASTER!", 1200, 250, 100, ORANGE, u - 5.2)
    else:
        q = u - SAND_U; sc.sandpapa = u < PULL_U + 0.2
        sc.under.append(lambda img, d: hole(d, DIGX, FL, 260))
        pile = 180 * (1 - ease(clamp(q / 0.5)))
        if q < 0.8 and not sc.hook: sc.word("FWOOSH!", 1150, 220, 140, ORANGE, q)
        if q < 0.6: sc.shake = 16 * (1 - q / 0.6); sc.over.append(lambda img, d: [sand_ball(d, DIGX + 300 - 330 * q / 0.6 + 40 * math.sin(k), FL - 500 * math.sin(math.pi * min(1, q / 0.6 + k * 0.05)), 26) for k in range(8)])
        if u < PULL_U:
            P.update(feet=FL + 120, arm=170, arm_l=-170, brows=1, mouth=0.6 if q < 2.5 else None, look=(0, -10), laugh=u > 17.0)
        if u > 9.6: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30) if u < 13.0 else FL)
        if 12.4 < u < PULL_U + 1.2:
            kx = 1640 - 640 * ease(clamp((u - 12.4) / 1.2)); lift, cr = kip_hop(u, 0.5, 80) if u < 13.6 else (0.0, 0.0)
            K_.update(x=kx, feet=FL - lift, crouch=cr, arm=150 if u > 13.6 else 30, arm_l=-30, look=(-30, 10))
            if u > 13.6: K_.update(arm=100, arm_l=-100, crouch=0.6 * clamp((u - 13.6) / 0.8) if u < PULL_U else 0.0, brows=1)
        if u >= PULL_U:
            qq = u - PULL_U
            if qq < 0.8: x, f = arc((DIGX + 40, FL + 120), (DIGX - 120, FL), qq / 0.8, 380); P.update(x=x, feet=f, rot=-200 * qq / 0.8 if qq < 0.8 else 0, arm=170, arm_l=-170, mouth=0.9, noshadow=True)
            else: P.update(x=DIGX - 120, feet=FL, rot=0, brows=1, mouth=None)
            if qq < 1.0: sc.word("POP!", DIGX, 300, 120, TEAL, qq)
            if qq > 0.8: sc.sandy = True
            K_.update(x=1000, laugh=qq > 1.0)
        if P.get("mouth") is None: P.pop("mouth", None)
    sc.pile = pile

def sand_ball(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=SAND, outline=SAND2, width=3)

def sand_papa(d, P, t):
    """Papa buried in a sand mountain up to the chin + a little sandcastle on his head."""
    x, f = P["x"], P["feet"]; hy = B.head_y(P["s"], f)
    d.chord([x - 330, hy + 40, x + 330, f + 260], 180, 360, fill=SAND, outline=OUTL, width=6)
    for k in range(9): d.ellipse([x - 260 + 60 * k - 6, hy + 220 + 50 * math.sin(k * 1.7) - 6, x - 260 + 60 * k + 6, hy + 220 + 50 * math.sin(k * 1.7) + 6], fill=SAND2)
    tx, ty = papa_top(P)
    d.rectangle([tx - 50, ty + 10, tx + 50, ty + 60], fill=SAND, outline=OUTL, width=4)
    for k in range(3): d.rectangle([tx - 50 + k * 40, ty - 6, tx - 30 + k * 40, ty + 12], fill=SAND, outline=OUTL, width=3)
    d.line([(tx, ty - 6), (tx, ty - 60)], fill=OUTL, width=4); d.polygon([(tx, ty - 60), (tx + 36, ty - 48), (tx, ty - 36)], fill=RED, outline=OUTL)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.sandy = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: the metal detector ----------------
BEEPS = [(2.4, 2), (3.2, 2), (5.6, 2), (6.6, 2)]
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]
    if not sc.hook: badge_ui(sc, 4, "METAL FINDER!")
    sc.sandy = u < 2.0
    walk = 600 + 500 * ease(clamp((u - 1.0) / 6.0))
    P.update(x=walk if u < 11.0 else 1100, arm=120, arm_l=-60, look=(20, 40))
    hx, hy = hand(P)
    ang = 0.6 + 0.25 * math.sin(u * 3) if u < 11.0 else -0.2 + 1.4 * math.sin((u - 11.0) * 2.4)
    bp = 0.0
    for (st, n) in BEEPS:
        if st < u < st + 0.5: bp = 1.0
    if 11.0 < u < 14.0: bp = abs(math.sin(u * 12))
    def det(img, d): detector(d, hx, hy, -ang, 0.9, bp)
    sc.over.append(det)
    if 3.6 < u < 7.2: pop_up(sc, "spoon", 3.6, u, (walk + 250, FL - 20), (walk + 330, 600))
    if 7.2 < u < 11.0: pop_up(sc, "can", 7.2, u, (walk + 250, FL - 20), (walk + 330, 600))
    if 11.0 < u < 16.0:
        P.update(mirror=(int((u - 11.0) / 0.4) % 2 == 0), feet=hop(u, 8, 20), brows=1, mouth=0.7)
        if u > 13.6:
            P.update(mirror=True, feet=FL); bx, by = P["x"], P["feet"] - 330
            sc.over.append(lambda img, d: S.ring(d, bx, by, 60 + 6 * math.sin(u * 8), YEL, 8))
            if u < 15.0: sc.word("BEEP! BEEP!", bx + 200, by - 200, 90, RED, u - 13.6)
    if P.get("mouth") is None: P.pop("mouth", None)
    if u > 15.0: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160); K_.update(laugh=True)

def pop_up(sc, kind, u0, u, p0, p1):
    q = u - u0
    x, y = arc(p0, p1, q / 0.6, 80) if q < 0.6 else (p1[0] + 10 * math.sin(q * 3), p1[1])
    sc.over.append(lambda img, d: pouch_item(d, kind, x, y, 1.3, 0.3 * math.sin(q * 4)))
    if q < 1.0: sc.word(kind.upper() + "?!", p1[0] + 40, p1[1] - 140, 80, PURP, q)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760)
    sc.A["kip"].update(look=(-10, 20), ears=0.8, brows=2)
    sc.A["kid"].update(brows=2, look=(20, 10), x=420, arm=120, arm_l=-30)
    sc.under.append(lambda img, d: (hole(d, 760 + 200, FL, 160), hole(d, 1250, FL, 140), hole(d, 480, FL, 120)))

# ---------------- lesson: read the map ----------------
STEPS = [("READ THE MAP", 1.0, 3.4), ("START AT THE TREE", 3.6, 7.0), ("10 BIG HOPS", 7.4, 11.0)]
@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]
    K_.update(x=1500, arm=150, arm_l=-40, look=(-20, -10))
    def steps(img, d):
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 300 + k * 92; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 40, 30 + 600 * kk, y + 40], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (80, y), str(k + 1), 58, ORANGE, kk); B.big_text(d, (325, y), lab, 52, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(568, y), (585, y + 18 * c), (613, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if u < 3.4: sc.over.append(lambda img, d: tmap(d, 1110, 250, 420, 240, 1.0, 4))
    if 3.6 < u < 7.4: sc.over.append(lambda img, d: S.ring(d, 1300, 600, 260 + 10 * math.sin(u * 6), YEL, 10))
    if 7.4 < u < 11.0:
        sc.over.append(lambda img, d: [d.ellipse([1300 - 60 * k - 16, FL + 10, 1300 - 60 * k + 16, FL + 30], fill=(150, 110, 70)) for k in range(int((u - 7.4) * 3) % 11)])
    if 11.4 < u < 15.0: sc.A["kid"].update(arm=150, arm_l=-150, laugh=True)
    if u > 18.6:
        lift, cr = kip_hop(u - 18.6, 0.6, 90); K_.update(feet=FL - lift, crouch=cr, arm=160, arm_l=-160, laugh=True)

HOP_T = []
for li, offs in ((0, (0.0, 1.0)), (2, (0.0, 1.0)), (3, (0.0, 0.5, 1.0)), (4, (0.0, 1.0)), (5, (0.0,))):
    for o in offs: HOP_T.append(L2[li]["t0"] + o * 60 / BPM2)
HOP_T.sort()
HOPX0, HOPDX = 1340, -36        # ten hops from the oak towards the X (Papa + Kip side by side)
@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]; b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L2, t)
    n = sum(1 for x in HOP_T if t >= x)
    def posx(k): return HOPX0 + HOPDX * k * 0 - 30 * k
    for nm, off in (("papa", -200), ("kip", 160)):
        A_ = sc.A[nm]; x0 = HOPX0 + off - 30 * n
        for i, ht in enumerate(HOP_T):
            if ht - 0.45 < t < ht:
                q = (t - ht + 0.45) / 0.45; x0 = HOPX0 + off - 30 * i - 30 * q; A_.update(feet=FL - 90 * math.sin(math.pi * q), noshadow=True)
        A_.update(x=x0, arm=150, arm_l=-150, laugh=n >= 10)
    sc.A["kid"].update(arm=120 + 30 * sw, arm_l=-120 - 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 26)
    def ui(img, d):
        for k in range(10):
            c = RC[k % 6] if k < n else (225, 225, 225); x = W / 2 - 450 + k * 100
            d.ellipse([x - 38, 90, x + 38, 166], fill=c, outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 128), str(k + 1), 44, (255, 255, 255), 1.0)
    sc.ui.append(ui)
    for i, ht in enumerate(HOP_T):
        if ht < t < ht + 1.0: sc.word(str(i + 1), P["x"] + 120, 360, 90, RC[i % 6], t - ht)
    if n >= 10:
        sc.under.append(lambda img, d: xmark(d, XSPOT, 925, 1.4)); sc.over.append(lambda img, d: S.ring(d, XSPOT, 920, 120 + 10 * math.sin(t * 6), YEL, 8))
        sc.kidjoy = True; sc.A["kid"].update(laugh=True, arm=165, arm_l=-165)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    if L is not None: sc.karaoke = L
    if u < 2.5: sc.ui.append(lambda img, d: S.banner(d, W, "COUNT THE HOPS!", u + 0.5, ORANGE, y=380))

# ---------------- twist: the chest floats away with Froggy ----------------
def twist_chest(u):
    """chest position (x, base, rot, scale) in the twist (park side view: it slides right, off the bank)."""
    if u < 4.4: return XSPOT, FL + 10 - 80 * ease(clamp((u - 0.2) / 0.6)) + 80 * ease(clamp((u - 1.0) / 0.4)), 0.0, 0.8
    if u < 5.4: return XSPOT, FL + 10, 0.0, 0.8
    q = u - 5.4; return XSPOT + 200 * q + 120 * q * q, FL + 10, 0.1 * math.sin(q * 8), 0.8
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; K_ = sc.A["kip"]; Kd = sc.A["kid"]; F = sc.A["frog"]
    cx, cb, rot, cs = twist_chest(u)
    if u < 1.6:
        P.update(x=XSPOT - 200, arm=150, arm_l=-150)
        sc.over.append(lambda img, d: shovel(d, XSPOT - 80, FL - 60 + 30 * math.sin(u * 10), 0.6, 1.0))
    else: P.update(x=XSPOT - 260, arm=170 if u < 4.0 else 30, arm_l=-170 if u < 4.0 else -30, laugh=1.6 < u < 3.6)
    if u < 0.5: sc.under.append(lambda img, d: hole(d, XSPOT, FL, 260))
    if u > 0.2: sc.under.append(lambda img, d: chest(d, cx, cb, cs, 0.0, glow=(t if 1.6 < u < 4.4 else 0.0), rot=rot))
    if 0.5 < u < 1.5: sc.word("CLUNK!", XSPOT, 400, 120, ORANGE, u - 0.5)
    if 1.6 < u < 4.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); K_.update(laugh=True, arm=160, arm_l=-160)
    if 4.0 < u < 4.8:
        fx, fy = arc((FX, FL + 5), (XSPOT, FL + 10 - 150 * cs - 0), (u - 4.0) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
        if u > 4.4: sc.word("MINE!", XSPOT, 300, 100, GREEN, u - 4.4)
    elif u >= 4.8: F.update(x=cx, feet=cb - 150 * cs - 20 * 0, z=6, noshadow=True, rot=math.degrees(rot))
    if 5.6 < u < 9.0: sc.word("SLIDE!", min(cx, 1700), 300, 100, BLUE, u - 5.6)
    if cx > W + 200: F.update(nodraw=True)
    if 6.0 < u < 13.0: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, laugh=False, feet=FL)
    if 7.0 < u < 8.4: sc.ui.append(lambda img, d: S.banner(d, W, "SPLOOSH! It floats!", u - 7.0 + 0.3, BLUE, y=300))
    if u > 12.6: K_.update(look=(20, 0))
    if 13.4 < u:
        kx = KX + (2500 - KX) * ease(clamp((u - 15.4) / 2.2)); lift, cr = kip_hop(u, 0.55, 100) if u > 15.4 else (0.0, 0.3)
        K_.update(x=kx, feet=FL - lift, crouch=cr, arm=60, arm_l=-60, mirror=False)
        if u < 14.2: kx2, ky2 = arc((BX, FL), (kx - 70, FL - 230), (u - 13.4) / 0.8, 260); Kd.update(x=kx2, feet=ky2, z=1, arm=150, arm_l=-150, noshadow=True)
        else: kid_on_back(sc, kx, FL - lift, t)
        if 13.4 < u < 14.4: sc.word("BOING!", BX + 300, 300, 90, GREEN, u - 13.4)
    if u > 15.0: P.update(x=XSPOT - 260 + 1600 * ease(clamp((u - 15.0) / 2.0)), feet=hop(u, 9, 20), arm=170, arm_l=-170)
    if u > 15.0: sc.A["star"].update(x=620 + 1700 * ease(clamp((u - 15.4) / 2.0)))

# ---------------- chase along the river ----------------
WX = 1330
PXC = 860
MUD_U, BRANCH_U, DUCK_U = 9.0, 21.0, 30.0
PAPA_LAG = (WX - PXC) / SPEED
def wx_of(u_event): return WX + SPEED * u_event
def chase_chest(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.5))
    return x, RIVER_Y + 40 + 6 * math.sin(u * 3), 0.08 * math.sin(u * 2.2)
def kip_runner(sc, x, u, t, **kw):
    lift, cr = kip_hop(u, 0.55, 110)
    k = dict(z=2, mirror=False, arm=60, arm_l=-60, look=(20, -6), crouch=cr); k.update(kw)
    K_ = sc.actor("kip", "kip", x, FL - lift, KPS, noshadow=lift > 30, **k)
    kid_on_back(sc, x, FL - lift, t)
    return K_
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=150 + 25 * math.sin(u * 9), arm_l=-150 + 25 * math.sin(u * 9), brows=1, look=(30, -6), tilt=5 * math.sin(u * 9)); p.update(kw)
    return sc.actor("papa", "papa", PXC, hop(u, 9, 22), PS, **p)
def chest_rider(sc, x, y, rot, t, star=True):
    sc.back.append(lambda img, d: chest(d, x, y, 0.62, 0.0, rot=rot))
    sc.actor("frog", "frog", x, y - 0.62 * 150 - 4, FS * 0.9, z=0, noshadow=True, rot=math.degrees(rot))
def duck_family(d, x, base, t):
    for k in range(5):
        s = 1.0 if k == 0 else 0.6; dx = x - k * 110 - (40 if k else 0)
        pouch_item(d, "duck", dx, base - 20 - abs(math.sin(t * 8 + k)) * 10, s, 0)
def mud(d, x, base):
    d.ellipse([x - 160, base - 20, x + 160, base + 30], fill=(120, 80, 45), outline=OUTL, width=4)
    for k in range(4): d.ellipse([x - 100 + k * 60 - 12, base - 8, x - 100 + k * 60 + 12, base + 6], fill=(150, 105, 60))
def branch(d, x, y):
    d.line([(x + 400, y - 140), (x - 120, y + 20)], fill=OUTL, width=40); d.line([(x + 400, y - 140), (x - 120, y + 20)], fill=(140, 90, 50), width=30)
    for k in range(5): leaf(d, x - 80 + k * 90, y - 10 - k * 30, 1.4, 0.4 * k)

@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    x, y, rot = chase_chest(u); chest_rider(sc, x, y, rot, t)
    P = papa_runner(sc, u, mouth=0.9 if u < 4 else None)
    if P.get("mouth") is None: P.pop("mouth", None)
    # mud
    xm = PXC + SPEED * (MUD_U + PAPA_LAG) - sc.scroll
    if -400 < xm < W + 400: sc.back.append(lambda img, d: mud(d, xm, FL + 20))
    mu = MUD_U + PAPA_LAG
    if mu < u < mu + 1.6:
        q = (u - mu) / 1.6; P.update(x=PXC + 200 * math.sin(math.pi * q), rot=-60 * math.sin(math.pi * q), feet=FL - 30 * math.sin(math.pi * q), mouth=0.9, arm=170, arm_l=-170)
        sc.word("SPLAT!", PXC + 100, 240, 120, (120, 80, 45), u - mu)
    if u > mu + 1.0: sc.muddy = True
    # branch
    bu = BRANCH_U + PAPA_LAG; xb = PXC + SPEED * bu - sc.scroll
    if -600 < xb < W + 600: sc.mid.append(lambda img, d: branch(d, xb, 470))
    if bu < u < bu + 1.4:
        q = (u - bu) / 1.4; P.update(rot=-50 * math.sin(math.pi * q), mouth=0.9, brows=1)
        if q < 0.6: sc.word("BONK!", PXC + 60, 230, 130, RED, u - bu); sc.shake = 10 * (1 - q / 0.6)
    if u > bu + 0.6: sc.leafhair = True
    # ducks
    du = DUCK_U + PAPA_LAG; xd = PXC + 300 + SPEED * du - sc.scroll - SPEED * 0
    xdd = PXC + 260 + SPEED * (du - 0) - sc.scroll + 120 * max(0.0, u - (du - 3))
    if -600 < xdd < W + 600: sc.back.append(lambda img, d: duck_family(d, xdd, FL + 30, t))
    if du + 0.2 < u < du + 1.4:
        q = (u - du - 0.2) / 1.2; P.update(feet=FL - 320 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True)
        sc.word("HOP!", PXC, 200, 120, TEAL, u - du - 0.2)
    # Kip tries a big hop to the chest - and misses
    kx = 420; kkw = {}
    if 40.8 < u < 44.0:
        q = u - 40.8
        if q < 1.6:
            hx, hy = arc((420, FL), (WX - 120, RIVER_Y + 60), q / 1.6, 260); kx = hx
            if q > 1.3: sc.water_hide = (WX - 400, WX + 160)
            sc.actor("kip", "kip", hx, hy, KPS, z=0, mirror=False, arm=170, arm_l=-170, look=(30, 20), noshadow=True)
            kid_on_back(sc, hx, hy, t)
        else:
            q2 = q - 1.6
            if q2 < 0.9: sc.water_hide = (WX - 400, WX + 160)
            sc.actor("kip", "kip", WX - 120, RIVER_Y + 300 - 260 * ease(clamp((q2 - 0.6) / 0.6)) if q2 > 0.6 else RIVER_Y + 300, KPS, z=0, mirror=False, brows=1, mouth=0.8, arm=170, arm_l=-170, noshadow=True)
            if q2 > 0.6: kx2 = WX - 120 - (WX - 120 - 420) * ease(clamp((q2 - 0.6) / 0.8)); sc.A["kip"].update(x=kx2, feet=FL if q2 > 1.4 else sc.A["kip"]["feet"])
            kid_on_back(sc, sc.A["kip"]["x"], sc.A["kip"]["feet"], t)
            if q2 < 1.2: sc.over.append(lambda img, d: splash_drops(d, WX - 120, RIVER_Y + 40, q2, 16)); sc.word("SPLASH!", WX - 120, 300, 130, BLUE, q2)
    else:
        if u > 44.0: kx += 200 * clamp((u - 44) / 3)
        kip_runner(sc, kx, u, t)
    sc.actor("star", "star", 900 + 30 * math.sin(u * 2), 170 + 30 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 600, 1, 3, 120))
    if u < 3.0: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT CHEST!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    x, y, rot = chase_chest(u + 2.0); chest_rider(sc, min(x, WX + 300), y, rot, t)
    papa_runner(sc, u); sc.muddy = True; sc.leafhair = True; kip_runner(sc, 420, u, t)
    sc.veil = 0.55; sc.bubbles = False
    sc_img = []
    def icon(d, i, cx, cy, s):
        if i == 0: B.put(sc_img[0], "papa", 0.3 * s, cx, cy + 120 * s, arm=165, arm_l=-165)
        elif i == 1: S.kip(sc_img[0], cx, cy + 140 * s, 0.24 * s, t, crouch=0.6, arm=160, arm_l=-160, laugh=True)
        else: B.star(ImageDraw.Draw(sc_img[0]), cx, cy, 90 * s, YEL)
    def q(img, d):
        sc_img.clear(); sc_img.append(img)
        B.big_text(d, (W / 2, 120), "Who can catch the chest?", 96, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Papa"), ("B", "Kip's super hop"), ("C", "Little Star")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "Let's see!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Kip's SUPER HOP ----------------
HOP_U, GRAB_U, POUCH_U, BACK_U = 2.4, 3.6, 8.6, 11.0
RIVR = (1180, RIVER_Y + 50)          # the rock in the river (screen)
def make_river_bg():
    img = make_tile("rocks", 3).copy(); d = ImageDraw.Draw(img)
    return img
RIVBG = make_river_bg()
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "river"
    sc.back.append(lambda img, d: rock(d, RIVR[0], RIVR[1] + 30, 0.55))
    # the chest floats in from the right towards the rock
    if u < GRAB_U: cx = 2100 - (2100 - (RIVR[0] + 160)) * ease(clamp(u / GRAB_U)); cy = RIVER_Y + 40 + 6 * math.sin(u * 3)
    elif u < BACK_U: cx, cy = RIVR[0] + 160, RIVER_Y + 40 + 4 * math.sin(u * 3)
    else:
        q = (u - BACK_U) / 1.0; cx, cy = arc((RIVR[0] + 160, RIVER_Y + 40), (1000, FL + 10), q, 300)
    if u < BACK_U + 1.0: sc.back.append(lambda img, d: chest(d, cx, cy, 0.62, 0.0, rot=0.06 * math.sin(u * 2)))
    else: sc.under.append(lambda img, d: chest(d, 1000, FL + 10, 0.8))
    F = None
    if u < POUCH_U: F = sc.actor("frog", "frog", cx, cy - 0.62 * 150 - 4, FS * 0.9, z=0, noshadow=True, brows=1 if u > GRAB_U else 0)
    # Kip
    if u < HOP_U: K_ = sc.actor("kip", "kip", 760, FL, KPS, z=2, mirror=False, crouch=clamp((u - 1.2) / 1.0), arm=60, arm_l=-60, look=(30, -10), brows=1)
    elif u < GRAB_U:
        q = (u - HOP_U) / (GRAB_U - HOP_U); kx, kf = arc((760, FL), (RIVR[0], RIVR[1] - 70), q, 420)
        K_ = sc.actor("kip", "kip", kx, kf, KPS, z=2, mirror=False, arm=170, arm_l=-170, look=(30, 20), noshadow=True)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, kx - 200, kf - 300, 1, 2, 80))
    elif u < BACK_U:
        K_ = sc.actor("kip", "kip", RIVR[0], RIVR[1] - 70, KPS, z=2, mirror=False, arm=100, arm_l=-40, look=(20, 20), noshadow=True,
                      laugh=GRAB_U + 2.4 < u < POUCH_U, pouch=1.0 if POUCH_U - 0.2 < u < POUCH_U + 0.8 else 0.2, crouch=0.5 if u > BACK_U - 0.8 else 0.0)
    else:
        q = (u - BACK_U) / 1.0
        if q < 1.0: kx, kf = arc((RIVR[0], RIVR[1] - 70), (1240, FL), q, 380); K_ = sc.actor("kip", "kip", kx, kf, KPS, z=2, mirror=True, arm=170, arm_l=-170, noshadow=True)
        else: K_ = sc.actor("kip", "kip", 1240, FL - kip_hop(u, 0.6, 60)[0] if 12.4 < u < 15.0 else FL, KPS, z=2, mirror=True, arm=160, arm_l=-160, laugh=True)
    if GRAB_U - 0.1 < u < GRAB_U + 1.2: sc.word("SUPER HOP!", 900, 200, 120, TEAL, u - HOP_U)
    if GRAB_U < u < GRAB_U + 1.0: sc.word("GOT IT!", RIVR[0] + 200, 380, 100, GREEN, u - GRAB_U)
    # Froggy jumps into the pouch
    if POUCH_U <= u:
        px, py = S.kip_pouch(K_["x"], K_["feet"], K_["s"], K_.get("crouch", 0.0), K_.get("mirror", False))
        if u < POUCH_U + 0.6: fx, fy = arc((cx, cy - 100), (px, py + 10), (u - POUCH_U) / 0.6, 200); sc.actor("frog", "frog", fx, fy, FS * 0.9, z=5, noshadow=True)
        else: sc.actor("frog", "frog", px, py + 20, FS * 0.7, z=5, noshadow=True)
        if POUCH_U + 0.5 < u < POUCH_U + 1.6: sc.word("POUCH RIDE!", px + 60, py - 260, 90, GREEN, u - POUCH_U - 0.5)
    # Papa + Barsy on the bank
    P = sc.actor("papa", "papa", 440, hop(u, 6, 30) if 12.4 < u < 15 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170 if u > GRAB_U else -40, brows=1 if u < GRAB_U + 0.5 else 0,
                 laugh=u > 12.0, look=(30, -30))
    sc.muddy = True; sc.leafhair = True
    sc.actor("kid", "kid", 140, hop(u, 7, 40) if 12.0 < u < 15.0 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170 if u > GRAB_U else -40, laugh=u > 12.0, look=(30, -20))
    sc.actor("star", "star", 700 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 16.0: sc.over.append(lambda img, d: [heart(d, 1100 + 90 * k, 200 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 2.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, KIP, GO!", u + 0.4, TEAL, y=300))

@v
def V_chest(sc):
    u, t = sc.u, sc.t; cast(sc); sc.muddy = u < 2.0; sc.leafhair = u < 2.0
    lid = ease(clamp((u - 2.0) / 0.6))
    sc.under.append(lambda img, d: chest(d, 1040, FL + 10, 1.0, lid, glow=t if u > 2.0 else 0.0))
    sc.A["frog"].update(x=820); sc.A["kid"].update(x=420); sc.A["papa"].update(x=640); sc.A["kip"].update(x=1460)
    if u > 2.4:
        for nm in ("kid", "papa", "kip"): sc.A[nm].update(arm=150, arm_l=-150, laugh=u < 4.0 or u > 10.0, look=(20, -20) if nm != "kip" else (-20, -20))
    if u > 4.0:
        q = u - 4.0
        cols = [(YEL, RED), ((200, 205, 215), BLUE), ((230, 150, 80), GREEN), (YEL, PURP), (YEL, TEAL)]
        targets = [(420, 780), (640, 730), (820, 850), (1460, 740), (620, 220)]
        def ms(img, d):
            for k in range(5):
                qq = q - k * 0.7
                if qq < 0: continue
                if qq < 0.7: x, y = arc((1040, 780), targets[k], qq / 0.7, 260)
                else: x, y = targets[k]
                medal(d, x, y, 1.1, cols[k][0], cols[k][1], 0.2 * math.sin(t * 3 + k))
        sc.over.append(ms)
    if 2.0 < u < 3.4: sc.word("WOW!", 1040, 300, 140, YEL, u - 2.0)
    if u > 11.0: sc.A["kip"].update(feet=FL - kip_hop(u, 0.6, 60)[0])

PICNIC_T = (2.0, 5.4, 8.8, 12.2, 14.0)
@v
def V_picnic(sc):
    u, t = sc.u, sc.t; cast(sc); K_ = sc.A["kip"]; K_.update(x=1300, pouch=0.6 + 0.4 * abs(math.sin(u * 6)) if u < 15 else 0.2)
    sc.under.append(lambda img, d: (d.polygon([(500, FL - 10), (1100, FL - 10), (1180, FL + 70), (420, FL + 70)], fill=RED, outline=OUTL),
                                     [d.line([(500 + 100 * k, FL - 10), (420 + 127 * k, FL + 70)], fill=(255, 255, 255), width=10) for k in range(7)]))
    sc.under.append(lambda img, d: chest(d, 1650, FL + 10, 0.7, 1.0))
    items = [("sandwich", (640, FL - 40)), ("lemonade", (760, FL - 50)), ("ball", (900, FL - 40)), ("umbrella", (1040, FL - 140)), ("duck", (1110, FL - 40))]
    for k, (kind, to) in enumerate(items):
        st = PICNIC_T[k]
        if u > st:
            pop_out(sc, kind, st, u, K_, 1.4 if kind == "duck" else 1.0, to=to)
            if kind == "duck" and st + 0.4 < u < st + 1.8: sc.word("QUACK!", 1250, 300, 100, YEL, u - st - 0.4)
        if st < u < st + 0.6: K_.update(arm=60 + 100 * (u - st) / 0.6, look=(0, 20))
    sc.A["papa"].update(x=700, arm=150 if u > 7.4 else 30)
    sc.A["kid"].update(x=420, laugh=u > 4.0)
    if u > 15.4: sc.A["frog"].update(x=990, feet=FL - 10 - abs(math.sin(u * 5)) * 60, z=6)
    if u > 15.0: sc.A["kid"].update(laugh=True, arm=160, arm_l=-160)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); li = L["li"] if L is not None else -1; b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    sc.under.append(lambda img, d: chest(d, 1040, FL + 10, 0.8, 1.0, glow=t))
    for nm, x in (("kid", 260), ("papa", 640)):
        a_ = sc.A[nm]; a_.update(x=x, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 40, laugh=True, tilt=8 * sw)
    lift, cr = kip_hop(t, 2 * b, 120); sc.A["kip"].update(x=1560, feet=FL - lift, crouch=cr, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True)
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.medals = True
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 50, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "TREASURE PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); sc.medals = True
    sc.under.append(lambda img, d: chest(d, 1040, FL + 10, 0.8, 1.0, glow=t))
    sc.A["kip"].update(x=1560); sc.A["papa"].update(x=640); sc.A["kid"].update(x=260); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid", "kip"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Kip will be back! Hop, hop, HOORAY!", 76, TEAL, pop(u - 9.0, 0.3)))
    if 9.0 < u < 12.0: sc.A["kip"].update(feet=FL - kip_hop(u, 0.6, 120)[0], crouch=kip_hop(u, 0.6, 120)[1])

# ---------------- render ----------------
def leaf_hair(d, a, t):
    hx, hy = papa_top(a)
    for k in range(9):
        ang = math.pi + k * math.pi / 8; leaf(d, hx + 110 * math.cos(ang), hy + 70 + 70 * math.sin(ang), 1.3, ang + 1.4 + 0.1 * math.sin(t * 4 + k), ((90, 180, 70), (120, 200, 80), (200, 160, 50))[k % 3])
def mud_spots(d, a, t):
    hx, hy = papa_top(a)
    for (dx, dy, r) in ((-70, 150, 22), (60, 200, 18), (-20, 330, 26), (80, 400, 20), (-90, 470, 24), (30, 560, 18)):
        d.ellipse([hx + dx - r, hy + dy - r * 0.8, hx + dx + r, hy + dy + r * 0.8], fill=(120, 80, 45))
def sandy_spots(d, a, t):
    hx, hy = papa_top(a)
    for (dx, dy, r) in ((-60, 70, 16), (50, 60, 14), (0, 40, 18), (-80, 300, 20), (70, 380, 18), (0, 500, 22)):
        d.ellipse([hx + dx - r, hy + dy - r, hx + dx + r, hy + dy + r], fill=SAND2)
def medal_on(d, a, col=YEL, rib=RED):
    k = a["kind"]
    if k in ("papa", "kid"): x, y = a["x"], B.head_y(a["s"], a["feet"]) + 250 * a["s"] / 0.74
    elif k == "kip": x, y = a["x"], a["feet"] - 500 * a["s"]
    else: return
    medal(d, x, y, 0.8, col, rib)

def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "park"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.water_hide = None; sc.inwater = False; sc.stone_sink = None; sc.fishhat = False; sc.leafhair = False; sc.sandpapa = False; sc.sandy = False; sc.muddy = False; sc.pile = 0.0
    sc.pouchwiggle = None; sc.kidjoy = False; sc.medals = False
    V[beat](sc)
    if sc.bg == "park": img = PARK.copy()
    elif sc.bg == "stream": img = STREAM.copy()
    elif sc.bg == "river": img = RIVBG.copy()
    else: img = strip_bg(sc.scroll)
    bg0 = img.copy(); d = ImageDraw.Draw(img)
    if sc.bg == "stream": stones(d, t, sc.stone_sink)
    if sc.bg == "park" and TL["song2"] <= te < TL["twist"] + 0.5 and beat != "song2": xmark(d, XSPOT, 925, 1.3)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    if sc.pile > 3: sand_pile(d, DIGX + 300, FL + 10, sc.pile)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (90, 150, 70))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            x, y = papa_top(a)
            if sc.sandy: sandy_spots(d, a, t)
            if sc.muddy: mud_spots(d, a, t)
            if sc.leafhair: leaf_hair(d, a, t)
            if sc.fishhat: fish(d, x + 10, y + 50, 1.0, 0.2 * math.sin(t * 6))
            if sc.sandpapa: sand_papa(d, a, t)
        if sc.medals and a["kind"] in ("papa", "kid", "kip"):
            medal_on(d, a, *{"papa": ((200, 205, 215), BLUE), "kid": (YEL, RED), "kip": (YEL, TEAL)}[a["kind"]])
    if sc.water_hide:
        x0, x1 = (int(v) for v in sc.water_hide); y0 = RIVER_Y + 45
        img.paste(bg0.crop((x0, y0, x1, H)), (x0, y0)); d = ImageDraw.Draw(img)
    if sc.inwater:
        d.rectangle([762, FL + 30, 1258, H], fill=(80, 165, 235))
        for k in range(6): d.arc([780 + k * 80, FL + 50 + 20 * (k % 2), 850 + k * 80, FL + 80 + 20 * (k % 2)], 200, 340, fill=(255, 255, 255), width=4)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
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
                if who == "papa" and (sc.leafhair or sc.fishhat or sc.sandpapa): hy -= 80
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 820, 560
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "SAND PAPA!", ORANGE)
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
def _ground(d, y, c1=(115, 200, 90)):
    d.rectangle([0, y, W, H], fill=c1); d.line([(0, y), (W, y)], fill=OUTL, width=6)

def thumb_a(path):
    """TREASURE! - the chest bursts open with golden light, Papa huge with leaf hair + a fish hat, Kip hopping with Barsy, Froggy on the lid."""
    img = _glow_bg((120, 195, 255), (230, 245, 255), 960, 520, (255, 235, 150)); d = ImageDraw.Draw(img)
    for (x, y, s) in [(380, 120, 0.8), (1250, 90, 0.7)]: K.cloud(d, x, y, s)
    _ground(d, 900)
    oak(d, 1700, 920, 0.8)
    chest(d, 980, 1040, 1.9, 1.0, glow=0.6)
    for k in range(9):
        a = -math.pi * (0.15 + 0.7 * k / 8); r = 420
        d.ellipse([980 + r * math.cos(a) - 26, 620 + r * math.sin(a) * 0.8 - 26, 980 + r * math.cos(a) + 26, 620 + r * math.sin(a) * 0.8 + 26], fill=(255, 205, 50), outline=OUTL, width=4)
    medal(d, 760, 330, 1.6, YEL, RED, 0.2); medal(d, 1230, 300, 1.5, (200, 205, 215), BLUE, -0.2)
    P = dict(x=440, feet=1180, s=0.95)
    _stick(img, B.char_layer("papa", 0.95, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -10)), 440, 1180, 14); d = ImageDraw.Draw(img)
    leaf_hair(d, P, 0.3); hx, hy = papa_top(P); fish(d, hx + 10, hy + 50, 1.3, 0.2)
    S.kip_sticker(img, 0.85, 1560, 1150, 16, mirror=True, laugh=True, arm=165, arm_l=-165, crouch=0.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.5, mirror=False, laugh=True, arm=170, arm_l=-170), 1350, 880, 12, rot=-8); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 1000, 700, 0.6, -8); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["TREASURE", "FOUND!"], 430, 30, [140, 170], [(255, 255, 255), (255, 190, 30)])
    B.bubble(d, 1680, 90, "WOW!", PURP, 1.3)
    return S.thumb_save(img, path)

def thumb_b(path):
    """SAND PAPA! - Papa buried in a sand mountain with a sandcastle on his head, sand flying, Kip + Barsy laughing."""
    img = _glow_bg((255, 210, 140), (255, 245, 220), 900, 420); d = ImageDraw.Draw(img)
    _ground(d, 940)
    P = dict(x=900, feet=1230, s=1.0)
    _stick(img, B.char_layer("papa", 1.0, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 900, 1230, 14); d = ImageDraw.Draw(img)
    sand_papa(d, P, 0.3)
    for k in range(14):
        a = -math.pi * (0.1 + 0.8 * k / 13); r = 500 + 60 * (k % 3)
        sand_ball(d, 900 + r * math.cos(a), 700 + r * math.sin(a) * 0.7, 26 + 6 * (k % 3))
    shovel(d, 1300, 700, 0.9, 1.6)
    S.kip_sticker(img, 0.75, 1650, 1120, 14, mirror=True, laugh=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.55, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 520, 1010, 0.5, -10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SAND", "PAPA?!"], 400, 30, [160, 185], [(255, 255, 255), (255, 140, 40)])
    B.bubble(d, 1700, 90, "FWOOSH!", RED, 1.15)
    return S.thumb_save(img, path)

def thumb_c(path):
    """WHO'S THAT?! - Kip bursts out of the bush mid-hop with BOING lines, Papa + Barsy amazed with the map, Froggy flying."""
    img = _glow_bg((120, 195, 255), (230, 245, 255), 1300, 420); d = ImageDraw.Draw(img)
    for (x, y, s) in [(380, 130, 0.8), (1100, 90, 0.7)]: K.cloud(d, x, y, s)
    _ground(d, 920)
    bush(d, 1400, 1040, 1.6, 0.5)
    S.kip_sticker(img, 0.95, 1400, 820, 16, mirror=True, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    for k in range(3): d.arc([1150 - 40 * k, 760 + 30 * k, 1650 + 40 * k, 900 + 30 * k], 20, 160, fill=(255, 255, 255), width=10)
    _stick(img, B.char_layer("papa", 0.85, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(20, -20)), 640, 1180, 14)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(20, -20)), 250, 1120, 12); d = ImageDraw.Draw(img)
    tmap(d, 720, 470, 380, 220, 1.0, 4)
    S.frog_sticker(img, 980, 560, 0.55, 14); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHO'S", "THAT?!"], 400, 30, [160, 185], [(255, 255, 255), TEAL])
    B.bubble(d, 1700, 90, "BOING!", ORANGE, 1.25)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_treasure_hunt", (W, H))
