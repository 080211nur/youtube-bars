"""Papa's Magic Show Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-23, second long video of the day: Cammy returns,
Rory visits at the end).
Setting: AT HOME a sunny LIVING ROOM turned into a homemade magic stage (starry blanket curtains, a hand-made
"MAGIC SHOW" banner, a hanging lamp, a beanbag, a little star table with a top hat) and a scrolling HOUSE HALLWAY
for the chase (doors, pictures, toy blocks, a laundry line, a slippery rug, a coat rack).
Story: Papa's magic show! PLAN hat / wand / "wiggle-woggle" / POOF = a bunny! -> SONG 1 "Magic Show" -> count 5
sparkles -> TRY 1 pull a bunny from the hat... a sock, then a never-ending rainbow scarf = SCARF PAPA -> TRY 2 the
wand fizzles... BOOM = FLUFFY PAPA (puffy grey fur) -> call & response WAVE! TAP! POOF! -> which hat is Froggy
under? -> TRY 3 the FLOATING trick: too many balloons, Papa floats to the lamp = FLOATING PAPA (hook), Froggy pops
them, BOING on the beanbag -> sub BONK -> TRY 4 the disappearing box: the box walks away with Papa inside = BOX PAPA
-> sad -> Cammy: go SLOW / PRACTICE / big SMILE / TOGETHER -> SONG 2 "Ten Magic Stars" -> TWIST Froggy hops into
the hat and the hat hops away -> CHASE down the hallway (blocks HOP, laundry DUCK, rug SLIDE, coat rack = HAT PAPA)
-> QUIZ "What does a magician wave?" -> Cammy turns wall-coloured, the hat hops into Cammy's arms, GOTCHA -> the real
show: a plush bunny TA-DA and Cammy disappears + reappears, Rory claps -> magic wiggle dance -> reprise -> outro.
Hook (first 5 s): FLOATING PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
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
whoa, chimes, bonk, plop, squeak = TY.whoa, TY.chimes, TY.bonk, TY.plop, TY.squeak
Tf = LT.Tf

W, H = 1920, 1080
FL = 950
PX, PS = 820, 0.74
BX, KS = 300, 0.62
FX, FS = 500, 0.5
CX, CS = 1640, 0.38
RX, RS = 1830, 0.4
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); TEAL = (20, 140, 155); VIO = (150, 60, 190)
HATC = (45, 40, 60); CURT = (120, 60, 170); GOLD = (255, 200, 60); SMOKE = (215, 215, 225)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
WALL0, WALL1 = (255, 236, 205), (250, 226, 190)
TBX, TBY = 1170, 770        # little magic table (top)
LAMPX, LAMPY = 1390, 200    # hanging lamp bottom
BAGX = 1330                 # beanbag
BOXX = 1200                 # magic box

mel = S.mel
SONG1 = [
    mel("Hats and wands, a mag ~ic show!", "E4 A4 C5 B4 A4 G4 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Wig ~gle, wog ~gle, here we go!", "C5 D5 E5 D5 C5 B4 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Wave the wand and tap, tap, tap,", "D5 D5 F5 E5 D5 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Out comes some ~thing from the hat!", "B4 C5 D5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Cam ~my fades and dis ~ap ~pears,", "A4 C5 E5 E5 D5 C5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Blink, blink, blink, Cam's back, hoo ~ray!", "G4 B4 D5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Bun ~nies, stars and scarves that glow,", "E5 E5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Mag ~ic, mag ~ic, ta ~da, show!", "C5 E5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, stars come pop ~ping out,", "C5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, twin ~kle all a ~bout!", "D5 F5 A5 A5 B5 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, from the mag ~ic hat,", "E5 G5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Spin a ~round and that is that!", "F5 E5 D5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they float up high,", "G5 G5 E5 C5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten light up the sky!", "A5 A5 F5 D5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten bright stars, now count with me,", "C6 B5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Mag ~ic stars for you and me!", "E5 G5 F5 D5 B4 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Mag ~ic fun with Cam ~my, hey!", "E5 F5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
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
TIE_U, RISE_U, LAMP_U, DRIFT_U, POPS, LAND_U = 1.8, 4.0, 6.0, 6.4, (11.4, 12.0, 12.6), 13.2     # try3
HOOK_BEAT, HOOK_U = "try3", 7.2
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "A magic show!"), ("open", 3.6, "papa", "I'm Papa the Great!"), ("open", 6.4, "kid", "Hat, wand, cape!"),
    ("open", 9.2, "papa", "Watch my magic!"),
    ("plan", 0.6, "papa", "Hat, wand, wiggle-woggle..."), ("plan", 4.4, "kid", "...and POOF!"), ("plan", 8.4, "star", "A bunny!"),
    ("meet", 0.6, "kid", "Who's coming to the show?"), ("meet", 3.2, "cammy", "Blink-blink... COLOR SWITCH!"), ("meet", 6.6, "kid", "Cammy! Hi!"),
    ("meet", 8.8, "cammy", "I love magic shows!"), ("meet", 11.6, "papa", "Front row for you!"),
    ("count", 0.6, "cammy", "Let's count sparkles!"), ("count", 9.0, "kid", "FIVE sparkles!"),
    ("try1", 0.6, "papa", "A bunny from my hat!"), ("try1", 5.6, "kid", "A sock?!"), ("try1", 8.2, "papa", "Wait, there's more!"),
    ("try1", 13.0, "cammy", "A SCARF PAPA!"), ("try1", 16.0, "kid", "Papa is all wrapped up!"), ("try1", 18.4, "papa", "Ta-da...?"),
    ("try2", 0.6, "papa", "Now my magic wand!"), ("try2", 3.0, "papa", "Wiggle-woggle..."), ("try2", 10.4, "kid", "Papa! Are you okay?"),
    ("try2", 12.8, "cammy", "A FLUFFY PAPA!"), ("try2", 16.6, "papa", "Cough! I'm fluffy!"),
    ("callresp", 0.6, "cammy", "Magic with us!"), ("callresp", 4.6, "cammy", "Now TAP!"), ("callresp", 8.6, "kid", "And POOF!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "cammy", "Under a magic hat!"), ("froggy", 7.0, "cammy", "Which hat is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Surprise!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "Now I will FLOAT!"), ("try3", 2.4, "kid", "So many balloons!"), ("try3", 4.4, "papa", "WHOA! Up, up!"),
    ("try3", 14.4, "kid", "Papa landed!"), ("try3", 16.6, "cammy", "So silly, Papa!"), ("try3", 18.8, "papa", "Best trick ever!"),
    ("try4", 0.6, "papa", "Now I DISAPPEAR!"), ("try4", 5.4, "kid", "WOW! He's gone!"), ("try4", 8.4, "kid", "The box is walking!"),
    ("try4", 11.2, "cammy", "A BOX PAPA!"), ("try4", 15.6, "papa", "Where is the door?"),
    ("sad", 1.0, "papa", "Magic is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "cammy", "I know magic tricks!"), ("lesson", 3.6, "cammy", "Go slow... and practice!"), ("lesson", 7.2, "cammy", "...with a big smile!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "cammy", "Let's count stars!"),
    ("twist", 0.6, "kid", "Look! Froggy!"), ("twist", 2.6, "frog", "Ribbit! A hat house!"), ("twist", 5.6, "kid", "The hat is hopping!"),
    ("twist", 8.6, "papa", "Come back, magic hat!"), ("twist", 11.6, "cammy", "Follow that hat!"), ("twist", 13.8, "cammy", "COLOR SWITCH... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "cammy", "Blocks! HOP!"), ("chase", 12.4, "kid", "Laundry!"),
    ("chase", 16.6, "cammy", "DUCK!"), ("chase", 22.0, "kid", "A slippery rug!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "cammy", "The coat rack! Look out!"), ("chase", 36.6, "papa", "A hat stack!"), ("chase", 39.4, "cammy", "Blink-blink!"),
    ("chase", 44.0, "kid", "Almost there!"),
    ("land", 0.8, "cammy", "I have an idea!"), ("land", 3.0, "cammy", "Now I'm the wall..."), ("land", 7.4, "kid", "Where is Cammy?"),
    ("land", 10.8, "cammy", "GOTCHA!"), ("land", 14.2, "kid", "Best magic ever!"),
    ("final", 0.6, "cammy", "Now, all together!"), ("final", 4.0, "kid", "Slow... and smile..."), ("final", 7.2, "papa", "TA-DA! A bunny!"),
    ("final", 11.0, "rory", "Bravo! Bravo!"), ("final", 13.4, "kid", "Rory is here!"), ("final", 16.0, "cammy", "Blink-blink... I'm back!"),
    ("dance", 1.8, "cammy", "Magic wiggle dance!"), ("dance", 5.0, "kid", "Wiggle, wiggle!"), ("dance", 9.2, "papa", "I'm a dancing wizard!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def top_hat(d, x, base, s=1.0, tilt=0.0, up=False, band=RED):
    """a magician's top hat standing on its brim at (x, base); up=True = upside-down (opening on top)."""
    T = Tf(x, base, s, tilt); w = 4 if s > 0.5 else 2
    if not up:
        body = [T(-70, -20), T(-62, -170), T(62, -170), T(70, -20)]
        d.polygon(body, fill=HATC, outline=OUTL); d.line(body, fill=OUTL, width=w + 1)
        tp = [T(-62 + 124 * k / 16, -170 - 14 * math.sin(math.pi * k / 16)) for k in range(17)] + [T(62 - 124 * k / 16, -170 + 14 * math.sin(math.pi * k / 16)) for k in range(17)]
        d.polygon(tp, fill=(75, 70, 95), outline=OUTL)
        bd = [T(-67, -70), T(67, -70), T(68, -40), T(-68, -40)]; d.polygon(bd, fill=band, outline=OUTL)
        br = [T(-120 + 240 * k / 20, -20 + 26 * math.sin(math.pi * k / 20)) for k in range(21)] + [T(120 - 240 * k / 20, -20 - 18 * math.sin(math.pi * k / 20)) for k in range(21)]
        d.polygon(br, fill=HATC, outline=OUTL); d.line(br + br[:1], fill=OUTL, width=w)
    else:
        hat_body_up(d, x, base, s, tilt, band); hat_rim_up(d, x, base, s, tilt)
def hat_body_up(d, x, base, s=1.0, tilt=0.0, band=RED):
    T = Tf(x, base, s, tilt)
    body = [T(-62, 0), T(-70, -150), T(70, -150), T(62, 0)]
    d.polygon(body, fill=HATC, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=4)
    bd = [T(-66, -100), T(66, -100), T(68, -130), T(-68, -130)]; d.polygon(bd, fill=band, outline=OUTL)
def hat_rim_up(d, x, base, s=1.0, tilt=0.0, hole=True):
    T = Tf(x, base, s, tilt)
    br = [T(-120 + 240 * k / 20, -150 - 22 * math.sin(math.pi * k / 20)) for k in range(21)] + [T(120 - 240 * k / 20, -150 + 22 * math.sin(math.pi * k / 20)) for k in range(21)]
    d.polygon(br, fill=HATC, outline=OUTL)
    if hole:
        ho = [T(-68 + 136 * k / 16, -150 - 12 * math.sin(math.pi * k / 16)) for k in range(17)] + [T(68 - 136 * k / 16, -150 + 12 * math.sin(math.pi * k / 16)) for k in range(17)]
        d.polygon(ho, fill=(20, 15, 30))
def hat_front_up(d, x, base, s=1.0, tilt=0.0, band=RED):
    """the hat body again + only the front half of the rim, drawn over whatever rises out of it."""
    hat_body_up(d, x, base, s, tilt, band); T = Tf(x, base, s, tilt)
    fr = [T(-120 + 240 * k / 20, -150 + 22 * math.sin(math.pi * k / 20)) for k in range(21)] + [T(68 - 136 * k / 16, -150 + 12 * math.sin(math.pi * k / 16)) for k in range(17)]
    d.polygon(fr, fill=HATC, outline=OUTL)
