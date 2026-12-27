"""Papa's Present Wrapping Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-22, second long video of the day, Dex returns;
Tula and Ziggy visit at the end).
Setting: AT HOME - a cozy living room on a snowy holiday morning (striped wall, snowy window, a decorated tree, the front
door, a wrapping table) and a scrolling SNOWY street outside for the sled chase (houses with snowy roofs, pines, snowmen).
Story: we wrap presents for our friends! PLAN box / paper / tape / bow = SURPRISE -> ding-dong, a wiggling present at the
door... SURPRISE, it's Dex! -> SONG 1 "Wrap It Up" -> Dex counts 5 bows -> TRY 1 the tape goes wild = TAPE PAPA ->
TRY 2 the paper roll rolls away and wraps him = PAPER PAPA -> call & response FOLD! TAPE! BOW! -> which present is
Froggy in? -> TRY 3 Papa climbs into the BIG box, the lid flops shut... POP! = PRESENT PAPA with a bow on his head
(hook) -> sub BONK -> TRY 4 the bow bag bursts, bows rain on him = BOW PAPA -> sad -> Dex: FOLD the paper / a LITTLE
tape / ONE bow on top / TOGETHER -> SONG 2 "Ten Little Bows" -> TWIST Froggy rides the present on the sled out of the
door -> CHASE in the snow (snow pile HOP, snowy branch DUCK, ice SLIDE, mailbox BONK + snow hat) -> QUIZ "What goes on top
of a present?" -> Dex grabs the sled rope, POOF into a snow pile, Froggy: SURPRISE! -> wrap together, ding-dong: Tula and
Ziggy come for their presents -> wiggle-wrap dance -> reprise party -> outro.
Hook (first 5 s): PRESENT PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk, plop, clack, squeak = TY.whoa, TY.chimes, TY.bonk, TY.plop, TY.clack, TY.squeak

W, H = 1920, 1080
FL = 950
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
DX, DS = 1500, 0.36
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); TEAL = (20, 140, 155); LIME = (95, 165, 20)
SNOW = LT.SNOW; PINE = LT.PINE; TAPE = (250, 240, 200)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
GIFT = [((70, 150, 235), RED), ((235, 80, 80), YEL), ((80, 190, 110), RED), ((180, 110, 220), YEL), ((255, 170, 60), BLUE)]

mel = S.mel
SONG1 = [
    mel("Pa ~per, rib ~bon, box and bow,", "G4 A4 C5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Wrap a pres ~ent, here we go!", "A4 B4 D5 E5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Fold the cor ~ners, nice and neat,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Dex goes ti ~ny roar, so sweet!", "D5 F5 A5 A5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Tape it here and tape it there,", "E5 E5 E5 D5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pres ~ents, pres ~ents ev ~'ry ~where!", "F5 F5 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Wrap it up, it's fun to do,", "G5 A5 G5 F5 E5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pres ~ents just for me and you!", "C5 D5 E5 G5 F5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, bows so big and bright,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, tie them nice and tight!", "D5 F5 A5 A5 B5 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, red and blue and green,", "E5 G5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Pret ~tiest bows you've ev ~er seen!", "F5 E5 D5 C5 D5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, a pink one too,", "A5 G5 F5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, a bow for you!", "G5 F5 E5 E5 D5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten lit ~tle bows, one, two, three,", "C6 C6 A5 G5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Pres ~ents un ~der ev ~'ry tree!", "A5 G5 E5 D5 E5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Wrap ~ping fun with Dex, hoo ~ray!", "E5 F5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 112, 120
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
POUR_U, GROW_U, BURST_U, TUL3_U, OFF_U = 1.4, 3.4, 7.0, 13.0, 14.6          # try3
HOOK_BEAT, HOOK_U = "try3", BURST_U + 1.6
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Presents for our friends!"), ("open", 3.6, "papa", "I'm a wrapping champ!"), ("open", 6.4, "kid", "Paper, tape, bows!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "First a box, then paper..."), ("plan", 4.4, "kid", "...tape and a bow!"), ("plan", 8.4, "star", "A big surprise!"),
    ("meet", 0.6, "kid", "Ding-dong! A present!"), ("meet", 2.8, "papa", "It's wiggling!"), ("meet", 5.0, "kid", "SURPRISE! It's Dex!"),
    ("meet", 6.6, "dex", "Tiny... ROAR!"), ("meet", 9.6, "dex", "I came to help!"), ("meet", 12.6, "kid", "Yay, Dex!"),
    ("count", 0.6, "dex", "Let's count bows!"), ("count", 9.0, "kid", "FIVE bows!"),
    ("try1", 0.6, "papa", "First, the tape!"), ("try1", 4.0, "kid", "Papa, it's so long!"), ("try1", 8.4, "papa", "Whoa! Sticky!"),
    ("try1", 11.6, "dex", "A TAPE PAPA!"), ("try1", 16.2, "kid", "Sticky, sticky Papa!"), ("try1", 18.4, "papa", "I meant to do that!"),
    ("try2", 0.6, "papa", "Now the paper!"), ("try2", 4.0, "kid", "It's rolling away!"), ("try2", 11.4, "kid", "Papa is all wrapped!"),
    ("try2", 13.6, "dex", "A PAPER PAPA!"), ("try2", 16.6, "papa", "Unwrap me, please!"),
    ("callresp", 0.6, "dex", "Wrap with us!"), ("callresp", 4.6, "dex", "Now TAPE!"), ("callresp", 8.6, "kid", "And a BOW!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "dex", "He's in a present!"), ("froggy", 7.0, "dex", "Which one is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "The BIG box! Easy!"), ("try3", 3.8, "kid", "Papa, where are you?"), ("try3", 5.4, "papa", "It's dark in here!"),
    ("try3", 10.4, "kid", "Papa is a PRESENT!"), ("try3", 12.4, "dex", "Pull the ribbon!"), ("try3", 15.6, "papa", "Thank you, Dex!"), ("try3", 18.6, "kid", "A bow on Papa!"),
    ("try4", 0.6, "papa", "Bows! Lots of bows!"), ("try4", 3.6, "kid", "Papa, the bag!"), ("try4", 10.4, "kid", "A BOW PAPA!"),
    ("try4", 12.4, "dex", "So pretty, Papa!"), ("try4", 15.4, "papa", "Am I a present?"),
    ("sad", 1.0, "papa", "Wrapping is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "dex", "I know wrap tricks!"), ("lesson", 3.6, "dex", "Fold it, a little tape..."), ("lesson", 7.2, "dex", "...one bow on top!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "dex", "Let's count bows!"),
    ("twist", 0.6, "kid", "So many presents!"), ("twist", 2.6, "frog", "Ribbit! Sled ride!"), ("twist", 5.6, "kid", "Froggy! The sled!"),
    ("twist", 8.6, "papa", "It's sliding away!"), ("twist", 11.6, "dex", "Follow that sled!"), ("twist", 13.8, "dex", "Tiny ROAR... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "dex", "Snow pile! HOP!"), ("chase", 12.4, "kid", "A snowy branch!"),
    ("chase", 16.6, "dex", "DUCK!"), ("chase", 22.0, "kid", "Ice! Uh-oh!"), ("chase", 27.4, "papa", "Slippy!"),
    ("chase", 31.4, "dex", "The mailbox! Look out!"), ("chase", 36.6, "papa", "A snow hat!"), ("chase", 39.4, "dex", "Tiny... ROAR!"),
    ("chase", 44.0, "kid", "Almost there!"),
    ("land", 0.8, "kid", "Go, Dex, go!"), ("land", 2.4, "dex", "Got the rope!"), ("land", 5.8, "frog", "Ribbit! Surprise!"),
    ("land", 10.8, "papa", "Hooray for Dex!"), ("land", 14.2, "kid", "The best surprise!"),
    ("final", 0.6, "dex", "Now, all together!"), ("final", 4.0, "kid", "Fold, tape, bow!"), ("final", 9.6, "papa", "Ding-dong! Friends!"),
    ("final", 11.6, "tula", "Eight arms... EIGHT HUGS!"), ("final", 14.0, "kid", "Happy Holidays!"), ("final", 16.2, "ziggy", "Zig-zag... thank you!"),
    ("dance", 1.8, "dex", "Wiggle-wrap dance!"), ("dance", 5.0, "kid", "Wiggle, wiggle!"), ("dance", 9.2, "papa", "I'm a dancing present!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
present = LT.present; bow = LT.bow; Tf = LT.Tf
def holiday_tree(d, x, base, t=0.0):
    d.rectangle([x - 30, base - 70, x + 30, base + 4], fill=(130, 85, 50), outline=OUTL, width=4)
    for i in range(4):
        yb = base - 60 - 130 * i; yt = yb - 200; wdt = 260 - 50 * i
        pts = [(x - wdt, yb), (x + wdt, yb), (x, yt)]
        d.polygon(pts, fill=(45, 145, 85), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
        d.line([(x - wdt * 0.8, yb - 20), (x + wdt * 0.6, yb - 70)], fill=YEL, width=6)
        for j in range(4):
            q = (j + 0.5) / 4; px = x - wdt * 0.75 + wdt * 1.5 * q; py = yb - 28 - 10 * (j % 2)
            c = RC[(i + j) % 6]; d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=c, outline=OUTL, width=3)
            d.ellipse([px - 8, py - 10, px - 2, py - 4], fill=(255, 255, 255))
    B.star(d, x, base - 60 - 130 * 3 - 210, 58, YEL)
def door(d, x, base, open_k=0.0):
    d.rectangle([x - 150, base - 520, x + 150, base], fill=(235, 245, 255), outline=OUTL, width=6)
    d.chord([x - 260, base - 120, x + 260, base + 60], 180, 360, fill=SNOW)
    w = 280 * (1 - 0.85 * open_k)
    d.rectangle([x - 140, base - 510, x - 140 + w, base], fill=(190, 60, 55), outline=OUTL, width=6)
    if w > 80:
        d.ellipse([x - 140 + w - 50, base - 270, x - 140 + w - 26, base - 246], fill=YEL, outline=OUTL, width=3)
        cx_ = x - 140 + w / 2; d.ellipse([cx_ - 60, base - 440, cx_ + 60, base - 320], outline=(45, 145, 85), width=22)
        bow(d, cx_, base - 330, 0.6, RED)
def garland(d):
    for k in range(0, W, 120):
        d.arc([k, -40, k + 120, 70], 0, 180, fill=(45, 145, 85), width=16)
        d.ellipse([k + 52, 56, k + 68, 72], fill=RC[(k // 120) % 6], outline=OUTL, width=2)
def paper_roll(d, x, y, s=1.0, col=RED, rot=0.0):
    T = Tf(x, y, s, rot)
    body = [T(-110, -26), T(110, -26), T(110, 26), T(-110, 26)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(4 * s)))
    for k in range(5):
        a_ = T(-90 + 45 * k, -26); b_ = T(-70 + 45 * k, 26); d.line([a_, b_], fill=(255, 255, 255), width=max(3, int(8 * s)))
    e = T(110, 0); r = 26 * s; d.ellipse([e[0] - r * 0.5, e[1] - r, e[0] + r * 0.5, e[1] + r], fill=(240, 220, 180), outline=OUTL, width=3)
def tape_disp(d, x, y, s=1.0):
    d.polygon([(x - 60 * s, y), (x + 60 * s, y), (x + 40 * s, y - 50 * s), (x - 50 * s, y - 50 * s)], fill=(90, 120, 200), outline=OUTL)
    d.ellipse([x - 34 * s, y - 80 * s, x + 26 * s, y - 20 * s], fill=TAPE, outline=OUTL, width=3); d.ellipse([x - 16 * s, y - 62 * s, x + 8 * s, y - 38 * s], fill=(200, 190, 160))
def bow_bag(d, x, y, s=1.0, puff=0.0):
    r = 70 * s * (1 + 0.25 * puff)
    d.ellipse([x - r, y - r * 1.1, x + r, y + r * 0.9], fill=(240, 120, 180), outline=OUTL, width=5)
    d.polygon([(x - 26 * s, y - r * 1.05), (x + 26 * s, y - r * 1.05), (x + 14 * s, y - r * 1.4), (x - 14 * s, y - r * 1.4)], fill=(240, 120, 180), outline=OUTL)
    for k in range(3): bow(d, x - 30 * s + 30 * k * s, y - r * 0.2 + 10 * (k % 2), 0.4 * s, RC[k])
def table(d, x, base):
    d.rectangle([x - 230, base - 250, x + 230, base - 220], fill=(200, 140, 90), outline=OUTL, width=5)
    for sx in (-1, 1): d.rectangle([x + sx * 200 - 14, base - 222, x + sx * 200 + 14, base], fill=(170, 115, 70), outline=OUTL, width=4)
def big_box(d, x, base, w=440, h=400, col=(70, 150, 235), rib=RED, lid_up=0.0, lid_rot=0.0, wob=0.0, t=0.0, flat=0.0, part="all"):
    """giant present; lid_up px lifts the lid; flat 0..1 = the four sides fall open on the floor."""
    a_ = wob * 0.05 * math.sin(t * 26)
    if flat > 0.01:
        k = clamp(flat)
        # the four walls fall open: the sides tip out to lie on the floor, the front flops toward us
        for sx in (-1, 1):
            ex = x + sx * w / 2; ang = k * math.pi / 2
            tip = (ex + sx * h * math.sin(ang), base - h * math.cos(ang))
            th = 30 * math.sin(ang)
            pts = [(ex, base), tip, (tip[0], tip[1] + 24 + th), (ex, base + 24 + th)]
            d.polygon(pts, fill=col, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
            mx0, my0 = (ex, base + 12 + th / 2); mx1, my1 = (tip[0], tip[1] + 12 + th / 2)
            d.line([(mx0, my0), (mx1, my1)], fill=rib, width=14)
        fh = h * (1 - k); fd = 120 * k
        back = [(x - w / 2, base), (x + w / 2, base), (x + w / 2, base + 10), (x - w / 2, base + 10)]
        d.polygon(back, fill=tuple(int(c * 0.8) for c in col), outline=OUTL)
        if fh > 4:
            fr = [(x - w / 2, base - fh), (x + w / 2, base - fh), (x + w / 2, base), (x - w / 2, base)]
            d.polygon(fr, fill=col, outline=OUTL); d.line(fr + fr[:1], fill=OUTL, width=6); d.rectangle([x - 20, base - fh, x + 20, base], fill=rib)
        if fd > 4:
            fr = [(x - w / 2, base), (x + w / 2, base), (x + w / 2 + fd * 0.4, base + fd), (x - w / 2 - fd * 0.4, base + fd)]
            d.polygon(fr, fill=col, outline=OUTL); d.line(fr + fr[:1], fill=OUTL, width=6)
            d.polygon([(x - 20, base), (x + 20, base), (x + 22, base + fd), (x - 22, base + fd)], fill=rib)
        return
    T = Tf(x, base, 1.0, a_)
    if part in ("all", "body"):
        body = [T(-w / 2, 0), T(w / 2, 0), T(w / 2, -h), T(-w / 2, -h)]
        d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=6)
        d.polygon([T(-22, 0), T(22, 0), T(22, -h), T(-22, -h)], fill=rib)
        for k in range(5): d.ellipse([T(-w / 2 + 40 + 80 * k, -h * 0.3)[0] - 10, T(0, -h * 0.3)[1] - 10, T(-w / 2 + 40 + 80 * k, -h * 0.3)[0] + 10, T(0, -h * 0.3)[1] + 10], fill=(255, 255, 255))
    if part in ("all", "lid") and lid_up < 900:
        L = Tf(T(0, -h - lid_up)[0], T(0, -h - lid_up)[1], 1.0, a_ + lid_rot)
        lidp = [L(-w / 2 - 16, 0), L(w / 2 + 16, 0), L(w / 2 + 16, -50), L(-w / 2 - 16, -50)]
        d.polygon(lidp, fill=col, outline=OUTL); d.line(lidp + lidp[:1], fill=OUTL, width=6)
        d.polygon([L(-22, 0), L(22, 0), L(22, -50), L(-22, -50)], fill=rib)
        bow(d, L(0, -56)[0], L(0, -56)[1], 1.6, rib)
def sled_gift(d, x, base, t=0.0, col=(80, 190, 110), rib=RED, lid=0.0):
    LT.sled(d, x, base, 0.0, 1.0)
    present(d, x - 10, base - 64, 200, 150, col, rib, 0.0, t, lid)
def snow_burst(d, x, y, tt, n=20, seed=4):
    rnd = random.Random(seed)
    for k in range(n):
        a_ = rnd.uniform(math.pi, 2 * math.pi); v = rnd.uniform(300, 700)
        px = x + math.cos(a_) * v * tt; py = y + math.sin(a_) * v * tt + 700 * tt * tt; r = rnd.uniform(10, 22)
        d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 255, 255), outline=LT.SNOW2, width=2)
def bows_fly(d, x, y, tt, n=12, seed=5):
    rnd = random.Random(seed)
    for k in range(n):
        a_ = rnd.uniform(math.pi * 1.15, math.pi * 1.85); v = rnd.uniform(500, 900)
        px = x + math.cos(a_) * v * tt; py = y + math.sin(a_) * v * tt + 600 * tt * tt
        bow(d, px, py, 0.7, RC[k % 6])

# Papa overlays
def tape_strips(d, a, t, box=True):
    """Papa all taped up: shiny tape bands wrapped around his body and head, plus a present stuck to his hand."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for (yy, tilt, wd) in ((-120, -40, 230), (-10, 50, 250), (190, -30, 230), (300, 40, 210), (430, -20, 190), (560, 30, 170)):
        p0, p1 = (x - wd, hy + yy - tilt), (x + wd, hy + yy + tilt)
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + 30)
        pts = [p0, mid, p1]
        d.line(pts, fill=OUTL, width=34, joint="curve"); d.line(pts, fill=(255, 225, 120), width=26, joint="curve")
        d.line([((p0[0] * 2 + mid[0]) / 3, (p0[1] * 2 + mid[1]) / 3 - 6), ((p1[0] * 2 + mid[0]) / 3, (p1[1] * 2 + mid[1]) / 3 - 6)], fill=(255, 250, 220), width=6)
    for sx in (-1, 1):
        ex, ey = x + sx * (wd + 10), hy + 560 + sx * 30
        d.polygon([(ex, ey - 13), (ex + sx * 50, ey - 30 + 8 * math.sin(t * 6)), (ex + sx * 44, ey + 6), (ex, ey + 13)], fill=(255, 225, 120), outline=OUTL)
    if box:
        hx, hy2 = x + 250, hy + 260 + 10 * math.sin(t * 6)
        present(d, hx, hy2 + 70, 140, 110, (235, 80, 80), YEL)
