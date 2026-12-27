"""Papa's Beach Day Mix-Up! (Meet Ziggy the Zebra) - 16:9 story cartoon, ~8:02 (2026-12-20, first long video of the day).
ZIGGY THE ZEBRA debuts (white zebra kid with bold black stripes, spiky mane, lilac-grey muzzle, black hooves, tufted tail
and a LIME-GREEN CAP with a yellow zig-zag; the fastest friend in town who runs in zig-zags; catchphrase
"Zig-zag... ZOOM!").
Setting: OUTDOORS - a sunny American BEACH (blue sea with rolling waves, sand, a lifeguard tower, striped umbrellas,
seagulls) and a scrolling chase along the shore.
Story: Beach day! Barsy wants to build the BIGGEST sandcastle -> PLAN: shovel, bucket, water, pat = CASTLE -> zig-zag
footprints appear... ZOOM! Ziggy screeches to a stop with Barsy's lost red bucket -> SONG 1 "Sandy Beach Day" -> Ziggy
zooms up 5 seashells -> TRY 1 the big shovel: Papa digs so fast he digs a deep hole and sinks in = HOLE PAPA -> TRY 2
water: a BIG wave rises behind Papa... SPLASH = WAVE PAPA (seaweed hat, a tiny fish) -> call & response (DIG! PAT! SPLASH!)
-> Froggy hides under one of 3 buckets (shell game) -> TRY 3 the GIANT bucket: Papa flips it... onto himself = BUCKET
PAPA walking around with only his legs showing (hook) -> Ziggy lifts it: a sandcastle hat -> sub BONK -> TRY 4 shiny
shells: SQUAWK! the seagulls land all over him = SEAGULL PAPA -> sad -> Ziggy: WET sand / PAT, pat / SMALL buckets /
TOGETHER -> SONG 2 "Ten Sandy Towers" -> TWIST: Froggy hops on the big beach ball and the wind rolls it away -> CHASE
along the shore (sandcastle HOP, umbrella DUCK, wave SPLASH, lifeguard chair BONK + bucket hat; Ziggy "Zig-zag... ZOOM!")
-> QUIZ "What makes sand stick together?" -> Ziggy zooms and catches the ball -> the BIGGEST sandcastle together ->
wave dance -> reprise party -> outro.
Hook (first 5 s): BUCKET PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
ZX, ZS = 1500, 0.4             # Ziggy
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
ZIG = (95, 165, 20); LIME = (120, 205, 35); SAND = (245, 215, 150); SAND2 = (225, 190, 120); SAND3 = (200, 160, 95)
SEA = (40, 150, 220); SEA2 = (70, 180, 240); FOAM = (240, 250, 255); AQUA = (40, 170, 220)

mel = S.mel
SONG1 = [
    mel("Sun is up and waves say hi,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Splash, splash, sea and san ~dy sky!", "F5 F5 E5 D5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Dig a hole and fill it up,", "A5 A5 G5 E5 F5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Zig ~gy zooms with my red cup!", "D5 E5 F5 G5 A5 B5 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Pat the sand and make a wall,", "C6 B5 A5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Build it big and build it tall!", "F5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Shells and buck ~ets, one, two, three,", "E5 E5 G5 G5 C6 C6 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Beach ~y day for you and me!", "G5 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, tow ~ers in a row,", "E5 E5 G5 G5 A5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Three and four, and up they go!", "F5 F5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, pat them nice and flat,", "D5 D5 F5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Zig ~gy zig-zags, how a ~bout that?", "E5 G5 A5 G5 E5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, a flag on top,", "G5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, we'll nev ~er stop!", "A5 A5 F5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("San ~dy tow ~ers, one, two, three,", "C6 B5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN big tow ~ers by the sea!", "E5 F5 G5 A5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Beach ~y day with Zig ~gy, oh!", "G5 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 108, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("castle", 18.0), ("wave", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
FILL_U, LIFT_U, FLIP_U, ZIG3_U, OFF_U = 1.4, 3.0, 4.4, 12.4, 14.0          # try3
HOOK_BEAT, HOOK_U = "try3", FLIP_U + 1.6
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Beach day! Yay!"), ("open", 3.6, "papa", "Let's build a sandcastle!"), ("open", 6.6, "kid", "The BIGGEST one!"),
    ("open", 9.4, "papa", "Oh no, where is your bucket?"),
    ("plan", 0.6, "papa", "First, we dig..."), ("plan", 4.4, "kid", "...then water and pat!"), ("plan", 8.4, "star", "A big castle!"),
    ("meet", 0.6, "kid", "Look! Zig-zag footprints!"), ("meet", 2.8, "kid", "Who's that?!"), ("meet", 4.6, "ziggy", "Zig-zag... ZOOM!"),
    ("meet", 7.6, "ziggy", "I'm Ziggy! Is this your bucket?"), ("meet", 11.4, "kid", "My red bucket! Thank you!"),
    ("count", 0.6, "ziggy", "Watch this! ZOOM!"), ("count", 9.0, "kid", "FIVE seashells!"),
    ("try1", 0.6, "papa", "A BIG shovel! Dig, dig!"), ("try1", 4.6, "kid", "Papa, not so deep!"), ("try1", 9.2, "papa", "Um... I'm stuck!"),
    ("try1", 12.4, "ziggy", "A HOLE PAPA!"), ("try1", 15.8, "papa", "I meant to do that!"), ("try1", 18.4, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "Now we need water!"), ("try2", 3.4, "kid", "Papa! Look behind you!"), ("try2", 5.4, "papa", "Behind me? What?"),
    ("try2", 12.0, "kid", "Papa is all wet!"), ("try2", 14.6, "ziggy", "A WAVE PAPA!"), ("try2", 17.6, "papa", "And a fishy hat!"),
    ("callresp", 0.6, "ziggy", "Do it with us!"), ("callresp", 4.6, "ziggy", "Now PAT, pat!"), ("callresp", 8.6, "kid", "And SPLASH!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "ziggy", "Under a bucket! Watch!"), ("froggy", 8.4, "ziggy", "Which bucket? Guess!"),
    ("froggy", 11.6, "frog", "Ribbit! Peek-a-boo!"), ("froggy", 14.0, "kid", "The middle one!"),
    ("try3", 0.4, "papa", "The GIANT bucket!"), ("try3", 2.0, "kid", "It's too big, Papa!"), ("try3", 6.8, "papa", "Help! Who turned off the sun?"),
    ("try3", 9.6, "kid", "Papa is a BUCKET!"), ("try3", 12.2, "ziggy", "Zig-zag... I got it!"), ("try3", 15.6, "papa", "Phew! Thank you!"), ("try3", 18.6, "kid", "Castle Papa!"),
    ("try4", 0.6, "papa", "Shiny shells for the top!"), ("try4", 3.4, "kid", "Papa, the seagulls!"), ("try4", 9.8, "kid", "Papa is a bird tree!"),
    ("try4", 12.4, "ziggy", "A SEAGULL PAPA!"), ("try4", 15.4, "papa", "Shoo, shoo, birdies!"),
    ("sad", 1.0, "papa", "Sandcastles are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "ziggy", "I know the castle tricks!"), ("lesson", 3.6, "ziggy", "Wet sand, pat, pat..."), ("lesson", 7.2, "ziggy", "...small buckets, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Pat, pat!"), ("lesson", 18.2, "ziggy", "Let's count towers!"),
    ("twist", 0.6, "kid", "Yay! We did it!"), ("twist", 2.6, "frog", "Ribbit! Ball ride!"), ("twist", 5.6, "kid", "Froggy! The wind!"),
    ("twist", 8.6, "papa", "The ball is rolling away!"), ("twist", 11.6, "ziggy", "I'm the fastest!"), ("twist", 13.8, "ziggy", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "ziggy", "A castle! HOP!"), ("chase", 12.4, "kid", "An umbrella!"),
    ("chase", 16.6, "ziggy", "DUCK!"), ("chase", 22.0, "kid", "A wave! Uh-oh!"), ("chase", 27.4, "papa", "Splashy!"),
    ("chase", 31.4, "ziggy", "The chair! Look out!"), ("chase", 36.6, "papa", "A bucket hat!"), ("chase", 39.4, "ziggy", "Zig-zag... ZOOM!"),
    ("chase", 44.0, "kid", "There it is!"),
    ("land", 0.8, "kid", "Go, Ziggy, go!"), ("land", 2.4, "ziggy", "Got the ball!"), ("land", 5.8, "frog", "Ribbit! Towel jump!"),
    ("land", 10.8, "papa", "Hooray for Ziggy!"), ("land", 14.2, "kid", "Thank you, Ziggy!"),
    ("castle", 0.6, "ziggy", "Now, all together!"), ("castle", 4.0, "kid", "Wet sand... pat, pat!"), ("castle", 9.0, "papa", "Small buckets!"),
    ("castle", 13.4, "kid", "The BIGGEST castle!"),
    ("wave", 0.6, "papa", "Wave dance! Like the sea!"), ("wave", 5.0, "kid", "Swoosh!"), ("wave", 9.2, "ziggy", "Zig-zag wave!"),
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

def bucket(d, x, base, s=1.0, col=RED, band=YEL, flip=False, sand=False):
    """sand pail (base = bottom of the bucket; flip = upside down, rim at the bottom)."""
    wt, wb, h = 70 * s, 54 * s, 120 * s
    if flip: wt, wb = wb, wt
    top = base - h
    d.polygon([(x - wt, top), (x + wt, top), (x + wb, base), (x - wb, base)], fill=col, outline=OUTL)
    d.line([(x - wt, top), (x + wt, top), (x + wb, base), (x - wb, base), (x - wt, top)], fill=OUTL, width=max(3, int(6 * s)))
    yb = top + h * 0.3; f = 0.3
    d.line([(x - wt + (wt - wb) * f - 1, yb), (x + wt - (wt - wb) * f + 1, yb)], fill=band, width=max(4, int(14 * s)))
    if not flip:
        d.arc([x - wt, top - 60 * s, x + wt, top + 50 * s], 200, 340, fill=OUTL, width=max(3, int(6 * s)))
        if sand: d.chord([x - wt + 4, top - 26 * s, x + wt - 4, top + 20 * s], 180, 360, fill=SAND2, outline=OUTL, width=max(2, int(4 * s)))

def shovel(d, x, y, s=1.0, rot=0.0, col=BLUE):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.line([R(0, -150), R(0, 40)], fill=OUTL, width=max(4, int(18 * s))); d.line([R(0, -150), R(0, 40)], fill=YEL, width=max(2, int(10 * s)))
    d.polygon([R(-40, 30), R(40, 30), R(30, 110), R(0, 130), R(-30, 110)], fill=col, outline=OUTL)
    d.line([R(-40, 30), R(40, 30), R(30, 110), R(0, 130), R(-30, 110), R(-40, 30)], fill=OUTL, width=max(3, int(5 * s)))
    d.rounded_rectangle([R(-28, -170)[0], R(-28, -170)[1] - 10 * s, R(28, -170)[0], R(28, -170)[1] + 14 * s], radius=int(8 * s), fill=YEL, outline=OUTL, width=max(2, int(4 * s))) if abs(rot) < 0.3 else None

def shell(d, x, y, s=1.0, col=(255, 170, 160)):
    d.pieslice([x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s], 180, 360, fill=col, outline=OUTL, width=max(2, int(4 * s)))
    for k in range(5):
        a = math.pi + k * math.pi / 4; d.line([(x, y), (x + 38 * s * math.cos(a), y + 38 * s * math.sin(a))], fill=OUTL, width=max(1, int(3 * s)))
    d.rectangle([x - 12 * s, y, x + 12 * s, y + 12 * s], fill=col, outline=OUTL, width=max(1, int(3 * s)))

def gull(d, x, y, s=1.0, t=0.0, flap=True, mirror=False):
    m = -1 if mirror else 1; f = math.sin(t * 14) if flap else -0.6
    d.ellipse([x - 60 * s, y - 28 * s, x + 50 * s, y + 30 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(4 * s)))
    hx = x + m * 50 * s; d.ellipse([hx - 26 * s, y - 52 * s, hx + 26 * s, y - 2 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(4 * s)))
    d.polygon([(hx + m * 22 * s, y - 32 * s), (hx + m * 62 * s, y - 24 * s), (hx + m * 22 * s, y - 18 * s)], fill=ORANGE, outline=OUTL)
    d.ellipse([hx + m * 4 * s - 6 * s, y - 40 * s, hx + m * 4 * s + 6 * s, y - 28 * s], fill=OUTL)
    for sx in (-1,):
        wy = y - 10 * s - 70 * s * f
        d.polygon([(x - 30 * s, y - 6 * s), (x - 90 * s, wy), (x + 10 * s, y - 2 * s)], fill=(190, 200, 215), outline=OUTL)
    d.polygon([(x - m * 60 * s, y), (x - m * 92 * s, y - 14 * s), (x - m * 86 * s, y + 16 * s)], fill=(190, 200, 215), outline=OUTL)
    if not flap:
        for sx in (-12, 12): d.line([(x + sx * s, y + 28 * s), (x + sx * s, y + 48 * s)], fill=ORANGE, width=max(2, int(5 * s)))

def beachball(d, x, y, r=110, rot=0.0):
    cols = [RED, (255, 255, 255), BLUE, (255, 255, 255), YEL, (255, 255, 255)]
    for k in range(6):
        a0 = math.degrees(rot) + k * 60; d.pieslice([x - r, y - r, x + r, y + r], a0, a0 + 60, fill=cols[k])
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=6)
    d.ellipse([x - r * 0.2, y - r * 0.2, x + r * 0.2, y + r * 0.2], fill=(255, 255, 255), outline=OUTL, width=3)

def umbrella(d, x, base, s=1.0, rot=0.0, cols=(RED, (255, 255, 255)), inside_out=False):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    d.line([R(0, 0), R(0, -330)], fill=OUTL, width=max(4, int(14 * s))); d.line([R(0, 0), R(0, -330)], fill=(240, 240, 250), width=max(2, int(7 * s)))
    n = 6
    for k in range(n):
        a0 = math.pi + k * math.pi / n; a1 = a0 + math.pi / n
        dip = 1 if not inside_out else -1
        pts = [R(0, -330)] + [R(220 * math.cos(a0 + (a1 - a0) * j / 4), -330 + dip * (130 * math.sin(a0 + (a1 - a0) * j / 4) + 0) + (40 if inside_out else 0)) for j in range(5)]
        d.polygon(pts, fill=cols[k % 2], outline=OUTL)
    d.ellipse([R(0, -345)[0] - 12 * s, R(0, -345)[1] - 12 * s, R(0, -345)[0] + 12 * s, R(0, -345)[1] + 12 * s], fill=YEL, outline=OUTL, width=3)

def castle(d, x, base, s=1.0, k=1.0, flags=True, t=0.0):
    """sandcastle; k 0..1 builds it up (towers appear one by one)."""
    if k <= 0.02: return
    towers = [(-180, 160), (-60, 240), (60, 240), (180, 160)]
    d.rectangle([x - 230 * s, base - 110 * s * min(1, k * 3), x + 230 * s, base], fill=SAND2, outline=OUTL, width=max(3, int(5 * s)))
    for j, (dx, h) in enumerate(towers):
        q = clamp(k * 5 - 1 - j)
        if q <= 0: continue
        hh = h * s * q; tx = x + dx * s
        d.rectangle([tx - 50 * s, base - hh, tx + 50 * s, base], fill=SAND, outline=OUTL, width=max(3, int(5 * s)))
        for c in range(3): d.rectangle([tx - 50 * s + c * 37 * s, base - hh - 22 * s, tx - 50 * s + c * 37 * s + 24 * s, base - hh], fill=SAND, outline=OUTL, width=max(2, int(4 * s)))
        d.rounded_rectangle([tx - 14 * s, base - hh + 30 * s, tx + 14 * s, base - hh + 64 * s], radius=int(12 * s), fill=SAND3, outline=OUTL, width=max(2, int(3 * s)))
        if flags and q > 0.9:
            fx, fy = tx, base - hh - 22 * s
            d.line([(fx, fy), (fx, fy - 80 * s)], fill=OUTL, width=max(2, int(5 * s)))
            wv = 6 * s * math.sin(t * 6 + j)
            d.polygon([(fx, fy - 80 * s), (fx + 50 * s, fy - 66 * s + wv), (fx, fy - 52 * s)], fill=[RED, BLUE, YEL, PINK][j], outline=OUTL)
    if k > 0.3: d.rounded_rectangle([x - 34 * s, base - 80 * s, x + 34 * s, base], radius=int(30 * s), fill=SAND3, outline=OUTL, width=max(2, int(4 * s)))

def lifeguard(d, x, base, s=1.0):
    for sx in (-1, 1):
        d.line([(x + sx * 90 * s, base), (x + sx * 50 * s, base - 300 * s)], fill=OUTL, width=max(6, int(22 * s))); d.line([(x + sx * 90 * s, base), (x + sx * 50 * s, base - 300 * s)], fill=(255, 255, 255), width=max(3, int(12 * s)))
    for k in range(4): d.line([(x - 80 * s + 8 * k * s, base - 60 * s - 60 * k * s), (x + 80 * s - 8 * k * s, base - 60 * s - 60 * k * s)], fill=(200, 60, 60), width=max(3, int(10 * s)))
    d.rectangle([x - 90 * s, base - 320 * s, x + 90 * s, base - 290 * s], fill=RED, outline=OUTL, width=max(2, int(5 * s)))
    d.rectangle([x - 80 * s, base - 440 * s, x + 80 * s, base - 320 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(5 * s)))
    d.polygon([(x - 120 * s, base - 440 * s), (x, base - 520 * s), (x + 120 * s, base - 440 * s)], fill=RED, outline=OUTL)
    B.big_text(d, (x, base - 380 * s), "+", int(90 * s), RED, 1.0)

def wave_wall(d, x0, x1, top, base, t=0.0):
    """a big curling cartoon wave from x0..x1, crest at `top`, bottom at `base` (curl + foam + spray)."""
    h = base - top; w = x1 - x0
    if h < 12 or w < 40: return
    def yq(q): return top + h * 0.85 * (1 - math.sin(math.pi * q) ** 0.7) + 8 * math.sin(q * 11 + t * 5) * math.sin(math.pi * q)
    n = 30; pts = [(x0, base)] + [(x0 + w * j / n, yq(j / n)) for j in range(n + 1)] + [(x1, base)]
    d.polygon(pts, fill=SEA2)
    for k, col in enumerate(((55, 160, 228), (40, 145, 215), (30, 128, 200))):     # darker bands lower down
        f = 0.35 + 0.2 * k
        band = [(x0, base)] + [(x0 + w * j / n, yq(j / n) + (base - yq(j / n)) * f) for j in range(n + 1)] + [(x1, base)]
        d.polygon(band, fill=col)
    d.line(pts[1:-1], fill=OUTL, width=5)
    r = max(10, min(h * 0.3, w * 0.16)); cx, cy = x0 + w * 0.5 - r * 0.3, top + r * 0.95
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SEA2); d.arc([cx - r, cy - r, cx + r, cy + r], 150, 400, fill=OUTL, width=5)        # the curling lip
    ri = r * 0.6; d.arc([cx - ri, cy - ri + r * 0.1, cx + ri, cy + ri + r * 0.1], 190, 380, fill=(30, 128, 200), width=max(5, int(r * 0.12)))
    d.arc([cx - r, cy - r, cx + r, cy + r], 170, 330, fill=FOAM, width=max(6, int(r * 0.18)))
    for j in range(16):
        q = j / 15; x = x0 + w * q; y = yq(q)
        rr = 16 + 8 * math.sin(j * 1.7 + t * 4)
        if abs(x - cx) < r * 0.9 and y < cy: continue
        d.ellipse([x - rr, y - rr * 0.8, x + rr, y + rr * 0.6], fill=FOAM, outline=(190, 220, 240), width=3)
    for j in range(10):     # spray
        a_ = -math.pi * (0.15 + 0.7 * j / 9); rr = r * (1.25 + 0.25 * math.sin(t * 6 + j))
        px, py = cx + rr * math.cos(a_), cy - r * 0.3 + rr * math.sin(a_); dr = 7 + 3 * (j % 3)
        d.ellipse([px - dr, py - dr, px + dr, py + dr], fill=FOAM, outline=(150, 200, 235), width=2)
    for j in range(3):
        yy = top + h * (0.45 + 0.15 * j); d.arc([x0 + w * 0.15, yy - 20, x1 - w * 0.15, yy + 50], 200, 340, fill=(150, 215, 250), width=6)

def mound(d, cx, base, w, h, col=SAND2):
    if w < 4 or h < 4: return
    d.chord([cx - w / 2, base - h, cx + w / 2, base + h], 180, 360, fill=col, outline=OUTL, width=5)
    for k in range(5): px = cx - w * 0.3 + w * 0.15 * k; py = base - h * (0.35 + 0.1 * (k % 2)); d.ellipse([px - 6, py - 4, px + 6, py + 4], fill=SAND3)

def seaweed_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 225 * s
    for k in range(5):
        bx = x - 120 * s + 60 * k * s
        pts = [(bx + 14 * math.sin(t * 3 + j + k) , top - j * 30 * s) for j in range(4)]
        d.line([(bx, top + 20 * s)] + pts, fill=(40, 120, 50), width=max(4, int(14 * s)), joint="curve")
    fx, fy = x + 60 * s, top - 40 * s
    d.ellipse([fx - 40 * s, fy - 20 * s, fx + 30 * s, fy + 20 * s], fill=ORANGE, outline=OUTL, width=3)
    d.polygon([(fx + 26 * s, fy), (fx + 60 * s, fy - 22 * s), (fx + 60 * s, fy + 22 * s)], fill=ORANGE, outline=OUTL)
    d.ellipse([fx - 26 * s, fy - 10 * s, fx - 14 * s, fy + 2 * s], fill=OUTL)

def drips(d, a, t, n=8):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k in range(n):
        px = x + (k - n / 2) * 50 * s; py = hy + 40 * s + ((t * 300 + k * 97) % (420 * s))
        d.ellipse([px - 8, py - 12, px + 8, py + 8], fill=(120, 200, 250), outline=(60, 140, 210), width=2)

def sand_puffs(d, x, y, q, n=9, col=SAND2):
    for k in range(n):
        a = -math.pi * (0.1 + 0.8 * k / (n - 1)); rr = 60 + 260 * q; px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.8 + 200 * q * q; r = 30 * (1 - 0.6 * q) + 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=SAND3, width=3)

def zz_trail(d, x0, x1, y, q, col=LIME):
    """the zig-zag speed trail Ziggy leaves behind."""
    if x1 == x0: return
    pts = []; n = 10
    for j in range(n + 1):
        f = j / n
        if f > q: break
        pts.append((x0 + (x1 - x0) * f, y + (40 if j % 2 else -40)))
    if len(pts) > 1:
        d.line(pts, fill=(255, 255, 255), width=22, joint="curve"); d.line(pts, fill=col, width=12, joint="curve")

def footprints(d, x0, x1, y, q):
    for j in range(12):
        f = j / 11
        if f > q: break
        x = x0 + (x1 - x0) * f; yy = y + (24 if j % 2 else -24)
        d.ellipse([x - 26, yy - 15, x + 26, yy + 15], fill=SAND3, outline=(170, 130, 75), width=3)
        for k in (-1, 1): d.ellipse([x - 34 + 10, yy + k * 22 - 6, x - 34 + 22, yy + k * 22 + 6], fill=SAND3)

# ---------------- the beach ----------------
def _sky(img, d, y1):
    top, bot = (110, 195, 255), (205, 238, 255)
    for y in range(0, y1, 4):
        q = y / y1; d.rectangle([0, y, W, y + 4], fill=tuple(int(top[i] + (bot[i] - top[i]) * q) for i in range(3)))
def cloud(d, x, y, s=1.0):
    for dx, dy, r in ((-60, 10, 50), (0, -10, 65), (60, 10, 50), (20, 20, 45)):
        d.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=(255, 255, 255))
def make_beach():
    img = Image.new("RGB", (W, H), SAND); d = ImageDraw.Draw(img)
    _sky(img, d, 560)
    d.ellipse([1600, 60, 1780, 240], fill=(255, 230, 90), outline=(255, 200, 60), width=8)
    for k in range(12):
        a = k * math.pi / 6; d.line([(1690 + 110 * math.cos(a), 150 + 110 * math.sin(a)), (1690 + 150 * math.cos(a), 150 + 150 * math.sin(a))], fill=(255, 215, 80), width=10)
    for x, y, s in ((300, 140, 1.1), (900, 90, 0.9), (1300, 190, 0.8)): cloud(d, x, y, s)
    d.rectangle([0, 520, W, 740], fill=SEA)
    for k in range(5):
        y = 545 + 40 * k
        for x in range(-40, W, 160): d.arc([x, y - 12, x + 120, y + 18], 200, 340, fill=SEA2, width=5)
    d.rectangle([0, 740, W, H], fill=SAND)
    rnd = random.Random(4)
    for k in range(260):
        x, y = rnd.uniform(0, W), rnd.uniform(760, H); r = rnd.uniform(2, 5); d.ellipse([x - r, y - r, x + r, y + r], fill=SAND2)
    lifeguard(d, 1760, 790, 0.55)
    umbrella(d, 110, 800, 0.8, 0.0, (BLUE, (255, 255, 255)))
    d.polygon([(30, 820), (300, 810), (320, 860), (20, 875)], fill=(255, 120, 150), outline=OUTL)
    for k in range(4): d.line([(40 + 70 * k, 820), (40 + 70 * k, 872)], fill=(255, 255, 255), width=10)
    return img
BEACH = make_beach()

def make_tile(i):
    img = Image.new("RGB", (W, H), SAND); d = ImageDraw.Draw(img)
    _sky(img, d, 560)
    for x, y, s in ((200 + 300 * i, 130, 1.0), (1100 + 200 * i, 100, 0.8)): cloud(d, x % W, y, s)
    d.rectangle([0, 520, W, 740], fill=SEA)
    for k in range(5):
        y = 545 + 40 * k
        for x in range(-40 + 50 * i, W, 160): d.arc([x, y - 12, x + 120, y + 18], 200, 340, fill=SEA2, width=5)
    d.rectangle([0, 740, W, H], fill=SAND)
    rnd = random.Random(10 + i)
    for k in range(260):
        x, y = rnd.uniform(0, W), rnd.uniform(760, H); r = rnd.uniform(2, 5); d.ellipse([x - r, y - r, x + r, y + r], fill=SAND2)
    if i % 3 == 0:
        umbrella(d, 300, 800, 0.7, 0.0, (GREEN, (255, 255, 255))); umbrella(d, 1300, 800, 0.7, 0.0, (ORANGE, (255, 255, 255)))
    elif i % 3 == 1:
        lifeguard(d, 900, 790, 0.5)
        for k in range(3): shell(d, 300 + 500 * k, 1010, 0.8)
    else:
        d.rectangle([600, 650, 620, 800], fill=(140, 95, 60), outline=OUTL, width=3)
        d.rounded_rectangle([480, 600, 740, 680], radius=14, fill=(255, 250, 235), outline=OUTL, width=5); B.big_text(d, (610, 640), "BEACH", 46, BLUE, 1.0)
        umbrella(d, 1500, 800, 0.7, 0.0, (PURP, (255, 255, 255)))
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

def shore(d, t, x0=0, x1=W):
    """animated foam line where the waves meet the sand."""
    pts = [(x, 742 + 10 * math.sin(x / 70 + t * 2.4)) for x in range(x0, x1 + 40, 40)]
    d.line(pts, fill=FOAM, width=14, joint="curve")
    pts2 = [(x, 726 + 8 * math.sin(x / 90 - t * 1.8)) for x in range(x0, x1 + 40, 40)]
    d.line(pts2, fill=(150, 215, 250), width=6, joint="curve")

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def zoom(mix, st, amp=0.2, dur=0.7): S.ziggy_zoom_sfx(mix, st, amp, dur)
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def dig(mix, st, amp=0.12): mix.add(st, S.whoosh(0.12, amp, False, seed=int(st * 13) % 90 + 1)); mix.thud(st + 0.05, amp * 0.5)
def splash(mix, st, amp=0.5, dur=1.2): mix.add(st, S.whoosh(dur, amp, False, seed=int(st * 7) % 50 + 9)); mix.add(st + 0.1, S.whoosh(dur * 0.8, amp * 0.6, False, seed=33))
def waves(mix, a, b, amp=0.06):
    t = a
    while t < b: mix.add(t, S.whoosh(1.6, amp, False, seed=int(t * 3) % 40 + 2)); t += 3.2
def squawk(mix, st, amp=0.12): mix.add(st, S.whistle_slide(1500, 900, 0.18, amp)); mix.add(st + 0.2, S.whistle_slide(1400, 800, 0.16, amp * 0.8))
def pat(mix, st, amp=0.15): mix.thud(st, amp); mix.tone(st, 300, 0.05, amp * 0.3, "wood")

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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); waves(mix, T, T + 12); mix.add(T + 1.4, B.word_yay(), 0.8, mouth="kid"); squawk(mix, T + 5.0, 0.06)
    mix.tone(T + 9.4, 600, 0.2, 0.08, "toy"); mix.tone(T + 9.8, 450, 0.3, 0.08, "toy")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100); waves(mix, T, T + 12, 0.04)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 4.0, "sneaky", 0.36)
    for k in range(6): pat(mix, T + 0.5 + k * 0.4, 0.06)
    zoom(mix, T + 3.6, 0.22, 0.8); mix.add(T + 4.4, S.whistle_slide(1600, 500, 0.4, 0.1)); mix.thud(T + 4.6, 0.3)
    ST.bed(mix, T + 4.6, T + 15, "happy", 0.34, 116); mix.add(T + 12.2, B.word_yay(), 0.9, mouth="kid"); chimes(mix, T + 12.8, 0.12)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["ziggy"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 1: splash(mix, L["t0"] + 3.0, 0.08, 0.6)
        if L["li"] == 3: zoom(mix, L["t0"] + 3.0, 0.08, 0.5)
        if L["li"] == 4: [pat(mix, L["t0"] + 2.6 + k * 0.3, 0.08) for k in range(3)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
CNT_X = [880, 1040, 1200, 1360, 1520]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): zoom(mix, T + st - 0.6, 0.08, 0.4); plop(mix, T + st, 0.25); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
DIG_U, STUCK_U, PULL_U, OUT1_U = 1.6, 7.6, 12.4, 14.0
HOLEX = 760
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + DIG_U, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    ST.bed(mix, T + DIG_U, T + STUCK_U, "chase", 0.3)
    for k in range(int((STUCK_U - DIG_U) / 0.22)): dig(mix, T + DIG_U + k * 0.22, 0.1)
    mix.add(T + DIG_U, S.whistle_slide(800, 300, STUCK_U - DIG_U, 0.05))
    ST.bed(mix, T + STUCK_U, T + PULL_U, "sneaky", 0.3, 100); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    zoom(mix, T + PULL_U - 0.8, 0.18, 0.6); mix.add(T + PULL_U + 0.2, S.whistle_slide(400, 1200, 1.2, 0.08)); mix.pop(T + OUT1_U, 0.6); mix.boing(T + OUT1_U + 0.05, 0.5)
    ST.bed(mix, T + OUT1_U + 0.4, T + 21, "happy", 0.3, 112)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 18.8 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
SCOOP_U, RISE_U, CRASH_U, DRAIN_U = 1.6, 3.0, 7.8, 9.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + RISE_U, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5); waves(mix, T, T + RISE_U, 0.05)
    ST.bed(mix, T + RISE_U, T + CRASH_U, "sneaky", 0.34, 100); mix.riser(T + RISE_U, CRASH_U - RISE_U, 0.14)
    splash(mix, T + CRASH_U, 0.7, 1.6); S.hit(mix, T + CRASH_U, 0.5); mix.add(T + CRASH_U + 0.1, whoa(), 0.8, mouth="papa")
    mix.add(T + DRAIN_U, S.whistle_slide(900, 300, 0.8, 0.08))
    ST.bed(mix, T + DRAIN_U + 0.6, T + 21, "happy", 0.3, 112); mix.add(T + 12.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): dig(mix, T + 1.6 + k * 0.9, 0.16)
    for k in range(4): pat(mix, T + 5.6 + k * 0.6, 0.18)
    for k in range(3): splash(mix, T + 9.6 + k * 0.9, 0.2, 0.5)
    mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
BKX = [960, 1180, 1400]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); plop(mix, T + 2.0, 0.3)
    for k in range(8): zoom(mix, T + 4.4 + k * 0.45, 0.05, 0.3)
    for k in range(3): mix.tone(T + 8.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.0, 0.6); chimes(mix, T + 11.2, 0.12); mix.add(T + 14.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + FLIP_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(4): pat(mix, T + FILL_U + k * 0.3, 0.12)
    mix.add(T + LIFT_U, S.whistle_slide(300, 700, FLIP_U - LIFT_U, 0.1)); mix.thud(T + FLIP_U, 0.7); S.hit(mix, T + FLIP_U, 0.5)
    ST.bed(mix, T + FLIP_U + 0.3, T + ZIG3_U, "sneaky", 0.34, 100)
    for k in range(int((ZIG3_U - FLIP_U - 0.6) / 0.5)): mix.tone(T + FLIP_U + 0.6 + k * 0.5, 260 + 40 * (k % 2), 0.08, 0.1, "wood")
    mix.boing(T + 8.4, 0.4); mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    zoom(mix, T + ZIG3_U - 0.6, 0.2, 0.7); mix.pop(T + OFF_U, 0.7); chimes(mix, T + OFF_U + 0.2, 0.12)
    ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
GULL_U, LAND_U = 3.6, 6.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + GULL_U, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(3): chimes(mix, T + 1.4 + k * 0.5, 0.05)
    ST.bed(mix, T + GULL_U, T + LAND_U + 1.0, "chase", 0.34)
    for k in range(8): squawk(mix, T + GULL_U + k * 0.4, 0.1)
    for k in range(5): mix.add(T + GULL_U + 0.2 + k * 0.5, S.whoosh(0.3, 0.12, False, seed=k + 3))
    mix.thud(T + LAND_U, 0.3)
    ST.bed(mix, T + LAND_U + 1.0, T + 19, "happy", 0.3, 116); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): squawk(mix, T + 15.8 + k * 0.4, 0.08)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80); waves(mix, T, T + 9, 0.04)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("WET sand", 1.0, 3.0), ("PAT, pat", 3.6, 5.0), ("SMALL buckets", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); zoom(mix, T + 0.2, 0.1, 0.5)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(4): pat(mix, T + 15.0 + k * 0.4, 0.12)
    zoom(mix, T + 18.8, 0.1, 0.5)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["ziggy"] * 2 + ["all"] * 6, chords=("F", "C", "G", "C"))
    for k, ht in enumerate(GL_T): pat(mix, ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); plop(mix, T + HOPC_U + 0.7, 0.3)
    mix.add(T + ROLLC_U - 0.3, S.whoosh(1.4, 0.3, False, seed=21))
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); zoom(mix, T + 11.4, 0.18, 0.6); zoom(mix, T + 14.6, 0.16, 0.6)
CASTLE_U, UMB_U, WAVE_U, CHAIR_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36); waves(mix, T, T + 47, 0.04)
    for k in range(int(47 / 0.6)): mix.tone(T + k * 0.6, 200 + 30 * (k % 2), 0.05, 0.035, "wood")
    bu = CASTLE_U + PAPA_LAG; mix.boing(T + bu, 0.5)
    gu = UMB_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = WAVE_U + PAPA_LAG; splash(mix, T + tu, 0.5, 1.2); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = CHAIR_U + PAPA_LAG; bonk(mix, T + su, 0.7)
    zoom(mix, T + 39.6, 0.22, 0.8); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
TOWX = 1500
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    zoom(mix, T + JUMP_U - 0.4, 0.22, 0.8); mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    mix.boing(T + STOP_U + 0.3, 0.5); mix.thud(T + STOP_U + 0.9, 0.3)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_castle(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.32, 112)
    for k in range(24): pat(mix, T + 1.6 + k * 0.42, 0.1)
    for k in range(4): plop(mix, T + 3.0 + k * 2.2, 0.2); mix.tone(T + 3.0 + k * 2.2, NOTE[["C5", "E5", "G5", "C6"][k]], 0.2, 0.1, "glock")
    mix.gong(T + 13.0, 0.15); chimes(mix, T + 13.2, 0.14); mix.add(T + 13.6, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_wave(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124); waves(mix, T, T + 14, 0.06)
    for k in range(5): mix.add(T + 1.0 + k * 2.4, S.whoosh(1.0, 0.16, False, seed=k + 11))
    zoom(mix, T + 9.0, 0.16, 0.6); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); zoom(mix, e + 3.0, 0.16, 0.6); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    zoom(mix, T + 9.0, 0.16, 0.6)

MOUTH = {}

# ---------------- scene helpers ----------------
def cast(sc, papa=True, kid=True, frog=True, star=True, zig=None):
    t = sc.t; br = math.sin(t * 2.2)
    if zig is None: zig = sc.te >= TL["meet"] + 4.4
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1150 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if zig: sc.actor("ziggy", "ziggy", ZX, FL, ZS, z=3, arm=30 + 8 * br, arm_l=-30, look=(-12, 4), mirror=True)

def hop(u, f=8, amp=40): return FL - abs(math.sin(u * f)) * amp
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

def zig_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("ziggy", "ziggy", x, feet, ZS, **k)

def cheer(sc, nm, u):
    sc.A[nm].update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30))

def zoom_to(sc, u, u0, u1, x0, x1, feet=FL, **kw):
    """Ziggy zig-zags from x0 to x1 between u0 and u1 (leaning, speed trail)."""
    q = clamp((u - u0) / max(0.01, u1 - u0)); x = x0 + (x1 - x0) * ease(q)
    f = feet - (30 * abs(math.sin(q * math.pi * 6)) if 0 < q < 1 else 0)
    moving = 0 < q < 1
    kw2 = dict(run=1.0 if moving else 0.0, zoom=1.0 if moving else 0.0, mirror=x1 < x0, arm=60 if moving else 30, arm_l=-60 if moving else -30)
    kw2.update(kw)
    z = zig_at(sc, x, f, **kw2)
    if moving: sc.under.append(lambda img, d: zz_trail(d, x0, x, FL - 60, 1.0))
    return z

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: cheer(sc, "kid", u)
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True); sc.under.append(lambda img, d: castle(d, 1250, FL + 10, 0.9, pop(u - 3.8, 0.4), True, t))
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-170, laugh=True); sc.under.append(lambda img, d: castle(d, 1250, FL + 10, 0.9 + 0.5 * pop(u - 6.4, 0.3), True, t))
    if u > 9.4: P.update(look=(-30, 20), brows=1, arm=95, arm_l=-60); Kd.update(brows=2, look=(20, 20))
    if u > 9.4: sc.ui.append(lambda img, d: B.big_text(d, (1250, 330), "?", 160, RED, pop(u - 9.6, 0.3)))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Beach Day!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc):
    cast(sc, zig=False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: shovel(d, cx, cy + 10, 0.32, 0.5)
        elif k == 1: bucket(d, cx, cy + 34, 0.45, RED)
        elif k == 2:
            for j in range(3): d.ellipse([cx - 30 + 22 * j, cy - 20 + 10 * (j % 2), cx - 10 + 22 * j, cy + 8 + 10 * (j % 2)], fill=SEA2, outline=OUTL, width=2)
        elif k == 3: d.ellipse([cx - 34, cy - 10, cx + 34, cy + 30], fill=SAND2, outline=OUTL, width=3); d.ellipse([cx - 20, cy - 40, cx + 20, cy - 4], fill=(255, 255, 255), outline=OUTL, width=3)
        else: castle(d, cx, cy + 40, 0.22, 1.0, False)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["DIG", "BUCKET", "WATER", "PAT", "CASTLE!"][k]
        B.big_text(d, (cx, cy + 100), lab, 38, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 380, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1360, 650), "= CASTLE!", 100, ORANGE, pop(u - 10.0, 0.3)))
        cheer(sc, "kid", u)

MEETX = 1350
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, zig=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, 0), brows=1 if u < 4.6 else 0)
    sc.under.append(lambda img, d: footprints(d, W + 60, MEETX + 120, FL + 40, clamp((u - 0.3) / 2.4)))
    if u > 0.6: Kd.update(arm=150, arm_l=-40)
    if u < 3.6 and u > 0.4: sc.word("?!", 1500, 420, 140, ZIG, u - 0.4)
    if 3.6 < u < 4.6:
        q = (u - 3.6) / 1.0; xs = W + 200 + (MEETX - W - 200) * q
        zig_at(sc, xs, FL - 30 * abs(math.sin(q * 18)), run=1.0, zoom=1.0, mirror=True, arm=60, arm_l=-60)
        sc.under.append(lambda img, d: zz_trail(d, W + 100, xs, FL - 60, 1.0)); sc.word("ZOOM!", 1500, 300, 130, ZIG, u - 3.6)
    elif u >= 4.6:
        q = u - 4.6
        kw = dict(laugh=4.8 < u < 5.4 or 7.0 < u < 8.6 or u > 11.4, arm=160 if 4.8 < u < 7.4 else (95 if u < 11.0 else 160), arm_l=-60 if u < 11.0 else -160, tilt=-14 * (1 - clamp(q / 0.4)), wink=5.4 < u < 6.4)
        zig_at(sc, MEETX, FL, **kw)
        if 7.4 < u < 11.6: sc.over.append(lambda img, d: bucket(d, MEETX - 140, FL - 230, 0.8, RED))
        if q < 0.5: sc.over.append(lambda img, d: sand_puffs(d, MEETX + 60, FL - 20, q / 0.5, 7))
        if q < 1.2: sc.word("SCREECH!", MEETX + 80, 330, 100, ORANGE, q)
        if 5.0 < u < 8.4: sc.ui.append(lambda img, d: ST.name_card(d, 1330, 220, "ZIGGY", "the Zebra!", u - 5.0, ZIG))
        if 11.4 < u: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)
        if u > 11.6: sc.over.append(lambda img, d: bucket(d, BX + 110, FL - 200, 0.7, RED))

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Z = sc.A["ziggy"]; Z.update(x=1250, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 3: Z.update(x=1250 + 160 * math.sin(ph * math.pi), zoom=1.0, run=1.0, laugh=False)
    def deco(img, d):
        for k in range(5):
            x = 200 + 380 * k + 20 * math.sin(t * 2 + k); y = 330 + 40 * math.sin(t * 1.7 + k)
            beachball(d, x, y, 46, t * 2 + k) if k % 2 == 0 else shell(d, x, y, 1.0, [(255, 170, 160), (255, 220, 150), (200, 170, 255)][k % 3])
        castle(d, 1650, FL + 10, 0.8, clamp((t - L1[0]["t0"]) / 30), True, t)
        if li == 7:
            for k in range(5): heart(d, 500 + 230 * k, 300 - 30 * math.sin(t * 3 + k), 28)
    sc.under.append(deco)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]
    sc.A["papa"].update(x=560, look=(30, 10)); sc.A["kid"].update(x=240, look=(30, 10))
    ts = [0.0, 1.0]; xs = [ZX, CNT_X[0] - 120]
    for k, st in enumerate(COUNT_C): ts += [st - 0.7, st - 0.1]; xs += [CNT_X[k] - 120, CNT_X[k] - 120]
    ts += [8.0, 9.0]; xs += [ZX, ZX]
    zx = float(np.interp(u, ts, xs)); moving = u < 9.0 and any(st - 0.7 < u < st - 0.1 for st in [1.0] + COUNT_C)
    Z.update(x=zx, run=1.0 if moving else 0.0, zoom=1.0 if moving else 0.0, mirror=False if u < 8.0 else True, feet=FL - (30 * abs(math.sin(u * 18)) if moving else 0))
    def shells(img, d):
        for k, st in enumerate(COUNT_C):
            if u >= st:
                y = 460 - 60 * pop(u - st, 0.3) if u < st + 0.3 else 400
                shell(d, CNT_X[k], y, 1.3, [(255, 170, 160), (255, 220, 150), (200, 170, 255), (170, 230, 210), (255, 190, 220)][k])
    sc.over.append(shells)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CNT_X[k] + 30, 290, 90, ZIG, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: shell(d, x, 108, 0.55)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 seashells!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Z.update(laugh=True, arm=160, arm_l=-160)

# ---------------- TRY 1: the big shovel -> HOLE PAPA ----------------
def sink(u):
    if u < DIG_U: return 0.0
    if u < STUCK_U: return 400 * ease(clamp((u - DIG_U) / (STUCK_U - DIG_U)))
    if u < OUT1_U: return 400
    return 400 * (1 - ease(clamp((u - OUT1_U) / 0.4)))
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 1, "THE BIG SHOVEL!", BLUE, None if u < 19.0 else False)
    Kd.update(x=220); sc.A["frog"].update(x=400); Z.update(x=1700)
    dep = sink(u); digging = DIG_U < u < STUCK_U
    P.update(x=HOLEX, feet=FL + dep, mirror=False, look=(20, 30), arm=95 + (50 * math.sin(u * 14) if digging else 0), arm_l=-60, noshadow=dep > 20)
    if dep > 20:
        w = 240
        sc.under.append(lambda img, d: d.ellipse([HOLEX - w, FL - 30, HOLEX + w, FL + 50], fill=SAND3, outline=OUTL, width=5))
        sc.under.append(lambda img, d: mound(d, HOLEX + 430, FL + 20, 380, 60 + 140 * min(1, dep / 400)))
        def cover(img, d):
            img.paste(BEACH.crop((HOLEX - w - 10, FL + 12, HOLEX + w + 10, H)), (HOLEX - w - 10, FL + 12))
            d.arc([HOLEX - w, FL - 30, HOLEX + w, FL + 50], 0, 180, fill=OUTL, width=5)
        sc.mid.append(cover)
    if u < DIG_U + 0.2 or digging:
        sy = min(FL - 330 + dep, FL - 160) + (40 * math.sin(u * 14) if digging else 0)
        sc.over.append(lambda img, d: shovel(d, HOLEX + 170, sy, 1.3, 0.5 + (0.5 * math.sin(u * 14) if digging else 0)))
    if digging:
        q = (u * 2.2) % 1.0; sc.over.append(lambda img, d: sand_puffs(d, HOLEX + 160, FL - 40, q, 6))
        if DIG_U < u < DIG_U + 2.0: sc.word("DIG! DIG!", 1150, 300, 110, BLUE, u - DIG_U)
        Kd.update(arm=150, arm_l=-40, brows=1 if u > 4.4 else 0)
    if STUCK_U < u < OUT1_U:
        P.update(brows=1, arm=170, arm_l=-170, mouth=0.6 if 9.2 < u < 10.6 else None, look=(0, -30))
        if P.get("mouth") is None: P.pop("mouth", None)
        if STUCK_U < u < STUCK_U + 3.0: sc.word("HOLE PAPA!", 1150, 230, 120, BROWN, u - STUCK_U)
        if u > 10.0: cheer(sc, "kid", u) if u < 11.6 else Kd.update(laugh=True, arm=170, arm_l=-170)
    if u > PULL_U - 1.2:
        zoom_to(sc, u, PULL_U - 1.2, PULL_U - 0.2, 1700, HOLEX + 280, arm=100 if u > PULL_U - 0.2 else 60, arm_l=-100 if u > PULL_U - 0.2 else -60, tilt=12 if PULL_U - 0.2 < u < OUT1_U else 0)
        if PULL_U < u < OUT1_U: sc.word("PULL!", HOLEX + 280, 330, 110, ZIG, u - PULL_U)
        if PULL_U - 0.8 < u < PULL_U + 0.6: sc.word("ZOOM!", 1500, 380, 110, ZIG, u - PULL_U + 0.8)
    if u > OUT1_U:
        q = u - OUT1_U; Z.update(x=HOLEX + 340 if q > 0.4 else HOLEX + 280 + 150 * q)
        P.update(feet=FL - 120 * math.sin(math.pi * clamp(q / 0.6)) if q < 0.6 else FL, arm=150, arm_l=-150, laugh=q > 1.4, brows=0)
        if q < 1.0: sc.word("POP!", HOLEX, 300, 130, ORANGE, q)
        Z.update(laugh=q > 1.0)
        if q > 4.0: cheer(sc, "kid", u)

# ---------------- TRY 2: water -> a BIG wave -> WAVE PAPA ----------------
P2X = 1000
def wave_h(u):
    if u < RISE_U: return 0.0
    if u < CRASH_U: return 520 * ease(clamp((u - RISE_U) / (CRASH_U - RISE_U - 0.4)))
    return 520 * (1 - clamp((u - CRASH_U) / 1.6))
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 2, "WATER!", AQUA, None if u < 19.0 else False)
    Kd.update(x=220); sc.A["frog"].update(x=400); Z.update(x=1700)
    wh = wave_h(u)
    P.update(x=P2X, mirror=False if u < CRASH_U else True, look=(20, 40) if u < 5.4 else (-30, 0))
    if u < CRASH_U:
        P.update(arm=60, arm_l=-60, feet=FL - abs(math.sin(u * 4)) * 6)
        sc.over.append(lambda img, d: bucket(d, P2X + 150, FL - 40, 0.7, RED, YEL, False, False))
        if wh > 4 and u < CRASH_U: sc.under.append(lambda img, d: wave_wall(d, P2X - 450, P2X + 650, 740 - wh, 760, t))
        if 3.4 < u: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9, look=(40, -20))
        if 5.4 < u < CRASH_U: P.update(brows=1, look=(30, -10))
        if 4.0 < u < CRASH_U: sc.word("UH-OH!", 500, 200, 110, RED, u - 4.0)
    elif u < DRAIN_U + 0.6:
        q = u - CRASH_U
        top = FL - 720 * (1 - clamp((q - 0.5) / 1.1)); sc.over.append(lambda img, d: wave_wall(d, P2X - 520, P2X + 700, top, FL + 30, t))
        if q < 1.0: sc.word("SPLASH!", 960, 220, 150, AQUA, q); sc.shake = 10 * (1 - q)
        P.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
    else:
        q = u - DRAIN_U - 0.6
        P.update(tint=((90, 170, 240), 0.25), arm=150 if q > 2.0 else 30, arm_l=-150 if q > 2.0 else -30, brows=1 if q < 2.0 else 0, laugh=q > 6.0)
        sc.wavepapa = True
        if 0.4 < q < 3.6: sc.word("WAVE PAPA!", 640, 230, 120, AQUA, q - 0.4)
        if q > 1.6: cheer(sc, "kid", u) if q < 3.6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.0: Z.update(laugh=True, arm=160, arm_l=-160)
        sc.under.append(lambda img, d: [d.ellipse([x - 90, FL - 10, x + 90, FL + 30], fill=(150, 200, 230)) for x in (P2X - 260, P2X + 300)])

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]; Z.update(x=1300)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "DIG!", 170, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "PAT, PAT!", 150, BROWN, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 10))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "SPLASH!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "DO IT WITH US!", u + 0.6, ZIG, y=300))
    for nm in ("kid", "papa", "ziggy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=95 + 50 * math.sin(u * 9), arm_l=-60, look=(0, 30))
        if 5.4 < u < 8.4: a_.update(arm=95, arm_l=-95, feet=FL - abs(math.sin(u * 10)) * 12, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))
    if 9.4 < u < 13.4:
        sc.over.append(lambda img, d: [d.ellipse([x - 20 + 30 * math.sin(u * 5 + x), 600 - 80 * ((u * 1.5 + x / 300) % 1) - 20, x + 20 + 30 * math.sin(u * 5 + x), 600 - 80 * ((u * 1.5 + x / 300) % 1) + 20], fill=SEA2, outline=OUTL, width=3) for x in range(200, 1800, 160)])

# ---------------- Froggy under one of 3 buckets (shell game) ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Z = sc.A["ziggy"]
    sc.A["papa"].update(x=640); Z.update(x=1700)
    # shuffle: buckets swap places while Ziggy zooms
    sh = [0, 1, 2]
    pos = [BKX[0], BKX[1], BKX[2]]
    if 4.4 < u < 8.0:
        k = int((u - 4.4) / 0.9); q = ((u - 4.4) % 0.9) / 0.9
        pairs = [(0, 1), (1, 2), (0, 2), (0, 1)]
        order = [0, 1, 2]
        for j in range(k):
            a_, b_ = pairs[j]; order[a_], order[b_] = order[b_], order[a_]
        a_, b_ = pairs[k % 4]
        xa, xb = BKX[a_], BKX[b_]
        for i in range(3):
            pos[order[i]] = BKX[i]
        ia, ib = order[a_], order[b_]
        pos[ia] = xa + (xb - xa) * ease(q); pos[ib] = xb + (xa - xb) * ease(q)
        hh = [0, 0, 0]; hh[ia] = -60 * math.sin(math.pi * q); hh[ib] = 30 * math.sin(math.pi * q)
    else: hh = [0, 0, 0]
    frog_b = 1                                  # Froggy's bucket ends in the middle
    if u >= 8.0: pos = [BKX[2], BKX[1], BKX[0]]
    lift = [0, 0, 0]
    if u > 11.0: lift[frog_b] = 120 * ease(clamp((u - 11.0) / 0.4))
    def bks(img, d):
        for i in range(3):
            bucket(d, pos[i], FL + 10 + hh[i] - lift[i], 1.1, [RED, BLUE, YEL][i], (255, 255, 255), True)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (BKX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.0: F.update(nodraw=True)
    else: F.update(nodraw=False, x=pos[frog_b], feet=FL + 5 - 60 * math.sin(math.pi * clamp((u - 11.0) / 0.5)), z=0)
    sc.mid.append(bks)
    if 4.4 < u < 8.0:
        zx = BKX[0] - 150 + (BKX[2] + 150 - BKX[0] + 150) * (0.5 + 0.5 * math.sin((u - 4.4) * 3))
        zig_at(sc, zx, FL - 30 * abs(math.sin(u * 16)), run=1.0, zoom=1.0, mirror=math.cos((u - 4.4) * 3) < 0, arm=60, arm_l=-60, z=7)
        sc.word("SHUFFLE!", 960, 220, 110, ZIG, u - 4.4)
    elif u >= 8.0: Z.update(x=1700, arm=95, arm_l=-60, laugh=u > 11.0, look=(-30, 10))
    if 8.4 < u < 11.0:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 8.4, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 8.6 + 0.3 * i: sc.word(lab, BKX[i], FL - 230, 90, [RED, BLUE, ORANGE][i], u - 8.6 - 0.3 * i)
    if 2.0 < u < 3.0: sc.word("HIDE!", BKX[1], 560, 90, GREEN, u - 2.0)
    if u > 11.0 and u < 12.4: sc.word("PEEK-A-BOO!", 700, 230, 100, GREEN, u - 11.0)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the GIANT bucket -> BUCKET PAPA (hook) ----------------
GBX = 900
def gb_x(u):
    """Papa's x while walking blind under the bucket (wobbles left and right)."""
    if u < FLIP_U: return GBX
    if u < OFF_U: q = u - FLIP_U; return GBX + 260 * math.sin(q * 0.9) + 40 * math.sin(q * 3.1)
    return GBX + 260 * math.sin((OFF_U - FLIP_U) * 0.9) + 40 * math.sin((OFF_U - FLIP_U) * 3.1)