def table(d, x=TBX, top=TBY):
    d.rectangle([x - 18, top, x + 18, FL - 10], fill=(150, 100, 60), outline=OUTL, width=4)
    d.polygon([(x - 110, FL + 5), (x + 110, FL + 5), (x + 30, FL - 30), (x - 30, FL - 30)], fill=(150, 100, 60), outline=OUTL)
    d.rounded_rectangle([x - 170, top - 26, x + 170, top + 10], radius=14, fill=(255, 245, 230), outline=OUTL, width=5)
    cl = [(x - 170, top + 4), (x + 170, top + 4), (x + 150, top + 120), (x - 150, top + 120)]
    d.polygon(cl, fill=CURT, outline=OUTL)
    for k in range(5):
        xx = x - 150 + 75 * k; d.chord([xx - 38, top + 98, xx + 38, top + 140], 0, 180, fill=CURT, outline=OUTL)
        B.star(d, xx + 38, top + 60, 18, GOLD)
def wand(d, x0, y0, ang=-0.6, L=210, glow=0.0, t=0.0):
    x1, y1 = x0 + L * math.cos(ang), y0 + L * math.sin(ang)
    d.line([(x0, y0), (x1, y1)], fill=OUTL, width=20); d.line([(x0, y0), (x1, y1)], fill=(30, 30, 40), width=12)
    tx, ty = x0 + (L - 40) * math.cos(ang), y0 + (L - 40) * math.sin(ang)
    d.line([(tx, ty), (x1, y1)], fill=(255, 255, 255), width=12)
    if glow > 0:
        for k in range(6):
            a = k * math.pi / 3 + t * 4; r = 30 + 30 * glow
            B.star(d, x1 + r * math.cos(a), y1 + r * math.sin(a), 10 + 10 * glow, RC[k])
    return x1, y1
def sparkles(d, x, y, q, n=8, R=220, seed=1):
    if q < 0 or q > 1: return
    rnd = random.Random(seed)
    for k in range(n):
        a = 2 * math.pi * k / n + rnd.uniform(-0.3, 0.3); r = R * q
        B.star(d, x + r * math.cos(a), y + r * math.sin(a) * 0.8, 26 * (1 - q) + 6, RC[k % 6])
def poof(d, x, y, q, R=260, col=SMOKE):
    """a smoke cloud that bursts and fades (q 0..1)."""
    if q < 0 or q > 1: return
    k = math.sin(math.pi * min(1, q * 1.6)) if q < 0.6 else (1 - q) / 0.4
    rr = R * (0.5 + 0.6 * min(1, q * 2))
    for j in range(9):
        a = j * 2 * math.pi / 9; r = rr * (0.45 + 0.1 * (j % 2)) * max(0.2, k)
        cx, cy = x + rr * 0.55 * math.cos(a), y + rr * 0.45 * math.sin(a)
        if r > 4: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(170, 170, 185), width=3)
    if rr * 0.6 * k > 4: d.ellipse([x - rr * 0.6 * k, y - rr * 0.6 * k, x + rr * 0.6 * k, y + rr * 0.6 * k], fill=col)
def scarf_chain(d, pts, t=0.0, w=34):
    """a long knotted chain of rainbow scarves along the points."""
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        a = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(a), math.cos(a); ww = w * (1 + 0.2 * math.sin(t * 6 + k))
        poly = [(x0 + nx * ww, y0 + ny * ww), (x1, y1), (x0 - nx * ww, y0 - ny * ww)]
        d.polygon(poly, fill=RC[k % 6], outline=OUTL); d.ellipse([x1 - 9, y1 - 9, x1 + 9, y1 + 9], fill=RC[(k + 1) % 6], outline=OUTL, width=2)
def sock(d, x, y, s=1.0, rot=0.0):
    T = Tf(x, y, s, rot)
    p = [T(-30, -90), T(30, -90), T(30, 10), T(80, 20), T(80, 60), T(-30, 60)]
    d.polygon(p, fill=(255, 255, 255), outline=OUTL); d.line(p + p[:1], fill=OUTL, width=max(2, int(5 * s)))
    for k in range(3): d.line([T(-30, -76 + 16 * k), T(30, -76 + 16 * k)], fill=RED, width=max(2, int(6 * s)))
    d.ellipse([T(50, 30)[0] - 12 * s, T(50, 30)[1] - 12 * s, T(50, 30)[0] + 12 * s, T(50, 30)[1] + 12 * s], fill=(255, 220, 120))
def bunny(d, x, y, s=1.0, rot=0.0, wink=False):
    """Mr. Hops, a soft plush bunny (feet at y)."""
    T = Tf(x, y, s, rot); w = max(2, int(5 * s))
    for sx in (-1, 1):
        e = [T(sx * 28 + 30 * math.cos(a) * 0.6, -250 + 80 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 18)]
        d.polygon(e, fill=(255, 255, 255), outline=OUTL); d.line(e, fill=OUTL, width=w)
        e2 = [T(sx * 28 + 14 * math.cos(a) * 0.6, -250 + 56 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14)]
        d.polygon(e2, fill=(255, 180, 200))
    bd = [T(70 * math.cos(a), -60 + 62 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24)]
    d.polygon(bd, fill=(255, 255, 255), outline=OUTL); d.line(bd, fill=OUTL, width=w)
    hd = [T(62 * math.cos(a), -165 + 55 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24)]
    d.polygon(hd, fill=(255, 255, 255), outline=OUTL); d.line(hd, fill=OUTL, width=w)
    for sx in (-1, 1):
        ex, ey = T(sx * 24, -172); r = 9 * s
        if wink and sx > 0: d.arc([ex - r, ey - r, ex + r, ey + r], 200, 340, fill=OUTL, width=w)
        else: d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=OUTL)
    nx, ny = T(0, -150); d.ellipse([nx - 9 * s, ny - 6 * s, nx + 9 * s, ny + 6 * s], fill=PINK)
    bx_, by_ = T(0, -112); d.polygon([T(-26, -116), T(0, -106), T(26, -116), T(26, -96), T(0, -106), T(-26, -96)], fill=RED, outline=OUTL)
def balloon_pos(x, y, k, n=6, s=1.0, t=0.0):
    off = (k - (n - 1) / 2) / max(1, (n - 1) / 2) * 1.25; L = (230 + 80 * abs(off) / 1.25) * s
    return x + L * math.sin(off) + 12 * math.sin(t * 2 + k), y - L * math.cos(off)
def balloon_bunch(d, x, y, n=6, t=0.0, popped=0, s=1.0):
    """balloons on strings tied at (x, y), fanned out around the head."""
    for k in range(popped, n):
        bx, by = balloon_pos(x, y, k, n, s, t)
        d.line([(x, y), ((x + bx) / 2 + 10 * math.sin(t * 3 + k), (y + by) / 2), (bx, by + 70 * s)], fill=(90, 90, 90), width=3, joint="curve")
        d.ellipse([bx - 58 * s, by - 70 * s, bx + 58 * s, by + 70 * s], fill=RC[k % 6], outline=OUTL, width=4)
        d.ellipse([bx - 30 * s, by - 50 * s, bx - 12 * s, by - 22 * s], fill=(255, 255, 255))
        d.polygon([(bx - 10 * s, by + 82 * s), (bx + 10 * s, by + 82 * s), (bx, by + 68 * s)], fill=RC[k % 6], outline=OUTL)
def bunch_top(x, y, n=6, s=1.0): return y - 330 * s - 70 * s
def lamp(d, x=LAMPX, y=LAMPY, sw=0.0):
    tx, ty = x + 200 * math.sin(sw), y - 250 + 250 * math.cos(sw) - 0
    d.line([(x, 0), (tx, ty - 60)], fill=OUTL, width=6)
    sh = [(tx - 90, ty), (tx + 90, ty), (tx + 45, ty - 80), (tx - 45, ty - 80)]
    d.polygon(sh, fill=(255, 210, 110), outline=OUTL); d.line(sh + sh[:1], fill=OUTL, width=5)
    d.chord([tx - 28, ty - 20, tx + 28, ty + 30], 0, 180, fill=(255, 250, 200), outline=OUTL, width=3)
def beanbag(d, x=BAGX, base=FL + 20, squash=0.0):
    h = 190 * (1 - 0.35 * squash); w = 230 * (1 + 0.15 * squash)
    d.ellipse([x - w, base - h, x + w, base + 30], fill=(255, 150, 60), outline=OUTL, width=6)
    d.arc([x - w * 0.6, base - h * 0.75, x + w * 0.6, base - h * 0.15], 200, 340, fill=(230, 120, 40), width=6)
def magic_box(d, x=BOXX, base=FL + 10, door=0.0, part="all", t=0.0, wob=0.0):
    """a tall star box; door 0 closed .. 1 open (the door swings to the left)."""
    T = Tf(x, base, 1.0, wob)
    if part in ("back", "all"):
        bk = [T(-170, 0), T(-170, -600), T(170, -600), T(170, 0)]
        d.polygon(bk, fill=(70, 40, 110), outline=OUTL); d.line(bk + bk[:1], fill=OUTL, width=6)
    if part in ("front", "all"):
        if door < 0.98:
            k = 1 - door
            dr = [T(-170, 0), T(-170, -600), T(-170 + 340 * k, -600 - 30 * door), T(-170 + 340 * k, 30 * door)]
            d.polygon(dr, fill=CURT, outline=OUTL); d.line(dr + dr[:1], fill=OUTL, width=6)
            if k > 0.3:
                for j in range(5): B.star(d, *T(-170 + 340 * k * (0.25 + 0.5 * (j % 2)), -520 + 110 * j), 30 * k, GOLD)
                kx, ky = T(-170 + 320 * k, -300); d.ellipse([kx - 14, ky - 14, kx + 14, ky + 14], fill=GOLD, outline=OUTL, width=3)
        else:
            dr = [T(-170, 0), T(-170, -600), T(-260, -630), T(-260, 30)]
            d.polygon(dr, fill=CURT, outline=OUTL); d.line(dr + dr[:1], fill=OUTL, width=6)
        d.polygon([T(-190, -600), T(190, -600), T(190, -640), T(-190, -640)], fill=GOLD, outline=OUTL)
def box_on_papa(d, a, t, walk=0.0):
    """Papa stuck in the box: the box hides his body, head out of the top, feet below."""
    x, s, feet = a["x"], a["s"], a["feet"]; hy = B.head_y(s, feet)
    top = hy + 100 * s; bot = feet - 40 * s; w = 165 * s / 0.74
    T = Tf(x, (top + bot) / 2, 1.0, 0.06 * math.sin(walk * 6))
    bx = [T(-w, (top - bot) / 2), T(w, (top - bot) / 2), T(w, (bot - top) / 2), T(-w, (bot - top) / 2)]
    d.polygon(bx, fill=CURT, outline=OUTL); d.line(bx + bx[:1], fill=OUTL, width=6)
    for j in range(4): B.star(d, *T(-w * 0.5 + w * (j % 2), (top - bot) / 2 + 70 + 90 * j), 26, GOLD)
    d.polygon([T(-w - 16, (top - bot) / 2), T(w + 16, (top - bot) / 2), T(w + 16, (top - bot) / 2 + 30), T(-w - 16, (top - bot) / 2 + 30)], fill=GOLD, outline=OUTL)
