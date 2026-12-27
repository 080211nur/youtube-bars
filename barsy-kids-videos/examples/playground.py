"""Papa's Playground Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-22, third long video of the day, Dex plays again).
Setting: a sunny TOWN PARK playground (slide with a tube, swings, seesaw, merry-go-round, sandbox, balloons on the bench)
and a scrolling park path for the balloon chase (trees, benches, lamp posts, flower beds).
Story: playground day! PLAN slide / swing / seesaw / spin = FUN -> someone is zooming down the slide... WHEEE, it's Dex!
-> SONG 1 "Playground Play" -> Dex hops up 5 ladder steps -> TRY 1 Papa gets stuck in the tube slide = STUCK PAPA ->
TRY 2 Papa swings so high he loops the bar = TANGLED PAPA -> call & response UP! DOWN! WHEEE! -> which sand castle
is Froggy in? -> TRY 3 Papa on the seesaw, tiny Dex jumps on the other end... BOING! = FLYING PAPA (hook), he lands
in the sandbox = SANDY PAPA with a bucket hat -> sub BONK -> TRY 4 the merry-go-round spins too fast = DIZZY PAPA -> sad ->
Dex: take TURNS / hold ON tight / go SLOW / play TOGETHER -> SONG 2 "Ten Little Steps" -> TWIST Froggy grabs the balloons
and floats away -> CHASE in the park (bench HOP, branch DUCK, puddle SLIDE, lamp post BONK + leaf hat) -> QUIZ "What goes
UP and DOWN?" -> Dex runs up the slide and swats the string with his tail, Froggy slides down WHEEE into Papa's arms ->
taking turns together -> seesaw dance -> reprise party -> outro.
Hook (first 5 s): FLYING PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
whoa, chimes, bonk, plop, clack, squeak = TY.whoa, TY.chimes, TY.bonk, TY.plop, TY.clack, TY.squeak
Tf = LT.Tf

W, H = 1920, 1080
FL = 950
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
DX, DS = 1500, 0.36
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); SAND = (245, 215, 140); SAND2 = (225, 190, 110)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Up the lad ~der, one, two, three,", "E5 E5 G5 A5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Down the slide, so fast and free!", "D5 E5 F5 E5 D5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Swing up high and touch the sky,", "E5 G5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Dex goes ti ~ny roar, oh my!", "F5 A5 G5 F5 E5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("See ~saw, see ~saw, up and down,", "G5 E5 G5 E5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Best ~est play ~ground in the town!", "A5 G5 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Come and play, it's fun to do,", "G5 A5 B5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Play ~ground fun for me and you!", "C6 A5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, climb ~ing up we go,", "G4 C5 E5 E5 F5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, step ~ping nice and slow!", "A4 D5 F5 F5 G5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, hold the rail so tight,", "B4 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Up and up to such a height!", "C5 E5 G5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, we're al ~most there,", "A5 A5 G5 F5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine, ten, up high in the air!", "G5 G5 F5 E5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten lit ~tle steps, one, two, three,", "C5 E5 G5 C6 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Down we slide, so fast, whee ~ee!", "G5 F5 E5 D5 C5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Play ~ground fun with Dex, hoo ~ray!", "C6 A5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 16.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 18.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
POUR_U, GROW_U, BURST_U, TUL3_U, OFF_U = 1.4, 3.4, 7.0, 13.0, 14.6          # try3: sit, Dex climbs, BOING, Dex helps, bucket off
FLY_D = 3.0                                                               # Papa's flight time
HOOK_BEAT, HOOK_U = "try3", BURST_U + 1.2
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Playground day!"), ("open", 3.6, "papa", "I'm a playground champ!"), ("open", 6.4, "kid", "Slide! Swing! Spin!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Slide, swing, seesaw..."), ("plan", 4.4, "kid", "...and spin!"), ("plan", 8.4, "star", "So much fun!"),
    ("meet", 0.6, "kid", "Look! The slide!"), ("meet", 2.8, "papa", "Who is that?"), ("meet", 5.0, "kid", "It's Dex!"),
    ("meet", 6.6, "dex", "Tiny... ROAR!"), ("meet", 9.6, "dex", "Let's play together!"), ("meet", 12.6, "kid", "Yay, Dex!"),
    ("count", 0.6, "dex", "Count the steps!"), ("count", 9.0, "kid", "FIVE steps! Wheee!"),
    ("try1", 0.6, "papa", "The slide! Easy!"), ("try1", 4.0, "kid", "Papa, the tube is tiny!"), ("try1", 8.4, "papa", "I'm stuck!"),
    ("try1", 11.6, "dex", "A STUCK PAPA!"), ("try1", 16.2, "kid", "Silly Papa!"), ("try1", 18.4, "papa", "I meant to do that!"),
    ("try2", 0.6, "papa", "Now the swing!"), ("try2", 4.0, "kid", "Not so high, Papa!"), ("try2", 11.4, "kid", "Papa is all tangled!"),
    ("try2", 13.6, "dex", "A TANGLED PAPA!"), ("try2", 16.6, "papa", "Unwind me, please!"),
    ("callresp", 0.6, "dex", "Play with us!"), ("callresp", 4.6, "dex", "Now DOWN!"), ("callresp", 8.6, "kid", "And WHEEE!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "dex", "In a sand castle!"), ("froggy", 7.0, "dex", "Which one is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "The seesaw! Easy!"), ("try3", 3.6, "dex", "My turn! Tiny..."), ("try3", 5.6, "dex", "...ROAR JUMP!"),
    ("try3", 10.6, "kid", "Papa can FLY!"), ("try3", 12.4, "dex", "Uh-oh! The sandbox!"), ("try3", 15.6, "papa", "Thank you, Dex!"),
    ("try3", 18.6, "kid", "A sandy Papa!"),
    ("try4", 0.6, "papa", "Spin, spin! Faster!"), ("try4", 3.6, "kid", "Too fast, Papa!"), ("try4", 10.4, "kid", "A DIZZY PAPA!"),
    ("try4", 12.4, "dex", "Wobble, wobble!"), ("try4", 15.4, "papa", "Two Barsys?"),
    ("sad", 1.0, "papa", "The playground is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "dex", "I know play tricks!"), ("lesson", 3.6, "dex", "Take turns, hold on..."), ("lesson", 7.2, "dex", "...and go slow!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "dex", "Let's count steps!"),
    ("twist", 0.6, "kid", "Look, balloons!"), ("twist", 2.6, "frog", "Ribbit! So pretty!"), ("twist", 5.6, "kid", "Froggy! Hold on!"),
    ("twist", 8.6, "papa", "He's floating away!"), ("twist", 11.6, "dex", "Follow those balloons!"), ("twist", 13.8, "dex", "Tiny ROAR... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "dex", "A bench! HOP!"), ("chase", 12.4, "kid", "A low branch!"),
    ("chase", 16.6, "dex", "DUCK!"), ("chase", 22.0, "kid", "A puddle! Uh-oh!"), ("chase", 27.4, "papa", "Slippy!"),
    ("chase", 31.4, "dex", "The lamp post! Look out!"), ("chase", 36.6, "papa", "A leaf hat!"), ("chase", 39.4, "dex", "Tiny... ROAR!"),
    ("chase", 44.0, "kid", "The slide! Almost there!"),
    ("land", 0.8, "kid", "Go, Dex, go!"), ("land", 2.4, "dex", "Tail SWISH!"), ("land", 5.8, "frog", "Ribbit! Wheee!"),
    ("land", 10.8, "papa", "Hooray for Dex!"), ("land", 14.2, "kid", "Dex saved Froggy!"),
    ("final", 0.6, "dex", "Now take turns!"), ("final", 3.4, "kid", "My turn! Wheee!"), ("final", 6.4, "dex", "My turn! Wheee!"),
    ("final", 9.6, "papa", "Slow and safe!"), ("final", 12.6, "kid", "Best playground day!"), ("final", 15.2, "dex", "Tiny ROAR of joy!"),
    ("dance", 1.8, "dex", "Seesaw dance!"), ("dance", 5.0, "kid", "Up and down!"), ("dance", 9.2, "papa", "I'm a dancing seesaw!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
SLX = 900                                  # slide ramp bottom (x); the ramp rises to the right
RAMP_A = math.atan2(-380, 420); RAMP_L = math.hypot(420, 380)
def ramp_pt(q, off=0.0):
    """point at fraction q along the slide ramp (0 bottom, 1 top), off px above the ramp surface."""
    ux, uy = math.cos(RAMP_A), math.sin(RAMP_A); nx, ny = uy, -ux
    return (SLX + ux * RAMP_L * q + nx * off, FL - 20 + uy * RAMP_L * q + ny * off)
TOPX, TOPY = SLX + 420, FL - 400
def slide(d, x=SLX, part="all"):
    """playground slide: orange ramp from (x, FL) up to the blue platform, ladder on the right."""
    if part in ("all", "back"):
        for xx in (x + 430, x + 560): d.rectangle([xx - 10, FL - 400, xx + 10, FL + 4], fill=(60, 140, 230), outline=OUTL, width=4)
        for k in range(6): d.line([(x + 430, FL - 50 - k * 60), (x + 560, FL - 50 - k * 60)], fill=OUTL, width=10); d.line([(x + 432, FL - 50 - k * 60), (x + 558, FL - 50 - k * 60)], fill=(255, 210, 60), width=5)
        d.polygon([(x + 400, FL - 410), (x + 580, FL - 410), (x + 580, FL - 380), (x + 400, FL - 380)], fill=(60, 140, 230), outline=OUTL)
        d.polygon([(x + 410, FL - 410), (x + 490, FL - 540), (x + 570, FL - 410)], fill=RED, outline=OUTL); d.line([(x + 410, FL - 410), (x + 490, FL - 540), (x + 570, FL - 410)], fill=OUTL, width=5)
        p0, p1 = (x - 20, FL), (x + 420, FL - 400)
        d.line([p0, p1], fill=OUTL, width=56); d.line([p0, p1], fill=(255, 140, 40), width=42)
        d.line([(x - 10, FL - 14), (x + 410, FL - 410)], fill=(255, 190, 110), width=8)
        d.rectangle([x + 170, FL - 160, x + 186, FL + 4], fill=(60, 140, 230), outline=OUTL, width=3)
TUBE = (0.24, 0.58)
def tube(d):
    """a short orange-striped tube over the middle of the ramp."""
    a, b = ramp_pt(TUBE[0], 60), ramp_pt(TUBE[1], 60)
    cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; T = Tf(cx, cy, 1.0, RAMP_A); hl = RAMP_L * (TUBE[1] - TUBE[0]) / 2
    body = [T(-hl, -150), T(hl, -150), T(hl, 130), T(-hl, 130)]
    d.polygon(body, fill=(70, 170, 230), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=7)
    for k in range(1, 5):
        q = -hl + 2 * hl * k / 5; d.line([T(q, -146), T(q, 126)], fill=(255, 220, 80), width=14)
    for e in (-hl, hl):
        p0, p1 = T(e, -150), T(e, 130); d.line([p0, p1], fill=OUTL, width=22); d.line([p0, p1], fill=(40, 120, 190), width=12)
SWX, BARY, SWL = 1150, 170, 620
def swing_frame(d, x=SWX):
    for sx in (-1, 1):
        d.line([(x + sx * 380, FL + 4), (x + sx * 300, BARY)], fill=OUTL, width=30); d.line([(x + sx * 380, FL + 4), (x + sx * 300, BARY)], fill=(230, 90, 80), width=20)
        d.line([(x + sx * 220, FL + 4), (x + sx * 300, BARY)], fill=OUTL, width=30); d.line([(x + sx * 220, FL + 4), (x + sx * 300, BARY)], fill=(230, 90, 80), width=20)
    d.line([(x - 320, BARY), (x + 320, BARY)], fill=OUTL, width=32); d.line([(x - 320, BARY), (x + 320, BARY)], fill=(230, 90, 80), width=22)
def swing_seat(d, ang, x=SWX, L=SWL, wrap=0.0):
    """seat on two chains; ang radians from straight down; wrap 0..1 = chains wound round the bar."""
    L_ = L * (1 - 0.82 * clamp(wrap))
    sx, sy = x + L_ * math.sin(ang), BARY + L_ * math.cos(ang)
    for dx in (-60, 60): d.line([(x + dx, BARY), (sx + dx, sy)], fill=OUTL, width=7); d.line([(x + dx, BARY), (sx + dx, sy)], fill=(190, 190, 200), width=3)
    if wrap > 0.05:
        for k in range(int(6 * wrap)): d.ellipse([x - 70, BARY - 22 + 4 * k, x + 70, BARY + 22 + 4 * k], outline=(160, 160, 170), width=6)
    d.rounded_rectangle([sx - 80, sy - 10, sx + 80, sy + 14], radius=6, fill=YEL, outline=OUTL, width=4)
    return sx, sy
SSX = 1150
def seesaw(d, tilt, x=SSX):
    """tilt + = the left end goes down (radians)."""
    d.polygon([(x - 70, FL + 6), (x + 70, FL + 6), (x, FL - 120)], fill=(60, 140, 230), outline=OUTL); d.line([(x - 70, FL + 6), (x + 70, FL + 6), (x, FL - 120)], fill=OUTL, width=5)
    T = Tf(x, FL - 120, 1.0, -tilt)
    plank = [T(-330, -18), T(330, -18), T(330, 18), T(-330, 18)]
    d.polygon(plank, fill=(255, 150, 50), outline=OUTL); d.line(plank + plank[:1], fill=OUTL, width=6)
    for e in (-280, 280):
        h0, h1 = T(e, -18), T(e, -70); d.line([h0, h1], fill=OUTL, width=14); d.line([h0, h1], fill=(60, 140, 230), width=8)
        d.ellipse([h1[0] - 20, h1[1] - 12, h1[0] + 20, h1[1] + 12], fill=RED, outline=OUTL, width=3)
    d.ellipse([x - 16, FL - 136, x + 16, FL - 104], fill=YEL, outline=OUTL, width=3)
def seesaw_end(tilt, side, x=SSX):
    T = Tf(x, FL - 120, 1.0, -tilt); return T(side * 300, -18)
MGX = 1150
def merry(d, ang, x=MGX, part="all"):
    """merry-go-round: a colourful disc (ellipse) with handle bars; ang = turn angle."""
    rx, ry, cy = 330, 70, FL - 40
    if part in ("all", "back"):
        d.rectangle([x - 40, cy, x + 40, FL + 6], fill=(120, 120, 140), outline=OUTL, width=4)
        d.ellipse([x - rx, cy - ry + 26, x + rx, cy + ry + 26], fill=(60, 120, 200), outline=OUTL, width=5)
        d.ellipse([x - rx, cy - ry, x + rx, cy + ry], fill=(255, 220, 90), outline=OUTL, width=6)
        for k in range(6):
            a0 = ang + k * math.pi / 3
            pts = [(x, cy)] + [(x + rx * math.cos(a0 + j * math.pi / 3 / 6), cy + ry * math.sin(a0 + j * math.pi / 3 / 6)) for j in range(7)]
            d.polygon(pts, fill=RC[k], outline=OUTL)
        d.ellipse([x - 50, cy - 12, x + 50, cy + 12], fill=(255, 255, 255), outline=OUTL, width=4)
    if part in ("all", "bars"):
        for k in range(6):
            a0 = ang + k * math.pi / 3 + 0.26
            ex, ey = x + rx * 0.8 * math.cos(a0), cy + ry * 0.8 * math.sin(a0)
            if (part == "bars") != (math.sin(a0) > 0): continue
            d.line([(ex, ey), (ex, ey - 150)], fill=OUTL, width=12); d.line([(ex, ey), (ex, ey - 150)], fill=(220, 220, 235), width=6)
            d.line([(ex, ey - 150), (x, cy - 170)], fill=OUTL, width=10); d.line([(ex, ey - 150), (x, cy - 170)], fill=(220, 220, 235), width=5)
def merry_back_bars(d, ang, x=MGX):
    rx, ry, cy = 330, 70, FL - 40
    for k in range(6):
        a0 = ang + k * math.pi / 3 + 0.26
        if math.sin(a0) > 0: continue
        ex, ey = x + rx * 0.8 * math.cos(a0), cy + ry * 0.8 * math.sin(a0)
        d.line([(ex, ey), (ex, ey - 150)], fill=OUTL, width=12); d.line([(ex, ey), (ex, ey - 150)], fill=(220, 220, 235), width=6)
        d.line([(ex, ey - 150), (x, cy - 170)], fill=OUTL, width=10); d.line([(ex, ey - 150), (x, cy - 170)], fill=(220, 220, 235), width=5)
SBX = 520
def sandbox(d, x=SBX, w=300):
    d.polygon([(x - w, FL + 40), (x + w, FL + 40), (x + w - 40, FL - 30), (x - w + 40, FL - 30)], fill=SAND, outline=OUTL)
    d.line([(x - w, FL + 40), (x + w, FL + 40)], fill=(200, 120, 70), width=18); d.line([(x - w + 40, FL - 30), (x + w - 40, FL - 30)], fill=(200, 120, 70), width=10)
    for k in range(5): d.arc([x - w + 60 + 110 * k, FL - 10, x - w + 130 + 110 * k, FL + 20], 200, 340, fill=SAND2, width=4)
def castle(d, x, base, s=1.0, wig=0.0, t=0.0, lift=0.0):
    """an upside-down-bucket sand castle; lift px raises it (Froggy pops out)."""
    a_ = wig * 0.08 * math.sin(t * 24); T = Tf(x, base - lift, s, a_)
    body = [T(-90, 0), T(90, 0), T(70, -140), T(-70, -140)]
    d.polygon(body, fill=SAND, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=5)
    for k in range(3):
        c0 = T(-70 + 50 * k, -140); c1 = T(-40 + 50 * k, -175)
        d.rectangle([min(c0[0], c1[0]), min(c0[1], c1[1]), max(c0[0], c1[0]), max(c0[1], c1[1])], fill=SAND, outline=OUTL, width=4)
    w0 = T(-20, 0); w1 = T(20, -60); d.chord([w0[0], w1[1], w1[0], w0[1] + 30], 180, 360, fill=SAND2, outline=OUTL, width=3)
    f0 = T(0, -175); d.line([f0, (f0[0], f0[1] - 60)], fill=OUTL, width=4); d.polygon([(f0[0], f0[1] - 60), (f0[0] + 40, f0[1] - 48), (f0[0], f0[1] - 36)], fill=RED, outline=OUTL)
def bucket(d, x, y, s=1.0, col=RED, rot=0.0, upside=False):
    T = Tf(x, y, s, rot); sg = -1 if upside else 1
    body = [T(-60, -60 * sg), T(60, -60 * sg), T(45, 60 * sg), T(-45, 60 * sg)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=5)
    d.line([T(-60, -60 * sg), T(60, -60 * sg)], fill=(255, 255, 255), width=8)
    h0, h1 = T(-60, -60 * sg), T(60, -60 * sg); x0, x1 = sorted((h0[0], h1[0])); ym = (h0[1] + h1[1]) / 2
    if x1 - x0 > 20: d.arc([x0, ym - 50, x1, ym + 50], 180 if not upside else 0, 360 if not upside else 180, fill=OUTL, width=5)
def bench(d, x, base, s=1.0):
    d.rectangle([x - 170 * s, base - 90 * s, x + 170 * s, base - 70 * s], fill=(200, 140, 80), outline=OUTL, width=4)
    for k in range(2): d.rectangle([x - 170 * s, base - (150 + 30 * k) * s, x + 170 * s, base - (130 + 30 * k) * s], fill=(200, 140, 80), outline=OUTL, width=4)
    for sx in (-1, 1): d.rectangle([x + sx * 140 * s - 10, base - 90 * s, x + sx * 140 * s + 10, base], fill=(70, 70, 80), outline=OUTL, width=3)
def balloons(d, x, y, t, n=5, tie=None, s=1.0):
    """bunch of balloons with strings meeting at (x, y); tie = where the strings end (bench post / Froggy's hand)."""
    tx, ty = tie if tie else (x, y + 160 * s)
    for k in range(n):
        a_ = -math.pi / 2 + (k - (n - 1) / 2) * 0.42; bx = x + 120 * s * math.cos(a_) + 6 * math.sin(t * 3 + k); by = y + 70 * s * math.sin(a_) - 20 * s
        d.line([(tx, ty), (bx, by + 46 * s)], fill=OUTL, width=3)
        d.ellipse([bx - 44 * s, by - 52 * s, bx + 44 * s, by + 46 * s], fill=RC[k % 6], outline=OUTL, width=4)
        d.ellipse([bx - 24 * s, by - 34 * s, bx - 10 * s, by - 16 * s], fill=(255, 255, 255))
        d.polygon([(bx - 8 * s, by + 46 * s), (bx + 8 * s, by + 46 * s), (bx, by + 56 * s)], fill=RC[k % 6], outline=OUTL)
BALX, BALY = 1800, 560
def lamp(d, x, base, dk=0.0):
    a_ = 0.06 * dk; T = Tf(x, base, 1.0, a_)
    d.line([T(0, 0), T(0, -520)], fill=OUTL, width=26); d.line([T(0, 0), T(0, -520)], fill=(60, 70, 90), width=16)
    c = T(0, -560); d.ellipse([c[0] - 48, c[1] - 48, c[0] + 48, c[1] + 48], fill=(255, 240, 160), outline=OUTL, width=5)
def low_branch(d, x, t):
    d.rectangle([x + 260, 160, x + 360, FL], fill=(150, 100, 60), outline=OUTL, width=6)
    d.polygon([(x + 300, 520), (x - 400, 600 + 10 * math.sin(t * 2)), (x - 400, 640), (x + 300, 580)], fill=(150, 100, 60), outline=OUTL)
    for k in range(7):
        bx = x - 350 + 110 * k; by = 620 + 10 * math.sin(t * 2 + k)
        d.ellipse([bx - 70, by - 60, bx + 70, by + 30], fill=(90, 180, 80), outline=OUTL, width=4)
    for (bx, by, r) in ((x + 310, 160, 200), (x + 140, 240, 140), (x + 480, 240, 140)): d.ellipse([bx - r, by - r * 0.8, bx + r, by + r * 0.8], fill=(90, 180, 80), outline=OUTL, width=6)
def puddle(d, x, base, w=560):
    d.ellipse([x - w / 2, base - 30, x + w / 2, base + 36], fill=(150, 200, 250), outline=(90, 150, 220), width=5)
    d.ellipse([x - w / 4, base - 14, x - w / 16, base + 6], fill=(205, 232, 255))
def sand_cloud(d, x, y, tt, n=18, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        a_ = rnd.uniform(math.pi, 2 * math.pi); v = rnd.uniform(250, 600)
        px = x + math.cos(a_) * v * tt; py = y + math.sin(a_) * v * tt + 700 * tt * tt; r = rnd.uniform(12, 26) * (1 - 0.5 * tt)
        d.ellipse([px - r, py - r, px + r, py + r], fill=SAND, outline=SAND2, width=2)
def bird(d, x, y, t, s=1.0):
    f = 20 * math.sin(t * 12) * s
    d.line([(x - 30 * s, y - f), (x, y), (x + 30 * s, y - f)], fill=OUTL, width=5)

# Papa overlays
def sand_coat(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); rnd = random.Random(11)
    for k in range(26):
        px = x + rnd.uniform(-190, 190); py = hy + rnd.uniform(-120, 520); r = rnd.uniform(14, 30)
        d.ellipse([px - r, py - r * 0.8, px + r, py + r * 0.8], fill=SAND, outline=SAND2, width=2)
def bucket_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 150 * s
    bucket(d, x, top - 10, 1.5, RED, 0.12, upside=True)
def tangle(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k in range(4):
        y = hy + 120 + 110 * k
        d.arc([x - 210, y - 50, x + 210, y + 50], 0, 360, fill=OUTL, width=12); d.arc([x - 210, y - 50, x + 210, y + 50], 0, 360, fill=(190, 190, 200), width=6)
def leaf_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 170 * s
    for k in range(5):
        lx = x - 120 + 60 * k; ly = top - 20 * math.sin(k * 1.3)
        d.ellipse([lx - 50, ly - 26, lx + 50, ly + 26], fill=[(240, 150, 50), (230, 90, 60), (250, 200, 60), (120, 180, 70), (240, 120, 40)][k], outline=OUTL, width=3)

# ---------------- the park ----------------
def sky(d):
    for y in range(0, 840, 4): c = min(235, int(150 + 85 * y / 700)); d.rectangle([0, y, W, y + 4], fill=(c - 40, min(255, c + 5), 255))
def park_tree(d, x, base, s=1.0, col=(90, 180, 80)):
    d.rectangle([x - 34 * s, base - 300 * s, x + 34 * s, base], fill=(150, 100, 60), outline=OUTL, width=5)
    for (bx, by, r) in ((0, -360, 170), (-130, -290, 120), (130, -280, 125)):
        d.ellipse([x + bx * s - r * s, base + by * s - r * 0.8 * s, x + bx * s + r * s, base + by * s + r * 0.8 * s], fill=col, outline=OUTL, width=5)
def ground(d, i=0):
    d.rectangle([0, 830, W, H], fill=(120, 195, 90)); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    K.flowers(d, W, 850, 1040, seed=7 + i, n=18)
def make_park():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); sky(d)
    K.sun(d, 1700, 140, 80, 0.0)
    for (x, y, s) in ((300, 130, 0.6), (1100, 100, 0.5)): K.cloud(d, x, y, s)
    for (x, s, c) in ((140, 1.1, (90, 180, 80)), (1880, 1.0, (110, 190, 90)), (640, 0.7, (120, 195, 95))): park_tree(d, x, 830, s, c)
    for k in range(0, W, 60): d.rectangle([k, 730, k + 24, 830], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, 760, W, 776], fill=(255, 255, 255), outline=OUTL, width=3)
    ground(d)
    return img
PARK = make_park()

TILE_KIND = ["trees", "benches", "flowers", "trees", "lamps", "benches"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); sky(d)
    for (x, y, s) in ((300 + 400 * (i % 2), 140, 0.55), (1300, 110, 0.45)): K.cloud(d, x, y, s)
    d.ellipse([-400, 650, 1200, 1000], fill=(140, 205, 110), outline=OUTL, width=4); d.ellipse([800, 670, 2400, 1000], fill=(130, 200, 100), outline=OUTL, width=4)
    if kind == "trees":
        for k in range(4): park_tree(d, 250 + 470 * k, 840, 0.9 + 0.15 * (k % 2), [(90, 180, 80), (110, 190, 90), (240, 160, 60)][(k + i) % 3])
    elif kind == "benches":
        park_tree(d, 300, 840, 1.0); park_tree(d, 1600, 840, 1.1, (240, 160, 60)); bench(d, 960, 845, 1.0)
    elif kind == "lamps":
        for k in range(3): lamp(d, 300 + 650 * k, 845)
        park_tree(d, 640, 840, 0.8)
    else:
        for k in range(3): park_tree(d, 400 + 600 * k, 840, 0.8, (110, 190, 90))
        for k in range(10): d.ellipse([100 + 180 * k, 800, 160 + 180 * k, 840], fill=RC[k % 6], outline=OUTL, width=3)
    d.rectangle([0, 830, W, 900], fill=(120, 195, 90)); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    d.rectangle([0, 900, W, H], fill=(225, 205, 165)); d.line([(0, 900), (W, 900)], fill=OUTL, width=4)
    for k in range(8): d.line([(k * 260, 900), (k * 260 - 40, H)], fill=(205, 185, 145), width=3)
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

# ---------------- audio ----------------
def rawr(mix, st, amp=0.2, n=1): S.dex_rawr_sfx(mix, st, amp, n)
def stomp(mix, st, amp=0.12, n=3): S.dex_stomp_sfx(mix, st, amp, n)
def wheee(mix, st, dur=1.0, amp=0.12): mix.add(st, S.whistle_slide(1200, 500, dur, amp))
def creak(mix, st, n=2, amp=0.06):
    for k in range(n): mix.add(st + 0.5 * k, S.whistle_slide(380, 300, 0.25, amp))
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.4, 0.1); mix.add(T + 1.6, B.word_yay(), 0.6, mouth="kid")
    wheee(mix, T + 6.6, 0.6, 0.08); creak(mix, T + 7.4); mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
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
    ST.bed(mix, T, T + POP_U, "sneaky", 0.34); stomp(mix, T + 0.8, 0.08, 4)
    mix.riser(T + 2.6, 1.4, 0.1); wheee(mix, T + 3.2, 1.4, 0.14)
    mix.boing(T + POP_U, 0.5); mix.thud(T + POP_U + 0.05, 0.2); chimes(mix, T + POP_U + 0.2, 0.12)
    ST.bed(mix, T + POP_U + 0.4, T + 16, "happy", 0.34, 116); rawr(mix, T + 6.9, 0.22); chimes(mix, T + 8.0, 0.12)
    mix.add(T + 7.6, B.load_clip("ha_ha_ha"), 0.9, mouth="kid"); mix.add(T + 13.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["dex"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 1: wheee(mix, L["t0"] + 0.6, 0.8, 0.06)
        if L["li"] == 3: rawr(mix, L["t0"] + 2.6, 0.12)
        if L["li"] == 4: creak(mix, L["t0"] + 0.2, 3, 0.04)
COUNT_C = [1.6, 2.6, 3.6, 4.6, 5.6]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): squeak(mix, T + st, 0.1); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    wheee(mix, T + 7.0, 1.4, 0.14); mix.boing(T + 8.6, 0.3)
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
WILD_U, SOAK_U = 3.2, 7.0          # try1: climbs up / slides into the tube / stuck
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WILD_U, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(5): mix.tone(T + 1.0 + 0.35 * k, 500 + 60 * k, 0.06, 0.06, "wood")
    wheee(mix, T + WILD_U, 1.0, 0.12); ST.bed(mix, T + WILD_U, T + SOAK_U + 1.0, "sneaky", 0.32)
    mix.thud(T + WILD_U + 1.0, 0.3); squeak(mix, T + WILD_U + 1.2, 0.12)
    for k in range(5): mix.thud(T + WILD_U + 1.6 + 0.4 * k, 0.1); squeak(mix, T + WILD_U + 1.7 + 0.4 * k, 0.06)
    mix.add(T + SOAK_U - 2.0, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + SOAK_U + 1.6, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    stomp(mix, T + 13.2, 0.08, 3); mix.pop(T + 14.6, 0.8); S.hit(mix, T + 14.6, 0.4); wheee(mix, T + 14.7, 0.8, 0.14); mix.thud(T + 15.6, 0.4); mix.boing(T + 15.7, 0.3)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
GRAB2, SPIN2, STOP2 = 2.2, 3.6, 9.4      # try2: swing higher / loop round the bar / tangled
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SPIN2, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    creak(mix, T + 1.0, 4, 0.05)
    mix.riser(T + SPIN2, STOP2 - SPIN2, 0.12); ST.bed(mix, T + SPIN2, T + STOP2, "chase", 0.34)
    for k in range(6): mix.add(T + SPIN2 + 0.9 * k, S.whoosh(0.5, 0.15, False, seed=k + 2))
    mix.add(T + SPIN2 + 2.6, whoa(4), 0.8, mouth="papa")
    for k in range(8): mix.tone(T + STOP2 - 1.6 + 0.2 * k, 1200 - 60 * k, 0.05, 0.05, "glock")
    mix.thud(T + STOP2, 0.3); mix.boing(T + STOP2 + 0.1, 0.4)
    ST.bed(mix, T + STOP2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 17.8 + 0.15 * k, 900 - 60 * k, 0.05, 0.05, "glock")
    mix.thud(T + 18.8, 0.3)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): mix.add(T + 1.6 + 0.9 * k, S.whistle_slide(500, 1000, 0.3, 0.06))
    for k in range(3): mix.add(T + 5.6 + 0.9 * k, S.whistle_slide(1000, 500, 0.3, 0.06))
    wheee(mix, T + 9.6, 1.2, 0.12); chimes(mix, T + 10.2, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [820, 1140, 1460]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); plop(mix, T + 2.0, 0.2)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    for k in range(3): mix.tone(T + 10.4 + 0.15 * k, 400, 0.06, 0.08, "wood")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + POUR_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.thud(T + POUR_U + 0.4, 0.4); creak(mix, T + POUR_U + 0.5, 2, 0.08)
    ST.bed(mix, T + GROW_U, T + BURST_U, "sneaky", 0.34, 100)
    for k in range(5): mix.tone(T + GROW_U + 0.3 * k, 500 + 60 * k, 0.06, 0.06, "wood")
    rawr(mix, T + 5.9, 0.2); mix.riser(T + 5.8, BURST_U - 5.8, 0.14)
    mix.thud(T + BURST_U, 0.5); mix.boing(T + BURST_U, 0.7); S.hit(mix, T + BURST_U, 0.5)
    mix.add(T + BURST_U + 0.05, S.whistle_slide(400, 1800, 1.2, 0.14)); mix.add(T + BURST_U + 0.2, whoa(5), 0.9, mouth="papa")
    ST.bed(mix, T + BURST_U + 0.4, T + BURST_U + FLY_D, "chase", 0.34)
    mix.add(T + BURST_U + 1.6, S.whistle_slide(1800, 300, 1.3, 0.12))
    mix.thud(T + BURST_U + FLY_D, 0.6); mix.add(T + BURST_U + FLY_D, S.whoosh(0.6, 0.3, False, seed=4)); bonk(mix, T + BURST_U + FLY_D + 0.3, 0.4)
    ST.bed(mix, T + BURST_U + FLY_D + 0.6, T + TUL3_U, "happy", 0.3, 112); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    stomp(mix, T + TUL3_U - 0.8, 0.08, 3); mix.pop(T + TUL3_U + 0.6, 0.6); mix.boing(T + TUL3_U + 0.7, 0.3)
    chimes(mix, T + OFF_U + 0.2, 0.12); ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
FAN_U, BLOW_U, WRAP_U = 2.0, 4.4, 8.4     # try4: push / ride faster / flung off dizzy
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + FAN_U, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    t = T + 0.6; g = 0.5
    while t < T + WRAP_U: mix.tone(t, 300 + 80 * (t - T) / WRAP_U * 6, 0.06, 0.05, "wood"); t += g; g = max(0.12, g * 0.9)
    ST.bed(mix, T + FAN_U, T + WRAP_U, "chase", 0.34); mix.riser(T + BLOW_U, WRAP_U - BLOW_U, 0.12); mix.add(T + BLOW_U + 0.5, whoa(5), 0.8, mouth="papa")
    mix.add(T + WRAP_U, S.whoosh(0.6, 0.3)); mix.thud(T + WRAP_U + 0.6, 0.4); mix.boing(T + WRAP_U + 0.7, 0.3)
    for k in range(6): mix.tone(T + WRAP_U + 1.0 + 0.25 * k, [1568, 1318, 1568, 1318, 1568, 1318][k], 0.15, 0.05, "glock")
    ST.bed(mix, T + WRAP_U + 1.0, T + 19, "happy", 0.3, 116); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("Take TURNS", 1.0, 3.0), ("Hold ON tight", 3.6, 5.0), ("Go SLOW", 5.4, 7.0), ("Play TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); rawr(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    rawr(mix, T + 18.8, 0.12)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["dex"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): mix.pop(ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    wheee(mix, L2[7]["t0"] + 0.4, 1.4, 0.1); chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); mix.pop(T + HOPC_U + 0.8, 0.3)
    mix.add(T + ROLLC_U, S.whistle_slide(300, 1200, 1.4, 0.1)); chimes(mix, T + ROLLC_U + 0.2, 0.1)
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); stomp(mix, T + 11.2, 0.12, 4); rawr(mix, T + 14.6, 0.16)
POOL_U, BR_U, SPR_U, MAIL_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = POOL_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = BR_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = SPR_U + PAPA_LAG; plop(mix, T + tu, 0.3); mix.add(T + tu + 0.1, S.whistle_slide(500, 1300, 1.0, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = MAIL_U + PAPA_LAG; bonk(mix, T + su, 0.7); mix.add(T + su + 0.3, S.whoosh(0.3, 0.15, False, seed=3))
    rawr(mix, T + 39.6, 0.3); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); creak(mix, T + 11.2, 2, 0.08); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.6, 5.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    for k in range(5): mix.tone(T + JUMP_U + 0.3 * k, 500 + 60 * k, 0.06, 0.06, "wood")
    mix.add(T + GRAB_U, S.whoosh(0.4, 0.3)); mix.pop(T + GRAB_U + 0.2, 0.4); chimes(mix, T + GRAB_U + 0.3, 0.12)
    wheee(mix, T + STOP_U, 1.6, 0.16); mix.boing(T + STOP_U + 1.7, 0.4)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
SHINE_U = 11.8
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 18, "happy", 0.32, 116)
    wheee(mix, T + 3.8, 1.2, 0.1); wheee(mix, T + 6.8, 1.2, 0.1); creak(mix, T + 9.4, 3, 0.05)
    mix.pop(T + SHINE_U, 0.5); chimes(mix, T + SHINE_U + 0.2, 0.14); mix.add(T + SHINE_U + 0.6, B.word_yay(), 1.0, mouth="kid")
    rawr(mix, T + 15.4, 0.14); mix.add(T + 16.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): mix.add(T + k + 0.05, S.whistle_slide(500 if k % 2 else 900, 900 if k % 2 else 500, 0.3, 0.04))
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
def yard(sc, slide_=True, bal=True):
    t = sc.t
    if slide_: sc.back.append(lambda img, d: slide(d))
    if bal: sc.back.append(lambda img, d: (bench(d, 1790, FL - 10, 0.8), balloons(d, BALX, BALY, t, 5, (1700, FL - 130))))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); Kd = sc.A["kid"]; P = sc.A["papa"]; yard(sc)
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Playground Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 6.6 < u < 7.4: sc.word("SLIDE!", 1120, 420, 100, ORANGE, u - 6.6)
    if 7.4 < u < 8.2: sc.word("SWING!", 1000, 420, 100, BLUE, u - 7.4)
    if 8.2 < u < 9.0: sc.word("SPIN!", 1280, 420, 100, PINK, u - 8.2)