def paper_wrap(d, a, k, t):
    """Papa wrapped in red striped paper from the feet up; k 0..1."""
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); n = int(6 * clamp(k) + 0.5)
    for j in range(n):
        y = a["feet"] - 60 - 110 * j
        d.rounded_rectangle([x - 200, y - 60, x + 200, y + 60], radius=30, fill=(230, 60, 60), outline=OUTL, width=6)
        for q in range(5): d.line([(x - 170 + 80 * q, y - 55), (x - 130 + 80 * q, y + 55)], fill=(255, 255, 255), width=12)
    if n >= 6:
        for sx in (-1, 1): d.ellipse([x + sx * 60 - 30, hy - 40, x + sx * 60 + 30, hy + 20], fill=(255, 255, 255), outline=OUTL, width=4); d.ellipse([x + sx * 60 - 12, hy - 22, x + sx * 60 + 12, hy + 2], fill=OUTL)
        bow(d, x, a["feet"] - 60 - 110 * 5 - 70, 1.3, YEL)
def bow_hat(d, a, s_=1.4):
    x, s = a["x"], a["s"]; bow(d, x, B.head_y(s, a["feet"]) - 215 * s, s_, YEL)
BOWPOS = [(-150, -150), (140, -170), (0, -250), (-200, 60), (200, 40), (-90, 230), (100, 260), (-180, 390), (170, 410), (0, 480), (-60, 90), (80, 130)]
def bows_on(d, a, n):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k in range(min(n, len(BOWPOS))): bow(d, x + BOWPOS[k][0], hy + BOWPOS[k][1], 1.35, RC[k % 6])
def snow_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 190 * s
    d.chord([x - 150, top - 110, x + 150, top + 60], 180, 360, fill=SNOW, outline=OUTL, width=5)
    d.ellipse([x - 60, top - 150, x + 40, top - 60], fill=SNOW, outline=OUTL, width=4)