def curtains(d, k=1.0, x0=520, x1=1620, top=40, bot=FL - 40):
    """starry blanket curtains on a rod (k = how open)."""
    d.line([(x0 - 60, top), (x1 + 60, top)], fill=(150, 100, 60), width=16)
    mid = (x0 + x1) / 2; w = (x1 - x0) / 2 * (1 - 0.82 * k)
    for side in (-1, 1):
        xin = mid + side * (w if k < 1 else (x1 - x0) / 2 * 0.18)
        xout = x0 if side < 0 else x1
        pts = [(xout - side * 0, top), (xin, top)]
        for j in range(9): pts.append((xin + side * 20 * math.sin(j * 1.1), top + (bot - top) * j / 8))
        pts += [(xout, bot)]
        d.polygon(pts, fill=CURT, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
        for j in range(4):
            xx = (xin + xout) / 2 + 20 * (j % 2) * side; yy = top + 140 + 170 * j
            if abs(xin - xout) > 70: B.star(d, xx, yy, 22, GOLD)
        d.ellipse([min(xin, xout) + abs(xin - xout) / 2 - 30, top + 380, min(xin, xout) + abs(xin - xout) / 2 + 30, top + 420], fill=GOLD, outline=OUTL, width=3)

# Papa overlays
def mag_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 160 * s
    top_hat(d, x + 6, top + 20, 0.95 * s / 0.74, -0.08, False)
def scarf_wrap(d, a, t, k=1.0):
    x, s, feet = a["x"], a["s"], a["feet"]; hy = B.head_y(s, feet)
    n = int(1 + 7 * k)
    for j in range(n):
        y = hy + 130 * s + j * 48 * s; w = (150 + 15 * math.sin(j)) * s / 0.74
        if y > feet - 40: break
        d.polygon([(x - w, y - 22 + 14 * (j % 2)), (x + w, y - 22 - 14 * (j % 2)), (x + w, y + 22 - 14 * (j % 2)), (x - w, y + 22 + 14 * (j % 2))], fill=RC[j % 6], outline=OUTL)
    if k > 0.9:
        tx, ty = x + 150 * s / 0.74, hy + 140 * s
        d.polygon([(tx, ty), (tx + 90 + 20 * math.sin(t * 6), ty - 40), (tx + 70, ty + 40)], fill=RC[2], outline=OUTL)
def fluffy(d, a, t, k=1.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); R = 230 * s / 0.74
    for j in range(15):
        an = -math.pi - 0.5 + j * (math.pi + 1.0) / 14; cx, cy = x + R * math.cos(an), hy - 20 * s + R * 0.9 * math.sin(an)
        r = (78 + 14 * (j % 2)) * s / 0.74 * k
        if r > 3: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(205, 205, 212), outline=(140, 140, 150), width=4)
    for j in range(15):
        an = -math.pi - 0.5 + j * (math.pi + 1.0) / 14; cx, cy = x + R * math.cos(an), hy - 20 * s + R * 0.9 * math.sin(an)
        r = (78 + 14 * (j % 2)) * s / 0.74 * k - 6
        if r > 3: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(205, 205, 212))
    for (dx, dy) in ((-60, 20), (50, 50), (-20, 80), (80, -10)):
        d.ellipse([x + dx * s - 14, hy + dy * s - 10, x + dx * s + 14, hy + dy * s + 10], fill=(120, 120, 130))
    for j in range(3):
        q = (t * 0.6 + j / 3) % 1.0; sx, sy = x - 40 + 40 * j, hy - R - 20 - 140 * q
        r = 22 + 30 * q; d.ellipse([sx - r, sy - r, sx + r, sy + r], outline=(160, 160, 175), width=max(1, int(5 * (1 - q)) + 1))
def hat_stack(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 160 * s
    for j, (col, tl) in enumerate(((RED, -0.1), (BLUE, 0.12), (GREEN, -0.15))):
        top_hat(d, x + 10 * math.sin(t * 4 + j) + 6 * j, top + 20 - 120 * j, 0.8, tl + 0.05 * math.sin(t * 5 + j), False, col)

# ---------------- the living room ----------------
def window(d, x0, y0, x1, y1):
    d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], fill=(255, 255, 255), outline=OUTL, width=5)
    for y in range(y0, y1, 4): q = (y - y0) / (y1 - y0); d.rectangle([x0, y, x1, min(y1, y + 4)], fill=(int(120 + 90 * q), int(190 + 45 * q), 255))
    d.ellipse([x1 - 90, y0 + 20, x1 - 30, y0 + 80], fill=(255, 225, 90))
    K.cloud(d, x0 + 90, y0 + 70, 0.25)
    d.chord([x0, y1 - 60, x1, y1 + 60], 180, 360, fill=(120, 195, 90))
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=8); d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=8)
def make_room():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, 830], fill=WALL0); d.rectangle([k + 40, 0, k + 80, 830], fill=WALL1)
    window(d, 90, 150, 420, 480)
    d.rectangle([1700, 200, 1860, 380], fill=(255, 250, 235), outline=(150, 100, 60), width=12); bunny(d, 1780, 365, 0.55)
    curtains(d, 1.0)
    # the hand-made banner on a string
    d.line([(640, 90), (960, 140), (1280, 90)], fill=OUTL, width=4, joint="curve")
    for k, ch in enumerate("MAGIC SHOW"):
        if ch == " ": continue
        q = k / 9; x = 660 + 600 * q; y = 90 + 50 * math.sin(math.pi * q) + 10
        d.polygon([(x - 34, y), (x + 34, y), (x, y + 90)], fill=RC[k % 6], outline=OUTL)
        B.big_text(d, (x, y + 30), ch, 34, (255, 255, 255), 1.0)
    # floor + rug
    d.rectangle([0, 808, W, 834], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, 834, W, H], fill=(205, 150, 100)); d.line([(0, 834), (W, 834)], fill=OUTL, width=4)
    for k in range(5): d.line([(0, 870 + 52 * k), (W, 870 + 52 * k)], fill=(180, 132, 88), width=3)
    d.ellipse([560, 900, 1600, 1060], fill=(120, 170, 230), outline=OUTL, width=5); d.ellipse([660, 925, 1500, 1035], outline=(255, 255, 255), width=6)
    # plant
    d.polygon([(30, FL + 20), (150, FL + 20), (130, FL - 90), (50, FL - 90)], fill=(220, 110, 70), outline=OUTL)
    for k in range(5): a = -math.pi / 2 + (k - 2) * 0.45; d.ellipse([90 + 120 * math.cos(a) - 40, FL - 90 + 120 * math.sin(a) - 22, 90 + 120 * math.cos(a) + 40, FL - 90 + 120 * math.sin(a) + 22], fill=(80, 170, 80), outline=OUTL, width=4)
    return img
ROOM = make_room()

TILE_KIND = ["hall", "living", "kitchen", "hall", "living", "hall"]
def door(d, x, col=(170, 110, 60)):
    d.rectangle([x - 130, 330, x + 130, 830], fill=col, outline=OUTL, width=6); d.ellipse([x + 80, 570, x + 104, 594], fill=YEL, outline=OUTL)
    for j in range(2): d.rectangle([x - 100, 360 + 230 * j, x + 100, 550 + 230 * j - 20], outline=(130, 80, 45), width=5)
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    c0, c1 = [((230, 225, 250), (220, 214, 244)), (WALL0, WALL1), ((215, 240, 225), (205, 232, 215))][["hall", "living", "kitchen"].index(kind)]
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, 830], fill=c0); d.rectangle([k + 40, 0, k + 80, 830], fill=c1)
    if kind == "hall":
        for x in (300, 1100): door(d, x)
        d.rectangle([1440, 230, 1660, 400], fill=(255, 250, 235), outline=(150, 100, 60), width=12); B.star(d, 1550, 315, 60, YEL)
    elif kind == "living":
        window(d, 200, 180, 560, 500); window(d, 1300, 180, 1660, 500)
        d.rounded_rectangle([700, 560, 1180, 830], radius=40, fill=(90, 150, 220), outline=OUTL, width=6)
        d.rounded_rectangle([730, 480, 1150, 640], radius=40, fill=(110, 170, 235), outline=OUTL, width=6)
    else:
        d.rectangle([150, 520, 900, 830], fill=(255, 255, 255), outline=OUTL, width=5); d.rectangle([150, 500, 900, 540], fill=(200, 160, 120), outline=OUTL, width=4)
        for k in range(3): d.rectangle([180 + 240 * k, 580, 380 + 240 * k, 800], outline=(200, 200, 210), width=4)
        window(d, 1200, 200, 1600, 480)
    d.rectangle([0, 808, W, 834], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, 834, W, H], fill=(205, 150, 100)); d.line([(0, 834), (W, 834)], fill=OUTL, width=4)
    for k in range(5): d.line([(0, 870 + 52 * k), (W, 870 + 52 * k)], fill=(180, 132, 88), width=3)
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
def swish(mix, st, amp=0.25): mix.add(st, S.whoosh(0.4, amp, True, seed=int(st * 7) % 50 + 2))
def poof_sfx(mix, st, amp=0.5): mix.poof(st, amp); mix.add(st, S.whoosh(0.5, amp * 0.4, False, seed=13))
def tap(mix, st, n=3, amp=0.2):
    for k in range(n): mix.tone(st + 0.35 * k, 1400, 0.05, amp * 0.6, "wood"); mix.tone(st + 0.35 * k, NOTE[["C6", "E6", "G6"][k % 3]], 0.15, amp * 0.3, "glock")
def sparkle(mix, st, amp=0.1): mix.chime(st, (1568.0, 2093.0, 2637.0), amp)
def balloon_pop(mix, st, amp=0.5): mix.pop(st, amp); mix.add(st, S.whoosh(0.15, amp * 0.3, True, seed=5))
def switch(mix, st, amp=0.2): S.cammy_switch_sfx(mix, st, amp)
def blink(mix, st, amp=0.15): S.cammy_blink_sfx(mix, st, amp)
def drum_roll(mix, a, b, amp=0.08):
    t = a
    while t < b: mix.snare(t, amp * (0.6 + 0.4 * (t - a) / max(0.1, b - a))); t += 0.06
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.4); mix.add(T + 1.6, B.word_yay(), 0.6, mouth="kid")
    for k in range(3): sparkle(mix, T + 6.6 + 0.8 * k, 0.08)
    mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    poof_sfx(mix, T + 8.4, 0.2); chimes(mix, T + 10.0, 0.12)
REVEAL_U = 3.2
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + REVEAL_U, "sneaky", 0.34)
    for st in (0.4, 1.6): blink(mix, T + st, 0.18)
    mix.riser(T + 2.2, 1.0, 0.12); switch(mix, T + REVEAL_U + 0.4, 0.3)
    mix.pop(T + REVEAL_U + 1.2, 0.5); mix.boing(T + REVEAL_U + 1.3, 0.4); chimes(mix, T + REVEAL_U + 1.4, 0.12)
    ST.bed(mix, T + REVEAL_U + 1.4, T + 16, "happy", 0.34, 116)
    mix.add(T + 7.6, B.word_yay(), 0.9, mouth="kid"); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
    for k in range(4): mix.clap(T + 12.8 + 0.3 * k, 0.2)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["cammy"] * 2 + ["all"] * 2, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 2: tap(mix, L["t0"] + 2.0, 3, 0.15)
        if L["li"] == 3: poof_sfx(mix, L["t1"] - 1.0, 0.15)
        if L["li"] in (4, 5): switch(mix, L["t1"] - 0.8, 0.1)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): sparkle(mix, T + st, 0.1); mix.pop(T + st, 0.2); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