@v
def V_sub(sc): cast(sc, dex=False); yard(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: d.line([(cx - 36, cy + 34), (cx + 30, cy - 30)], fill=OUTL, width=20); d.line([(cx - 36, cy + 34), (cx + 30, cy - 30)], fill=ORANGE, width=12)
        elif k == 1:
            for dx in (-22, 22): d.line([(cx + dx, cy - 44), (cx + dx, cy + 14)], fill=OUTL, width=4)
            d.rounded_rectangle([cx - 34, cy + 10, cx + 34, cy + 24], radius=4, fill=YEL, outline=OUTL, width=3)
        elif k == 2:
            d.polygon([(cx - 14, cy + 34), (cx + 14, cy + 34), (cx, cy + 8)], fill=BLUE, outline=OUTL)
            d.line([(cx - 46, cy + 18), (cx + 46, cy - 2)], fill=OUTL, width=14); d.line([(cx - 46, cy + 18), (cx + 46, cy - 2)], fill=ORANGE, width=8)
        elif k == 3:
            d.ellipse([cx - 46, cy - 6, cx + 46, cy + 22], fill=YEL, outline=OUTL, width=4)
            for q in range(3): d.line([(cx, cy + 8), (cx + 40 * math.cos(u * 3 + q * 2.1), cy + 8 + 12 * math.sin(u * 3 + q * 2.1))], fill=RED, width=5)
        else: B.star(d, cx, cy, 44, YEL)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["SLIDE", "SWING", "SEESAW", "SPIN", "FUN!"][k], 36, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); yard(sc)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1300, 300, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1300, 570), "= FUN!", 90, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