# ---------------- the living room ----------------
TREEX, DOORX, TABX = 1130, 1760, 1150
def make_room():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    CK.wall(d, (255, 236, 214), (248, 225, 198))
    CK.snow_window(d, 120, 170, 500, 470)
    garland(d)
    door(d, DOORX, 830)
    holiday_tree(d, TREEX, 830)
    CK.floor(d, 830, (200, 140, 95))
    for k, (gx_, w_, h_) in enumerate(((930, 150, 110), (1060, 120, 90), (1330, 160, 120))):
        c, r = GIFT[k]; present(d, gx_, 860, w_, h_, c, r)
    d.ellipse([500, 950, 1500, 1060], fill=(200, 60, 70), outline=OUTL, width=4); d.ellipse([560, 965, 1440, 1045], fill=(220, 90, 95))
    return img
ROOM = make_room()

TILE_KIND = ["houses", "pines", "houses", "park", "houses", "pines"]
def sky(d):
    for y in range(0, 840, 4): c = min(235, int(170 + 65 * y / 620)); d.rectangle([0, y, W, y + 4], fill=(c - 30, min(255, c + 12), 255))
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); sky(d)
    for (x, y, s) in ((300 + 400 * (i % 2), 140, 0.55), (1300, 110, 0.45)): K.cloud(d, x, y, s)
    d.ellipse([-400, 620, 1200, 1000], fill=(225, 235, 250), outline=OUTL, width=4); d.ellipse([800, 640, 2400, 1000], fill=(235, 242, 255), outline=OUTL, width=4)
    if kind == "houses":
        for k in range(2):
            hx = 200 + 900 * k + 200 * (i % 2); col = [(255, 220, 180), (200, 230, 255), (230, 255, 210)][(i + k) % 3]
            d.rectangle([hx, 420, hx + 560, 830], fill=col, outline=OUTL, width=6); d.polygon([(hx - 30, 430), (hx + 280, 260), (hx + 590, 430)], fill=[(110, 150, 220), (200, 90, 80), (120, 180, 110)][(i + k) % 3], outline=OUTL)
            d.polygon([(hx - 30, 430), (hx + 280, 260), (hx + 590, 430), (hx + 280, 300)], fill=SNOW, outline=OUTL)
            for j in range(2): d.rectangle([hx + 60 + 300 * j, 500, hx + 200 + 300 * j, 620], fill=(255, 235, 150), outline=OUTL, width=5)
            d.rectangle([hx + 240, 660, hx + 330, 830], fill=(150, 100, 60), outline=OUTL, width=5)
    elif kind == "pines":
        for k in range(4): LT.pine(d, 250 + 470 * k, 840, 380 + 60 * (k % 2))
    else:
        for k in range(2): LT.pine(d, 300 + 1300 * k, 840, 420)
        LT.snowman(d, 1840, 850, 0.9)
    d.rectangle([0, 830, W, 900], fill=SNOW); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    d.rectangle([0, 900, W, H], fill=(215, 222, 235)); d.line([(0, 900), (W, 900)], fill=OUTL, width=4)
    for k in range(8): d.line([(k * 260, 900), (k * 260 - 40, H)], fill=(195, 202, 220), width=3)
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
PARK = make_tile("park", 3)

# ---------------- audio ----------------
def rawr(mix, st, amp=0.2, n=1): S.dex_rawr_sfx(mix, st, amp, n)
def stomp(mix, st, amp=0.12, n=3): S.dex_stomp_sfx(mix, st, amp, n)
def ding_dong(mix, st): mix.tone(st, 784.0, 0.7, 0.2, "bell"); mix.tone(st + 0.5, 622.25, 0.9, 0.2, "bell")
def rip(mix, st, dur=0.5, amp=0.2): mix.add(st, S.whoosh(dur, amp, False, seed=int(st * 13) % 80 + 1))
def crinkle(mix, a, b, amp=0.05, seed=1):
    t = a; rnd = random.Random(seed)
    while t < b: mix.pop(t, amp * (0.4 + rnd.random())); mix.tone(t, 2400 + 800 * rnd.random(), 0.03, amp * 0.4, "glock"); t += 0.06 + 0.06 * rnd.random()
def jingle(mix, st, n=6, amp=0.06):
    for k in range(n): mix.tone(st + 0.08 * k, 2600 + 300 * (k % 3), 0.06, amp, "glock")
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); jingle(mix, T + 0.4); mix.add(T + 1.6, B.word_yay(), 0.6, mouth="kid")
    crinkle(mix, T + 6.6, T + 8.6, 0.05); mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