TAP1, PULL1, SOCK1, MORE1, WRAP1 = 1.6, 3.4, 4.6, 7.4, 9.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + PULL1, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    tap(mix, T + TAP1, 3, 0.25); drum_roll(mix, T + PULL1, T + SOCK1, 0.08)
    mix.pop(T + SOCK1, 0.5); mix.add(T + SOCK1 + 0.05, S.whistle_slide(900, 500, 0.4, 0.1)); mix.tone(T + SOCK1 + 0.3, 200, 0.4, 0.15, "bass")
    ST.bed(mix, T + MORE1, T + WRAP1 + 3, "chase", 0.32)
    for k in range(int((WRAP1 + 2.6 - MORE1) / 0.18)): mix.tone(T + MORE1 + 0.18 * k, 500 + 30 * (k % 12), 0.06, 0.05, "pluck")
    for k in range(4): mix.add(T + WRAP1 + 0.6 * k, S.whoosh(0.5, 0.2, k % 2 == 0, seed=k + 3))
    mix.add(T + WRAP1 + 0.4, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + WRAP1 + 3.0, T + 21, "happy", 0.3, 112); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): mix.boing(T + 15.0 + 0.6 * k, 0.15)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
WAVE2, FIZZ2, BOOM2, CLEAR2 = 1.6, 4.6, 6.6, 8.2
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + FIZZ2, "sneaky", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): swish(mix, T + WAVE2 + 0.6 * k, 0.15); sparkle(mix, T + WAVE2 + 0.6 * k + 0.2, 0.05)
    for k in range(10): mix.tone(T + FIZZ2 + 0.18 * k, 300 + 120 * k, 0.08, 0.05, "pluck"); mix.pop(T + FIZZ2 + 0.18 * k, 0.05)
    mix.riser(T + FIZZ2, BOOM2 - FIZZ2, 0.12)
    S.hit(mix, T + BOOM2, 0.8); poof_sfx(mix, T + BOOM2, 0.8); mix.thud(T + BOOM2, 0.5)
    mix.add(T + CLEAR2 + 0.3, K.word([(0, "a"), (1, "o")], [(0, 300), (1, 220)], 0.18, 0.4, 3), 0.8, mouth="papa"); mix.add(T + CLEAR2 + 0.7, K.word([(0, "a"), (1, "o")], [(0, 300), (1, 220)], 0.18, 0.4, 4), 0.8, mouth="papa")
    ST.bed(mix, T + CLEAR2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 11.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): mix.pop(T + 14.0 + 0.4 * k, 0.05)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): swish(mix, T + 1.6 + 0.9 * k, 0.15)
    tap(mix, T + 5.6, 3, 0.2); poof_sfx(mix, T + 9.6, 0.4); sparkle(mix, T + 9.8, 0.12)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [950, 1250, 1550]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); sparkle(mix, T + 11.8, 0.12); chimes(mix, T + 12.0, 0.12)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + RISE_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(6): mix.add(T + TIE_U - 1.0 + 0.3 * k, S.whistle_slide(400, 700, 0.25, 0.05))
    mix.add(T + RISE_U, S.whistle_slide(300, 1200, 2.0, 0.1)); mix.add(T + RISE_U + 0.2, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + RISE_U, T + POPS[0], "chase", 0.36)
    bonk(mix, T + LAMP_U, 0.6); mix.tone(T + LAMP_U + 0.1, 1200, 0.6, 0.06, "glock")
    mix.add(T + 8.0, whoa(6), 0.7, mouth="papa")
    for k in range(8): mix.add(T + DRIFT_U + 0.6 * k, S.whoosh(0.5, 0.06, k % 2 == 0, seed=k))
    for k, st in enumerate(POPS): balloon_pop(mix, T + st, 0.6); mix.add(T + st + 0.1, S.whistle_slide(900 - 150 * k, 500 - 100 * k, 0.4, 0.08))
    mix.boing(T + LAND_U, 0.7); mix.thud(T + LAND_U, 0.4); mix.boing(T + LAND_U + 0.6, 0.4); chimes(mix, T + LAND_U + 0.8, 0.12)
    ST.bed(mix, T + LAND_U + 0.8, T + 22, "happy", 0.3, 116); mix.add(T + 15.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
ENTER4, CLOSE4, POOF4, OPEN4, WALK4, BUMP4 = 1.4, 2.4, 3.8, 5.0, 7.6, 13.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + POOF4, "sneaky", 0.3, 104); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.thud(T + CLOSE4, 0.3); drum_roll(mix, T + CLOSE4 + 0.2, T + POOF4, 0.08)
    poof_sfx(mix, T + POOF4, 0.6); sparkle(mix, T + POOF4 + 0.1, 0.12)
    mix.tone(T + OPEN4, 300, 0.2, 0.1, "wood"); mix.chime(T + OPEN4 + 0.2, (1046.5, 1318.5, 1568.0), 0.12)
    for k in range(5): mix.clap(T + OPEN4 + 0.4 + 0.25 * k, 0.2)
    mix.add(T + 7.0, S.whistle_slide(400, 1300, 0.5, 0.1))
    ST.bed(mix, T + WALK4, T + 19, "happy", 0.32, 116)
    for k in range(int((BUMP4 - WALK4) / 0.4)): mix.tone(T + WALK4 + 0.4 * k, 180 + 40 * (k % 2), 0.08, 0.1, "wood")
    bonk(mix, T + BUMP4, 0.5); mix.add(T + 12.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.tone(T + 15.0 + 0.4 * k, 200, 0.08, 0.08, "wood")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("go SLOW", 1.0, 3.0), ("PRACTICE", 3.6, 5.0), ("big SMILE", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); switch(mix, T + 0.2, 0.1)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    tap(mix, T + 1.4, 2, 0.1); sparkle(mix, T + 2.4, 0.08); tap(mix, T + 3.8, 3, 0.1); blink(mix, T + 18.6, 0.12)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["cammy"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): mix.pop(ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, AWAY_U = 2.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + AWAY_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5); mix.thud(T + HOPIN_U + 0.7, 0.3)
    for k in range(int((17 - AWAY_U) / 0.45)): mix.boing(T + AWAY_U + 0.45 * k, 0.25 * max(0.2, 1 - k / 14))
    ST.bed(mix, T + AWAY_U + 0.4, T + 17, "chase", 0.34); switch(mix, T + 14.0, 0.2)
BLK_U, LND_U, RUG_U, RACK_U = 8.0, 17.0, 26.0, 32.0
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    for k in range(int(47 / 0.6)): mix.boing(T + 0.3 + 0.6 * k, 0.06)
    bu = BLK_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = LND_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = RUG_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1400, 1.0, 0.12)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = RACK_U + PAPA_LAG; mix.thud(T + su, 0.3)
    for k in range(3): mix.pop(T + su + 0.3 + 0.3 * k, 0.4); mix.tone(T + su + 0.3 + 0.3 * k, NOTE[["C5", "E5", "G5"][k]], 0.15, 0.1, "glock")
    switch(mix, T + 39.6, 0.2); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); chimes(mix, T + 11.2); mix.riser(T + 12.0, 2.5, 0.12)
HIDE_U, HATIN_U, CATCH_U = 2.0, 4.0, 10.2
@a
def A_land(mix, T):
    ST.bed(mix, T, T + HIDE_U, "sneaky", 0.34, 104); switch(mix, T + HIDE_U, 0.3)
    ST.bed(mix, T + HIDE_U, T + CATCH_U, "sneaky", 0.28, 96)
    for k in range(int((CATCH_U - HATIN_U) / 0.6)): mix.boing(T + HATIN_U + 0.6 * k, 0.2)
    switch(mix, T + CATCH_U, 0.35); mix.pop(T + CATCH_U, 0.5); S.hit(mix, T + CATCH_U, 0.4)
    mix.boing(T + CATCH_U + 0.9, 0.5); chimes(mix, T + CATCH_U + 1.0, 0.14)
    ST.bed(mix, T + CATCH_U + 0.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
    for k in range(5): mix.clap(T + 12.6 + 0.3 * k, 0.2)
BUN_U, FADE_U, BACK_U, RORY_U = 5.4, 12.6, 15.0, 9.6
@a
def A_final(mix, T):
    ST.bed(mix, T, T + RORY_U, "calm", 0.32, 100)
    tap(mix, T + 1.6, 3, 0.15); drum_roll(mix, T + 3.2, T + BUN_U, 0.06)
    poof_sfx(mix, T + BUN_U, 0.3); mix.pop(T + BUN_U + 0.3, 0.4); chimes(mix, T + BUN_U + 0.4, 0.14)
    for k in range(6): mix.clap(T + BUN_U + 0.8 + 0.25 * k, 0.22)
    S.rory_sniff_sfx(mix, T + RORY_U + 0.2, 0.15, 2)
    ST.bed(mix, T + RORY_U, T + 19, "happy", 0.34, 116)
    for k in range(6): mix.clap(T + 11.0 + 0.3 * k, 0.2)
    blink(mix, T + FADE_U - 0.4, 0.15); mix.add(T + FADE_U, S.whistle_slide(1200, 500, 0.8, 0.08)); switch(mix, T + BACK_U, 0.3)
    mix.add(T + 14.4, B.word_yay(), 1.0, mouth="kid"); mix.add(T + 17.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(7): sparkle(mix, T + 2 * k + 0.5, 0.05)
    switch(mix, T + 4.0, 0.12); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); switch(mix, e + 3.0, 0.16); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    switch(mix, T + 9.0, 0.16)

MOUTH = {}

# ---------------- scene helpers ----------------
def cam_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("cammy", "cammy", x, feet, CS, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, cammy=None, tbl=True):
    t = sc.t; br = math.sin(t * 2.2)
    if cammy is None: cammy = sc.te >= TL["meet"] + REVEAL_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 520 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if cammy: cam_at(sc, CX, FL, z=3, arm=30 + 8 * br)
    if tbl: sc.back.append(lambda img, d: table(d))
    sc.cape = True; sc.maghat = True
def hand(px, feet=FL, s=PS): return px + 230 * s / 0.74, B.head_y(s, feet) + 250 * s / 0.74
def papa_wand(sc, px, ang=-0.6, glow=0.0, feet=FL):
    hx, hy = hand(px, feet); t = sc.t
    sc.over.append(lambda img, d: wand(d, hx - 20, hy + 10, ang, 210, glow, t))
    return hx - 20 + 210 * math.cos(ang), hy + 10 + 210 * math.sin(ang)
def table_hat(sc, up=True, x=TBX):
    sc.back.append(lambda img, d: hat_body_up(d, x, TBY - 26) if up else top_hat(d, x, TBY - 26, 1.0))
    if up: sc.back.append(lambda img, d: hat_rim_up(d, x, TBY - 26))
def cape(d, a, t):
    x, s, feet = a["x"], a["s"], a["feet"]; hy = B.head_y(s, feet); k = s / 0.74
    sw = 14 * math.sin(t * 2)
    pts = [(x - 120 * k, hy + 140 * k), (x + 120 * k, hy + 140 * k), (x + 230 * k + sw, feet - 40), (x - 230 * k + sw, feet - 40)]
    d.polygon(pts, fill=(150, 30, 60), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    for j in range(3): B.star(d, x - 150 * k + 150 * k * j + sw * 0.5, feet - 140 * k, 20 * k, GOLD)
V = {}
def v(f): V[f.__name__[2:]] = f; return f

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, cammy=False); Kd = sc.A["kid"]; P = sc.A["papa"]; table_hat(sc, False)
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=u > 0.8, feet=hop(u, 6, 30))
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-150, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-60, mouth=0.8)
    if u > 9.2: P.update(arm=150, arm_l=-40, laugh=True); papa_wand(sc, PX, -1.2, 1.0)
    else: papa_wand(sc, PX, -0.4)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 230, "Magic Show!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 6.6 < u < 7.4: sc.word("HAT!", 1170, 470, 100, PURP, u - 6.6)
    if 7.4 < u < 8.2: sc.word("WAND!", 1150, 360, 100, BLUE, u - 7.4)
    if 8.2 < u < 9.0: sc.word("CAPE!", 820, 330, 100, RED, u - 8.2)
    if u > 9.2: sc.over.append(lambda img, d: sparkles(d, 1200, 450, ((u - 9.2) % 1.2) / 1.2, 8, 200, int(u)))
    if 3.6 < u < 5.0: sc.word("PAPA THE GREAT!", 1150, 330, 90, ORANGE, u - 3.6)