def slide_ride(q):
    """position on the slide going down: q 0 at the top platform, 1 at the bottom (feet x, feet y)."""
    p = ramp_pt(1 - q, 10); return p[0], p[1]
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, dex=False); P = sc.A["papa"]; Kd = sc.A["kid"]; yard(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -20) if u < POP_U else (30, 10), brows=1 if 0.6 < u < POP_U else 0)
    if u < 1.0: Kd.update(arm=150, arm_l=-40, mouth=0.8)
    if u < 2.4:
        q = clamp(u / 2.4); dex_at(sc, SLX + 640 - 110 * ease(q), FL - 410 * ease(q) if q < 1 else FL - 410, run=1.0, mirror=True, z=0)
        if u > 0.8: sc.word("STOMP, STOMP!", 1500, 300, 80, MINT, u - 0.8)
    elif u < 3.0:
        dex_at(sc, TOPX + 40, TOPY + 10, arm=170, arm_l=-170, laugh=True, z=6, noshadow=True)
    elif u < POP_U:
        q = (u - 3.0) / (POP_U - 3.0); x, y = slide_ride(q ** 1.6)
        dex_at(sc, x, y, arm=170, arm_l=-170, laugh=True, z=6, noshadow=True, mirror=True)
        sc.word("WHEEE!", 1150, 360, 130, ORANGE, u - 3.0)
        sc.over.append(lambda img, d: ST.whoosh_lines(d, x + 140, y - 140, 1, 3, 100))
    else:
        q = u - POP_U
        fx = SLX - 80 - 200 * ease(clamp(q / 0.6)); fy = FL - 120 * math.sin(math.pi * clamp(q / 0.6))
        dex_at(sc, fx, fy, roar=1.0 if 6.6 < u < 8.0 else 0.0, laugh=8.0 < u < 9.4 or u > 12.6, arm=160 if u < 6.6 else 95, arm_l=-60, wink=10.0 < u < 10.8, z=6)
        P.update(x=480); Kd.update(x=200); sc.A["frog"].update(x=340)
        if 0.4 < q < 2.2: sc.word("TA-DA!", 960, 250, 130, PINK, q - 0.4)
        if 5.0 < u < 9.6: sc.ui.append(lambda img, d: ST.name_card(d, 1480, 200, "DEX", "the Dino!", u - 5.0, MINT))
        if 6.8 < u < 9.0: sc.word("TINY ROAR!", 1000, 330, 90, ORANGE, u - 6.8)
        if 7.6 < u < 9.6: P.update(laugh=True); Kd.update(laugh=True)
        if u > 12.6: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_song1(sc):
    t = sc.t; cast(sc); yard(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 300), ("papa", 620)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Dx = sc.A["dex"]; Dx.update(x=1580, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, run=0.5)
    sc.A["frog"].update(x=450, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if li in (1, 7):
        q = ((t - L["t0"]) / 2.2) % 1.0; x, y = slide_ride(q)
        sc.A["frog"].update(x=x, feet=y, z=6, noshadow=True)
    if L is not None: sc.karaoke = L
    if li == 3: Dx.update(roar=1.0, laugh=False)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); yard(sc); Dx = sc.A["dex"]
    sc.A["papa"].update(x=560, look=(30, -10)); sc.A["kid"].update(x=240, look=(30, -10))
    n = sum(1 for st in COUNT_C if u >= st)
    lx = SLX + 495
    if u < COUNT_C[0]: Dx.update(x=lx, arm=170, arm_l=-60)
    elif u < 6.4:
        k = n - 1; q = clamp((u - COUNT_C[k]) / 0.35); y0 = FL - 60 * k; y1 = FL - 60 * (k + 1)
        Dx.update(x=lx, feet=y0 + (y1 - y0) * q - 40 * math.sin(math.pi * q), arm=170, arm_l=-170, noshadow=True, z=0)
    elif u < 7.0: Dx.update(x=TOPX + 40, feet=TOPY + 10, arm=170, arm_l=-170, laugh=True, noshadow=True, z=6)
    elif u < 8.6:
        x, y = slide_ride(((u - 7.0) / 1.6) ** 1.6); Dx.update(x=x, feet=y, arm=170, arm_l=-170, laugh=True, noshadow=True, z=6)
        sc.word("WHEEE!", 1150, 330, 120, ORANGE, u - 7.0)
    else: Dx.update(x=SLX - 140, laugh=True, roar=1.0 if 9.4 < u < 10.4 else 0.0, arm=150, arm_l=-150)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.2: sc.word(str(k + 1), 1700, 420 - 40 * k, 110, MINT, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 100), str(k + 1), 50, MINT, 1.0)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 steps!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the tube slide -> STUCK PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]; yard(sc)
    sc.mid.append(lambda img, d: tube(d))
    badge_ui(sc, 1, "THE TUBE SLIDE!", ORANGE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Dx.update(x=1700)
    stuck_q = 0.6
    lx = SLX + 495; pcy = lambda q: ramp_pt(q, 130)
    if u < 1.0: P.update(x=700, arm=150, arm_l=-40, laugh=True, look=(40, -10))
    elif u < WILD_U:
        q = clamp((u - 1.0) / (WILD_U - 1.0))
        P.update(x=700 + (lx - 700) * ease(clamp(q * 2)), feet=FL - 380 * clamp(q * 2 - 1), arm=170, arm_l=-170, z=0, noshadow=q > 0.5, mirror=False)
        if q > 0.5: sc.word("CLIMB, CLIMB!", 1650, 360, 80, BLUE, u - 2.1)
    elif u < 14.6:
        if u < WILD_U + 1.2:
            q = 1 - (1 - stuck_q) * ease((u - WILD_U) / 1.2)
        else:
            q = stuck_q + 0.01 * math.sin(u * 20) * (1 if u > 13.0 else 0.3)
        cx, cy = ramp_pt(q, 70)
        P.update(x=cx, rot=-48, cy=cy, s=0.6, arm=170, arm_l=-170, mouth=0.9 if u > WILD_U + 1.2 else 0.5, brows=1, z=0, noshadow=True)
        if WILD_U < u < WILD_U + 1.2: sc.word("WHEEE...", 1250, 330, 100, ORANGE, u - WILD_U)
        if WILD_U + 1.2 < u < WILD_U + 2.4: sc.word("BUMP!", 1080, 420, 130, RED, u - WILD_U - 1.2); sc.shake = 8 * (1 - (u - WILD_U - 1.2) / 1.2)
        if u > WILD_U + 1.6:
            Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9 if u < 9 else None)
            if Kd.get("mouth") is None: Kd.pop("mouth", None)
        if 9.6 < u < 12.6: sc.word("STUCK PAPA!", 1300, 230, 120, ORANGE, u - 9.6)
        if u > 10.4: cheer(sc, "kid", u) if u < 12.6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > 11.0: Dx.update(laugh=True)
        if u > 12.4:
            Dx.update(x=TOPX + 40, feet=TOPY + 10, arm=95, arm_l=-95, noshadow=True, z=6, laugh=False, mirror=True)
            if u > 13.6: sc.word("PUSH!", TOPX, TOPY - 220, 100, MINT, u - 13.6)
    else:
        q = u - 14.6
        if q < 0.9:
            x, y = slide_ride(1 - stuck_q + (stuck_q) * q / 0.9); fx, fy = x - 400 * max(0, q - 0.5), y
            P.update(x=fx, rot=-48 + 40 * q, cy=fy - 110, s=0.6 + 0.14 * q / 0.9, arm=170, arm_l=-170, mouth=1.0, z=6, noshadow=True)
            if q < 0.8: sc.word("POP!", 1060, 400, 150, ORANGE, q)
        else:
            P.update(x=SLX - 260, feet=FL, arm=150 + 20 * math.sin(q * 4), arm_l=-150, laugh=u > 18.4, tilt=6 * math.sin(q * 3))
            if q < 1.2: sc.over.append(lambda img, d: K.confetti(d, SLX - 260, FL - 300, q - 0.9, 20, seed=3))
        Dx.update(x=TOPX + 40, feet=TOPY + 10, laugh=True, arm=170, arm_l=-170, noshadow=True, z=6)
        Kd.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 2: the swing -> TANGLED PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]; yard(sc, slide_=False)
    sc.back.append(lambda img, d: swing_frame(d))
    badge_ui(sc, 2, "THE SWING!", BLUE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Dx.update(x=1650)
    if u < 1.4:
        sc.back.append(lambda img, d: swing_seat(d, 0.0))
        P.update(x=700 + (SWX - 700) * ease(clamp(u / 1.2)), arm=150, arm_l=-40, laugh=True)
        return
    if u < SPIN2:
        amp = 0.25 + 0.5 * (u - 1.4) / (SPIN2 - 1.4); ang = amp * math.sin((u - 1.4) * 3.2); wrap = 0.0
    elif u < STOP2:
        q = (u - SPIN2) / (STOP2 - SPIN2); ang = 0.75 + 2 * math.pi * 2.0 * ease(q) * 1.0; wrap = clamp(q * 1.6)
    elif u < 17.8:
        ang = math.pi + 0.06 * math.sin(u * 3); wrap = 1.0
    else:
        q = clamp((u - 17.8) / 1.0); ang = 0.0; wrap = 1 - q
    L_ = SWL * (1 - 0.82 * wrap); sx, sy = SWX + L_ * math.sin(ang), BARY + L_ * math.cos(ang)
    sc.back.append(lambda img, d: swing_seat(d, ang, wrap=wrap))
    rot = -math.degrees(ang) if abs(math.sin(ang / 2)) > 0.02 else 0.0
    if u >= 17.8:
        q = clamp((u - 17.8) / 1.0)
        if q < 1: P.update(x=SWX, rot=180.0 + 180.0 * ease(q), cy=BARY + 300 + (FL - 280 - BARY - 300) * q * q, arm=170, arm_l=-170, mouth=0.9, z=3, noshadow=True)
        else:
            P.update(x=SWX, feet=FL, arm=150, arm_l=-150, laugh=u > 19.6, tilt=6 * math.sin(u * 4), z=3)
            if u < 19.4: sc.word("THUMP!", SWX, 600, 110, ORANGE, u - 18.8)
        sc.tangle = u < 18.0
    elif wrap > 0.6:
        P.update(x=SWX, rot=180.0 + 8 * math.sin(u * 3), cy=BARY + 300, arm=170, arm_l=-170, mouth=0.8, brows=1, z=3, noshadow=True)
        sc.tangle = u > STOP2
    else:
        P.update(x=sx, rot=rot if abs(rot) > 0.5 else 0.0, cy=sy - 260, feet=sy + 8, arm=170, arm_l=-170, laugh=u < 3.0, mouth=0.9 if u > 3.0 else None, brows=1 if u > 3 else 0, z=3, noshadow=True)
        if P.get("mouth") is None: P.pop("mouth", None)
    if 3.6 < u < 5.4: sc.word("HIGHER!", 1500, 320, 110, BLUE, u - 3.6)
    if SPIN2 + 1.0 < u < SPIN2 + 3.0: sc.word("LOOP-DE-LOOP!", 960, 600, 120, ORANGE, u - SPIN2 - 1.0)
    if SPIN2 < u < STOP2: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9); Dx.update(shock=True, look=(-30, -30))
    if u > STOP2:
        if u - STOP2 < 1.0: sc.shake = 6 * (1 - (u - STOP2))
        if 3.4 < u - STOP2 < 6.4: sc.word("TANGLED PAPA!", 1250, 600, 110, BLUE, u - STOP2 - 3.4)
        if u - STOP2 > 1.4: cheer(sc, "kid", u) if u < 13 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u - STOP2 > 3.6: Dx.update(laugh=True)
        if 17.2 < u < 18.6: sc.word("UNWIND!", 1500, 500, 110, MINT, u - 17.2)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Dx = sc.A["dex"]; Dx.update(x=1650); yard(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "UP!", 170, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "DOWN!", 170, ORANGE, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "WHEEE!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "PLAY WITH US!", u + 0.6, MINT, y=300))
    for nm in ("kid", "papa", "dex"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=170, arm_l=-170, feet=FL - 60 * abs(math.sin((u - 1.4) * 3.5)), laugh=True)
        if 5.4 < u < 8.4: a_.update(arm=60, arm_l=-60, feet=FL + 30 * abs(math.sin((u - 5.4) * 3.5)), tilt=10 * math.sin(u * 7))
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 40))
    if 9.4 < u < 13.4:
        x, y = slide_ride(((u - 9.4) / 1.8) % 1.0); sc.A["frog"].update(x=x, feet=y, z=6, noshadow=True)