def giant_bucket_over(d, x, feet, t, wob=0.0):
    hy = B.head_y(PS, feet); top = hy - 250 * PS - 30; base = feet - 190
    rot = 0.06 * math.sin(t * 6) * wob
    wt, wb = 190, 260; ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): cx_, cy_ = x, (top + base) / 2; return (cx_ + px * ca - py * sa, cy_ + px * sa + py * ca)
    hh = (base - top) / 2
    pts = [R(-wt, -hh), R(wt, -hh), R(wb, hh), R(-wb, hh)]
    d.polygon(pts, fill=RED, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=7)
    d.line([R(-wt - (wb - wt) * 0.7, hh * 0.4), R(wt + (wb - wt) * 0.7, hh * 0.4)], fill=YEL, width=26)
    d.line([R(-wb + 10, hh - 10), R(wb - 10, hh - 10)], fill=(200, 40, 40), width=14)
    d.arc([R(-wb, hh - 60)[0], R(0, hh - 60)[1], R(wb, hh)[0], R(0, hh + 130)[1]], 20, 160, fill=OUTL, width=8)
    for k in range(4):     # sand spilling off
        px, py = R(-wt + 60 + 90 * k, -hh); d.ellipse([px - 18, py - 30 + 6 * math.sin(t * 5 + k), px + 18, py], fill=SAND2, outline=SAND3, width=2)