POP_U = 4.6
@a
def A_meet(mix, T):
    ding_dong(mix, T + 0.2); ST.bed(mix, T + 1.0, T + POP_U, "sneaky", 0.34)
    mix.add(T + 1.4, S.whoosh(0.8, 0.15, False, seed=5))
    for k in range(5): mix.thud(T + 2.4 + 0.4 * k, 0.1); mix.tone(T + 2.4 + 0.4 * k, 300 + 40 * k, 0.08, 0.08, "wood")
    mix.riser(T + 3.4, 1.2, 0.12); mix.pop(T + POP_U, 0.6)
    mix.boing(T + POP_U + 0.1, 0.4); jingle(mix, T + POP_U + 0.2)
    ST.bed(mix, T + POP_U + 0.4, T + 16, "happy", 0.34, 116); rawr(mix, T + 6.9, 0.22); chimes(mix, T + 8.0, 0.12)
    mix.add(T + 7.6, B.load_clip("ha_ha_ha"), 0.9, mouth="kid"); mix.add(T + 13.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["dex"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 0: crinkle(mix, L["t0"] + 2.0, L["t0"] + 3.0, 0.04)
        if L["li"] == 3: rawr(mix, L["t0"] + 2.6, 0.12)
        if L["li"] == 4: rip(mix, L["t0"] + 0.4, 0.3, 0.1); rip(mix, L["t0"] + 1.4, 0.3, 0.1)
        if L["li"] == 7: jingle(mix, L["t1"] - 0.6)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): squeak(mix, T + st, 0.1); mix.pop(T + st + 0.3, 0.2); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
WILD_U, SOAK_U = 3.2, 7.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WILD_U, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    rip(mix, T + 1.6, 1.4, 0.12); ST.bed(mix, T + WILD_U, T + SOAK_U + 1.0, "chase", 0.32)
    for k in range(5): mix.add(T + WILD_U + 0.7 * k, S.whistle_slide(500 + 200 * (k % 2), 900 - 200 * (k % 2), 0.4, 0.06)); rip(mix, T + WILD_U + 0.7 * k + 0.2, 0.3, 0.08)
    mix.thud(T + SOAK_U, 0.4); mix.boing(T + SOAK_U + 0.1, 0.4); mix.add(T + SOAK_U + 0.2, whoa(), 0.8, mouth="papa")
    for k in range(4): mix.pop(T + SOAK_U + 0.5 + 0.2 * k, 0.2)
    ST.bed(mix, T + SOAK_U + 1.6, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 15.0 + 0.3 * k, 600 + 60 * (k % 2), 0.05, 0.05, "wood")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
GRAB2, SPIN2, STOP2 = 2.2, 3.6, 9.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SPIN2, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    t = T + GRAB2
    while t < T + SPIN2: mix.tone(t, 200, 0.06, 0.05, "wood"); t += 0.15
    mix.riser(T + SPIN2, STOP2 - SPIN2, 0.12); mix.add(T + SPIN2 + 0.2, whoa(4), 0.8, mouth="papa"); ST.bed(mix, T + SPIN2, T + STOP2, "chase", 0.34)
    crinkle(mix, T + SPIN2, T + STOP2, 0.05, 3)
    mix.thud(T + STOP2, 0.4); mix.boing(T + STOP2 + 0.1, 0.4); jingle(mix, T + STOP2 + 0.3)
    ST.bed(mix, T + STOP2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    rip(mix, T + 18.2, 0.8, 0.2)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    crinkle(mix, T + 1.4, T + 4.4, 0.05); rip(mix, T + 5.6, 0.4, 0.15); rip(mix, T + 6.8, 0.4, 0.15)
    jingle(mix, T + 9.6); chimes(mix, T + 10.2, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [820, 1140, 1460]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.15)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    for k in range(3): mix.tone(T + 10.4 + 0.15 * k, 400, 0.06, 0.08, "wood")
    mix.pop(T + 11.8, 0.5); jingle(mix, T + 12.0); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + POUR_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.boing(T + POUR_U, 0.4); mix.thud(T + POUR_U + 0.7, 0.3); mix.thud(T + 2.4, 0.4); mix.tone(T + 2.4, 160, 0.2, 0.15, "bass")
    ST.bed(mix, T + GROW_U, T + BURST_U, "sneaky", 0.34, 100); mix.riser(T + GROW_U + 1.6, BURST_U - GROW_U - 1.6, 0.14)
    for k in range(int((BURST_U - GROW_U) / 0.3)): mix.thud(T + GROW_U + 0.3 * k, 0.08); mix.tone(T + GROW_U + 0.3 * k, 220 + 20 * (k % 3), 0.06, 0.05, "wood")
    mix.pop(T + BURST_U, 0.9); S.hit(mix, T + BURST_U, 0.6); mix.boing(T + BURST_U + 0.05, 0.6); jingle(mix, T + BURST_U + 0.2, 8, 0.08); mix.add(T + BURST_U + 0.1, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + BURST_U + 2.2, T + TUL3_U, "happy", 0.3, 112); mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    stomp(mix, T + TUL3_U - 0.8, 0.08, 3); rip(mix, T + TUL3_U, 0.6, 0.2); mix.thud(T + TUL3_U + 0.7, 0.3); mix.thud(T + TUL3_U + 0.9, 0.3)
    chimes(mix, T + OFF_U + 0.2, 0.12); ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
FAN_U, BLOW_U, WRAP_U = 2.0, 4.4, 7.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + FAN_U, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    t = T + FAN_U
    while t < T + BLOW_U: mix.tone(t, 300 + 200 * (t - T - FAN_U), 0.1, 0.05, "toy"); t += 0.2
    mix.pop(T + BLOW_U, 0.9); S.hit(mix, T + BLOW_U, 0.5); mix.add(T + BLOW_U, S.whistle_slide(400, 1600, 0.6, 0.12)); ST.bed(mix, T + BLOW_U, T + WRAP_U, "chase", 0.34)
    for k in range(10): mix.pop(T + BLOW_U + 1.2 + 0.25 * k, 0.15); mix.tone(T + BLOW_U + 1.2 + 0.25 * k, 1200 + 80 * k, 0.05, 0.05, "glock")
    mix.boing(T + WRAP_U, 0.5); ST.bed(mix, T + WRAP_U + 0.8, T + 19, "happy", 0.3, 116); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("FOLD the paper", 1.0, 3.0), ("a LITTLE tape", 3.6, 5.0), ("ONE bow on top", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); rawr(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    crinkle(mix, T + 1.4, T + 2.8, 0.04); rip(mix, T + 4.0, 0.2, 0.1); jingle(mix, T + 6.0, 4); rawr(mix, T + 18.8, 0.12)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["dex"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): mix.pop(ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); plop(mix, T + HOPC_U + 0.7, 0.3)
    mix.add(T + ROLLC_U, S.whistle_slide(300, 900, 0.8, 0.1)); jingle(mix, T + ROLLC_U + 0.2)
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); stomp(mix, T + 11.2, 0.12, 4); rawr(mix, T + 14.6, 0.16)
POOL_U, BR_U, SPR_U, MAIL_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    for k in range(int(47 / 1.6)): jingle(mix, T + 1.6 * k, 3, 0.03)
    bu = POOL_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = BR_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = SPR_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1300, 1.0, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = MAIL_U + PAPA_LAG; bonk(mix, T + su, 0.7); mix.add(T + su + 0.3, S.whoosh(0.3, 0.15, False, seed=3))
    rawr(mix, T + 39.6, 0.3); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); jingle(mix, T + 11.2); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
POOLX = 1520
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    stomp(mix, T + 0.2, 0.1, 4); mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    mix.add(T + STOP_U, S.whoosh(0.5, 0.4, False, seed=8)); mix.thud(T + STOP_U + 0.1, 0.5)
    mix.pop(T + STOP_U + 0.9, 0.5); jingle(mix, T + STOP_U + 1.0, 8, 0.08); mix.boing(T + STOP_U + 1.1, 0.4)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
SHINE_U = 9.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + SHINE_U, "happy", 0.32, 112)
    crinkle(mix, T + 1.0, T + 2.6, 0.04); rip(mix, T + 3.4, 0.2, 0.1); rip(mix, T + 4.4, 0.2, 0.1); jingle(mix, T + 6.6)
    ding_dong(mix, T + SHINE_U); ST.bed(mix, T + SHINE_U + 1.0, T + 19, "happy", 0.34, 116)
    S.tula_bloop_sfx(mix, T + 11.2, 0.14, 3); mix.pop(T + 14.6, 0.5); jingle(mix, T + 14.6, 8, 0.08); chimes(mix, T + 14.8, 0.14)
    mix.add(T + 15.0, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): jingle(mix, T + k, 2, 0.04)
    rawr(mix, T + 4.0, 0.12); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); rawr(mix, e + 3.0, 0.16); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    rawr(mix, T + 9.0, 0.16)

MOUTH = {}

# ---------------- scene helpers ----------------
def dex_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("dex", "dex", x, feet, DS, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, dex=None):
    t = sc.t; br = math.sin(t * 2.2)
    if dex is None: dex = sc.te >= TL["meet"] + POP_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 520 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if dex: dex_at(sc, DX, FL, z=3, arm=30 + 8 * br)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def table_under(sc, roll=True, tape=True, bag=True, x=TABX):
    t = sc.t
    def f(img, d):
        table(d, x, FL)
        if roll: paper_roll(d, x + 60, FL - 278, 1.0, RED, 0.0)
        if tape: tape_disp(d, x - 150, FL - 252, 1.0)
        if bag: bow_bag(d, x + 170, FL - 310, 0.7)
    sc.under.append(f)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); Kd = sc.A["kid"]; P = sc.A["papa"]; table_under(sc)
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Gift Wrap Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 6.6 < u < 7.4: sc.word("PAPER!", 1210, 520, 100, RED, u - 6.6)
    if 7.4 < u < 8.2: sc.word("TAPE!", 1000, 520, 100, BLUE, u - 7.4)
    if 8.2 < u < 9.0: sc.word("BOWS!", 1320, 520, 100, PINK, u - 8.2)

@v
def V_sub(sc): cast(sc, dex=False); table_under(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: d.rectangle([cx - 34, cy - 22, cx + 34, cy + 34], fill=(200, 160, 110), outline=OUTL, width=4)
        elif k == 1: paper_roll(d, cx - 8, cy, 0.4, RED, -0.5)
        elif k == 2: tape_disp(d, cx, cy + 30, 0.6)
        elif k == 3: bow(d, cx, cy, 0.8, PINK)
        else: present(d, cx, cy + 40, 70, 56, (70, 150, 235), RED)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["BOX", "PAPER", "TAPE", "BOW", "SURPRISE!"][k], 36, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); table_under(sc)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 330, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1360, 600), "= SURPRISE!", 90, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