# ---------------- which sand castle is Froggy in? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Dx = sc.A["dex"]; yard(sc, slide_=False)
    sc.back.append(lambda img, d: sandbox(d, 1140, 520))
    sc.A["papa"].update(x=480, look=(40, 20)); Dx.update(x=1790, look=(-30, 20)); sc.A["kid"].update(x=200, look=(40, 20))
    wig = 10.4 < u < 11.0
    lift = 120 * math.sin(math.pi * clamp((u - 11.6) / 0.8)) if u > 11.6 else 0.0
    def castles(img, d):
        for i, x in enumerate(FRX): castle(d, x, FL + 10, 1.25, 1.0 if (wig and i == 0) else 0.0, t, lift if i == 1 else 0.0)
    sc.mid.append(castles)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL - 40), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=8, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: sand_cloud(d, FRX[1], FL - 80, (u - 11.6) / 1.2, 16, 4))
    if 4.0 < u < 7.0: sc.word("SHUFFLE, SHUFFLE!", 1140, 300, 100, PURP, u - 4.0)
    if 4.0 < u < 7.0: sc.mid.append(lambda img, d: sand_cloud(d, 1140, FL - 20, ((u - 4.0) % 1.0), 10, int(u)))
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which one is Froggy?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], FL - 330, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 30))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the seesaw -> FLYING PAPA (hook) -> SANDY PAPA ----------------
SBX3 = 420
def fly_path(q):
    """Papa's flight from the seesaw's left end up into the sky and down into the sandbox."""
    p0 = seesaw_end(-0.32, -1); x = p0[0] + (SBX3 - p0[0]) * q
    c0 = p0[1] - 270; c1 = FL + 20 - 270
    cy = c0 + (c1 - c0) * q - 330 * math.sin(math.pi * q)
    return x, cy + 270
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]; yard(sc, slide_=False)
    badge_ui(sc, 3, "THE SEESAW!", PURP, None if u < 20.0 else False)
    sc.back.append(lambda img, d: sandbox(d, SBX3, 260))
    Kd.update(x=160, look=(30, -10)); sc.A["frog"].update(x=820, feet=FL + 5); Dx.update(x=1700)
    if u < POUR_U: tilt = -0.32
    elif u < BURST_U: tilt = 0.32 * ease(clamp((u - POUR_U) / 0.4)) - 0.32 * (1 - ease(clamp((u - POUR_U) / 0.4)))
    else: tilt = 0.32 - 0.64 * ease(clamp((u - BURST_U) / 0.15)) if u < BURST_U + 0.6 else -0.32 + 0.04 * math.sin((u - BURST_U) * 8) * max(0, 1 - (u - BURST_U - 0.6) / 2)
    sc.back.append(lambda img, d: seesaw(d, tilt))
    le = seesaw_end(tilt, -1); re_ = seesaw_end(tilt, 1)
    if u < POUR_U:
        P.update(x=700 + (le[0] - 700) * ease(clamp(u / POUR_U)), arm=150, arm_l=-40, laugh=True, look=(40, 10))
    elif u < BURST_U:
        P.update(x=le[0], feet=le[1] + 4, arm=170, arm_l=-170, laugh=u < GROW_U + 1.2, z=2, noshadow=True, look=(40, -10))
        if u > POUR_U and u < POUR_U + 1.0: sc.word("CREAK!", le[0], 420, 90, ORANGE, u - POUR_U)
        if u < GROW_U: Dx.update(x=1700, laugh=True)
        elif u < 5.8:
            q = clamp((u - GROW_U) / 1.6); Dx.update(x=1700 - 160 * ease(q), run=1.0 if q < 1 else 0.0, arm=150, arm_l=-60)
        else:
            q = clamp((u - 5.8) / (BURST_U - 5.8)); fx, fy = arc((1540, FL), (re_[0] + 10, re_[1]), q, 340)
            Dx.update(x=fx, feet=fy, roar=1.0, arm=170, arm_l=-170, noshadow=True, z=6)
            sc.word("ROAR JUMP!", 900, 260, 110, MINT, u - 5.8)
        if u > GROW_U + 1.4: P.update(brows=1, mouth=0.6, laugh=False)
    else:
        Dx.update(x=re_[0] + 10, feet=re_[1], laugh=u > BURST_U + 1.0, arm=170, arm_l=-170, noshadow=True, z=6) if u < TUL3_U - 1.4 else None
        q = u - BURST_U
        if q < 0.5: sc.word("BOING!", SSX, 460, 170, ORANGE, q); sc.shake = 12 * (1 - q / 0.5)
        if q < FLY_D:
            k = q / FLY_D; fx, fy = fly_path(k)
            P.update(x=fx, feet=fy, rot=-25 * math.sin(q * 3), cy=fy - 270, arm=170 + 10 * math.sin(q * 14), arm_l=-170 - 10 * math.sin(q * 14), mouth=1.0, brows=1, z=7, noshadow=True)
            sc.over.append(lambda img, d: ST.whoosh_lines(d, fx + 120, fy - 50, 1, 3, 110))
            if 0.5 < q < 2.6 and not sc.hook: sc.word("FLYING PAPA!", 1250, 300, 120, BLUE, q - 0.5)
            if 0.4 < q < 2.6: sc.over.append(lambda img, d: [bird(d, 600 + 300 * j + 120 * q, 120 + 50 * j, t + j) for j in range(3)])
            Kd.update(arm=170, arm_l=-170, brows=1, mouth=0.9, look=(20, -60)); Dx.update(shock=True, look=(-30, -60))
        else:
            r = q - FLY_D
            P.update(x=SBX3, feet=FL + 20, arm=150 + 20 * math.sin(r * 4), arm_l=-150, tilt=6 * math.sin(r * 3), laugh=u > 15.0, z=3)
            sc.sandy = u < OFF_U + 1.0; sc.buckethat = u < OFF_U
            if r < 1.2: sc.over.append(lambda img, d: sand_cloud(d, SBX3, FL - 80, r / 1.2, 22, 6)); sc.word("FLUMP!", SBX3, 300, 130, ORANGE, r)
            if 0.6 < r < 3.0: sc.word("SANDY PAPA!", 1150, 250, 120, ORANGE, r - 0.6)
            if r > 0.8: Kd.update(laugh=True, arm=170, arm_l=-170) if u < 13 else cheer(sc, "kid", u)
            if u > TUL3_U - 1.4:
                tq = clamp((u - TUL3_U + 1.4) / 1.2); dxx = 1500 - (1500 - SBX3 - 220) * ease(tq)
                Dx.update(x=dxx, feet=FL, run=1.0 if tq < 1 else 0.0, mirror=True, arm=170 if u > TUL3_U else 95, arm_l=-60, laugh=u > OFF_U, z=6, shock=False, look=(-12, 4))
                if TUL3_U < u < OFF_U + 0.8: sc.word("PULL!", SBX3 + 300, 330, 100, MINT, u - TUL3_U)
            if u > OFF_U:
                bq = clamp((u - OFF_U) / 0.6); bx_, by_ = arc((SBX3, B.head_y(PS, FL + 20) - 120), (SBX3 + 330, FL - 40), bq, 160)
                sc.mid.append(lambda img, d: bucket(d, bx_, by_, 1.2, RED, bq * 3, upside=bq < 0.5))
                if u > OFF_U + 3.0: sc.word("Ta-da!", SBX3, 300, 110, PINK, u - OFF_U - 3.0)