def sand_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 230 * s
    castle(d, x, top + 30, 0.55, 1.0, True, t)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 3, "THE GIANT BUCKET!", RED, None if u < 20.0 else False)
    Kd.update(x=220, look=(30, -10)); sc.A["frog"].update(x=400); Z.update(x=1720)
    x = gb_x(u)
    if u < FLIP_U: sc.under.append(lambda img, d: mound(d, GBX + 620, FL + 20, 300, 110))
    if u < FILL_U:
        P.update(x=GBX, arm=95, arm_l=-60, mirror=False, look=(30, 20))
        sc.under.append(lambda img, d: bucket(d, GBX + 330, FL + 10, 2.0, RED, YEL, False, False))
    elif u < LIFT_U:
        P.update(x=GBX, arm=95 + 30 * math.sin(u * 10), arm_l=-60, mirror=False, look=(30, 20))
        sc.under.append(lambda img, d: bucket(d, GBX + 330, FL + 10, 2.0, RED, YEL, False, True))
        sc.word("FILL IT UP!", 1300, 330, 90, BROWN, u - FILL_U)
    elif u < FLIP_U:
        q = (u - LIFT_U) / (FLIP_U - LIFT_U)
        P.update(x=GBX, arm=170, arm_l=-170, mouth=0.4, brows=1, look=(0, -40), feet=FL - 10 * math.sin(u * 20))
        hy = B.head_y(PS, FL)
        bx_, by_ = GBX + 330 * (1 - q), FL + 10 - (FL + 10 - (hy - 120)) * ease(q)
        sc.over.append(lambda img, d: bucket(d, bx_, by_, 2.0, RED, YEL, q > 0.5, q <= 0.5))
        if q > 0.4: sc.word("WOBBLE...", 1300, 300, 90, RED, u - LIFT_U - 0.5)
    elif u < OFF_U:
        q = u - FLIP_U
        P.update(x=x, arm=95 + 20 * math.sin(u * 5), arm_l=-95 - 20 * math.sin(u * 5), mirror=math.cos(q * 0.9) < 0, feet=FL - abs(math.sin(u * 5)) * 14, tilt=6 * math.sin(u * 3))
        sc.mid.append(lambda img, d: giant_bucket_over(d, x, P["feet"], t, 1.0))
        sc.bucketpapa = True
        if q < 0.8: sc.word("THUNK!", x, 260, 130, RED, q); sc.shake = 8 * (1 - q / 0.8)
        if 1.4 < q < 4.4 and not sc.hook: sc.word("BUCKET PAPA!", 640, 200, 120, RED, q - 1.4)
        if 2.0 < q: cheer(sc, "kid", u) if u < 11.0 else Kd.update(arm=150, arm_l=-150, laugh=True)
        if u > ZIG3_U - 1.0: zoom_to(sc, u, ZIG3_U - 1.0, ZIG3_U, 1720, x + 380, arm=150, arm_l=-60, z=7)
        if ZIG3_U < u: sc.word("ZIG-ZAG!", 1500, 330, 100, ZIG, u - ZIG3_U)
    else:
        q = u - OFF_U
        P.update(x=x, arm=150, arm_l=-150, laugh=q > 1.6, brows=1 if q < 1.0 else 0, mirror=True)
        sc.sandhat = True
        zig_at(sc, x + 380, FL, arm=170, arm_l=-60, laugh=True)
        if q < 0.9:
            yb = B.head_y(PS, FL) - 260 - 500 * q; sc.over.append(lambda img, d: bucket(d, x + 250, yb, 2.0, RED, YEL, True))
            sc.word("POP!", x, 280, 130, ORANGE, q)
        if 3.2 < q < 6.0: sc.word("CASTLE PAPA!", 640, 220, 110, BROWN, q - 3.2)
        if q > 3.8: cheer(sc, "kid", u)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: shiny shells -> SEAGULL PAPA ----------------