MBX = 1300
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    dk = clamp((u - 0.8) / 0.6) * (1 - clamp((u - 3.0) / 0.6))
    sc.back.append(lambda img, d: door(d, DOORX, 830, dk))
    bx = DOORX - (DOORX - MBX) * ease(clamp((u - 1.2) / 1.2))
    wob = 1.0 if 2.4 < u < POP_U else 0.0
    if u < POP_U: sc.mid.append(lambda img, d: big_box(d, bx, FL + 10, 300, 260, (80, 190, 110), RED, 0.0, 0.0, wob, t))
    else:
        q = u - POP_U; lu = 600 * q if q < 1.2 else 1000
        sc.under.append(lambda img, d: big_box(d, MBX, FL + 10, 300, 260, (80, 190, 110), RED, 1000, 0.0, 0.0, t, clamp(q / 0.5) * 0.999 + 0.001))
        if q < 1.2: sc.over.append(lambda img, d: big_box(d, MBX + 520 * q, FL + 10, 300, 260, (80, 190, 110), RED, lu, q * 3, 0.0, t, 0.0, "lid"))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, 10), brows=1 if 0.6 < u < POP_U + 1 else 0)
    if u < POP_U:
        if 0.2 < u < 1.8: sc.word("DING-DONG!", DOORX - 200, 300, 100, PURP, u - 0.2)
        if 2.6 < u < 4.4: sc.word("WIGGLE, WIGGLE!", MBX, 470, 100, GREEN, u - 2.6)
        if u > 0.6: Kd.update(arm=170, arm_l=-60, mouth=0.8 if u < 2.0 else None)
        if Kd.get("mouth") is None: Kd.pop("mouth", None)
    else:
        q = u - POP_U
        if q < 1.0: sc.over.append(lambda img, d: K.confetti(d, MBX, FL - 300, q, 30, seed=2))
        if q < 0.6:
            fx, fy = arc((MBX, FL - 120), (MBX - 40, FL), q / 0.6, 200)
            dex_at(sc, fx, fy, arm=170, arm_l=-170, shock=True, z=6, noshadow=True)
            sc.word("POP!", MBX, 330, 150, ORANGE, q)
        else:
            dex_at(sc, MBX, FL, roar=1.0 if 6.6 < u < 8.0 else 0.0, laugh=8.0 < u < 9.4 or u > 12.6, arm=160 if u < 6.6 else 95, arm_l=-60, wink=10.0 < u < 10.8, z=6)
            if 0.6 < q < 2.2: sc.word("SURPRISE!", 640, 250, 130, PINK, q - 0.6)
            if 5.0 < u < 9.6: sc.ui.append(lambda img, d: ST.name_card(d, 1480, 200, "DEX", "the Dino!", u - 5.0, MINT))
            if 6.8 < u < 9.0: sc.word("TINY ROAR!", 1650, 560, 90, ORANGE, u - 6.8)
            if 7.6 < u < 9.6: P.update(laugh=True); Kd.update(laugh=True)
            if u > 12.6: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2); table_under(sc)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Dx = sc.A["dex"]; Dx.update(x=1560, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, run=0.5)
    sc.A["frog"].update(x=480, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 3: Dx.update(roar=1.0, laugh=False)
    if li in (6, 7): sc.over.append(lambda img, d: [bow(d, 960 + 420 * math.cos(k * 1.3 + t), 380 + 60 * math.sin(k + t * 2), 0.8, RC[k]) for k in range(5)])

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Dx = sc.A["dex"]
    sc.A["papa"].update(x=560, look=(30, 10)); sc.A["kid"].update(x=240, look=(30, 10)); Dx.update(x=1560, arm=95, arm_l=-95)
    n = sum(1 for st in COUNT_C if u >= st + 0.5)
    tops = [(980 + 120 * k, FL - 110 - 30 * (k % 2)) for k in range(5)]
    def gifts(img, d):
        for k in range(5):
            c, r = GIFT[k]; present(d, 980 + 120 * k, FL + 10, 110, 90 + 30 * (k % 2), c, r)
            if k < n: bow(d, tops[k][0], tops[k][1] - 10, 0.8, r)
        for k, st in enumerate(COUNT_C):
            q = (u - st) / 0.5
            if 0 <= q < 1: ex, ey = arc((1560, FL - 260), (tops[k][0], tops[k][1] - 10), q, 220); bow(d, ex, ey, 0.8, GIFT[k][1])
    sc.mid.append(gifts)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), 1220, 500, 110, MINT, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: bow(d, x, 100, 0.6, RC[k])
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 bows!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Dx.update(laugh=True, roar=1.0 if 9.4 < u < 10.4 else 0.0)

# ---------------- TRY 1: the tape -> TAPE PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]; table_under(sc)
    badge_ui(sc, 1, "THE TAPE!", BLUE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Dx.update(x=1650)
    px = 820 + (60 * math.sin((u - WILD_U) * 4) if WILD_U < u < SOAK_U else 0); P.update(x=px, mirror=True)
    hx, hy = px + 230, B.head_y(PS, FL) + 250
    if u < SOAK_U:
        P.update(arm=95, arm_l=-60, look=(40, 10), laugh=u < 1.6)
        if u > 1.4:
            pts = [(TABX - 150, FL - 300)]
            n = 14
            for j in range(1, n + 1):
                q = j / n; x0 = TABX - 150 + (hx - TABX + 150) * q
                wv = 0 if u < WILD_U else 140 * math.sin(q * 9 + u * 7) * clamp((u - WILD_U) / 0.6)
                pts.append((x0, FL - 300 + (hy - FL + 300) * q + wv * math.sin(math.pi * q)))
            sc.over.append(lambda img, d: (d.line(pts, fill=OUTL, width=26, joint="curve"), d.line(pts, fill=TAPE, width=18, joint="curve")))
        if 1.6 < u < 3.2: sc.word("RRRRIP!", 1150, 400, 100, BLUE, u - 1.6)
        if WILD_U < u:
            P.update(brows=1, mouth=0.9, tilt=10 * math.sin(u * 6), laugh=False); Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
            if u < WILD_U + 1.6: sc.word("STRETCH!", 960, 300, 120, BLUE, u - WILD_U)
    else:
        q = u - SOAK_U; sc.tape = q < 12.6
        if q < 1.0: sc.word("STICK!", px, 260, 150, ORANGE, q); sc.shake = 8 * (1 - q)
        if 2.6 < q < 5.6: sc.word("TAPE PAPA!", 1250, 250, 130, BLUE, q - 2.6)
        P.update(brows=1 if q < 4 else 0, arm=60 + 10 * math.sin(q * 5), arm_l=-60, laugh=u > 18.4, tilt=5 * math.sin(q * 3))
        if q > 3.6: cheer(sc, "kid", u) if q < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.4: Dx.update(laugh=True)
        if u > 18.4: P.update(arm=150, arm_l=-150)

# ---------------- TRY 2: the paper roll -> PAPER PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]; table_under(sc, roll=u < GRAB2)
    badge_ui(sc, 2, "THE PAPER!", RED, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Dx.update(x=1700)
    hy = B.head_y(PS, FL)
    if u < SPIN2:
        P.update(x=860, arm=95, arm_l=-60, look=(40, 10), laugh=u < 2.0)
        if u > GRAB2:
            q = u - GRAB2; rx = TABX + 60 + 500 * q; ry = FL - 278 + min(250, 400 * q * q)
            hx = 860 + 230
            sc.under.append(lambda img, d: d.polygon([(hx, hy + 220), (rx, ry - 24), (rx, ry + 24), (hx, hy + 290)], fill=(230, 60, 60), outline=OUTL))
            sc.mid.append(lambda img, d: paper_roll(d, rx, ry, 1.0, RED, q * 6))
            sc.word("ROLL, ROLL!", 1300, 420, 100, RED, q)
    elif u < STOP2:
        q = u - SPIN2; sp = 4 + 8 * min(1, q / 2)
        P.update(x=860 + 60 * math.sin(q * 2), mirror=int(q * sp) % 2 == 0, arm=170, arm_l=-170, mouth=0.9, brows=1, feet=FL - abs(math.sin(q * 6)) * 30)
        sc.paper = clamp(q / (STOP2 - SPIN2 - 0.6))
        sc.over.append(lambda img, d: [d.arc([P["x"] - 260, hy - 80, P["x"] + 260, hy + 360], (q * 600 + 120 * j) % 360, (q * 600 + 120 * j + 70) % 360, fill=(255, 255, 255), width=12) for j in range(3)])
        if q < 1.6: sc.word("SPIN, SPIN!", 960, 260, 140, ORANGE, q)
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9); Dx.update(look=(int(-40 * math.cos(u * 2)), 0), shock=True)
    else:
        q = u - STOP2; P.update(x=860, tilt=6 * math.sin(q * 3), laugh=q > 9)
        sc.paper = 1.0 if q < 8.6 else 1 - clamp((q - 8.6) / 1.0)
        if 8.6 < q < 10.0: sc.over.append(lambda img, d: bows_fly(d, 860, hy + 100, (q - 8.6) / 1.4, 0, 1))
        if q < 1.0: sc.word("WRAPPED!", 960, 230, 140, RED, q)
        if 3.4 < q < 6.4: sc.word("PAPER PAPA!", 1250, 250, 120, RED, q - 3.4)
        if q > 1.2: cheer(sc, "kid", u) if q < 3.4 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 3.6: Dx.update(laugh=True)
        if 8.6 < q < 9.6: sc.word("RIIIP!", 860, 300, 120, ORANGE, q - 8.6)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Dx = sc.A["dex"]; Dx.update(x=1650); table_under(sc, roll=False)
    k_ = 0 if u < 1.4 else (1 if u < 5.4 else (2 if u < 9.4 else 3))
    def gift(img, d):
        x, y = TABX, FL - 250
        if k_ == 0: d.rectangle([x - 90, y - 120, x + 90, y], fill=(200, 160, 110), outline=OUTL, width=5)
        else:
            d.rectangle([x - 90, y - 120, x + 90, y], fill=(80, 150, 235), outline=OUTL, width=5)
            for q in range(4): d.line([(x - 70 + 45 * q, y - 115), (x - 50 + 45 * q, y - 5)], fill=(255, 255, 255), width=8)
        if k_ >= 2: d.rectangle([x - 90, y - 70, x + 90, y - 50], fill=TAPE, outline=OUTL, width=3)
        if k_ >= 3: bow(d, x, y - 130, 1.3, RED)
    sc.mid.append(gift)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "FOLD!", 160, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "TAPE!", 160, ORANGE, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 10))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "BOW!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "WRAP WITH US!", u + 0.6, MINT, y=300))
    for nm in ("kid", "papa", "dex"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=95 + 50 * math.sin(u * 6), arm_l=-95 - 50 * math.sin(u * 6))
        if 5.4 < u < 8.4: a_.update(arm=95 + 30 * math.sin(u * 12), arm_l=-60, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))