@v
def V_bonk(sc):
    cast(sc); yard(sc, slide_=False); P = sc.A["papa"]; sc.sandy = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the merry-go-round -> DIZZY PAPA ----------------
def mg_ang(u):
    if u < FAN_U: return 0.6 * u
    if u < WRAP_U: q = u - FAN_U; return 0.6 * FAN_U + 1.5 * q + 0.9 * q * q
    q = u - WRAP_U; v0 = 1.5 + 1.8 * (WRAP_U - FAN_U); return 0.6 * FAN_U + 1.5 * (WRAP_U - FAN_U) + 0.9 * (WRAP_U - FAN_U) ** 2 + v0 * (1 - math.exp(-q / 1.2)) * 1.2
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]; yard(sc, slide_=False)
    badge_ui(sc, 4, "THE SPINNER!", PINK, None if u < 17.0 else False)
    ang = mg_ang(u)
    sc.back.append(lambda img, d: (merry_back_bars(d, ang), merry(d, ang, part="back")))
    sc.mid.append(lambda img, d: merry(d, ang, part="bars"))
    Kd.update(x=200); sc.A["frog"].update(x=330); Dx.update(x=1650, look=(-30, 0))
    if u < BLOW_U:
        P.update(x=MGX - 400, arm=95, arm_l=-95, look=(40, 10), laugh=u < FAN_U, tilt=-10 if u > 0.6 else 0, mirror=False)
        if 0.6 < u < 2.4: sc.word("PUSH!", MGX - 360, 400, 100, PINK, u - 0.6)
        if u > FAN_U: P.update(x=MGX - 400 + 120 * clamp((u - FAN_U) / 1.0), feet=FL - 60 * math.sin(math.pi * clamp((u - BLOW_U + 1.0) / 1.0)))
        if u > 2.8: sc.word("FASTER!", 1250, 330, 110, ORANGE, u - 2.8)
    elif u < WRAP_U:
        a0 = ang + 0.26; px = MGX + 260 * math.cos(a0); pz = math.sin(a0)
        P.update(x=px, feet=FL - 40 + 40 * pz, arm=170, arm_l=-170, mouth=0.9, brows=1, z=3 if pz > 0 else -1, mirror=math.sin(a0) < 0, noshadow=True)
        sc.over.append(lambda img, d: [d.arc([MGX - 380, FL - 300 - 40 * j, MGX + 380, FL + 60 - 40 * j], (u * 500 + 120 * j) % 360, (u * 500 + 120 * j + 60) % 360, fill=(255, 255, 255), width=10) for j in range(3)])
        if u < BLOW_U + 1.6: sc.word("WHIRL!", 960, 260, 150, PINK, u - BLOW_U)
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9); Dx.update(look=(int(-40 * math.cos(u * 6)), 0), shock=True)
    else:
        q = u - WRAP_U
        if q < 0.7:
            fx, fy = arc((MGX + 260, FL - 40), (MGX + 520, FL), q / 0.7, 200)
            P.update(x=fx, feet=fy, rot=-q * 500, cy=fy - 270, arm=170, arm_l=-170, mouth=1.0, noshadow=True, z=5)
            sc.word("WHOOSH!", MGX + 400, 300, 120, BLUE, q)
        else:
            r = q - 0.7
            P.update(x=MGX + 520 + 30 * math.sin(r * 3), tilt=14 * math.sin(r * 4), arm=95 + 40 * math.sin(r * 5), arm_l=-95 - 40 * math.sin(r * 5 + 1), look=(int(30 * math.cos(r * 6)), int(30 * math.sin(r * 6))), laugh=r > 6.0, z=5)
            sc.over.append(lambda img, d: ST.dizzy(d, MGX + 520 + 30 * math.sin(r * 3), B.head_y(PS, FL) - 220, t, 120, 5))
            if 0.4 < r < 3.4: sc.word("DIZZY PAPA!", 960, 250, 120, PINK, r - 0.4)
            if r > 1.2: cheer(sc, "kid", u) if r < 4.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if r > 3.2: Dx.update(laugh=True, x=1750)
            if r > 6.0 and u < 18.4: sc.word("WOBBLE!", MGX + 520, 380, 90, PURP, r - 6.0)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); yard(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=640, feet=FL)
    sc.A["dex"].update(look=(-10, 20), brows=2, x=1700)
    sc.A["kid"].update(brows=2, look=(20, 10), x=330, arm=120, arm_l=-30); sc.A["frog"].update(x=180)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Dx = sc.A["dex"]; P = sc.A["papa"]; Kd = sc.A["kid"]; yard(sc)
    Dx.update(x=1650, arm=150, arm_l=-40, look=(-10, 10)); P.update(x=620, look=(30, 10)); Kd.update(x=300)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6:
        sc.word("TURNS!", 1150, 300, 100, BLUE, u - 1.0); Dx.update(arm=95)
        Kd.update(arm=95, arm_l=-30, look=(40, 0)); P.update(arm=95, arm_l=-30)
    elif 3.6 <= u < 5.4:
        sc.word("HOLD ON!", 1150, 300, 100, ORANGE, u - 3.6); Dx.update(arm=170, arm_l=-170, laugh=True)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-170)
    elif 5.4 <= u < 7.4:
        sc.word("S-L-O-W...", 1150, 300, 100, PURP, u - 5.4)
        x, y = slide_ride(clamp((u - 5.4) / 2.0) ** 0.8); sc.A["frog"].update(x=x, feet=y, z=6, noshadow=True)
    elif 7.4 <= u < 10.6: Dx.update(laugh=True, arm=170, arm_l=-170)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Dx.update(laugh=True, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); yard(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 300), ("papa", 620)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    Dx = sc.A["dex"]; lx = SLX + 495
    if li < 7 and n > 0:
        k = min(n, 6); Dx.update(x=lx, feet=FL - 60 * k + 10 * math.sin(ph * math.pi), laugh=True, arm=170, arm_l=-170, noshadow=True, z=0)
    elif li == 7:
        q = clamp((t - L["t0"]) / 2.4); x, y = slide_ride(q ** 1.5); Dx.update(x=x, feet=y, arm=170, arm_l=-170, laugh=True, noshadow=True, z=6)
    else: Dx.update(x=1650, laugh=True, run=0.4)
    sc.A["frog"].update(x=450, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 1720, 400, 110, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: B.big_text(d, (x, 94), str(k + 1), 40, MINT, 1.0)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy grabs the balloons and floats away ----------------
def float_xy(u):
    if u < ROLLC_U: return BALX - 80, FL - 130
    q = u - ROLLC_U; return BALX - 80 + 60 * q + 25 * q * q, FL - 130 - min(420, 180 * q)
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Dx = sc.A["dex"]; yard(sc, bal=False)
    sc.back.append(lambda img, d: bench(d, 1790, FL - 10, 0.8))
    Dx.update(x=1250)
    fx, fy = float_xy(u)
    if u < HOPC_U: sc.back.append(lambda img, d: balloons(d, BALX, BALY, t, 5, (1700, FL - 130)))
    if u < 2.0: cheer(sc, "kid", u)
    elif HOPC_U <= u < HOPC_U + 0.9:
        hx, hy = arc((FX, FL + 5), (BALX - 80, FL - 130), (u - HOPC_U) / 0.9, 260); F.update(x=hx, feet=hy, z=6, noshadow=True)
        sc.back.append(lambda img, d: balloons(d, BALX, BALY, t, 5, (1700, FL - 130)))
    if u >= HOPC_U + 0.9:
        if fx < W + 300:
            F.update(x=fx, feet=fy + 5 * math.sin(t * 4), z=7, noshadow=True)
            sc.over.append(lambda img, d: balloons(d, fx + 10, fy - 330, t, 5, (fx + 10, fy - 120)))
        else: F.update(nodraw=True)
    if ROLLC_U < u < ROLLC_U + 1.6: sc.word("UP, UP, UP!", 1400, 260, 120, PINK, u - ROLLC_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -40), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -40), laugh=False)
    if 11.6 < u < 14.0: Dx.update(laugh=True, run=1.0)
    if 13.8 < u < 14.6: Dx.update(roar=1.0, laugh=False)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=520 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        Dx.update(x=1250 + 900 * ease(clamp((u - 14.6) / 1.4)), run=1.0, mirror=False)