P4X = 900
GULL_SPOTS = [(-95, 345), (95, 345), (0, 262), (-285, 650), (285, 650)]
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Z = sc.A["ziggy"]
    badge_ui(sc, 4, "SHINY SHELLS!", PINK, None if u < 17.0 else False)
    Kd.update(x=240); sc.A["frog"].update(x=420); Z.update(x=1620)
    P.update(x=P4X, mirror=False, look=(30, -10))
    hy = B.head_y(PS, FL)
    if u < GULL_U:
        P.update(arm=170, arm_l=-60, laugh=u < 2.6)
        sc.over.append(lambda img, d: [shell(d, P4X + 160 + 40 * k, hy - 260 - 20 * k, 0.8, (255, 225, 120)) for k in range(3)])
        sc.over.append(lambda img, d: [d.line([(P4X + 180 + 50 * k, hy - 330), (P4X + 200 + 50 * k, hy - 360)], fill=(255, 255, 255), width=5) for k in range(3)] if int(u * 4) % 2 else None)
        if u > 3.0: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9, look=(40, -40))
        for k in range(5):
            if u > 2.6: gx_, gy_ = W + 120 - 260 * (u - 2.6) * (1 + 0.3 * k), 150 + 60 * k; sc.over.append(lambda img, d, gx_=gx_, gy_=gy_: gull(d, gx_, gy_, 0.9, t + k, True, True))
    else:
        q = u - GULL_U
        P.update(arm=170 if q < 2.6 else 95, arm_l=-170 if q < 2.6 else -95, mouth=0.9 if q < 2.6 else None, brows=1 if q < 4.0 else 0, laugh=q > 6.0,
                 x=P4X + (120 * math.sin(q * 6) if q < 2.6 else 0), feet=FL - (abs(math.sin(q * 8)) * 20 if q < 2.6 else 0))
        if P.get("mouth") is None: P.pop("mouth", None)
        px = P["x"]
        def gulls(img, d):
            for k, (dx, dy) in enumerate(GULL_SPOTS):
                land = LAND_U - GULL_U + 0.25 * k
                if q < land:
                    ang = q * 2.2 + k * 1.3; gx_ = px + 380 * math.cos(ang); gy_ = hy - 200 + 160 * math.sin(ang)
                    gull(d, gx_, gy_, 0.85, t + k, True, math.sin(ang) > 0)
                else:
                    gull(d, px + dx, dy, 0.85, t + k, False, k % 2 == 0)
        sc.over.append(gulls)
        if q < 2.4: sc.word("SQUAWK!", 1350, 300, 110, (120, 130, 150), q)
        if q > LAND_U - GULL_U + 1.6 and q < LAND_U - GULL_U + 4.6: sc.word("SEAGULL PAPA!", 640, 160, 110, (110, 120, 145), q - (LAND_U - GULL_U + 1.6))
        if q > 5.0: cheer(sc, "kid", u) if q < 7.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 7.4: Z.update(laugh=True, arm=160, arm_l=-160)
        if u > 15.4:
            for k in range(5):
                qq = u - 15.6 - 0.2 * k
                if qq > 0: sc.over.append(lambda img, d, qq=qq, k=k: gull(d, px + 200 + 600 * qq, hy - 300 - 300 * qq - 40 * k, 0.8, t + k, True, False))

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["ziggy"].update(look=(-10, 20), brows=2, x=1250)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30)
    sc.A["frog"].update(x=230)
    sc.under.append(lambda img, d: d.ellipse([1450, FL - 60, 1800, FL + 30], fill=SAND2, outline=OUTL, width=4))
    sc.under.append(lambda img, d: bucket(d, 1560, FL + 20, 0.8, RED, YEL, True))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Z = sc.A["ziggy"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    Z.update(x=1250, arm=150, arm_l=-40, look=(-10, 10))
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
    if u < 1.0: Z.update(zoom=1.0)
    if 1.0 < u < 3.6: Z.update(arm=110, arm_l=-30, mouth=0.3)
    elif 3.6 <= u < 5.4: Z.update(arm=95 + 40 * math.sin(u * 10), arm_l=-95, laugh=True)
    elif 5.4 <= u < 7.4: Z.update(arm=95, arm_l=-60); sc.over.append(lambda img, d: bucket(d, 1250 + 130, FL - 220, 0.5, BLUE))
    elif 7.4 <= u < 10.6: Z.update(arm=170, arm_l=-170, laugh=True)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if 14.8 < u < 17.0: P.update(arm=95 + 40 * math.sin(u * 10), arm_l=-60)
    if u > 18.2: Z.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t)
    n = sum(1 for x in GL_T if t >= x)
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["ziggy"].update(x=1740, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    XS = [850 + 76 * k for k in range(10)]
    def towers(img, d):
        for k, ht in enumerate(GL_T):
            if t < ht: continue
            q = clamp((t - ht) / 0.3); hh = (150 + 30 * (k % 3)) * pop(t - ht, 0.3)
            d.rectangle([XS[k] - 32, FL + 10 - hh, XS[k] + 32, FL + 10], fill=SAND3, outline=OUTL, width=4)
            for c in range(2): d.rectangle([XS[k] - 32 + c * 44, FL + 10 - hh - 18, XS[k] - 12 + c * 44, FL + 10 - hh], fill=SAND3, outline=OUTL, width=3)
            d.rounded_rectangle([XS[k] - 10, FL + 10 - hh + 22, XS[k] + 10, FL + 10 - hh + 46], radius=8, fill=BROWN)
            if k % 2 == 0: d.line([(XS[k], FL + 10 - hh - 18), (XS[k], FL - hh - 70)], fill=OUTL, width=4); d.polygon([(XS[k], FL - hh - 70), (XS[k] + 34, FL - hh - 58), (XS[k], FL - hh - 46)], fill=[RED, BLUE, YEL, PINK, GREEN][(k // 2) % 5], outline=OUTL)
    sc.under.append(towers)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), XS[k], 440 if k % 2 == 0 else 330, 90, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: d.rectangle([x - 16, 80, x + 16, 112], fill=SAND, outline=OUTL, width=3)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the beach ball away ----------------
TBX = 1150
def ball_x(u): return TBX + (0 if u < ROLLC_U else 60 * (u - ROLLC_U) ** 2 + 80 * (u - ROLLC_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Z = sc.A["ziggy"]
    Z.update(x=1700)
    x = ball_x(u); r = 110; rot = (x - TBX) / r
    if u < HOPC_U: cheer(sc, "kid", u) if u < 2.0 else None
    elif u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), (x, FL - 2 * r), (u - HOPC_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 400:
        sc.mid.append(lambda img, d: beachball(d, x, FL - r + 10, r, rot))
        if u > HOPC_U + 0.9: F.update(x=x, feet=FL - 2 * r + 20 + 6 * math.sin(t * 10), z=6, noshadow=True, s=0.45)
        if u > ROLLC_U: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 220, FL - 140, 1, 2, 100))
    else: F.update(nodraw=True)
    if ROLLC_U - 0.4 < u < ROLLC_U + 2.0:
        sc.over.append(lambda img, d: [d.arc([600 + 150 * k - 200 * (u - ROLLC_U), 300 + 60 * k, 900 + 150 * k - 200 * (u - ROLLC_U), 420 + 60 * k], 200, 340, fill=(255, 255, 255), width=8) for k in range(3)])
        sc.word("WHOOSH! WIND!", 700, 230, 100, AQUA, u - ROLLC_U + 0.4)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: Z.update(arm=170, arm_l=-60, laugh=True)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=1150 + 900 * ease(clamp((u - 15.4) / 2.0)))
        Z.update(x=1700 + 500 * ease(clamp((u - 14.4) / 1.0)), run=1.0, zoom=1.0, mirror=False)

# ---------------- chase along the shore ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_ball(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_ball(sc, x, t, scroll):
    r = 110; rot = (x + scroll) / r
    sc.mid.append(lambda img, d: beachball(d, x, FL - r + 10, r, rot))
    sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 220, FL - 140, 1, 2, 100))
    return sc.actor("frog", "frog", x, FL - 2 * r + 20 + 6 * math.sin(t * 10), 0.45, z=6, noshadow=True)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_ball(u); frog_ball(sc, sx, t, sc.scroll)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(CASTLE_U); bu = CASTLE_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: castle(d, xb, FL + 10, 0.8, 1.0, True, t))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, TEAL, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(UMB_U); gu = UMB_U + PAPA_LAG
    if -600 < xg < W + 600: sc.mid.append(lambda img, d: umbrella(d, xg, FL + 10, 1.25, -0.5, (RED, (255, 255, 255))))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(WAVE_U); tu = WAVE_U + PAPA_LAG
    if tu - 1.6 < u < tu + 1.6:
        wq = (u - tu + 1.6) / 3.2; top = FL - 600 * math.sin(math.pi * wq)
        sc.over.append(lambda img, d: wave_wall(d, PXC - 700, PXC + 300, top, FL + 30, t))
        if tu - 0.2 < u < tu + 1.4: sc.word("SPLASH!", PXC + 300, 240, 120, AQUA, u - tu + 0.2)
    if u > tu + 0.4: P.update(tint=((90, 170, 240), 0.2 * (1 - clamp((u - tu - 0.4) / 8))))
    xs = at(CHAIR_U); su = CHAIR_U + PAPA_LAG
    if -500 < xs < W + 500: sc.back.append(lambda img, d: lifeguard(d, xs + 180, FL + 10, 1.0))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u < su - 0.3 and -500 < xs < W + 500: sc.back.append(lambda img, d: bucket(d, xs + 180, FL + 10 - 440, 0.8, RED, YEL, False))
    elif su - 0.3 <= u < su + 0.5:
        fq = (u - su + 0.3) / 0.8; fx_, fy_ = arc((xs + 180, FL + 10 - 440), (PXC + 30 * math.sin(u * 1.3), B.head_y(PS, FL) - 180 * PS), fq, 120)
        sc.over.append(lambda img, d: bucket(d, fx_, fy_, 0.8, RED, YEL, fq > 0.5))
    if u > su + 0.5: sc.buckethat = True
    zx = PXC + 330 + 20 * math.sin(u * 2); zkw = dict(run=1.0, zoom=1.0, mirror=False, z=3)
    if 39.4 < u:
        zx = PXC + 330 + (WX + 230 - PXC - 330) * ease(clamp((u - 39.6) / 1.2)) + 20 * math.sin(u * 2); zkw["z"] = 7
        if u < 41.0: sc.word("ZIG-ZAG... ZOOM!", 1300, 250, 90, ZIG, u - 39.4)
        if u < 42.0: sc.under.append(lambda img, d: zz_trail(d, PXC + 330, zx, FL - 60, 1.0))
    zig_at(sc, zx, FL - abs(math.sin(u * 9)) * 20, **zkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT BALL!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_ball(min(u + 2.0, 44.0)), WX + 300); frog_ball(sc, sx, t, sc.scroll)
    papa_runner(sc, u); kid_runner(sc, u); sc.buckethat = True
    zig_at(sc, PXC + 330, FL, run=1.0, zoom=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            for j in range(3):
                x_, y_ = cx - 40 * s + 40 * j * s, cy - 10 * s + 20 * (j % 2) * s
                d.polygon([(x_, y_ - 50 * s), (x_ - 26 * s, y_ + 6 * s), (x_ + 26 * s, y_ + 6 * s)], fill=SEA2)
                d.ellipse([x_ - 26 * s, y_ - 20 * s, x_ + 26 * s, y_ + 30 * s], fill=SEA2, outline=OUTL, width=3)
        elif i == 1:
            d.rounded_rectangle([cx - 45 * s, cy - 70 * s, cx + 45 * s, cy + 70 * s], radius=int(12 * s), fill=(255, 170, 60), outline=OUTL, width=4)
            d.rectangle([cx - 45 * s, cy - 70 * s, cx + 45 * s, cy - 40 * s], fill=(255, 255, 255), outline=OUTL, width=3)
            d.line([(cx + 20 * s, cy - 100 * s), (cx + 10 * s, cy - 50 * s)], fill=RED, width=max(3, int(8 * s)))
        else:
            d.polygon([(cx - 70 * s, cy + 60 * s), (cx + 60 * s, cy - 70 * s), (cx + 80 * s, cy - 50 * s), (cx - 50 * s, cy + 80 * s)], fill=(250, 250, 255), outline=OUTL)
            for j in range(5): d.line([(cx - 40 * s + 24 * j * s, cy + 30 * s - 24 * j * s), (cx - 10 * s + 24 * j * s, cy + 60 * s - 24 * j * s)], fill=(200, 205, 220), width=3)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What makes sand stick?", 96, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Water"), ("B", "Juice"), ("C", "Feathers")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "WATER makes it stick!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Ziggy zooms and catches the ball ----------------
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "beach"; r = 110
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (TOWX - 420 - 1100) * (1 - (1 - q) ** 2)
    else: bx = TOWX - 420
    sc.under.append(lambda img, d: d.polygon([(TOWX - 170, FL - 20), (TOWX + 170, FL - 30), (TOWX + 190, FL + 30), (TOWX - 190, FL + 34)], fill=(255, 205, 60), outline=OUTL))
    sc.under.append(lambda img, d: [d.line([(TOWX - 130 + 70 * k, FL - 22), (TOWX - 140 + 70 * k, FL + 32)], fill=(255, 255, 255), width=10) for k in range(4)])
    sc.mid.append(lambda img, d: beachball(d, bx, FL - r + 10, r, bx / r))
    top = (bx, FL - 2 * r + 20)
    if u < STOP_U + 0.3: sc.actor("frog", "frog", top[0], top[1], 0.45, z=6, noshadow=True)
    else:
        q = u - STOP_U - 0.3; fx, fy = arc(top, (TOWX, FL - 10), clamp(q / 0.6), 260)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 10 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45 if q < 0.6 else FS, z=6, noshadow=True)
        if 0.6 < q < 1.8: sc.word("FLOP!", 1100, 300, 110, PINK, q - 0.6)
        if 1.8 < q < 3.8: sc.word("SOFT LANDING!", 960, 300, 100, GREEN, q - 1.8)
    if u < GRAB_U:
        zx = 200 + (bx - 200 - 200) * ease(u / GRAB_U); zig_at(sc, zx, FL - 30 * abs(math.sin(u * 16)), mirror=False, run=1.0, zoom=1.0, arm=60, arm_l=-60, z=7)
        sc.under.append(lambda img, d: zz_trail(d, 0, zx, FL - 60, 1.0))
    else:
        zig_at(sc, bx - 200, FL, mirror=False, arm=95 if u < STOP_U else 150, arm_l=-95 if u < STOP_U else -150, laugh=u > STOP_U + 1.0, tilt=15 if u < STOP_U else 0, z=7)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1100, 380, 100, ZIG, u - GRAB_U)
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.buckethat = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1400 + 90 * k, 600 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, ZIGGY, GO!", u + 0.6, ZIG, y=300))