@v
def V_sub(sc): cast(sc, cammy=False); table_hat(sc, False); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: top_hat(d, cx, cy + 40, 0.42)
        elif k == 1: wand(d, cx - 40, cy + 36, -0.8, 110)
        elif k == 2: B.big_text(d, (cx, cy), "~~~", 40, PURP, 1.0)
        elif k == 3: poof(d, cx, cy, 0.3, 70)
        else: bunny(d, cx, cy + 50, 0.32)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["HAT", "WAND", "WIGGLE", "POOF", "BUNNY!"][k], 36, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, cammy=False, tbl=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1300, 330, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230); sc.A["frog"].update(x=400)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1300, 600), "= A BUNNY!", 80, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, cammy=False); P = sc.A["papa"]; Kd = sc.A["kid"]; table_hat(sc, False)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10))
    if u < REVEAL_U:
        bl = any(st < u < st + 0.18 or st + 0.36 < u < st + 0.54 for st in (0.4, 1.6))
        cam_at(sc, 1640, FL, fade=1.0, blink=bl, look=(-30, 0), z=5)
        if 0.4 < u < 2.0: sc.word("BLINK-BLINK!", 1640, 420, 100, VIO, u - 0.4)
        Kd.update(arm=150, arm_l=-40)
    else:
        q = u - REVEAL_U
        if q < 1.4:
            k = clamp(q / 1.2)
            cam_at(sc, 1640, FL, fade=1 - k, shimmer=1.0 - 0.5 * k, arm=170, arm_l=-170, z=5)
            sc.over.append(lambda img, d: [B.star(d, 1640 + 220 * math.cos(j * 1.25 + q * 4), FL - 260 + 160 * math.sin(j * 1.25 + q * 4), 26, RC[j % 6]) for j in range(6)])
            sc.word("COLOR SWITCH!", 1250, 250, 120, VIO, q)
        else:
            cam_at(sc, CX, FL, laugh=6.6 < u < 8.6 or u > 13.0, arm=160 if u < 9.0 else 95, arm_l=-60, wink=10.0 < u < 10.8, z=6)
            if 6.6 < u < 9.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
            if 11.6 < u < 14.0:
                P.update(arm=150, arm_l=-40, laugh=True)
                sc.back.append(lambda img, d: d.rounded_rectangle([1520, 860, 1760, 900], radius=16, fill=(255, 220, 120), outline=OUTL, width=4))
                sc.word("FRONT ROW!", 1640, 420, 90, ORANGE, u - 11.6)
            if u > 12.8: [sc.A[n].update(laugh=True) for n in ("kid",)]

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 820)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["cammy"]; C.update(x=1640, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, run=0.5)
    sc.A["frog"].update(x=500, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    table_hat(sc, True)
    if li == 4: C.update(fade=clamp((t - L["t0"]) / 1.5) * 0.95)
    if li == 5: C.update(fade=0.95 * (1 - clamp((t - L["t0"]) / 0.8)), shimmer=1.0)
    if li in (2, 3, 6, 7):
        for k in range(3):
            q = (ph * 0.25 + k / 3) % 1.0
            sc.over.append(lambda img, d, q=q, k=k: B.star(d, TBX - 60 + 60 * k + 40 * math.sin(q * 6), TBY - 200 - 360 * q, 30 * (1 - q) + 10, RC[k + 1]))
    if li == 3: sc.over.append(lambda img, d: bunny(d, TBX, TBY - 140 - 60 * abs(math.sin(ph * math.pi / 2)), 0.6))
    sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["cammy"]; P = sc.A["papa"]; table_hat(sc, True)
    sc.A["kid"].update(look=(30, -10)); P.update(look=(30, -10))
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    for k, st in enumerate(COUNT_C):
        if st - 0.4 < u < st + 0.3: P.update(arm=150, arm_l=-40); papa_wand(sc, PX, -1.0, 1.0)
        if st < u < st + 1.4: sc.word(str(k + 1), 1000 + 160 * k, 360, 110, VIO, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def stars(img, d):
        for k, st in enumerate(COUNT_C):
            q = clamp((u - st) / 0.6)
            if u > st:
                x, y = TBX + (1000 + 160 * k - TBX) * ease(q), TBY - 150 - (330 - 40 * (k % 2)) * ease(q)
                B.star(d, x, y, 46 + 6 * math.sin(t * 5 + k), RC[k])
                if q < 1: sparkles(d, x, y, q, 6, 100, k)
    sc.over.append(stars)
    sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    def ui(img, d):
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: B.star(d, x, 100, 28, RC[k])
        if u > 8.6: B.big_text(d, (W / 2, 220), "5 sparkles!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, shimmer=1.0 if 9.4 < u < 10.4 else 0.0)

# ---------------- TRY 1: a bunny from the hat... SCARF PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; table_hat(sc, True)
    badge_ui(sc, 1, "A BUNNY FROM THE HAT!", PURP, None if u < 19.0 else False)
    px = 900; P.update(x=px)
    hx, hy = hand(px)
    if u < PULL1:
        P.update(arm=150, arm_l=-40, laugh=u < TAP1)
        if u > TAP1:
            k = int((u - TAP1) / 0.35)
            if k < 3:
                ang = -0.2 + 0.5 * (((u - TAP1) % 0.35) < 0.12); papa_wand(sc, px, ang, 0.3)
                sc.word(["TAP!", "TAP!", "TAP!"][k], TBX + 60 * (k - 1), 520 - 30 * k, 90, VIO, (u - TAP1) % 0.35)
            else: papa_wand(sc, px, -0.9)
        else: papa_wand(sc, px, -1.0, 1.0)
        sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    elif u < MORE1:
        P.update(arm=60, arm_l=-60, look=(40, 30), brows=1 if u > SOCK1 else 0, mouth=0.6 if u > SOCK1 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if u < SOCK1:
            rise = 0
            if u - PULL1 > 0.6: sc.word("DRUM ROLL...", 1200, 330, 90, ORANGE, u - PULL1 - 0.6)
        else:
            q = clamp((u - SOCK1) / 0.4); sy = TBY - 150 - 200 * ease(q)
            sc.over.append(lambda img, d: sock(d, TBX + 20, sy, 1.0, 0.1 * math.sin(u * 6)))
            if u - SOCK1 < 1.4: sc.word("A SOCK?!", 1250, 300, 130, RED, u - SOCK1)
            Kd.update(mouth=0.9, brows=1, arm=170, arm_l=-60); C.update(laugh=u > SOCK1 + 0.8)
        sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    else:
        q = u - MORE1
        sc.over.append(lambda img, d: sock(d, TBX + 140, TBY - 30, 0.8, 1.4))
        if u < WRAP1:
            # pulling and pulling a never-ending scarf chain
            n = int(6 + q * 8); pts = [(TBX + 15 * math.sin(t * 9), TBY - 170)]
            for j in range(n):
                a_ = -1.6 + j * 0.5 + q * 2; r = 40 + j * 22
                pts.append((TBX + r * math.cos(a_) * 0.9, TBY - 300 + r * math.sin(a_) * 0.6))
            sc.over.append(lambda img, d: scarf_chain(d, pts, t))
            P.update(arm=95 + 40 * math.sin(u * 14), arm_l=-60, mouth=0.8, brows=1)
            sc.word("MORE?!", 1200, 280, 120, PINK, q)
            sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
        else:
            r = u - WRAP1; k = clamp(r / 2.2)
            sc.wrap = k
            if r < 2.6:
                P.update(rot=360 * ease(clamp(r / 2.2)) * 2 if r < 2.2 else 0.0, cy=B.head_y(PS, FL) + 150, arm=170, arm_l=-170, mouth=0.9)
                sc.over.append(lambda img, d: [d.arc([px - 260 - 20 * j, 380 + 40 * j, px + 260 + 20 * j, 560 + 40 * j], 200 + 50 * j + r * 300, 320 + 50 * j + r * 300, fill=RC[j], width=22) for j in range(4)])
                sc.word("SPIN, SPIN!", 1250, 300, 110, ORANGE, r)
            else:
                P.update(arm=20, arm_l=-20, brows=1 if r < 6 else 0, laugh=u > 18.0, feet=FL - (abs(math.sin(r * 5)) * 40 if 5.8 < r < 9.2 else 0))
                if 3.0 < r < 6.0: sc.word("SCARF PAPA!", 1250, 250, 130, PINK, r - 3.0)
                if 5.8 < r < 9.2: sc.word("BOING, BOING!", 1250, 400, 90, BLUE, r - 5.8)
            if r > 3.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if r > 3.4: C.update(laugh=True)

# ---------------- TRY 2: the wand fizzles... BOOM = FLUFFY PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; table_hat(sc, False)
    badge_ui(sc, 2, "THE MAGIC WAND!", BLUE, None if u < 19.0 else False)
    px = 820
    if u < BOOM2:
        if u < WAVE2: P.update(arm=150, arm_l=-40, laugh=True); papa_wand(sc, px, -1.0)
        elif u < FIZZ2:
            ang = -1.0 + 0.6 * math.sin((u - WAVE2) * 6); P.update(arm=150 + 20 * math.sin((u - WAVE2) * 6), arm_l=-40, blink=True)
            papa_wand(sc, px, ang, 0.6)
            if u < FIZZ2 - 0.6: sc.word("WIGGLE-WOGGLE...", 1150, 330, 90, PURP, u - WAVE2)
        else:
            q = u - FIZZ2; sh = 6 * math.sin(u * 50) * q
            P.update(arm=150, arm_l=-40, brows=1, mouth=0.5, x=px + sh * 0.3)
            wx, wy = papa_wand(sc, px, -1.0 + 0.04 * math.sin(u * 40), 0.0)
            sc.over.append(lambda img, d: [B.star(d, wx + 60 * math.cos(u * 13 + j), wy + 60 * math.sin(u * 11 + j * 2), 10 + 8 * q, RC[j]) for j in range(6)])
            sc.word("FIZZ... FIZZ...", 1250, 300, 100, ORANGE, q)
            Kd.update(arm=170, arm_l=-60, brows=1); C.update(shock=q > 1.0)
            if q > 1.0: sc.shake = 3 * q
    else:
        q = u - BOOM2
        if q < 1.6:
            sc.over.append(lambda img, d: poof(d, px, B.head_y(PS, FL) + 40, q / 1.6, 380, (165, 165, 178)))
            if q < 0.2: sc.flash = 1 - q / 0.2
            sc.word("BOOM!", px, 250, 170, RED, q); sc.shake = 12 * max(0.0, 1 - q)
            sc.fluffy = clamp((q - 0.4) / 0.6)
        else: sc.fluffy = 1.0
        P.update(x=px, brows=1 if q < 6 else 0, blink=1.6 < q < 2.4, mouth=0.9 if 1.8 < q < 3.0 else None, laugh=u > 16.6, arm=60, arm_l=-60, tilt=4 * math.sin(q * 3))
        if P.get("mouth") is None: P.pop("mouth", None)
        if 2.0 < q < 3.4: sc.word("COUGH! COUGH!", 1250, 420, 90, (120, 120, 130), q - 2.0)
        if 4.0 < q < 7.0: sc.word("FLUFFY PAPA!", 1250, 250, 130, (120, 120, 140), q - 4.0)
        if q > 3.4: cheer(sc, "kid", u) if q < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.0: C.update(laugh=True)
        if u > 16.6: P.update(arm=150, arm_l=-150)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["cammy"]; table_hat(sc, True)
    P = sc.A["papa"]
    st = 0 if u < 1.4 else (1 if u < 5.4 else (2 if u < 9.4 else 3))
    if st == 1: papa_wand(sc, PX, -1.0 + 0.6 * math.sin(u * 7), 0.5)
    elif st == 2:
        k = int((u - 5.6) / 0.35) if u > 5.6 else -1; papa_wand(sc, PX, -0.2 + (0.5 if 0 <= k < 3 and ((u - 5.6) % 0.35) < 0.12 else 0), 0.3)
    elif st == 3:
        papa_wand(sc, PX, -1.2, 1.0)
        if 9.6 < u < 11.0: sc.over.append(lambda img, d: poof(d, TBX, TBY - 250, (u - 9.6) / 1.4, 200))
        if u > 10.2: sc.over.append(lambda img, d: bunny(d, TBX, TBY - 150 - 40 * abs(math.sin(u * 6)), 0.6, 0.1 * math.sin(u * 5), True))
    else: papa_wand(sc, PX, -0.5)
    sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "WAVE!", 160, PURP, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "TAP, TAP, TAP!", 140, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "POOF!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "MAGIC WITH US!", u + 0.6, VIO, y=300))
    for nm in ("kid", "papa", "cammy"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=150 + 25 * math.sin(u * 7), arm_l=-60)
        if 5.4 < u < 8.4: a_.update(arm=95 - 30 * (((u - 5.6) % 0.35) < 0.12), arm_l=-60)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 20))

# ---------------- which hat is Froggy under? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc, tbl=False); F = sc.A["frog"]; C = sc.A["cammy"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=1800, look=(-30, -10)); sc.A["kid"].update(x=230, look=(40, -20))
    wig = 10.4 < u < 11.0
    lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0
    sh = 4.0 < u < 7.0
    def hats(img, d):
        d.rounded_rectangle([820, FL - 20, 1690, FL + 20], radius=16, fill=(255, 245, 230), outline=OUTL, width=5)
        for i, x in enumerate(FRX):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0); yy = FL - 20 - (12 * abs(math.sin(t * 20)) if (wig and i == 0) else 0) - (230 * lift if i == 1 else 0)
            top_hat(d, xx, yy, 1.1, 0.0, False, RC[i])
    sc.over.append(hats)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL - 20), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL - 20 - 60 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=0, noshadow=True)
        sc.word("SURPRISE!", FRX[1], 380, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, FRX[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, PURP, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which hat is Froggy?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], 640, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", FRX[0], 560, 90, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the floating trick -> FLOATING PAPA (hook) ----------------
FLY = 280
def float_xy(u):
    """Papa's feet while floating: rises, bonks the lamp, drifts left-right, drops a little with every pop."""
    if u < RISE_U: return PX, FL
    if u < LAMP_U: q = ease((u - RISE_U) / (LAMP_U - RISE_U)); return PX + (LAMPX - 120 - PX) * q, FL - FLY * q
    pops = sum(1 for p in POPS if u > p)
    if u < POPS[0]:
        q = u - DRIFT_U; x = LAMPX - 120 - 520 * (0.5 - 0.5 * math.cos(q * 0.9)) if u > DRIFT_U else LAMPX - 120
        return x, FL - FLY + 10 * math.sin(u * 3)
    x0 = LAMPX - 120 - 520 * (0.5 - 0.5 * math.cos((POPS[0] - DRIFT_U) * 0.9))
    x = x0 + (BAGX - x0) * clamp((u - POPS[0]) / (LAND_U - POPS[0]))
    if u < LAND_U: return x, FL - FLY + 80 * pops
    return BAGX, FL - FLY + 80 * 3
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc, tbl=False); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; F = sc.A["frog"]
    badge_ui(sc, 3, "THE FLOATING TRICK!", ORANGE, None if u < 20.0 else False)
    Kd.update(x=230, look=(30, -20)); F.update(x=420); C.update(x=1800, look=(-30, -20))
    sw = 0.5 * math.exp(-(u - LAMP_U) * 1.2) * math.sin((u - LAMP_U) * 7) if u > LAMP_U else 0.0
    sc.back.append(lambda img, d: lamp(d, LAMPX, LAMPY, sw))
    sq = clamp(1 - abs(u - LAND_U - 0.2) / 0.4) if u > LAND_U - 0.2 else 0.0
    sc.back.append(lambda img, d: beanbag(d, BAGX, FL + 20, sq))
    fx, fy = float_xy(u)
    pops = sum(1 for p in POPS if u > p)
    nb = 0 if u < TIE_U - 1.0 else min(6, int((u - TIE_U + 1.0) / 0.3) + 1)
    if u < LAND_U:
        if u >= RISE_U: P.update(x=fx, feet=fy, noshadow=True, arm=170, arm_l=-170 if u < 8.6 else -60, mouth=1.0 if u < 8.6 else None, laugh=u > 8.6, brows=1 if u < 8.6 else 0, tilt=6 * math.sin(u * 2))
        else: P.update(arm=150 if u < TIE_U else 95, arm_l=-40, laugh=u < TIE_U)
        if P.get("mouth") is None: P.pop("mouth", None)
        hy = B.head_y(PS, fy)
        if nb > 0: sc.under.append(lambda img, d: balloon_bunch(d, fx, hy + 60, nb, t, pops, 1.0))
        if not sc.hook and RISE_U < u < RISE_U + 2.0: sc.word("UP, UP, UP!", 1250, 420, 110, BLUE, u - RISE_U)
        if LAMP_U < u < LAMP_U + 1.0: sc.word("BONK!", LAMPX + 60, 330, 130, ORANGE, u - LAMP_U); sc.shake = 6 * (1 - (u - LAMP_U))
        if LAMP_U < u < LAMP_U + 0.8: sc.over.append(lambda img, d: ST.dizzy(d, fx, hy - 230, t, 100, 4))
        if not sc.hook and 7.6 < u < 10.0: sc.word("FLOATING PAPA!", 960, 200, 120, PURP, u - 7.6)
        if 8.6 < u < 10.6 and not sc.hook: sc.word("WHEEE!", 500, 330, 110, RED, u - 8.6)
        if u > RISE_U + 1.0: cheer(sc, "kid", u) if u > 8.6 else Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1)
        C.update(laugh=u > 8.6, arm=170, arm_l=-170)
        # Froggy hops up and pops them one by one
        for k, p in enumerate(POPS):
            if p - 0.5 < u < p + 0.1:
                q = (u - p + 0.5) / 0.6; bx, by = balloon_pos(fx, hy + 60, k, 6, 1.0, t)
                gx, gy = arc((420 if k == 0 else fx - 200, FL), (bx, by + 80), q, 120); F.update(x=gx, feet=gy, z=7, noshadow=True)
            if p < u < p + 0.6:
                sc.word("POP!", fx - 120 + 120 * k, 220 + 40 * k, 110, RC[k], u - p)
                sc.over.append(lambda img, d, p=p, k=k: sparkles(d, *balloon_pos(fx, hy + 60, k, 6, 1.0, t), (u - p) / 0.6, 10, 160, k))
        if POPS[0] - 0.5 < u < LAND_U and not any(p - 0.5 < u < p + 0.1 for p in POPS): F.update(x=fx - 200, feet=FL, z=7)
        if u < RISE_U and TIE_U - 1.0 < u: sc.word("PUFF, PUFF!", 1150, 330, 90, PINK, u - TIE_U + 1.0)
    else:
        q = u - LAND_U; P.update(x=BAGX, feet=FL - 120 - 60 * abs(math.sin(q * 6)) * max(0, 1 - q / 1.2), arm=150, arm_l=-150, laugh=q > 1.2, noshadow=True, z=3)
        sc.under.append(lambda img, d: balloon_bunch(d, BAGX, B.head_y(PS, FL - 120) + 60, 6, t, 3, 1.0))
        if q < 1.2: sc.word("BOING!", BAGX, 280, 140, ORANGE, q)
        if 1.2 < q < 4.2: sc.word("BEANBAG LANDING!", 1150, 250, 100, PURP, q - 1.2)
        F.update(x=600, feet=FL)
        if q > 0.8: cheer(sc, "kid", u) if q < 4 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 1.6: C.update(laugh=True)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the disappearing box -> BOX PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc, tbl=False); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; F = sc.A["frog"]
    badge_ui(sc, 4, "THE MAGIC BOX!", RED, None if u < 17.0 else False)
    Kd.update(x=240, look=(40, -10)); F.update(x=420); C.update(x=1780, look=(-30, -10))
    door = 0.0
    if u < WALK4:
        door = 1.0 if ENTER4 - 0.6 < u < CLOSE4 else (clamp((u - OPEN4) / 0.4) if u > OPEN4 else 0.0)
        if ENTER4 - 0.6 < u < CLOSE4: door = 1.0 - clamp((u - CLOSE4 + 0.3) / 0.3)
        sc.back.append(lambda img, d: magic_box(d, BOXX, FL + 10, 0, "back"))
        if u < ENTER4:
            P.update(x=820 + 380 * ease(clamp((u - 0.6) / 0.8)) if u > 0.6 else 820, arm=150, arm_l=-150, laugh=True, run=0.5 if u > 0.6 else 0.0)
        elif u < CLOSE4: P.update(x=BOXX, arm=150, arm_l=-40, laugh=True, z=0);
        else: P.update(nodraw=True)
        sc.mid.append(lambda img, d: magic_box(d, BOXX, FL + 10, door, "front"))
        if CLOSE4 < u < POOF4: sc.word("DRUM ROLL...", 1250, 250, 90, ORANGE, u - CLOSE4)
        if POOF4 < u < POOF4 + 1.4: sc.over.append(lambda img, d: poof(d, BOXX, FL - 320, (u - POOF4) / 1.4, 360)); sc.word("POOF!", BOXX, 230, 150, PURP, u - POOF4)
        if u > OPEN4:
            if u - OPEN4 < 2.0: sc.word("GONE!", 1250, 230, 130, BLUE, u - OPEN4 - 0.2)
            Kd.update(arm=170, arm_l=-170, mouth=0.9, feet=hop(u, 6, 30)); C.update(arm=170, arm_l=-170, laugh=True)
        if u > 6.8:
            sc.mid.append(lambda img, d: [d.ellipse([BOXX - 120 + 80 * j - 26, FL - 10, BOXX - 120 + 80 * j + 26, FL + 24], fill=(255, 255, 255), outline=OUTL, width=4) for j in range(2)])
            sc.word("FEET?!", BOXX, 640, 90, RED, u - 6.8)
    else:
        q = u - WALK4
        if u < BUMP4: x = BOXX - 600 * (0.5 - 0.5 * math.cos(q * 0.9)); x = BOXX + (x - BOXX)
        else: x = BOXX - 600 * (0.5 - 0.5 * math.cos((BUMP4 - WALK4) * 0.9))
        sc.boxpapa = True; sc.boxwalk = u
        P.update(x=x, feet=FL - abs(math.sin(u * 6)) * 20 * (u < BUMP4), arm=20, arm_l=-20, mouth=0.8 if q < 1.4 else None, brows=1 if u < BUMP4 + 1.0 else 0, look=(-30 if math.cos(q * 0.9) > 0 else 30, 0), laugh=u > 15.6)
        if P.get("mouth") is None: P.pop("mouth", None)
        if q < 1.4: sc.word("WHAT?!", 1250, 330, 110, ORANGE, q)
        if 3.6 < q < 6.6: sc.word("BOX PAPA!", 1150, 250, 130, PURP, q - 3.6)
        if BUMP4 < u < BUMP4 + 1.0: sc.word("BONK!", x, 260, 130, ORANGE, u - BUMP4); sc.shake = 6 * (1 - (u - BUMP4))
        if u > BUMP4 + 0.6:
            r = u - BUMP4 - 0.6; top = B.head_y(PS, FL) - 175 * PS
            if r < 0.8: fx, fy = arc((420, FL), (x, top + 30), r / 0.8, 380); F.update(x=fx, feet=fy, z=8, noshadow=True)
            else: F.update(x=x, feet=top + 30, z=8, noshadow=True, s=0.42)
            if 0.8 < r < 2.4: sc.word("RIBBIT!", x, 300, 100, GREEN, r - 0.8)
        if q > 2.0: cheer(sc, "kid", u) if q < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 3.0: C.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); table_hat(sc, False)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=820, feet=FL)
    sc.A["cammy"].update(look=(-10, 20), brows=2, x=1650)
    sc.A["kid"].update(brows=2, look=(20, 10), x=480, arm=120, arm_l=-30); sc.A["frog"].update(x=260)
    sc.over.append(lambda img, d: wand(d, 960, FL + 10, -0.05, 210))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["cammy"]; P = sc.A["papa"]; Kd = sc.A["kid"]; table_hat(sc, True)
    C.update(x=1640, arm=150, arm_l=-40, look=(-10, 10)); P.update(x=820, look=(30, 10)); Kd.update(x=300)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if u < 3.6: papa_wand(sc, 820, -0.9 + 0.3 * math.sin(u * 2), 0.2); P.update(arm=150, arm_l=-40)
    elif u < 5.4:
        k = int((u - 3.8) / 0.35) if u > 3.8 else -1; papa_wand(sc, 820, -0.2 + (0.5 if 0 <= k < 3 and ((u - 3.8) % 0.35) < 0.12 else 0), 0.3)
    else: papa_wand(sc, 820, -1.1, 1.0 if u < 7.4 else 0.0)
    if 1.0 < u < 3.6: sc.word("SLOW...", 1170, 420, 90, BLUE, u - 1.0); C.update(arm=95)
    elif 3.6 <= u < 5.4: sc.word("PRACTICE!", 1170, 420, 90, PURP, u - 3.6)
    elif 5.4 <= u < 7.4:
        sc.word("SMILE!", 1170, 420, 100, PINK, u - 5.4); [sc.A[n].update(laugh=True) for n in ("kid", "papa", "cammy")]
        sc.over.append(lambda img, d: sparkles(d, TBX, TBY - 260, (u - 5.4) / 2.0, 10, 260, 3))
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170)
    sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=hop(u, 6, 30), shimmer=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; table_hat(sc, True)
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    def stars(img, d):
        for k in range(10):
            sx = 640 + 130 * k; sy = 260 + 60 * math.sin(k * 0.9) + 10 * math.sin(t * 3 + k)
            if k < n:
                q = clamp((t - GL_T[k]) / 0.5)
                x, y = TBX + (sx - TBX) * ease(q), TBY - 160 + (sy - TBY + 160) * ease(q)
                B.star(d, x, y, 38 + 5 * math.sin(t * 5 + k), RC[k % 6])
                if q < 1: sparkles(d, x, y, q, 6, 90, k)
    sc.over.append(stars)
    sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    for nm, x in (("kid", 300), ("papa", 760)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["cammy"].update(x=1660, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, run=0.4, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20, col=[None, (80, 190, 90), (255, 200, 50), (70, 140, 235)][int(ph / 8) % 4])
    sc.A["frog"].update(x=520, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 640 + 130 * k, 450, 100, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: B.star(d, x, 94, 24, RC[k % 6])
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy hops into the hat, the hat hops away ----------------
def hat_hop_xy(u):
    if u < AWAY_U: return TBX, TBY - 26
    q = u - AWAY_U; x = TBX + 150 * q + 25 * q * q; ph = (q / 0.45) % 1.0
    base = FL if q > 0.45 else TBY - 26 + (FL - TBY + 26) * q / 0.45
    return x, base - 140 * math.sin(math.pi * ph)
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["cammy"]
    C.update(x=1640)
    hx, hy = hat_hop_xy(u)
    if u < HOPIN_U: cheer(sc, "kid", u); table_hat(sc, True); sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    elif u < HOPIN_U + 0.8:
        fx, fy = arc((FX, FL + 5), (TBX, TBY - 170), (u - HOPIN_U) / 0.8, 420); F.update(x=fx, feet=fy, z=0, noshadow=True)
        table_hat(sc, True); sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    else:
        F.update(nodraw=True)
        if hx < W + 300:
            sc.over.append(lambda img, d: top_hat(d, hx, hy, 1.0, 0.25 * math.sin(u * 8), False))
            for sx in (-1, 1): sc.over.append(lambda img, d, sx=sx: d.ellipse([hx + sx * 40 - 26, hy - 6, hx + sx * 40 + 26, hy + 22], fill=(110, 200, 90), outline=OUTL, width=4))
            if u > AWAY_U: sc.over.append(lambda img, d: ST.whoosh_lines(d, hx - 180, hy - 90, 1, 2, 100))
    if HOPIN_U + 0.8 < u < HOPIN_U + 2.0: sc.word("PLOP!", TBX, 400, 110, GREEN, u - HOPIN_U - 0.8)
    if AWAY_U < u < AWAY_U + 1.6: sc.word("BOING! BOING!", 1300, 300, 110, RED, u - AWAY_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True, run=1.0)
    if 13.8 < u < 14.8: C.update(shimmer=1.0, laugh=False, mouth=0.8)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=520 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1640 + 500 * ease(clamp((u - 14.6) / 1.4)), run=1.0)

# ---------------- chase down the hallway ----------------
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
def hopping_hat(sc, x, u):
    ph = (u / 0.6) % 1.0; y = FL - 160 * math.sin(math.pi * ph)
    sc.over.append(lambda img, d: (top_hat(d, x, y, 1.0, 0.2 * math.sin(u * 8)), [d.ellipse([x + sx * 40 - 26, y - 6, x + sx * 40 + 26, y + 22], fill=(110, 200, 90), outline=OUTL, width=4) for sx in (-1, 1)]))
def blocks(d, x, base):
    for j, (dx, lv, col) in enumerate(((-120, 0, RED), (0, 0, BLUE), (120, 0, YEL), (-60, 1, GREEN), (60, 1, ORANGE), (0, 2, PURP))):
        y = base - 110 * lv; d.rounded_rectangle([x + dx - 55, y - 110, x + dx + 55, y], radius=10, fill=col, outline=OUTL, width=5)
        B.big_text(d, (x + dx, y - 55), "ABCDEF"[j], 50, (255, 255, 255), 1.0)
def laundry(d, x, t):
    for sx in (-1, 1): d.rectangle([x + sx * 300 - 12, 380, x + sx * 300 + 12, FL + 10], fill=(150, 100, 60), outline=OUTL, width=5)
    d.line([(x - 300, 420), (x, 470 + 10 * math.sin(t * 2)), (x + 300, 420)], fill=OUTL, width=5, joint="curve")
    for j, (col, kind) in enumerate(((RED, "sock"), (BLUE, "towel"), (YEL, "shirt"), (GREEN, "sock"), (PINK, "towel"))):
        q = (j + 0.5) / 5; xx = x - 300 + 600 * q; yy = 420 + 50 * math.sin(math.pi * q)
        if kind == "towel": d.rectangle([xx - 50, yy, xx + 50, yy + 230], fill=col, outline=OUTL, width=5)
        elif kind == "shirt": d.polygon([(xx - 60, yy), (xx + 60, yy), (xx + 50, yy + 180), (xx - 50, yy + 180)], fill=col, outline=OUTL)
        else: sock(d, xx, yy + 100, 0.9)
def rug(d, x, base, w=620):
    d.ellipse([x - w / 2, base - 40, x + w / 2, base + 40], fill=(230, 90, 120), outline=OUTL, width=5)
    d.ellipse([x - w / 2 + 50, base - 24, x + w / 2 - 50, base + 24], outline=(255, 220, 120), width=6)
def coat_rack(d, x, base, n_hats=3):
    d.line([(x, base), (x, base - 560)], fill=OUTL, width=22); d.line([(x, base), (x, base - 560)], fill=(150, 100, 60), width=14)
    d.polygon([(x - 90, base + 10), (x + 90, base + 10), (x, base - 60)], fill=(150, 100, 60), outline=OUTL)
    for j, (col, sx) in enumerate(((RED, -1), (BLUE, 1), (GREEN, -1))):
        if j < n_hats:
            hx = x + sx * 90; hy = base - 560 + 130 * j
            d.line([(x, hy + 40), (hx, hy)], fill=OUTL, width=8); top_hat(d, hx, hy + 30, 0.6, 0.2 * sx, False, col)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED; sc.cape = True; sc.maghat = True
    hopping_hat(sc, chase_hx(u), u)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(BLK_U); bu = BLK_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: blocks(d, xb, FL + 20))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 380 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, VIO, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 360 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(LND_U); gu = LND_U + PAPA_LAG
    if -700 < xg < W + 700: sc.mid.append(lambda img, d: laundry(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(RUG_U); tu = RUG_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: rug(d, xw, FL + 20, 640))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-25, arm=170, arm_l=-170, mouth=0.9, feet=FL - 10, run=0.0)
        if u < tu + 1.0: sc.over.append(lambda img, d: ST.whoosh_lines(d, PXC - 260, FL - 100, 1, 3, 140))
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 330, 380, 120, PINK, u - tu + 0.2)
    xs = at(RACK_U); su = RACK_U + PAPA_LAG
    if -500 < xs < W + 500: sc.mid.append(lambda img, d: coat_rack(d, xs + 60, FL + 10, 0 if u > su + 0.3 else 3))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("PLOP, PLOP, PLOP!", PXC + 200, 260, 100, GREEN, u - su)
    if u > su + 0.4: sc.hatstack = True
    cxx = PXC + 330 + 20 * math.sin(u * 2); ckw = dict(run=1.0, z=3)
    if 39.4 < u < 41.0:
        ckw.update(shimmer=1.0, z=7)
        sc.word("BLINK-BLINK!", 1250, 250, 100, VIO, u - 39.4)
    cam_at(sc, cxx, FL - abs(math.sin(u * 9)) * 20, **ckw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT HAT!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.cape = True
    hopping_hat(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u)
    papa_runner(sc, u); kid_runner(sc, u); sc.hatstack = True
    cam_at(sc, PXC + 330, FL, run=1.0, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: wand(d, cx - 70 * s, cy + 50 * s, -0.6, 170 * s, 0.6, 1.0)
        elif i == 1:
            d.chord([cx - 90 * s, cy - 50 * s, cx + 90 * s, cy + 70 * s], 0, 180, fill=YEL, outline=OUTL, width=5)
            d.line([(cx + 80 * s, cy + 10 * s), (cx + 100 * s, cy - 10 * s)], fill=(120, 90, 40), width=8)
        else: sock(d, cx - 20 * s, cy + 20 * s, 0.8 * s, 0.0)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What does a magician wave?", 84, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "A magic wand"), ("B", "A banana"), ("C", "A sock")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A MAGIC WAND!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.maghat = True; sc.cape = True; table_hat(sc, False, -400)
    sc.back.append(lambda img, d: table(d))
    hide = clamp((u - HIDE_U) / 0.8) if u > HIDE_U else 0.0
    back = clamp((u - CATCH_U) / 0.5) if u > CATCH_U else 0.0
    fade = 0.97 * hide * (1 - back)
    cx = 1560
    # the hat hops in from the right and right into Cammy's arms
    if u < HATIN_U: hx, hy = W + 300, FL
    elif u < CATCH_U:
        q = u - HATIN_U; hx = W + 200 - (W + 200 - cx - 30) * clamp(q / (CATCH_U - HATIN_U)); hy = FL - 160 * math.sin(math.pi * ((q / 0.6) % 1.0))
    else: hx, hy = cx + 20, FL - 300
    sc.over.append(lambda img, d: (top_hat(d, hx, hy, 1.0, 0.2 * math.sin(u * 8)), [d.ellipse([hx + sx * 40 - 26, hy - 6, hx + sx * 40 + 26, hy + 22], fill=(110, 200, 90), outline=OUTL, width=4) for sx in (-1, 1)] if u < CATCH_U + 0.9 else None))
    if u > CATCH_U + 0.9:
        q = u - CATCH_U - 0.9; fx, fy = arc((hx, hy), (560, FL - 120), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else FL - 120 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45, z=8, noshadow=True)
        if 0.6 < q < 1.4: sc.over.append(lambda img, d: K.confetti(d, 560, FL - 300, q - 0.6, 30, seed=5))
        if 0.7 < q < 2.2: sc.word("FROGGY!", 560, 330, 120, GREEN, q - 0.7)
    cam_at(sc, cx, FL, fade=fade, shimmer=1.0 if HIDE_U - 0.2 < u < HIDE_U + 0.6 or CATCH_U < u < CATCH_U + 0.6 else 0.0, arm=150 if u > CATCH_U else 30, arm_l=-150 if u > CATCH_U else -30, laugh=u > CATCH_U + 0.4, look=(30, 0) if u < CATCH_U else (-12, 4), z=6)
    if HIDE_U < u < HIDE_U + 1.4: sc.word("SHHH... HIDE!", cx - 150, 300, 100, PURP, u - HIDE_U)
    if CATCH_U < u < CATCH_U + 1.4: sc.word("GOTCHA!", cx - 200, 300, 150, VIO, u - CATCH_U); sc.flash = max(0.0, 0.5 - (u - CATCH_U))
    sc.actor("papa", "papa", 820, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > CATCH_U else 30, arm_l=-170 if u > CATCH_U else -30, laugh=u > CATCH_U + 0.2, look=(30, -10), brows=1 if 7.0 < u < CATCH_U else 0)
    sc.actor("kid", "kid", 480, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > CATCH_U + 0.5 else (150 if 7.4 < u < 9.6 else 40), arm_l=-150 if u > CATCH_U + 0.5 else -30, laugh=u > CATCH_U + 0.2, look=(30, -20))
    sc.hatstack = u < 11.0
    sc.actor("star", "star", 300 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if 7.4 < u < CATCH_U: sc.word("WHERE?", 1250, 420, 90, ORANGE, u - 7.4)
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1100 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.2: sc.ui.append(lambda img, d: S.banner(d, W, "CAMMY HAS AN IDEA!", u + 0.6, VIO, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["cammy"]; table_hat(sc, True)
    P.update(x=820); Kd.update(x=280); C.update(x=1560); sc.A["frog"].update(x=440)
    if u < BUN_U:
        P.update(arm=150, arm_l=-40)
        if 1.6 < u < 2.8:
            k = int((u - 1.6) / 0.35); papa_wand(sc, 820, -0.2 + (0.5 if k < 3 and ((u - 1.6) % 0.35) < 0.12 else 0), 0.3)
        else: papa_wand(sc, 820, -0.9)
        if 3.2 < u < BUN_U: sc.word("SLOW... SMILE...", 1170, 360, 90, PURP, u - 3.2); [sc.A[n].update(laugh=True) for n in ("kid", "papa")]
    else:
        q = u - BUN_U
        papa_wand(sc, 820, -1.2, 0.6)
        if q < 1.2: sc.over.append(lambda img, d: poof(d, TBX, TBY - 260, q / 1.2, 220))
        by = TBY - 140 - 120 * ease(clamp((q - 0.2) / 0.5))
        if q > 0.2: sc.over.append(lambda img, d: bunny(d, TBX, by, 0.75, 0.1 * math.sin(u * 3), q > 2.0))
        if 0.2 < q < 2.6: sc.word("TA-DA!", TBX, 240, 150, ORANGE, q - 0.2)
        for nm in ("kid", "papa"): sc.A[nm].update(laugh=True, arm=170, arm_l=-170 if nm == "kid" else -40)
    sc.over.append(lambda img, d: hat_front_up(d, TBX, TBY - 26))
    if u > RORY_U:
        q = u - RORY_U; ex = 2150 - 300 * ease(clamp(q / 1.2))
        sc.actor("rory", "rory", ex, FL, RS, z=5, mirror=True, run=1.0 if q < 1.2 else 0.0, laugh=q > 1.2, arm=150 + 30 * math.sin(u * 12) if q > 1.2 else 95, arm_l=-150 + 30 * math.sin(u * 12) if q > 1.2 else -60)
        if 1.4 < q < 3.0: sc.word("BRAVO!", 1800, 380, 100, ORANGE, q - 1.4)
    # Cammy's big trick: Cammy disappears ... and is back on the other side
    if u < FADE_U: pass
    elif u < BACK_U:
        k = clamp((u - FADE_U) / 0.8); C.update(fade=0.97 * k, arm=170, arm_l=-170)
        if u - FADE_U < 1.6: sc.word("GONE!", 1560, 400, 110, VIO, u - FADE_U)
    else:
        k = clamp((u - BACK_U) / 0.5); C.update(x=600, fade=0.97 * (1 - k), shimmer=1.0 if u - BACK_U < 0.8 else 0.0, laugh=True, arm=170, arm_l=-170)
        if u - BACK_U < 2.0: sc.word("I'M BACK!", 640, 330, 120, VIO, u - BACK_U)
        if u - BACK_U < 1.6: sc.over.append(lambda img, d: K.confetti(d, 600, 300, (u - BACK_U) * 0.6, 40, seed=3))
        P.update(laugh=True, arm=170, arm_l=-170)

def friends(sc, ph=0.0, dance=False, t=0.0):
    sc.actor("rory", "rory", RX - 60, FL - (abs(math.sin(ph * math.pi / 2)) * 40 if dance else 0), RS, z=3, mirror=True, laugh=True, run=0.5 if dance else 0.0, arm=150 + (25 * math.sin(ph * math.pi / 2) if dance else 0), arm_l=-150)
@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc, tbl=False)
    for i, (nm, x) in enumerate((("kid", 260), ("papa", 680), ("cammy", 1250))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (24 if st % 2 else 0))
    sc.A["cammy"].update(col=[None, (80, 190, 90), (255, 200, 50), (70, 140, 235)][int(u) % 4])
    friends(sc, u * 2, True, t)
    sc.A["frog"].update(x=960, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.over.append(lambda img, d: [B.star(d, 300 + 330 * k, 220 + 40 * math.sin(u * 4 + k), 30, RC[k]) for k in range(5)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "MAGIC WIGGLE DANCE!", u + 0.4, PURP, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 1300, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, tbl=False)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 260), ("papa", 680)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["cammy"].update(x=1250 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150, laugh=True, run=0.5, shimmer=0.8)
    friends(sc, ph, True, t)
    sc.A["frog"].update(x=960, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "MAGIC PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, tbl=False)
    sc.A["papa"].update(x=680); sc.A["kid"].update(x=260); sc.A["frog"].update(x=960)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["cammy"].update(x=1250, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    friends(sc, 0.0, False, t)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Cammy will be back! COLOR SWITCH!", 66, VIO, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["cammy"].update(shimmer=1.0, laugh=False)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "room"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.cape = False; sc.maghat = False; sc.wrap = 0.0; sc.fluffy = 0.0; sc.hatstack = False; sc.boxpapa = False; sc.boxwalk = 0.0
    V[beat](sc)
    img = ROOM.copy() if sc.bg == "room" else strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    P = sc.A.get("papa")
    if sc.cape and P is not None and not P.get("nodraw") and abs(P.get("rot", 0.0)) < 0.5 and not sc.boxpapa and sc.wrap <= 0: cape(d, P, t)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    shc = (175, 125, 82)
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] != "custom":
            ST.shadow(d, a, FL + 4, shc)
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.wrap > 0: scarf_wrap(d, a, t, sc.wrap)
            if sc.boxpapa: box_on_papa(d, a, t, sc.boxwalk)
            if sc.fluffy > 0: fluffy(d, a, t, sc.fluffy)
            if sc.hatstack: hat_stack(d, a, t)
            elif sc.maghat and sc.fluffy <= 0: mag_hat(d, a, t)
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
                if who == "papa": hy -= 170 if (sc.fluffy > 0 or sc.hatstack) else 110
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1150, 430
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.35, 1.4, 0.8, (0.4,), 34)
        img = ST.hook_ui(img, t, "FLOATING PAPA!", PURP, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _room_bg(cx, cy, blur=3):
    img = ROOM.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 245, 225), (230, 190, 255), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """FLOATING PAPA?! - Papa high in the air under a huge bunch of balloons, Froggy leaping to pop one."""
    img = _room_bg(1000, 420); d = ImageDraw.Draw(img)
    pf = 820; hy = B.head_y(0.85, pf)
    balloon_bunch(d, 1000, hy + 80, 7, 0.3, 0, 1.3)
    _stick(img, B.char_layer("papa", 0.85, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 1000, pf, 14, rot=-8); d = ImageDraw.Draw(img)
    top_hat(d, 1010, hy - 120, 1.1, -0.1)
    for k in range(3): d.arc([700 - 40 * k, 900 + 30 * k, 1300 + 40 * k, 1000 + 30 * k], 200, 340, fill=(255, 255, 255), width=8)
    S.cammy_sticker(img, 0.46, 1740, 1085, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 220, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLOATING", "PAPA?!"], 330, 30, [125, 175], [PURP, ORANGE])
    B.bubble(d, 1640, 90, "WHEEE!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """SCARF PAPA?! - a rainbow scarf storm out of the top hat wrapping Papa up."""
    img = _room_bg(1000, 540); d = ImageDraw.Draw(img)
    a_ = dict(x=900, feet=1180, s=0.95)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 900, 1180, 14); d = ImageDraw.Draw(img)
    scarf_wrap(d, a_, 0.3, 1.0)
    pts = [(1350, 900)] + [(1350 + (60 + 26 * j) * math.cos(-1.6 + j * 0.55), 700 + (60 + 26 * j) * math.sin(-1.6 + j * 0.55) * 0.7) for j in range(16)]
    hat_body_up(d, 1350, 1040, 1.4); hat_rim_up(d, 1350, 1040, 1.4)
    scarf_chain(d, pts, 0.3, 40); hat_front_up(d, 1350, 1040, 1.4)
    top_hat(d, 910, B.head_y(0.95, 1180) - 130, 1.25, -0.1)
    S.cammy_sticker(img, 0.45, 1760, 1080, 12, t=0.3, laugh=True, arm=170, arm_l=-60); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SCARF", "PAPA?!"], 380, 30, [190, 190], [PINK, PURP])
    B.bubble(d, 1680, 90, "TA-DA?!", ORANGE, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """WHERE'S CAMMY?! - Cammy half-faded into the curtain (only eyes), Papa pulling a bunny from the hat."""
    img = _room_bg(1100, 500); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.85, mouth=1.0, arm=170, arm_l=-60, mirror=True, laugh=False), 720, 1150, 14); d = ImageDraw.Draw(img)
    top_hat(d, 730, B.head_y(0.85, 1150) - 120, 1.1, -0.1)
    hat_body_up(d, 1180, 1050, 1.3); hat_rim_up(d, 1180, 1050, 1.3); bunny(d, 1180, 900, 1.1, 0.1, True); hat_front_up(d, 1180, 1050, 1.3)
    sparkles(d, 1180, 520, 0.5, 10, 260, 2)
    S.cammy_sticker(img, 0.5, 1690, 1090, 12, t=0.3, arm=170, arm_l=-170, fade=0.75, shock=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, mouth=1.0, arm=170, arm_l=-170), 220, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MAGIC", "PAPA?!"], 360, 30, [180, 180], [PURP, ORANGE])
    B.bubble(d, 1680, 90, "POOF!", PINK, 1.1)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_magic_show_mix_up", (W, H))