# ---------------- chase in the park ----------------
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
def frog_float(sc, x, t, y=None):
    y = 520 + 30 * math.sin(t * 1.6) if y is None else y
    sc.over.append(lambda img, d: balloons(d, x + 10, y - 330, t, 5, (x + 10, y - 120)))
    return sc.actor("frog", "frog", x, y, 0.45, z=7, noshadow=True)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_bk(u); frog_float(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(POOL_U); bu = POOL_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: bench(d, xb, FL + 10, 1.0))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, MINT, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(BR_U); gu = BR_U + PAPA_LAG
    if -700 < xg < W + 700: sc.mid.append(lambda img, d: low_branch(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SPR_U); tu = SPR_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: puddle(d, xw, FL + 20))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.4: sc.word("SPLISH!", PXC + 200, 240, 120, BLUE, u - tu + 0.2)
    xs = at(MAIL_U); su = MAIL_U + PAPA_LAG
    if -500 < xs < W + 500:
        dk = clamp((u - su) / 0.3) * (1 - clamp((u - su - 0.6) / 0.6)); sc.mid.append(lambda img, d: lamp(d, xs + 60, FL + 10, dk * math.sin(u * 30)))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.3: sc.leafhat = True
    dxx = PXC + 330 + 20 * math.sin(u * 2); dkw = dict(run=1.0, mirror=False, z=3)
    if 39.4 < u < 41.0:
        dkw.update(roar=1.0, z=7)
        sc.word("TINY ROAR!", 1250, 250, 100, ORANGE, u - 39.4)
    dex_at(sc, dxx, FL - abs(math.sin(u * 9)) * 20, **dkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THOSE BALLOONS!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_bk(min(u + 2.0, 44.0)), WX + 300); frog_float(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.leafhat = True
    dex_at(sc, PXC + 330, FL, run=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            d.polygon([(cx - 20 * s, cy + 50 * s), (cx + 20 * s, cy + 50 * s), (cx, cy + 10 * s)], fill=BLUE, outline=OUTL)
            d.line([(cx - 110 * s, cy + 30 * s), (cx + 110 * s, cy - 10 * s)], fill=OUTL, width=int(22 * s)); d.line([(cx - 110 * s, cy + 30 * s), (cx + 110 * s, cy - 10 * s)], fill=ORANGE, width=int(14 * s))
        elif i == 1: bench(d, cx, cy + 60 * s, 0.55 * s)
        else: park_tree(d, cx, cy + 70 * s, 0.3 * s)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What goes UP and DOWN?", 90, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "A seesaw"), ("B", "A bench"), ("C", "A tree")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A SEESAW!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; yard(sc, bal=False)
    lx = SLX + 495
    fxF = 1150 + 300 * (1 - clamp(u / GRAB_U)); fyF = TOPY - 130 + 20 * math.sin(t * 2)
    if u < GRAB_U + 0.2:
        frog_float(sc, fxF, t, fyF)
    else:
        q = u - GRAB_U - 0.2
        bx_, by_ = fxF + 10 + 80 * q, fyF - 330 - 300 * q
        if by_ > -400: sc.over.append(lambda img, d: balloons(d, bx_, by_, t, 5, (bx_ - 30, by_ + 260)))
        if q < 0.5: fx, fy = arc((fxF, fyF), (TOPX - 40, TOPY + 10), q / 0.5, 80)
        elif u < STOP_U: fx, fy = TOPX - 40, TOPY + 10
        else:
            r = clamp((u - STOP_U) / 1.6); fx, fy = slide_ride(r ** 1.5)
            if r >= 1: fx, fy = SLX - 120, FL - 230
        if u > STOP_U + 1.6:
            r = u - STOP_U - 1.6; fx, fy = SLX - 120 - 60 * clamp(r / 0.4), FL - 230 - 40 * math.sin(math.pi * clamp(r / 0.4))
        sc.actor("frog", "frog", fx, fy, 0.45, z=8, noshadow=True)
        if STOP_U < u < STOP_U + 1.6: sc.word("WHEEE!", 1150, 330, 130, GREEN, u - STOP_U)
        if 0 < q < 1.2: sc.word("SWISH!", TOPX + 160, TOPY - 200, 110, MINT, q)
    if u < JUMP_U: dex_at(sc, 300 + (lx - 300) * ease(u / JUMP_U), FL - 20 * abs(math.sin(u * 16)), mirror=False, run=1.0, z=0)
    elif u < GRAB_U:
        q = (u - JUMP_U) / (GRAB_U - JUMP_U); dex_at(sc, lx, FL - 400 * q, arm=170, arm_l=-170, z=0, noshadow=True)
    else:
        dex_at(sc, TOPX + 70, TOPY + 10, arm=150, arm_l=-150, laugh=u > GRAB_U + 0.6, roar=1.0 if GRAB_U < u < GRAB_U + 0.6 else 0.0, z=6, noshadow=True, mirror=u < STOP_U)
    px = -300 + (SLX - 140 + 300) * clamp((u - 3.0) / 2.0); kx = -500 + 760 * clamp((u - 3.4) / 2.0)
    sc.actor("papa", "papa", px, FL, PS, z=4, mirror=True, arm=170 if u < STOP_U + 1.0 else 120, arm_l=-170 if u < STOP_U + 1.0 else -120, laugh=u > 7.0, look=(30, -20), run=1.0 if u < 5.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 7.4, look=(30, -20), run=1.0 if u < 5.4 else 0.0)
    sc.leafhat = u < 9.0
    sc.actor("star", "star", 1500 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 700 + 90 * k, 400 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, DEX, GO!", u + 0.6, MINT, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); yard(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Dx = sc.A["dex"]
    P.update(x=560); Kd.update(x=280); Dx.update(x=1700); sc.A["frog"].update(x=420)
    lx = SLX + 495
    def ride(a_, t0, kind):
        if t0 < u < t0 + 1.4: a_.update(x=lx, feet=FL - 400 * clamp((u - t0) / 1.4), arm=170, arm_l=-170, noshadow=True, z=0)
        elif t0 + 1.4 <= u < t0 + 2.0: a_.update(x=TOPX + 40, feet=TOPY + 10, arm=170, arm_l=-170, laugh=True, noshadow=True, z=6)
        elif t0 + 2.0 <= u < t0 + 3.2:
            x, y = slide_ride(((u - t0 - 2.0) / 1.2) ** 1.5); a_.update(x=x, feet=y, arm=170, arm_l=-170, laugh=True, noshadow=True, z=6)
    ride(Kd, 1.8, "kid"); ride(Dx, 4.8, "dex")
    if 1.4 < u < 3.4: sc.word("TAKE TURNS!", 1500, 250, 100, BLUE, u - 1.4)
    if 9.4 < u < 11.4: sc.word("SLOW AND SAFE!", 1300, 250, 100, PURP, u - 9.4)
    if u > SHINE_U:
        q = u - SHINE_U
        for nm in ("kid", "papa"): sc.A[nm].update(arm=150, arm_l=-150, laugh=True)
        Dx.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 5, 20), roar=1.0 if 3.6 < q < 4.6 else 0.0)
        if q < 3.0: sc.over.append(lambda img, d: K.confetti(d, 960, 300, q * 0.6, 40, seed=3))
        if q < 3.4: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "BEST PLAYGROUND DAY!", 110, pop(q, 0.3)))

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); yard(sc, slide_=False)
    tilt = 0.3 * math.sin(u * math.pi)
    sc.back.append(lambda img, d: seesaw(d, tilt))
    le, re_ = seesaw_end(tilt, -1), seesaw_end(tilt, 1)
    sc.A["kid"].update(x=le[0], feet=le[1] + 4, arm=170, arm_l=-170, laugh=True, noshadow=True)
    sc.A["dex"].update(x=re_[0], feet=re_[1], arm=170, arm_l=-170, laugh=True, noshadow=True, z=6)
    st = int(u * 2) % 4
    sc.A["papa"].update(x=380, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (24 if st % 2 else 0))
    sc.A["frog"].update(x=1650, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "SEESAW DANCE!", u + 0.4, PINK, y=300))
    for j, s0 in enumerate((3.0, 6.0, 11.0)):
        if s0 < u < s0 + 1.4: sc.word(["UP!", "DOWN!", "WHEEE!"][j], 1500, 230, 110, [BLUE, ORANGE, PINK][j], u - s0)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); yard(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 600)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["dex"].update(x=1600 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150, laugh=True, run=0.5)
    x, y = slide_ride(((t - TL["party"]) / 2.2) % 1.0)
    sc.A["frog"].update(x=x, feet=y, z=6, noshadow=True)
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PLAYGROUND PARTY!", u + 0.4, RED, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); yard(sc)
    sc.A["papa"].update(x=600); sc.A["kid"].update(x=260); sc.A["frog"].update(x=430)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["dex"].update(x=1620, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Dex will be back! TINY ROAR!", 70, MINT, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["dex"].update(roar=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "park"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.sandy = False; sc.buckethat = False; sc.tangle = False; sc.leafhat = False
    V[beat](sc)
    img = PARK.copy() if sc.bg == "park" else strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] != "custom" and abs(a.get("rot", 0.0)) < 0.5:
            ST.shadow(d, a, FL + 4, (80, 150, 70))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa":
            if sc.tangle: tangle(d, dict(x=a["x"], s=a["s"], feet=a.get("cy", a["feet"]) - 270 + 600), t)
            if abs(a.get("rot", 0.0)) < 0.5:
                if sc.sandy: sand_coat(d, a, t)
                if sc.buckethat: bucket_hat(d, a)
                if sc.leafhat: leaf_hat(d, a)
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
                if abs(a_.get("rot", 0.0)) > 0.5: hx, hy = a_["x"], a_.get("cy", a_["feet"]) - 300
                else: hx, hy = ST.head_top(a_)
                hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.buckethat or sc.leafhat): hy -= 110
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, min(max(hx, 260), W - 260), max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