# ---------------- the BIGGEST sandcastle, all together ----------------
@v
def V_castle(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(x=560); sc.A["kid"].update(x=260); sc.A["ziggy"].update(x=1700); sc.A["frog"].update(x=420)
    k = clamp((u - 1.4) / 11.0)
    sc.under.append(lambda img, d: castle(d, 1150, FL + 10, 1.6, k, True, t))
    if u < 12.6:
        for nm in ("kid", "papa", "ziggy"): sc.A[nm].update(arm=95 + 45 * math.sin(u * 9 + len(nm)), arm_l=-60, look=(30, 20) if nm != "ziggy" else (-30, 20))
        if int(u * 2.4) % 2 == 0: sc.over.append(lambda img, d: sand_puffs(d, 1150, FL - 300 * k, (u * 2.4) % 1, 5))
        for j, (lab, st) in enumerate((("WET SAND!", 3.0), ("PAT, PAT!", 5.2), ("SMALL BUCKETS!", 7.4), ("TOGETHER!", 9.6))):
            if st < u < st + 1.8: sc.word(lab, 1150, 230, 100, [AQUA, BROWN, RED, ZIG][j], u - st)
    else:
        for nm in ("kid", "papa", "ziggy"): cheer(sc, nm, u)
        sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "TA-DA!", 160, pop(u - 12.8, 0.3)))
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (u - 12.8) * 0.6, 40, seed=3))