# ---------------- which present is Froggy in? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Dx = sc.A["dex"]
    sc.A["papa"].update(x=560, look=(40, 20)); Dx.update(x=1790, look=(-30, 20)); sc.A["kid"].update(x=230, look=(40, 20))
    wig = 10.4 < u < 11.0
    lid1 = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0
    def gifts(img, d):
        for i, x in enumerate(FRX):
            c, r = GIFT[i + 1]; present(d, x, FL + 10, 220, 180, c, r, 1.0 if (wig and i == 0) else 0.0, t, lid1 if i == 1 else 0.0)
    sc.mid.append(gifts)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL - 100), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL - 190 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=8, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 430, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], FL - 300, u - 11.6, 26, seed=4))
    if 4.0 < u < 7.0: sc.word("SHUFFLE, SHUFFLE!", 1140, 300, 100, PURP, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which one is Froggy?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], FL - 330, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 30))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the BIG box -> PRESENT PAPA (hook) ----------------
BIGX = 1150
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]
    badge_ui(sc, 3, "THE BIG BOX!", PURP, None if u < 20.0 else False)
    Kd.update(x=220, look=(30, -10)); sc.A["frog"].update(x=400); Dx.update(x=1740)
    col, rib = (70, 150, 235), RED
    if u < POUR_U:
        P.update(x=760, arm=150, arm_l=-60, look=(40, 10), laugh=True)
        sc.mid.append(lambda img, d: big_box(d, BIGX, FL + 10, 440, 400, col, rib, 420, -0.4, 0.0, t))
    elif u < BURST_U:
        lid_y = 420 if u < 2.4 else 0.0
        lr = -0.4 if u < 2.4 else 0.0
        wob = 1.0 if u > GROW_U else 0.0
        if u < POUR_U + 0.8:
            q = (u - POUR_U) / 0.8; fx, fy = arc((760, FL), (BIGX, FL - 60), q, 420)
            P.update(x=fx, feet=fy, arm=170, arm_l=-170, mouth=0.9, noshadow=True, z=0)
        else:
            sc.actor("papa", "custom", BIGX, FL - 200, 1.0, z=0, draw=lambda img, d: None)
        sc.mid.append(lambda img, d: big_box(d, BIGX, FL + 10, 440, 400, col, rib, lid_y, lr, wob, t))
        if 2.4 < u < 3.6: sc.word("FLOP!", BIGX, 380, 120, PURP, u - 2.4)
        if u > 3.8: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9 if u < 5 else None); Dx.update(shock=True)
        if Kd.get("mouth") is None: Kd.pop("mouth", None)
        if u > GROW_U + 0.4: sc.word("BUMP! BUMP!", 1500, 330, 100, BLUE, u - GROW_U - 0.4)
    elif u < OFF_U:
        q = u - BURST_U
        lu = 120 + 900 * q if q < 1.0 else 1000
        P.update(x=BIGX, feet=FL - 40 + 60 * max(0, 1 - q / 0.3), arm=170, arm_l=-170, mouth=1.0 if q < 2 else None, laugh=q > 2.0, z=3)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.bowhat = True
        sc.mid.append(lambda img, d: big_box(d, BIGX, FL + 10, 440, 400, col, rib, lu, q * 4, 0.0, t, 0.0, "body"))
        if q < 1.0: sc.over.append(lambda img, d: big_box(d, BIGX, FL + 10, 440, 400, col, rib, lu, q * 4, 0.0, t, 0.0, "lid"))
        if q < 0.9: sc.word("SURPRISE!", 960, 220, 170, PINK, q); sc.shake = 12 * (1 - q / 0.9); sc.flash = 0.4 * (1 - q / 0.3) if q < 0.3 else 0.0
        if q < 1.4: sc.over.append(lambda img, d: K.confetti(d, BIGX, FL - 420, q, 40, seed=6))
        if 1.4 < q < 4.4 and not sc.hook: sc.word("PRESENT PAPA!", 1300, 250, 120, BLUE, q - 1.4)
        if q > 2.0: cheer(sc, "kid", u) if u < 11.6 else Kd.update(arm=150, arm_l=-150, laugh=True)
        if u > TUL3_U - 1.0:
            Dx.update(x=1740 - 300 * ease(clamp((u - TUL3_U + 1.0) / 0.8)), run=1.0 if u < TUL3_U - 0.2 else 0.0, arm=150, arm_l=-60, laugh=u > TUL3_U, z=7)
            if u > TUL3_U: sc.word("PULL!", 1500, 380, 110, MINT, u - TUL3_U)
            dxx = Dx["x"]
            sc.over.append(lambda img, d: (d.line([(BIGX + 20, FL - 250), (dxx - 60, FL - 230)], fill=OUTL, width=16), d.line([(BIGX + 20, FL - 250), (dxx - 60, FL - 230)], fill=RED, width=10)))
    else:
        q = u - OFF_U; sc.bowhat = True
        sc.under.append(lambda img, d: big_box(d, BIGX, FL + 10, 440, 400, col, rib, 1000, 0.0, 0.0, t, clamp(q / 0.5) * 0.999 + 0.001))
        P.update(x=BIGX, feet=FL, arm=150, arm_l=-150, laugh=q > 1.6, z=3)
        dex_at(sc, 1500, FL, arm=170, arm_l=-60, laugh=True)
        if q < 1.0: sc.word("FLOP!", BIGX, 600, 110, PURP, q)
        if 3.4 < q < 6.4: sc.word("BOW HAT!", 1150, 250, 110, YEL, q - 3.4)
        if q > 3.8: cheer(sc, "kid", u)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; sc.bowhat = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the bow bag -> BOW PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]; table_under(sc, bag=False)
    badge_ui(sc, 4, "SO MANY BOWS!", PINK, None if u < 17.0 else False)
    Kd.update(x=200); sc.A["frog"].update(x=330); Dx.update(x=1700, look=(-30, 0))
    px = 820; P.update(x=px); hy = B.head_y(PS, FL)
    bx, by = px + 230, hy + 230
    if u < BLOW_U:
        P.update(arm=95, arm_l=-60, look=(40, 10), laugh=u < FAN_U)
        pf = clamp((u - FAN_U) / (BLOW_U - FAN_U)) if u > FAN_U else 0.0
        sc.over.append(lambda img, d: bow_bag(d, bx + 30, by + 40 * pf * 0, 1.0, pf))
        if u > FAN_U: sc.word("SQUEEZE!", 1300, 470, 100, PINK, u - FAN_U); P.update(brows=1, mouth=0.6, laugh=False)
    elif u < WRAP_U:
        q = u - BLOW_U
        P.update(arm=170, arm_l=-170, brows=1, mouth=0.9, look=(0, -40))
        if q < 1.0: sc.word("POP!", bx, 300, 160, PINK, q); sc.shake = 8 * (1 - q)
        sc.over.append(lambda img, d: bows_fly(d, bx, by, min(q, 1.2) * 0.9, 16, 5))
        sc.bowk = int(clamp((q - 1.2) / 2.0) * 12)
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
        if q > 1.2: sc.word("BOWS! BOWS!", 1250, 250, 100, ORANGE, q - 1.2)
    else:
        q = u - WRAP_U; sc.bowk = 12
        if q < 1.0: sc.word("TA-DA?!", px, 300, 140, PINK, q)
        if 1.4 < q < 4.4: sc.word("BOW PAPA!", 1150, 250, 120, PINK, q - 1.4)
        P.update(arm=150 + 20 * math.sin(q * 4), arm_l=-150, tilt=6 * math.sin(q * 3))
        if q > 2.0: cheer(sc, "kid", u) if q < 4.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.0: Dx.update(laugh=True)
        if q > 9.6: sc.bowk = 12 - int(clamp((q - 9.6) / 1.4) * 12)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); table_under(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["dex"].update(look=(-10, 20), brows=2, x=1650)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30); sc.A["frog"].update(x=230)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Dx = sc.A["dex"]; P = sc.A["papa"]; Kd = sc.A["kid"]; table_under(sc, roll=False, bag=False)
    Dx.update(x=1500, arm=150, arm_l=-40, look=(-10, 10)); P.update(x=700, look=(30, 10)); Kd.update(x=300)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    st_ = 0 if u < 3.6 else (1 if u < 5.4 else 2)
    def gift(img, d):
        x, y = TABX, FL - 250
        fold = clamp((u - 1.0) / 2.0)
        d.rectangle([x - 90, y - 120, x + 90, y], fill=(80, 150, 235), outline=OUTL, width=5)
        if fold < 1: d.polygon([(x - 90, y - 120), (x - 90 - 120 * (1 - fold), y - 160 * (1 - fold) - 120 * fold), (x - 90, y - 120 - 0)], fill=(110, 175, 245), outline=OUTL)
        if u > 3.6: d.rectangle([x - 30, y - 70, x + 30, y - 50], fill=TAPE, outline=OUTL, width=3)
        if u > 5.4: bow(d, x, y - 130, 1.3 * pop(u - 5.4, 0.3), RED)
    sc.mid.append(gift)
    if 1.0 < u < 3.6: sc.word("FOLD...", 1150, 420, 90, BLUE, u - 1.0); Dx.update(arm=95)
    elif 3.6 <= u < 5.4: sc.word("A LITTLE!", 1150, 420, 90, ORANGE, u - 3.6); Dx.update(arm=95, laugh=True)
    elif 5.4 <= u < 7.4: sc.word("ONE BOW!", 1150, 420, 90, RED, u - 5.4)
    elif 7.4 <= u < 10.6: Dx.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Dx.update(laugh=True, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    def gifts(img, d):
        for k in range(10):
            gx_ = 880 + 95 * (k % 5) + (45 if k >= 5 else 0); gy = FL + 10 - (0 if k < 5 else 100)
            c, r = GIFT[k % 5]; present(d, gx_, gy, 90, 90, c, r) if False else None
            d.rectangle([gx_ - 42, gy - 90, gx_ + 42, gy], fill=c, outline=OUTL, width=4); d.rectangle([gx_ - 8, gy - 90, gx_ + 8, gy], fill=r)
            if k < n: bow(d, gx_, gy - 96, 0.6, RC[k % 6])
    sc.mid.append(gifts)
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["dex"].update(x=1600, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, run=0.4, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 1100, 560, 100, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: bow(d, x, 94, 0.5, RC[k % 6])
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the present sled out of the door ----------------
TRB = 1450
def bk_x(u): return TRB + (0 if u < ROLLC_U else 70 * (u - ROLLC_U) ** 2 + 90 * (u - ROLLC_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Dx = sc.A["dex"]
    sc.back.append(lambda img, d: door(d, DOORX, 830, 1.0))
    Dx.update(x=1150); x = bk_x(u)
    if u < 2.0: cheer(sc, "kid", u)
    elif HOPC_U <= u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), (x - 10, FL - 214), (u - HOPC_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 300:
        sc.mid.append(lambda img, d: sled_gift(d, x, FL + 10, t))
        if u > HOPC_U + 0.9: F.update(x=x - 10, feet=FL - 214 + 4 * math.sin(t * 10), z=7, noshadow=True, s=0.42)
        if ROLLC_U < u: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 200, FL - 80, 1, 2, 100))
    else: F.update(nodraw=True)
    if ROLLC_U < u < ROLLC_U + 1.4: sc.word("WHEEE!", 1300, 300, 130, RED, u - ROLLC_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: Dx.update(laugh=True, run=1.0)
    if 13.8 < u < 14.6: Dx.update(roar=1.0, laugh=False)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=520 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        Dx.update(x=1150 + 900 * ease(clamp((u - 14.6) / 1.4)), run=1.0, mirror=False)

# ---------------- chase in the snow ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_bk(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_sled(sc, x, t):
    sc.mid.append(lambda img, d: sled_gift(d, x, FL + 10, t))
    sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 200, FL - 80, 1, 2, 100))
    return sc.actor("frog", "frog", x - 10, FL - 214 + 4 * math.sin(t * 10), 0.42, z=7, noshadow=True)
def snowy_branch(d, x, t):
    d.rectangle([x + 300, 200, x + 380, FL], fill=(130, 90, 55), outline=OUTL, width=6)
    d.polygon([(x + 330, 520), (x - 380, 600 + 10 * math.sin(t * 2)), (x - 380, 640), (x + 330, 580)], fill=(130, 90, 55), outline=OUTL)
    for k in range(7):
        bx = x - 340 + 110 * k; by = 640 + 10 * math.sin(t * 2 + k)
        d.polygon([(bx - 70, by), (bx + 70, by), (bx, by - 90)], fill=PINE, outline=OUTL); d.chord([bx - 60, by - 70, bx + 60, by - 20], 180, 360, fill=SNOW)
    LT.pine(d, x + 340, 840, 330)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_bk(u); frog_sled(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(POOL_U); bu = POOL_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: LT.snow_pile(d, xb, FL + 20, 440, 150))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, MINT, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(BR_U); gu = BR_U + PAPA_LAG
    if -700 < xg < W + 700: sc.mid.append(lambda img, d: snowy_branch(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SPR_U); tu = SPR_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: LT.icepatch(d, xw, FL + 20, 560))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.4: sc.word("WHOOSH!", PXC + 200, 240, 120, BLUE, u - tu + 0.2)
    xs = at(MAIL_U); su = MAIL_U + PAPA_LAG
    if -500 < xs < W + 500:
        dk = clamp((u - su) / 0.3) * (1 - clamp((u - su - 0.6) / 0.6)); sc.mid.append(lambda img, d: LT.mailbox(d, xs + 60, FL + 10, dk))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.3: sc.snowhat = True
    dxx = PXC + 330 + 20 * math.sin(u * 2); dkw = dict(run=1.0, mirror=False, z=3)
    if 39.4 < u < 41.0:
        dkw.update(roar=1.0, z=7)
        sc.word("TINY ROAR!", 1250, 250, 100, ORANGE, u - 39.4)
    dex_at(sc, dxx, FL - abs(math.sin(u * 9)) * 20, **dkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    sc.over.append(lambda img, d: LT.flakes(d, t, 30, 5))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT SLED!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_bk(min(u + 2.0, 44.0)), WX + 300); frog_sled(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.snowhat = True
    dex_at(sc, PXC + 330, FL, run=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: bow(d, cx, cy, 1.6 * s, RED)
        elif i == 1:
            d.rounded_rectangle([cx - 80 * s, cy - 10 * s, cx + 70 * s, cy + 40 * s], radius=int(20 * s), fill=(90, 120, 220), outline=OUTL, width=4)
            d.rounded_rectangle([cx - 80 * s, cy - 60 * s, cx - 10 * s, cy + 10 * s], radius=int(14 * s), fill=(90, 120, 220), outline=OUTL, width=4)
            d.rectangle([cx - 90 * s, cy + 32 * s, cx + 80 * s, cy + 50 * s], fill=(255, 255, 255), outline=OUTL, width=3)
        else:
            d.ellipse([cx - 70 * s, cy - 40 * s, cx + 50 * s, cy + 40 * s], fill=(255, 150, 60), outline=OUTL, width=4)
            d.polygon([(cx + 40 * s, cy), (cx + 90 * s, cy - 40 * s), (cx + 90 * s, cy + 40 * s)], fill=(255, 150, 60), outline=OUTL)
            d.ellipse([cx - 45 * s, cy - 14 * s, cx - 25 * s, cy + 6 * s], fill=OUTL)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What goes on top of a present?", 80, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "A bow"), ("B", "A shoe"), ("C", "A fish")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A BOW!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "park"
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (POOLX - 300 - 1100) * (1 - (1 - q) ** 2)
    else: bx = POOLX - 300
    poof = clamp((u - STOP_U) / 0.8) if u > STOP_U else 0.0
    sc.mid.append(lambda img, d: sled_gift(d, bx, FL + 10, t, lid=clamp((u - STOP_U - 0.9) / 0.4) if u > STOP_U + 0.9 else 0.0))
    sc.mid.append(lambda img, d: LT.snow_pile(d, POOLX + 60, FL + 20, 520, 220))
    if 0 < poof < 1: sc.over.append(lambda img, d: snow_burst(d, POOLX - 120, FL - 150, poof, 24))
    top = (bx - 10, FL - 214)
    if u < STOP_U + 0.9: sc.actor("frog", "frog", top[0], top[1], 0.42, z=7, noshadow=True)
    else:
        q = u - STOP_U - 0.9; fx, fy = arc(top, (bx + 260, FL - 200), clamp(q / 0.6), 300)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 200 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if q < 1.4: sc.over.append(lambda img, d: K.confetti(d, bx, FL - 300, q, 30, seed=5))
        if 0.0 < q < 1.4: sc.word("SURPRISE!", bx + 100, 330, 120, GREEN, q)
        if 1.8 < q < 3.8: sc.word("SNOW PARTY!", 960, 300, 100, BLUE, q - 1.8)
    if u < GRAB_U: dex_at(sc, 200 + (bx - 420) * ease(u / GRAB_U), FL - 20 * abs(math.sin(u * 16)), mirror=False, run=1.0, z=7)
    else:
        dex_at(sc, bx - 330, FL, mirror=False, arm=95 if u < STOP_U else 150, arm_l=-95 if u < STOP_U else -150, laugh=u > STOP_U + 1.0, z=7)
        if u < STOP_U + 0.6:
            rx = bx - 330
            sc.over.append(lambda img, d: (d.line([(rx + 60, FL - 120), (bx - 160, FL - 60)], fill=OUTL, width=12), d.line([(rx + 60, FL - 120), (bx - 160, FL - 60)], fill=RED, width=6)))
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1100, 380, 100, MINT, u - GRAB_U)
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.snowhat = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    sc.over.append(lambda img, d: LT.flakes(d, t, 30, 5))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 600 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, DEX, GO!", u + 0.6, MINT, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]
    P.update(x=520); Kd.update(x=220); Dx.update(x=1190); sc.A["frog"].update(x=380)
    dk = clamp((u - SHINE_U) / 0.6)
    sc.back.append(lambda img, d: door(d, DOORX, 830, dk))
    lid = clamp((u - 14.6) / 0.4) if u > 14.6 else 0.0
    def gifts(img, d):
        for k in range(3):
            if u > 1.0 + 1.6 * k: c, r = GIFT[k]; present(d, 790 + 115 * k, FL + 10, 105, 90, c, r)
    sc.mid.append(gifts)
    if u < SHINE_U:
        for nm in ("kid", "papa", "dex"): sc.A[nm].update(arm=95 + 30 * math.sin(u * 4 + len(nm)), arm_l=-60, look=(30, 20) if nm != "dex" else (-30, 20))
        if 1.0 < u < 3.0: sc.word("FOLD!", 960, 330, 100, BLUE, u - 1.0)
        if 3.4 < u < 5.4: sc.word("TAPE!", 1100, 330, 100, ORANGE, u - 3.4)
        if 5.8 < u < 8.2: sc.word("BOW!", 1000, 330, 100, RED, u - 5.8)
    else:
        q = u - SHINE_U
        if q < 1.4: sc.word("DING-DONG!", DOORX - 200, 300, 100, PURP, q)
        tx = DOORX + 100 - 440 * ease(clamp((q - 0.6) / 1.2)); zx = DOORX + 260 - 320 * ease(clamp((q - 1.0) / 1.2))
        sc.actor("tula", "tula", tx, FL, 0.42, z=5, mirror=True, laugh=q > 2.2, wiggle=0.5, hug=1.0 if 2.6 < q < 4.4 else 0.0, arm=150, arm_l=-60)
        sc.actor("ziggy", "ziggy", zx, FL, 0.4, z=6, mirror=True, laugh=q > 2.2, run=1.0 if q < 2.2 else 0.0, arm=150 if q > 5.6 else 30, arm_l=-30)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=150, arm_l=-150, laugh=True, look=(40, 0))
        Dx.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 5, 20) if q > 5.0 else FL)
        if q > 5.6: sc.over.append(lambda img, d: K.confetti(d, 1600, 300, (q - 5.6) * 0.6, 40, seed=3))
        if 5.0 < q < 8.0: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "HAPPY HOLIDAYS!", 130, pop(q - 5.0, 0.3)))