def hook_xy():
    q = (HOOK_U + 0.8 - BURST_U) / FLY_D; x, y = fly_path(q); return x, y - 270
HOOK_CX, HOOK_CY = hook_xy()
def frame(t):
    if t < HOOK:
        u = HOOK_U + 0.5 * t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, max(420, HOOK_CY), 1.3, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "FLYING PAPA!", BLUE, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _park_bg(cx, cy, blur=3):
    img = PARK.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (180, 225, 255), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """FLYING PAPA?! - Papa launched sky-high off the seesaw, tiny Dex roaring on the other end."""
    img = _park_bg(960, 420); d = ImageDraw.Draw(img)
    seesaw(d, -0.32, 1150)
    for j in range(3): bird(d, 1300 + 140 * j, 160 + 40 * j, j * 0.4, 1.3)
    L = B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=170, arm_l=-170).rotate(-18, expand=True, resample=Image.BICUBIC)
    _stick(img, L, 800, 760, 14); d = ImageDraw.Draw(img)
    ST.whoosh_lines(d, 980, 650, 1, 4, 160)
    S.dex_sticker(img, 0.55, 1470, 900, 14, t=0.3, roar=1.0, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, brows=1, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLYING", "PAPA?!"], 1560, 30, [150, 180], [ORANGE, BLUE])
    B.bubble(d, 1120, 560, "BOING!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """STUCK PAPA?! - Papa jammed in the tube slide, head and feet poking out, Dex pushing."""
    img = _park_bg(1100, 500); d = ImageDraw.Draw(img)
    slide(d)
    cx, cy = ramp_pt(0.55, 130)
    L = B.char_layer("papa", 0.74, mouth=1.0, brows=1, arm=170, arm_l=-170).rotate(-48, expand=True, resample=Image.BICUBIC)
    img.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L); d = ImageDraw.Draw(img)
    tube(d)
    S.dex_sticker(img, 0.42, TOPX + 60, TOPY + 10, 12, t=0.3, laugh=True, arm=95, arm_l=-95, mirror=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["STUCK", "PAPA?!"], 420, 30, [170, 190], [ORANGE, RED])
    B.bubble(d, 1640, 200, "PUSH!", MINT, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """DIZZY PAPA?! - Papa spinning off the merry-go-round with dizzy stars."""
    img = _park_bg(960, 540); d = ImageDraw.Draw(img)
    merry(d, 0.5, 1100)
    _stick(img, B.char_layer("papa", 0.9, mouth=1.0, brows=1, arm=150, arm_l=-60, look=(30, 30)), 900, 1180, 14, rot=-10); d = ImageDraw.Draw(img)
    ST.dizzy(d, 900, 260, 0.4, 160, 6)
    S.dex_sticker(img, 0.5, 1700, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["DIZZY", "PAPA?!"], 400, 30, [170, 190], [ORANGE, PINK])
    B.bubble(d, 1640, 140, "WHIRL!", PURP, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_playground_mix_up", (W, H))