@v
def V_wave(sc):
    u, t = sc.u, sc.t; cast(sc)
    for i, (nm, x) in enumerate((("kid", 300), ("papa", 700), ("ziggy", 1150))):
        ph = u * 4 - i * 0.9; sw = math.sin(ph)
        sc.A[nm].update(x=x + 30 * math.sin(ph * 0.5), arm=95 + 70 * sw, arm_l=-95 + 70 * sw, laugh=True, feet=FL - abs(sw) * 26, tilt=10 * sw)
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.under.append(lambda img, d: [d.arc([160 + 320 * k - 140, 560 - 50 * math.sin(u * 4 - k), 160 + 320 * k + 140, 680 - 50 * math.sin(u * 4 - k)], 200, 340, fill=FOAM, width=14) for k in range(7)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "WAVE DANCE!", u + 0.4, AQUA, y=300))
    for j, st in enumerate((2.0, 5.0, 8.0, 11.0)):
        if st < u < st + 1.4: sc.word("SWOOSH!", 1400, 200, 110, AQUA, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        a_ = sc.A[nm]; a_.update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["ziggy"].update(x=1150 + 80 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.under.append(lambda img, d: castle(d, 1620, FL + 10, 1.1, 1.0, True, t))
    sc.over.append(lambda img, d: beachball(d, 300 + 1300 * ((t * 0.12) % 1), 220 + 60 * abs(math.sin(t * 2.5)), 60, t * 3))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BEACH PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["ziggy"].update(x=1150, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Ziggy will be back! Zig-zag... ZOOM!", 70, ZIG, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["ziggy"].update(zoom=1.0, laugh=False, arm=60, arm_l=-60)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = te = TL[beat] + u
    sc.bg = "beach"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.wavepapa = False; sc.sandhat = False; sc.buckethat = False; sc.bucketpapa = False
    V[beat](sc)
    img = BEACH.copy() if sc.bg == "beach" else strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    shore(d, t)
    if sc.bg == "beach":
        for k in range(2):
            gx_ = (300 + 700 * k + 80 * t) % (W + 400) - 200; gull(d, gx_, 120 + 50 * k + 10 * math.sin(t * 2 + k), 0.5, t + k, True, False)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 20 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, SAND3)
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.wavepapa: seaweed_hat(d, a, t); drips(d, a, t)
            if sc.sandhat: sand_hat(d, a, t)
            if sc.buckethat: bucket(d, a["x"], B.head_y(a["s"], a["feet"]) - 180 * a["s"], 0.8, RED, YEL, True)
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
                if a_.get("nodraw") and who == "frog": hx, hy = BKX[1], FL - 320
                elif who == "papa" and sc.bucketpapa: hx, hy = a_["x"], B.head_y(PS, a_["feet"]) - 300
                else: hx, hy = ST.head_top(a_)
                hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.sandhat or sc.buckethat or sc.wavepapa): hy -= 110
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1000, 520
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "BUCKET PAPA!", RED, rw_txt="Earlier that morning...")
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
def _beach_bg(cx, cy, blur=3):
    img = BEACH.copy(); d = ImageDraw.Draw(img); shore(d, 0.4)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img