def friends(sc, ph=0.0, dance=False, t=0.0):
    sc.actor("tula", "tula", 1420, FL - (abs(math.sin(ph * math.pi / 2)) * 40 if dance else 0), 0.42, z=3, mirror=True, laugh=True, wiggle=1.0 if dance else 0.4, hug=0.5 + 0.5 * math.sin(ph * math.pi / 2) if dance else 0.0, arm=150, arm_l=-150)
    sc.actor("ziggy", "ziggy", 1760, FL - (abs(math.sin(ph * math.pi / 2 + 1)) * 40 if dance else 0), 0.4, z=3, mirror=True, laugh=True, arm=150 + (25 * math.sin(ph * math.pi / 2) if dance else 0), arm_l=-150)
@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc)
    for i, (nm, x) in enumerate((("kid", 260), ("papa", 620), ("dex", 1080))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (24 if st % 2 else 0))
    friends(sc, u * 2, True, t)
    sc.A["frog"].update(x=850, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.over.append(lambda img, d: [bow(d, 200 + 380 * k, 120 + ((u * 120 + 200 * k) % 700), 0.7, RC[k % 6]) for k in range(5)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "WIGGLE-WRAP DANCE!", u + 0.4, PINK, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 1300, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 620)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["dex"].update(x=1080 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150, laugh=True, run=0.5)
    friends(sc, ph, True, t)
    sc.A["frog"].update(x=850, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PRESENT PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(x=620); sc.A["kid"].update(x=260); sc.A["frog"].update(x=850)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["dex"].update(x=1080, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    friends(sc, 0.0, False, t)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Dex will be back! TINY ROAR!", 70, MINT, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["dex"].update(roar=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "room"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.tape = False; sc.paper = 0.0; sc.bowhat = False; sc.bowk = 0; sc.snowhat = False
    V[beat](sc)
    if sc.bg == "room": img = ROOM.copy()
    elif sc.bg == "park": img = PARK.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    shc = (150, 100, 70) if sc.bg == "room" else (190, 200, 225)
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] != "custom":
            ST.shadow(d, a, FL + 4, shc)
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.tape: tape_strips(d, a, t)
            if sc.paper > 0: paper_wrap(d, a, sc.paper, t)
            if sc.bowk: bows_on(d, a, sc.bowk)
            if sc.bowhat: bow_hat(d, a)
            if sc.snowhat: snow_hat(d, a)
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
                if a_ is None or a_.get("hide") or a_.get("nodraw"): continue
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.bowhat or sc.snowhat or sc.paper >= 1.0 or sc.bowk): hy -= 110
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1100, 560
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "PRESENT PAPA!", BLUE, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _room_bg(cx, cy, blur=3):
    img = ROOM.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """PRESENT PAPA?! - Papa bursting out of a giant gift box with a bow on his head, confetti, lid flying."""
    img = _room_bg(1000, 520); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 980, 1060, 14); d = ImageDraw.Draw(img)
    bow_hat(d, dict(x=980, feet=1060, s=0.95), 1.9)
    big_box(d, 980, 1100, 620, 380, (70, 150, 235), RED, 0.0, 0.0, 0.0, 0.0, 0.0, "body")
    L = Tf(1420, 330, 1.0, 0.5); lidp = [L(-200, 0), L(200, 0), L(200, -60), L(-200, -60)]
    d.polygon(lidp, fill=(70, 150, 235), outline=OUTL); d.line(lidp + lidp[:1], fill=OUTL, width=6)
    K.confetti(d, 980, 500, 0.5, 60, seed=4)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.dex_sticker(img, 0.5, 1730, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PRESENT", "PAPA?!"], 400, 30, [135, 185], [ORANGE, BLUE])
    B.bubble(d, 1640, 90, "SURPRISE!", PINK, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """BOW PAPA?! - Papa covered in ten bows, the bow bag bursting, Dex and Barsy laughing."""
    img = _room_bg(960, 540); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170), 880, 1200, 14); d = ImageDraw.Draw(img)
    a_ = dict(x=880, feet=1200, s=0.95)
    for k, (dx, dy) in enumerate(BOWPOS): bow(d, 880 + dx * 1.2, B.head_y(0.95, 1200) + dy * 1.2, 1.2, RC[k % 6])
    bows_fly(d, 1250, 700, 0.5, 12, 3)
    S.dex_sticker(img, 0.5, 1720, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BOW", "PAPA?!"], 380, 30, [190, 190], [ORANGE, PINK])
    B.bubble(d, 1680, 90, "POP!", RED, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """PAPER PAPA?! - Papa wrapped head to toe in striped paper, peeking eyes, the paper roll rolling."""
    img = _room_bg(960, 540); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, arm=60, arm_l=-60), 880, 1180, 14); d = ImageDraw.Draw(img)
    a_ = dict(x=880, feet=1180, s=0.95); paper_wrap(d, a_, 1.0, 0.3)
    paper_roll(d, 1350, 1000, 1.6, RED, 0.4)
    S.dex_sticker(img, 0.5, 1720, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PAPER", "PAPA?!"], 380, 30, [170, 190], [ORANGE, RED])
    B.bubble(d, 1680, 90, "SPIN!", ORANGE, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_present_wrapping_mix_up", (W, H))