def thumb_a(path):
    """BUCKET PAPA?! - a giant red bucket with only Papa's legs sticking out, walking blind; Ziggy zooms in, Barsy laughs."""
    img = _beach_bg(960, 560); d = ImageDraw.Draw(img)
    for k in range(3): gull(d, 1100 + 230 * k, 200 + 60 * (k % 2), 0.9, k * 0.7, True, True)
    PF = 1075
    _stick(img, B.char_layer("papa", 0.9, arm=110, arm_l=-110, mirror=True), 900, PF, 14, rot=-5); d = ImageDraw.Draw(img)
    hy = B.head_y(0.9, PF); top = hy - 250 * 0.9 - 30; base = PF - 215
    pts = [(900 - 240, top), (900 + 240, top), (900 + 330, base), (900 - 330, base)]
    W2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); wd = ImageDraw.Draw(W2); wd.polygon(pts, fill=(255, 255, 255, 255)); W2 = W2.filter(ImageFilter.MaxFilter(29)); img.paste(W2, (0, 0), W2); d = ImageDraw.Draw(img)
    d.polygon(pts, fill=RED, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=9)
    d.line([(900 - 285, top + (base - top) * 0.5), (900 + 285, top + (base - top) * 0.5)], fill=YEL, width=34)
    for k in range(5): d.ellipse([900 - 200 + 90 * k - 26, top - 40, 900 - 200 + 90 * k + 26, top + 4], fill=SAND2, outline=SAND3, width=3)
    B.big_text(d, (900, top + (base - top) * 0.72), "?!", 150, YEL, 1.0)
    for k in range(3): d.arc([900 - 420 - 40 * k, 560 - 40 * k, 900 - 300 - 40 * k, 780 + 40 * k], 120, 240, fill=(255, 255, 255), width=10)
    S.ziggy_sticker(img, 0.52, 1600, 1080, 14, t=0.3, run=1.0, zoom=1.0, arm=60, arm_l=-60, mouth=0.9, mirror=True); d = ImageDraw.Draw(img)
    zz_trail(d, 1950, 1760, 900, 1.0)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BUCKET", "PAPA?!"], 330, 30, [170, 190], [(255, 255, 255), RED])
    B.bubble(d, 1640, 90, "WHERE AM I?", RED, 1.0)
    return S.thumb_save(img, path)

def thumb_b(path):
    """WAVE PAPA - a huge wave crashing over Papa (seaweed hat, fish), Barsy + Ziggy shocked."""
    img = _beach_bg(960, 500); d = ImageDraw.Draw(img)
    wave_wall(d, 400, 1600, 120, 1080, 0.4)
    L = B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=175, arm_l=-175)
    arr = np.array(L).astype(np.float32); arr[..., :3] = arr[..., :3] * 0.8 + np.array((90, 170, 240), np.float32) * 0.2; L = Image.fromarray(arr.astype(np.uint8))
    _stick(img, L, 960, 1180, 14); d = ImageDraw.Draw(img)
    seaweed_hat(d, dict(x=960, feet=1180, s=0.95), 0.3); drips(d, dict(x=960, feet=1180, s=0.95), 0.3, 10)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.ziggy_sticker(img, 0.5, 1700, 1080, 14, t=0.2, shock=True, arm=170, arm_l=-60, brows=1); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WAVE", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), AQUA])
    B.bubble(d, 1700, 90, "SPLASH!", AQUA, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """WHO'S THAT?! - Ziggy zooming in a zig-zag trail across the sand, Barsy + Papa amazed, footprints."""
    img = _beach_bg(1100, 560); d = ImageDraw.Draw(img)
    pts = [(2000 - 160 * j, 860 + (60 if j % 2 else -60)) for j in range(8)]
    d.line(pts, fill=(255, 255, 255), width=46, joint="curve"); d.line(pts, fill=LIME, width=28, joint="curve")
    S.ziggy_sticker(img, 0.95, 1080, 1100, 16, t=0.3, run=1.0, zoom=1.0, arm=60, arm_l=-60, laugh=True, mirror=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(30, -20)), 230, 1120, 12, rot=6)
    _stick(img, B.char_layer("papa", 0.66, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(30, -20)), 1700, 1140, 12, rot=-4); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHO'S", "THAT?!"], 330, 30, [190, 190], [(255, 255, 255), ZIG])
    B.bubble(d, 1700, 90, "ZOOM!", ZIG, 1.25)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_beach_day_mix_up", (W, H))
