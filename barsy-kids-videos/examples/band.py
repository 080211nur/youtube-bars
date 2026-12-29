"""Papa's Music Band Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-30, second long video of the day: POM THE PANDA comes
back - he rolls in as a ball and bounces BOOM-BOOM on the big drum).
Setting: HOME, a cosy lilac living room (sunny window, a garland of music notes, a couch on the right, a big red drum, a toy
piano), the house hallway / kitchen strip for the chase (fort.strip_bg).
Story: band day! PLAN drum / bells / horn / sing = BAND SHOW! -> knock knock... a ball rolls in and bounces on the big drum:
Pom! -> SONG 1 "Boom Boom Band" -> Pom bounces over 5 little drums, we count the BOOMs -> TRY 1 the cymbals clang on Papa's
own head = WOBBLY PAPA -> TRY 2 the accordion stretches, snaps back and wraps round Papa = SQUEEZE PAPA (every step goes
HONK) -> call & response BOOM! TOOT! ROLL! -> which drum is Froggy in? -> TRY 3 the big TUBA: BWAAAMP! Papa flies across the
room onto the couch and the tuba lands on him = TUBA PAPA (hook) -> sub BONK -> TRY 4 the toy piano, too fast: the notes
stick all over him = NOTE PAPA -> sad -> Pom's tips: play SOFT / take TURNS / LISTEN / TOGETHER -> SONG 2 "Ten Little Notes"
-> TWIST the wind blows the band's song sheet away with Froggy riding on it -> CHASE through the house (blocks HOP,
streamers DUCK, bubbles SLIDE, pillows = PILLOW PAPA) -> QUIZ "Which one goes BOOM?" -> Pom bounces off the drum, catches the
song, Froggy lands on Papa's head -> the BAND SHOW, taking turns, then all together -> roly-poly band dance -> reprise party
-> outro.
Hook (first 5 s): TUBA PAPA! -> "How did THIS happen?!" -> "Earlier that day..."."""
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
swish, roll, rumble, giggle, pboing = LK.swish, LK.roll, LK.rumble, LK.giggle, LK.pboing
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
PMC = LK.PMC
BRASS = (250, 195, 55); BRASS_D = (205, 145, 35); BRASS_L = (255, 230, 140)
COUCH = (120, 150, 225); COUCH_D = (85, 115, 195); WOOD = (200, 150, 100); WOOD2 = (160, 110, 70)

W, H = 1920, 1080
FL = 950
PX, PS = 860, 0.74
BX, KS = 300, 0.62
FX, FS = 470, 0.5
NX, NS = 1170, 0.42                 # Pom
SHADOW = (170, 125, 85)

mel = S.mel
SONG1 = [
    mel("Boom, boom, boom, the big red drum,", "C5 C5 C5 E5 G5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Toot, toot, toot, the horn says hum!", "D5 D5 D5 F5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Ding, ding, ding, the bells ring bright,", "E5 E5 E5 G5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pom goes roll ~ing left and right!", "A5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Clap your hands and stomp your feet,", "C5 E5 G5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Ev ~ery bod ~y keep the beat!", "F5 E5 D5 C5 D5 E5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("We're a band, a hap ~py band,", "G5 G5 A5 G5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Boom, boom, boom, come take my hand!", "C6 B5 A5 G5 E5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, notes go up and down,", "C5 E5 G5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, mu ~sic all a ~round!", "D5 F5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, toot ~ing loud and clear,", "E5 G5 B5 B5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Pom rolls in, the drum is here!", "F5 E5 D5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, we keep the beat,", "G5 G5 A5 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, it sounds so sweet!", "E5 F5 G5 E5 D5 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Count the notes from one to ten,", "G4 C5 E5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go play the song a ~gain!", "D5 E5 F5 G5 A5 B5 C6", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Boom, boom, boom, the band is grand!", "C5 E5 G5 C6 B5 G5 C6", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 116, 104, 124
CH = ("C", "F", "G", "C")
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("arrive", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 12.0), ("try1", 20.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 16.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 22.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
GO3, BLAST3, LAND3, SIT3 = 0.6, 2.2, 4.2, 5.4          # try3 (the tuba -> the couch)
HOOK_BEAT, HOOK_U = "try3", 3.8
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "TUBA PAPA!", GOLD, 1560, 560, "Earlier that day..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Let's make a band!"), ("open", 3.8, "papa", "A family band!"), ("open", 7.0, "kid", "Boom, boom, boom!"),
    ("plan", 0.6, "papa", "A drum, some bells..."), ("plan", 4.4, "kid", "...a big horn..."), ("plan", 8.4, "star", "And we SING!"),
    ("arrive", 0.4, "kid", "Knock, knock?"), ("arrive", 5.8, "pom", "Roly-poly... HELLO!"), ("arrive", 8.4, "pom", "Can I play too?"),
    ("arrive", 10.6, "kid", "Yes! Join our band!"), ("arrive", 12.8, "papa", "Welcome, Pom!"),
    ("count", 0.4, "pom", "Watch me bounce!"), ("count", 9.0, "kid", "FIVE booms!"),
    ("try1", 0.2, "papa", "The cymbals!"), ("try1", 3.6, "kid", "Papa's wobbling!"), ("try1", 7.0, "pom", "A WOBBLY PAPA!"),
    ("try1", 10.2, "papa", "Wh-wh-whoa!"), ("try1", 13.6, "frog", "Ribbit! Wobble!"), ("try1", 16.6, "kid", "Ha ha ha!"),
    ("try2", 0.2, "papa", "Now the accordion!"), ("try2", 2.0, "pom", "I'll help! Pull!"), ("try2", 5.8, "kid", "It snapped back!"),
    ("try2", 8.6, "pom", "A SQUEEZE PAPA!"), ("try2", 11.8, "papa", "Every step goes HONK!"), ("try2", 15.2, "kid", "Ha ha! Honk, honk!"),
    ("try2", 17.8, "frog", "Ribbit! Honk!"),
    ("callresp", 0.6, "pom", "Say it with us!"), ("callresp", 4.6, "pom", "Now TOOT!"), ("callresp", 8.6, "kid", "And... ROLL!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "pom", "In a drum!"), ("froggy", 7.0, "pom", "Which drum?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Peekaboo!"), ("froggy", 14.4, "pom", "Hee-hee!"),
    ("try3", 0.2, "papa", "The big tuba!"), ("try3", 6.8, "kid", "Papa flew!"),
    ("try3", 9.4, "pom", "A TUBA PAPA!"), ("try3", 12.4, "frog", "Ribbit! Toot toot!"), ("try3", 15.0, "papa", "I'm stuck in the tuba!"),
    ("try3", 18.2, "pom", "Ha ha! Toot, toot!"),
    ("try4", 0.4, "papa", "Now the piano!"), ("try4", 4.0, "kid", "Too fast, Papa!"), ("try4", 7.6, "kid", "The notes are stuck!"),
    ("try4", 10.0, "frog", "Ribbit! Plink!"), ("try4", 12.6, "pom", "A NOTE PAPA!"), ("try4", 15.6, "papa", "I'm a song!"),
    ("sad", 1.0, "papa", "Music is too tricky..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "pom", "Four easy tips!"), ("lesson", 3.6, "pom", "Play soft, take turns..."), ("lesson", 7.2, "pom", "...listen, together!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Teamwork!"), ("lesson", 18.2, "pom", "Let's count notes!"),
    ("twist", 0.6, "kid", "Our band song!"), ("twist", 2.6, "frog", "Ribbit! La la la!"), ("twist", 5.6, "kid", "The wind!"),
    ("twist", 8.6, "papa", "Froggy, hold on!"), ("twist", 11.4, "pom", "Follow that song!"), ("twist", 13.4, "pom", "Hee-hee... GO!"),
    ("chase", 2.4, "papa", "Wait, Froggy!"), ("chase", 7.0, "pom", "Blocks! HOP!"), ("chase", 12.4, "kid", "Streamers!"),
    ("chase", 16.6, "pom", "DUCK!"), ("chase", 22.0, "kid", "Bubbles!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "pom", "Pillows! Look out!"), ("chase", 36.6, "papa", "I'm a pillow!"), ("chase", 40.4, "pom", "Roly-poly... ROLL!"),
    ("land", 0.8, "kid", "Pom, the drum!"), ("land", 5.4, "pom", "Got the song!"), ("land", 8.0, "frog", "Wheee!"),
    ("land", 11.2, "kid", "Froggy's flying!"), ("land", 14.2, "papa", "Got you, Froggy!"),
    ("final", 0.6, "kid", "My turn! DING!"), ("final", 3.0, "papa", "My turn! BOOM!"), ("final", 5.2, "pom", "Drum roll!"),
    ("final", 7.8, "frog", "Ribbit! Plink!"), ("final", 10.2, "star", "All together now!"), ("final", 16.4, "kid", "We're a BAND!"),
    ("dance", 1.8, "pom", "Roly-poly dance!"), ("dance", 5.0, "kid", "Boom! Boom!"), ("dance", 9.2, "pom", "Hee-hee!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- drawing helpers ----------------
def xf(x, y, s, rot=0.0, mirror=False):
    sg = -1 if mirror else 1; ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda px, py: (x + (sg * px * ca - py * sa) * s, y + (sg * px * sa + py * ca) * s)
def ell(P, cx, cy, rx, ry, n=30): return [P(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]
def poly(d, pts, fill, w=5):
    d.polygon(pts, fill=fill); d.line(pts + pts[:1], fill=OUTL, width=w, joint="curve")

# ---------------- props ----------------
def big_drum(d, x, base, s=1.0, hit=0.0, col=RED):
    """a big marching drum standing on the floor: top skin at base - 200s."""
    w, h = 170 * s, 200 * s; lw = max(3, int(7 * s))
    d.rectangle([x - w, base - h, x + w, base], fill=col, outline=OUTL, width=lw)
    for k in range(6):
        x0 = x - w + k * 2 * w / 6; x1 = x - w + (k + 1) * 2 * w / 6
        d.line([(x0, base - h + 24 * s), ((x0 + x1) / 2, base - 24 * s), (x1, base - h + 24 * s)], fill=GOLD, width=max(2, int(7 * s)))
    for yy in (base - h, base - 22 * s): d.rectangle([x - w, yy, x + w, yy + 22 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(4 * s)))
    dy = 10 * s * clamp(hit)
    d.ellipse([x - w, base - h - 40 * s + dy, x + w, base - h + 40 * s - dy], fill=(250, 245, 230), outline=OUTL, width=lw)
    if hit > 0.05:
        for k in range(3):
            r = (60 + 50 * k) * s * (1.4 - 0.4 * hit)
            d.arc([x - w - r, base - h - 60 * s - r * 0.5, x + w + r, base - h + 20 * s + r * 0.2], 200, 340, fill=(255, 255, 255), width=max(2, int(7 * s * hit)))
def mini_drum(d, cx, cy, s=1.0): big_drum(d, cx, cy + 100 * s, 0.5 * s)
def cymbal(d, x, y, r=100, face=False):
    rx = r if face else r * 0.32
    d.ellipse([x - rx, y - r, x + rx, y + r], fill=BRASS, outline=OUTL, width=5)
    d.ellipse([x - rx * 0.62, y - r * 0.62, x + rx * 0.62, y + r * 0.62], outline=BRASS_D, width=4)
    d.ellipse([x - rx * 0.3, y - r * 0.3, x + rx * 0.3, y + r * 0.3], fill=BRASS_D, outline=OUTL, width=3)
    d.arc([x - rx * 0.85, y - r * 0.85, x + rx * 0.85, y + r * 0.85], 200, 250, fill=BRASS_L, width=6)
def accordion(d, x0, x1, y, h=170, col=RED, s=1.0):
    """an accordion lying sideways: end boxes at x0 and x1, pleated bellows between."""
    bw = 70 * s; h = h * s; a, b = x0 + bw, x1 - bw
    if b > a:
        n = max(3, int((b - a) / (26 * s)))
        for k in range(n):
            xa = a + (b - a) * k / n; xb = a + (b - a) * (k + 1) / n
            d.rectangle([xa, y - h / 2, xb, y + h / 2], fill=(255, 255, 255) if k % 2 else (255, 215, 110))
            d.line([(xa, y - h / 2), (xa, y + h / 2)], fill=OUTL, width=2)
        d.line([(a, y - h / 2), (b, y - h / 2)], fill=OUTL, width=4); d.line([(a, y + h / 2), (b, y + h / 2)], fill=OUTL, width=4)
    for xx in (x0, x1 - bw):
        d.rounded_rectangle([xx, y - h / 2 - 16 * s, xx + bw, y + h / 2 + 16 * s], radius=int(12 * s), fill=col, outline=OUTL, width=5)
        for j in range(3): cx_, cy_ = xx + bw / 2, y - 50 * s + 50 * s * j; d.ellipse([cx_ - 10 * s, cy_ - 10 * s, cx_ + 10 * s, cy_ + 10 * s], fill=(255, 255, 255), outline=OUTL, width=2)
def tuba(d, x, y, s=1.0, rot=0.0, mirror=False):
    """a big shiny tuba (centre of the round body at x, y); returns the centre of the bell opening."""
    P = xf(x, y, s, rot, mirror); lw = max(3, int(6 * s))
    ring = ell(P, 20, 20, 88, 100, 36); ring = ring + ring[:2]
    d.line(ring, fill=OUTL, width=int(58 * s), joint="curve"); d.line(ring, fill=BRASS, width=int(44 * s), joint="curve")
    d.line(ell(P, 20, 20, 88, 100, 36)[24:31], fill=BRASS_L, width=int(10 * s))
    for j in range(3):
        poly(d, [P(78 + 24 * j, -110), P(96 + 24 * j, -110), P(96 + 24 * j, -20), P(78 + 24 * j, -20)], (235, 235, 245), max(2, int(4 * s)))
        poly(d, ell(P, 87 + 24 * j, -118, 14, 8, 12), (235, 235, 245), max(2, int(3 * s)))
    poly(d, [P(10, -70), P(70, -70), P(175, -265), P(-75, -265)], BRASS, lw)
    poly(d, ell(P, 50, -268, 128, 36), BRASS_D, lw); poly(d, ell(P, 50, -268, 100, 24), (130, 85, 20), max(2, int(3 * s)))
    d.line([P(-60, -20), P(-150, -80)], fill=OUTL, width=int(30 * s)); d.line([P(-60, -20), P(-150, -80)], fill=BRASS, width=int(18 * s))
    poly(d, ell(P, -160, -86, 18, 14, 14), BRASS_D, max(2, int(3 * s)))
    return P(50, -268)
def music_note(d, x, y, s=1.0, col=BLUE, double=False, rot=0.0):
    P = xf(x, y, s, rot)
    poly(d, ell(P, 0, 0, 24, 17, 16), col, max(2, int(4 * s)))
    d.line([P(20, -4), P(20, -92)], fill=OUTL, width=max(3, int(7 * s)))
    if double:
        poly(d, ell(P, 74, 10, 24, 17, 16), col, max(2, int(4 * s))); d.line([P(94, 6), P(94, -80)], fill=OUTL, width=max(3, int(7 * s)))
        d.polygon([P(18, -96), P(96, -84), P(96, -66), P(18, -78)], fill=OUTL)
    else: d.polygon([P(18, -94), P(56, -60), P(48, -50), P(18, -72)], fill=OUTL)
def piano(d, x, base, s=1.0, glow=-1, col=PINK):
    """a toy upright piano: keyboard shelf at base - 210s."""
    lw = max(3, int(6 * s))
    for sx in (-1, 1): d.rectangle([x + sx * 190 * s - 14 * s, base - 140 * s, x + sx * 190 * s + 14 * s, base], fill=WOOD2, outline=OUTL, width=4)
    d.rounded_rectangle([x - 230 * s, base - 380 * s, x + 230 * s, base - 130 * s], radius=int(30 * s), fill=col, outline=OUTL, width=lw)
    d.rounded_rectangle([x - 180 * s, base - 350 * s, x + 180 * s, base - 260 * s], radius=int(14 * s), fill=(255, 235, 245), outline=OUTL, width=4)
    for j in range(3): music_note(d, x - 110 * s + 110 * s * j, base - 285 * s, 0.4 * s, RC[j * 2])
    d.rectangle([x - 250 * s, base - 240 * s, x + 250 * s, base - 180 * s], fill=(255, 255, 255), outline=OUTL, width=lw)
    n = 12; kw = 500 * s / n
    for k in range(n):
        kx = x - 250 * s + kw * k
        if k == glow: d.rectangle([kx, base - 240 * s, kx + kw, base - 180 * s], fill=YEL)
        d.line([(kx, base - 240 * s), (kx, base - 180 * s)], fill=OUTL, width=2)
        if k % 7 not in (2, 6) and k < n - 1: d.rectangle([kx + kw * 0.65, base - 240 * s, kx + kw * 1.35, base - 210 * s], fill=OUTL)
def bells(d, x, y, sw=0.0, s=1.0):
    """a jingle-bell stick."""
    a = math.radians(20 * sw); P = xf(x, y, s, 20 * sw)
    d.line([P(0, 60), P(0, -60)], fill=WOOD2, width=int(14 * s))
    for j in range(3):
        cx_, cy_ = P(0, -50 + 40 * j); r = 22 * s
        d.ellipse([cx_ - r - 18 * s, cy_ - r, cx_ - 18 * s + r, cy_ + r], fill=GOLD, outline=OUTL, width=3)
        d.ellipse([cx_ + 18 * s - r, cy_ - r, cx_ + 18 * s + r, cy_ + r], fill=GOLD, outline=OUTL, width=3)
def sheet(d, x, y, s=1.0, rot=0.0, t=0.0):
    """the band's song sheet: a white page with a staff and notes, corners flapping."""
    P = xf(x, y, s, rot); fl = 14 * math.sin(t * 9)
    poly(d, [P(-150, -190), P(150, -190 + fl), P(150, 190), P(-150, 190 - fl)], (255, 255, 250), max(3, int(6 * s)))
    B.big_text(d, P(0, -150), "OUR SONG", max(14, int(40 * s)), RED, 1.0)
    for r in range(2):
        for k in range(5): d.line([P(-120, -90 + 140 * r + 18 * k), P(120, -90 + 140 * r + 18 * k)], fill=(150, 150, 170), width=max(1, int(3 * s)))
        for j in range(4): music_note(d, *P(-85 + 60 * j, -40 + 140 * r - 18 * (j % 3)), 0.42 * s, RC[(j + 2 * r) % 6], False, rot)
def music_stand(d, x, base):
    d.line([(x, base), (x, base - 420)], fill=OUTL, width=12); d.line([(x, base), (x, base - 420)], fill=(170, 170, 185), width=6)
    for sx in (-1, 1): d.line([(x, base - 20), (x + sx * 90, base)], fill=OUTL, width=8)
    d.rounded_rectangle([x - 160, base - 440, x + 160, base - 410], radius=10, fill=(170, 170, 185), outline=OUTL, width=4)
def couch(d, x0, x1, base):
    d.rounded_rectangle([x0, base - 330, x1, base - 140], radius=40, fill=COUCH, outline=OUTL, width=6)
    d.rounded_rectangle([x0 + 20, base - 170, x1 - 20, base - 60], radius=30, fill=COUCH, outline=OUTL, width=6)
    for k in range(3):
        cx0 = x0 + 40 + (x1 - x0 - 80) * k / 3; cx1 = x0 + 40 + (x1 - x0 - 80) * (k + 1) / 3
        d.rounded_rectangle([cx0 + 6, base - 200, cx1 - 6, base - 140], radius=24, fill=(165, 190, 245), outline=OUTL, width=4)
    for xx in (x0 - 20, x1 - 70): d.rounded_rectangle([xx, base - 250, xx + 90, base - 60], radius=30, fill=COUCH_D, outline=OUTL, width=6)
    for xx in (x0 + 30, x1 - 50): d.rectangle([xx, base - 60, xx + 20, base - 20], fill=WOOD2, outline=OUTL, width=3)
def blocks(d, x):
    cols = [RED, BLUE, YEL, GREEN, PURP, ORANGE]
    for j, (dx, lv) in enumerate([(-90, 0), (0, 0), (90, 0), (-45, 1), (45, 1), (0, 2)]):
        bx, by = x + dx, FL - 80 * lv
        d.rectangle([bx - 40, by - 80, bx + 40, by], fill=cols[j], outline=OUTL, width=5); B.big_text(d, (bx, by - 40), "ABCDEF"[j], 44, (255, 255, 255), 1.0)
def streamers(d, x):
    for sx in (-1, 1): d.rectangle([x + sx * 300 - 10, FL - 520, x + sx * 300 + 10, FL], fill=(255, 255, 255), outline=OUTL, width=4)
    d.line([(x - 300, FL - 500), (x, FL - 440), (x + 300, FL - 500)], fill=OUTL, width=4)
    for j in range(9):
        q = (j + 0.5) / 9; fx = x - 300 + 600 * q; fy = FL - 500 + 60 * (1 - abs(2 * q - 1))
        pts = [(fx - 14, fy), (fx + 14, fy)] + [(fx + 14 + 10 * math.sin(k * 1.3 + j), fy + 30 * k) for k in range(1, 6)][::-1]
        pts = [(fx - 14, fy), (fx + 14, fy), (fx + 14 + 10 * math.sin(j), fy + 150), (fx - 14 + 10 * math.sin(j), fy + 150)]
        d.polygon(pts, fill=RC[j % 6], outline=OUTL)
def bubbles_floor(d, x):
    d.ellipse([x - 260, FL - 30, x + 260, FL + 40], fill=(190, 225, 250), outline=OUTL, width=5)
    for j in range(9):
        bx, by, r = x - 220 + 55 * j, FL - 30 - 30 * (j % 3), 22 + 8 * (j % 2)
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(235, 248, 255), outline=(120, 170, 220), width=3)
def pillows(d, x):
    for (dx, dy, w, h, c) in ((-120, 0, 240, 110, (240, 120, 150)), (110, 0, 230, 110, (120, 170, 240)), (0, -100, 240, 110, (255, 200, 80)), (-40, -190, 180, 90, (140, 210, 140))):
        d.rounded_rectangle([x + dx - w / 2, FL + dy - h, x + dx + w / 2, FL + dy], radius=40, fill=c, outline=OUTL, width=5)
def stars_round(d, x, y, t, n=3, col=YEL):
    for j in range(n): B.star(d, x + 110 * math.cos(t * 5 + j * 2.1), y + 30 * math.sin(t * 5 + j * 2.1), 18, col)
def wobble_lines(d, x, y, t, k=1.0, h=200):
    for sx in (-1, 1):
        for j in range(2):
            xx = x + sx * (260 + 40 * j)
            pts = [(xx + sx * 14 * math.sin(t * 40 + i + j) * k, y - h / 2 + h * i / 8) for i in range(9)]
            d.line(pts, fill=(255, 255, 255), width=8); d.line(pts, fill=BRASS_D, width=3)

# ---------------- Papa gags ----------------
def acc_on(d, a, t):
    """SQUEEZE PAPA: the accordion wrapped round his tummy, pleats breathing in and out."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    top, bot = hy + 165 * sc_, f - 95 * sc_; w = 235 * sc_ * (1 + 0.05 * math.sin(t * 7))
    accordion(d, x - w - 70 * sc_, x + w + 70 * sc_, (top + bot) / 2, (bot - top) / sc_, RED, sc_)
def tuba_on(d, a, t):
    """TUBA PAPA: the tuba's tubes coiled round his tummy and the big bell round his face (he peeks out of it)."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    cy = hy + 320 * sc_
    pts = [(x + 205 * sc_ * math.cos(2 * math.pi * k / 36), cy + 95 * sc_ * math.sin(2 * math.pi * k / 36)) for k in range(38)]
    d.line(pts, fill=OUTL, width=int(52 * sc_), joint="curve"); d.line(pts, fill=BRASS, width=int(38 * sc_), joint="curve")
    for j in range(3): d.rounded_rectangle([x + 40 * sc_ + 30 * sc_ * j, cy - 150 * sc_, x + 60 * sc_ + 30 * sc_ * j, cy - 70 * sc_], radius=6, fill=(235, 235, 245), outline=OUTL, width=3)
    d.line([(x - 205 * sc_, cy), (x - 225 * sc_, hy + 150 * sc_)], fill=OUTL, width=int(44 * sc_)); d.line([(x - 205 * sc_, cy), (x - 225 * sc_, hy + 150 * sc_)], fill=BRASS, width=int(30 * sc_))
    cyh = hy - 5 * sc_; R0, R1, R2 = 186 * sc_, 226 * sc_, 262 * sc_
    d.ellipse([x - R2 - 5, cyh - R2 - 5, x + R2 + 5, cyh + R2 + 5], outline=OUTL, width=int(R2 - R1 + 12))
    d.ellipse([x - R2, cyh - R2, x + R2, cyh + R2], outline=BRASS_D, width=int(R2 - R1))
    d.ellipse([x - R1 - 4, cyh - R1 - 4, x + R1 + 4, cyh + R1 + 4], outline=OUTL, width=int(R1 - R0 + 10))
    d.ellipse([x - R1, cyh - R1, x + R1, cyh + R1], outline=BRASS, width=int(R1 - R0))
    d.arc([x - R1 + 8, cyh - R1 + 8, x + R1 - 8, cyh + R1 - 8], 200, 250, fill=BRASS_L, width=int(10 * sc_))
    q = (t * 0.8) % 1.0
    music_note(d, x + 260 * sc_ + 40 * q * sc_, cyh - R2 - 40 * sc_ - 160 * q * sc_, 0.7 * sc_, RC[int(t * 0.8) % 6])
NOTE_SPOTS = [(-190, 220, 0, -0.3), (150, 260, 1, 0.3), (-60, 360, 2, 0.1), (200, 420, 3, -0.2), (-210, 470, 4, 0.4), (60, 520, 5, -0.1),
              (-170, -120, 1, -0.5), (180, -140, 2, 0.4), (10, -230, 3, 0.0)]
def notes_on(d, a, t):
    """NOTE PAPA: music notes stuck all over his fur (and his head)."""
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (dx, dy, c, r) in enumerate(NOTE_SPOTS):
        music_note(d, x + dx * sc_, hy + dy * sc_, 0.75 * sc_, RC[c], j % 3 == 1, math.degrees(r) + 8 * math.sin(t * 4 + j))
def dizzy_on(d, a, t):
    x, s, f = a["x"], a["s"], a["feet"]; stars_round(d, x, B.head_y(s, f) - 220 * s / 0.74, t)

# ---------------- backgrounds ----------------
WIN = (380, 170, 760, 520)
COUCHX0, COUCHX1, COUCHB = 1440, 1880, 900
COUCHX = 1580
def make_room():
    img = Image.new("RGB", (W, H), (250, 236, 250)); d = ImageDraw.Draw(img); FT.wall(d, (250, 236, 250), (242, 226, 246))
    x0, y0, x1, y1 = WIN
    d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=(255, 255, 255), outline=OUTL, width=5)
    sky_ = B.gradient(x1 - x0, y1 - y0, (120, 195, 250), (215, 240, 255)).convert("RGB"); img.paste(sky_, (x0, y0)); d = ImageDraw.Draw(img)
    K.cloud(d, x0 + 120, y0 + 90, 0.45); d.ellipse([x1 - 120, y0 + 30, x1 - 30, y0 + 120], fill=(255, 220, 90), outline=(255, 190, 60), width=5)
    d.rectangle([x0, y1 - 110, x1, y1], fill=(120, 195, 100))
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=10); d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=10)
    d.rectangle([x0 - 40, y1 + 10, x1 + 40, y1 + 34], fill=(255, 255, 255), outline=OUTL, width=4)
    for sx, xx in ((-1, x0 - 30), (1, x1 + 30)):
        d.polygon([(xx - 50, y0 - 50), (xx + 50, y0 - 50), (xx + 30 * sx + 25, y1 + 70), (xx - 35 + 30 * sx, y1 + 70)], fill=(120, 200, 190), outline=OUTL)
    d.rectangle([x0 - 110, y0 - 60, x1 + 110, y0 - 40], fill=WOOD2, outline=OUTL, width=3)
    d.line([(900, 80), (1400, 135), (1900, 80)], fill=OUTL, width=3)
    for k in range(8):
        q = k / 7; nx_ = 940 + 920 * q; ny_ = 80 + 55 * (1 - abs(2 * q - 1)) + 70
        music_note(d, nx_, ny_, 0.55, RC[k % 6], k % 3 == 1, 8 * math.sin(k))
    d.rectangle([1000, 260, 1180, 420], fill=(255, 250, 235), outline=WOOD2, width=12); B.star(d, 1090, 340, 50, YEL)
    d.rectangle([1260, 250, 1420, 420], fill=(255, 250, 235), outline=WOOD2, width=12); music_note(d, 1325, 370, 0.8, RED, True)
    d.rectangle([130, 240, 290, 400], fill=(255, 250, 235), outline=WOOD2, width=12); heart(d, 210, 320, 44, PINK)
    FT.floor(d, 830, (205, 155, 110))
    d.ellipse([520, 915, 1560, 1065], fill=(190, 140, 230), outline=OUTL, width=5); d.ellipse([600, 935, 1480, 1045], fill=(225, 190, 250))
    couch(d, COUCHX0, COUCHX1, COUCHB)
    return img
ROOM = make_room()
def strip_bg(scroll): return FT.strip_bg(scroll)

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def boom(mix, st, amp=0.45): S.drum(mix, st, amp)
def crash(mix, st, amp=0.25):
    mix.snare(st, amp)
    for k in range(10): mix.hat(st + 0.015 * k, amp * 0.7 * (1 - k / 10))
    mix.tone(st, 2900, 1.2, amp * 0.12, "bell"); mix.tone(st, 4150, 1.0, amp * 0.08, "bell")
def toot(mix, st, dur=0.5, amp=0.12, f=110.0):
    mix.tone(st, f, dur, amp, "flute"); mix.tone(st, f * 2, dur, amp * 0.45, "flute"); mix.tone(st, f / 2, dur, amp * 0.7, "pad")
def honk(mix, st, dur=0.4, amp=0.08, f=392.0):
    mix.tone(st, f, dur, amp, "flute"); mix.tone(st, f * 1.007, dur, amp, "flute"); mix.tone(st, f * 1.5, dur, amp * 0.5, "flute")
def plink(mix, st, n="C6", amp=0.1): mix.tone(st, NOTE[n], 0.35, amp, "toy")
def ding(mix, st, n="E6", amp=0.08): mix.tone(st, NOTE[n], 0.7, amp, "bell"); mix.sleigh(st, amp * 0.6)
def knock(mix, st, amp=0.25):
    for k in range(2): mix.tone(st + 0.22 * k, 170, 0.1, amp * 0.5, "wood"); mix.thud(st + 0.22 * k, amp * 0.5)
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 116); chimes(mix, T + 0.3); boom(mix, T + 1.0, 0.3); boom(mix, T + 1.5, 0.3)
    toot(mix, T + 4.4, 0.4, 0.08, 131); ding(mix, T + 5.4); mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
    for k in range(3): boom(mix, T + 7.2 + 0.45 * k, 0.3)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    boom(mix, T + 1.6, 0.3); ding(mix, T + 4.4, "G6"); toot(mix, T + 6.0, 0.5, 0.1, 131)
    for k, n in enumerate(("C6", "E6", "G6")): mix.tone(T + 8.4 + 0.2 * k, NOTE[n], 0.3, 0.1, "glock")
    chimes(mix, T + 10.0, 0.12)
KNOCK_A, IN_A, ON_A, OPEN_A, DOWN_A = 0.2, 1.6, 3.4, 5.6, 7.2
DRUM_A = (3.4, 4.0, 4.6)
@a
def A_arrive(mix, T):
    ST.bed(mix, T, T + IN_A, "calm", 0.3, 100); knock(mix, T + KNOCK_A, 0.3); knock(mix, T + KNOCK_A + 0.8, 0.3)
    ST.bed(mix, T + IN_A, T + OPEN_A, "sneaky", 0.3, 104); rumble(mix, T + IN_A, ON_A - IN_A, 0.12); giggle(mix, T + IN_A + 0.4, 0.08, 2)
    for k, st in enumerate(DRUM_A): boom(mix, T + st, 0.45); mix.boing(T + st + 0.05, 0.2)
    pboing(mix, T + OPEN_A - 0.2, 0.3); roll(mix, T + OPEN_A, 0.14)
    ST.bed(mix, T + OPEN_A, T + 15, "happy", 0.34, 116); chimes(mix, T + 10.4, 0.12); mix.add(T + 11.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["pom"] * 2 + ["all"] * 2, chords=CH)
    b = 60 / BPM1
    for L in L1:
        if L["li"] in (0, 7):
            for k in range(3): boom(mix, L["t0"] + k * 0.5 * b, 0.25)
        if L["li"] == 1:
            for k in range(3): toot(mix, L["t0"] + k * 0.5 * b, 0.2, 0.06, 131)
        if L["li"] == 2:
            for k in range(3): ding(mix, L["t0"] + k * 0.5 * b, "E6", 0.05)
        if L["li"] == 3: rumble(mix, L["t0"], 1.6, 0.08)
        if L["li"] == 4:
            for k in range(3): mix.clap(L["t0"] + 2 * k * 0.5 * b, 0.2)
COUNT_C = [1.6, 2.8, 4.0, 5.2, 6.4]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); boom(mix, T + st, 0.4); mix.boing(T + st + 0.04, 0.12)
    mix.thud(T + 7.6, 0.2); chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
SWING1, CLANG1, FROG1 = 1.0, 2.4, 12.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + CLANG1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + SWING1, S.whoosh(0.4, 0.2, True, seed=7)); crash(mix, T + CLANG1, 0.4); mix.gong(T + CLANG1, 0.2)
    mix.add(T + CLANG1 + 0.3, whoa(3), 0.8, mouth="papa")
    for k in range(int((10.0 - CLANG1) / 0.12)): mix.tone(T + CLANG1 + 0.3 + 0.12 * k, 600 + 80 * (k % 2), 0.08, 0.02 * (1 - k * 0.12 / 8), "toy")
    ST.bed(mix, T + 3.0, T + 20, "happy", 0.3, 112)
    mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(T + FROG1 + 0.8, 0.3)
    for k in range(int(3.0 / 0.15)): mix.tone(T + FROG1 + 0.9 + 0.15 * k, 900 + 120 * (k % 2), 0.08, 0.02, "toy")
    mix.add(T + 16.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 18.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
PULL2, SNAP2 = 1.4, 4.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + PULL2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(2): honk(mix, T + 0.3 + 0.55 * k, 0.4, 0.07, [392, 330][k])
    for k in range(6): honk(mix, T + PULL2 + 0.5 * k, 0.5, 0.06, 262 + 40 * k)
    mix.add(T + PULL2, S.whistle_slide(400, 900, SNAP2 - PULL2, 0.05))
    mix.add(T + SNAP2, S.whoosh(0.3, 0.3, False, seed=13)); mix.thud(T + SNAP2 + 0.3, 0.4); honk(mix, T + SNAP2 + 0.3, 0.6, 0.12, 196)
    roll(mix, T + SNAP2 + 0.2, 0.12); mix.add(T + SNAP2 + 0.5, whoa(4), 0.7, mouth="papa")
    ST.bed(mix, T + SNAP2 + 0.8, T + 21, "happy", 0.3, 112)
    for k in range(int((19.0 - SNAP2 - 1.4) / 0.62)): honk(mix, T + SNAP2 + 1.4 + 0.62 * k, 0.25, 0.06, [330, 262][k % 2])
    giggle(mix, T + 9.0, 0.1, 3); mix.add(T + 15.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): boom(mix, T + 1.6 + 0.9 * k, 0.4)
    for k in range(3): toot(mix, T + 5.6 + 0.8 * k, 0.4, 0.1, [131, 165, 196][k])
    rumble(mix, T + 9.6, 3.0, 0.1)
    for k in range(10): mix.snare(T + 9.6 + 0.08 * k, 0.08)
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
DRUMS = [700, 980, 1260]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); boom(mix, T + 2.0, 0.3)
    roll(mix, T + 3.6, 0.12); rumble(mix, T + 4.0, 3.0, 0.08)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.1)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); boom(mix, T + 11.8, 0.25); chimes(mix, T + 12.0, 0.12); giggle(mix, T + 14.4, 0.1, 3)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + BLAST3, "calm", 0.3, 100); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + GO3 + 0.1, S.whistle_slide(300, 700, 1.0, 0.05)); toot(mix, T + 1.5, 0.25, 0.05, 220)
    toot(mix, T + BLAST3, 1.8, 0.3, 65); toot(mix, T + BLAST3, 1.8, 0.2, 98); mix.thud(T + BLAST3, 0.5); S.hit(mix, T + BLAST3, 0.4)
    mix.add(T + BLAST3 + 0.2, whoa(6), 0.8, mouth="papa"); mix.add(T + BLAST3, S.whistle_slide(500, 1700, 1.0, 0.1))
    mix.add(T + LAND3 - 0.5, S.whistle_slide(1600, 500, 0.5, 0.1)); mix.thud(T + LAND3, 0.4); S.hit(mix, T + LAND3, 0.5)
    mix.boing(T + LAND3 + 0.1, 0.4); mix.boing(T + LAND3 + 0.5, 0.25); toot(mix, T + LAND3 + 0.3, 0.5, 0.15, 98)
    mix.chime(T + SIT3, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    ST.bed(mix, T + SIT3, T + 22, "happy", 0.3, 112); mix.add(T + 7.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(5): toot(mix, T + 8.0 + 2.2 * k, 0.35, 0.08, [98, 110][k % 2])
    giggle(mix, T + 18.6, 0.1, 3); chimes(mix, T + 19.2, 0.12)
    for k in range(4): mix.clap(T + 19.8 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
GO4, CRASH4 = 1.6, 5.4
PNOTES = ["C6", "D6", "E6", "G6", "A6", "C6", "E6", "D6"]
def plink_times():
    ts = [0.3, 0.8, 1.3]; st = GO4
    while st < CRASH4: ts.append(st); st += max(0.07, 0.38 - 0.08 * (st - GO4))
    return ts
PLINKS = plink_times()
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + CRASH4, "happy", 0.28, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    for k, st in enumerate(PLINKS): plink(mix, T + st, PNOTES[k % 8], 0.07)
    mix.riser(T + 3.6, CRASH4 - 3.6, 0.1)
    S.hit(mix, T + CRASH4, 0.5)
    for k in range(9): mix.pop(T + CRASH4 + 0.06 * k, 0.25); plink(mix, T + CRASH4 + 0.06 * k, PNOTES[k % 8], 0.05)
    mix.add(T + CRASH4 + 0.4, whoa(5), 0.8, mouth="papa")
    ST.bed(mix, T + CRASH4 + 0.8, T + 19, "happy", 0.3, 112)
    mix.add(T + 8.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): plink(mix, T + 9.6 + 0.3 * k, ["C6", "C6", "G6", "G6", "A6", "G6"][k], 0.08)
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "A4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("Play SOFT", 1.0, 3.0), ("Take TURNS", 3.6, 5.0), ("LISTEN", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    LK.steps_audio(mix, T, STEPS); giggle(mix, T + 1.2, 0.08, 3)
    for k in range(3): boom(mix, T + 1.4 + 0.5 * k, 0.12)
    ding(mix, T + 3.8, "E6", 0.05); toot(mix, T + 4.3, 0.3, 0.05, 131); roll(mix, T + 18.4, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["pom"] * 2 + ["all"] * 6, chords=CH)
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.15); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, BLOW_U, AWAY_U = 2.0, 4.6, 8.0
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + BLOW_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5)
    for k in range(4): mix.tone(T + HOPIN_U + 0.9 + 0.3 * k, NOTE[["C6", "E6", "G6", "E6"][k]], 0.25, 0.06, "glock")
    mix.add(T + BLOW_U, S.whoosh(1.6, 0.3, True, seed=21)); mix.add(T + BLOW_U + 0.6, S.whistle_slide(500, 1300, 1.0, 0.08))
    ST.bed(mix, T + BLOW_U, T + AWAY_U, "sneaky", 0.3, 104)
    ST.bed(mix, T + AWAY_U, T + 16, "chase", 0.34); giggle(mix, T + 13.4, 0.12, 3)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1640; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.splash(1.0, 0.3, seed=5)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    for k in range(5): mix.pop(T + tu + 0.1 * k, 0.15)
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su + 0.1, S.whoosh(0.5, 0.15, False, seed=17)); mix.poof(T + su + 0.05, 0.4)
    roll(mix, T + 40.4, 0.18); rumble(mix, T + 41.6, 5.0, 0.1); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
BOOM_U, CATCH_U, LANDP_U, HEAD_U = 3.0, 4.0, 4.8, 9.0
DRX = 760; CX_, CY_ = 1150, 520
@a
def A_land(mix, T):
    ST.bed(mix, T, T + BOOM_U, "chase", 0.3); rumble(mix, T, BOOM_U - 0.6, 0.12)
    boom(mix, T + BOOM_U, 0.55); pboing(mix, T + BOOM_U + 0.05, 0.4); mix.add(T + BOOM_U, S.whistle_slide(600, 1600, 1.0, 0.1))
    mix.chime(T + CATCH_U, (1318.5, 1568.0, 2093.0), 0.1); mix.thud(T + LANDP_U, 0.3)
    ST.bed(mix, T + LANDP_U, T + HEAD_U, "calm", 0.3, 100)
    for k in range(6): mix.tone(T + CATCH_U + 0.6 + 0.7 * k, NOTE[["C6", "B5", "A5", "G5", "F5", "E5"][k]], 0.25, 0.06, "glock")
    mix.boing(T + HEAD_U, 0.4); chimes(mix, T + HEAD_U + 0.2, 0.14)
    ST.bed(mix, T + HEAD_U, T + 18, "happy", 0.3, 116); mix.add(T + HEAD_U + 1.0, B.word_yay(), 1.0, mouth="kid")
TURNS = [(0.6, "kid"), (2.8, "papa"), (5.0, "pom"), (7.6, "frog")]
ALL_F, WIN_F = 10.0, 14.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + ALL_F, "calm", 0.26, 108)
    for k in range(4): ding(mix, T + 0.8 + 0.4 * k, ["C6", "E6", "G6", "C7" if "C7" in NOTE else "E6"][k], 0.07)
    for k in range(4): boom(mix, T + 3.0 + 0.45 * k, 0.3)
    for k in range(20): mix.snare(T + 5.2 + 0.08 * k, 0.07)
    boom(mix, T + 6.9, 0.4)
    for k in range(5): plink(mix, T + 7.8 + 0.3 * k, ["C6", "D6", "E6", "G6", "C6"][k], 0.08)
    ST.bed(mix, T + ALL_F, T + 22, "party", 0.36, 124)
    b = 60 / 124
    for k in range(int(12 / b)):
        st = T + ALL_F + k * b
        if k % 2 == 0: boom(mix, st, 0.25)
        else: ding(mix, st, "G6", 0.03)
    mix.chime(T + WIN_F, (1046.5, 1318.5, 1568.0, 2093.0), 0.12); crash(mix, T + WIN_F, 0.2)
    mix.add(T + 16.8, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + 18.0 + 0.3 * k, 0.2) for k in range(6)]
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(4): rumble(mix, T + 1.0 + 3.0 * k, 1.0, 0.06); boom(mix, T + 2.6 + 3.0 * k, 0.3)
    roll(mix, T + 2.0, 0.12); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"], chords=CH)
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def pm_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("pom", "pom", x, feet, s, **k)
def pm_ball(sc, x, base, ang, s=NS, **kw):
    """Pom rolling as a ball resting on base (ang in degrees, + = rolling left)."""
    k = dict(z=5, roll=1.0, laugh=True, noshadow=False); k.update(kw)
    return sc.actor("pom", "pom", x, base, s, rot=ang, cy=S.pom_ball_cy(base, s), **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, pom=True):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if pom: pm_at(sc, NX, FL, z=3, arm=30 + 8 * br)
def floating_notes(sc, x, y, t, n=4, spread=200):
    sc.over.append(lambda img, d: [music_note(d, x + spread * math.sin(t * 1.3 + j * 1.7), y - ((t * 120 + 90 * j) % 300), 0.55, RC[j % 6], j % 2 == 1, 10 * math.sin(t * 3 + j)) for j in range(n)])
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.acc = False; sc.tuba = False; sc.notes = False; sc.pillows = False; sc.dizzy = False
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    return ROOM.copy()
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("rot", 0.0)) > 0.5 or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.acc: acc_on(d, a, t)
    if sc.tuba: tuba_on(d, a, t)
    if sc.notes: notes_on(d, a, t)
    if sc.pillows: FT.pillow_papa(d, a, t)
    if sc.dizzy: dizzy_on(d, a, t)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.tuba or sc.notes or sc.pillows): hy -= 120
    if who == "pom" and a.get("roll", 0) > 0.5: hy = min(hy, a["feet"] - 330)
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    hit = max(0.0, 1 - (u - 1.0) / 0.3) if 1.0 < u < 1.3 else (max(0.0, 1 - (u - 1.5) / 0.3) if 1.5 < u < 1.8 else 0.0)
    sc.under.append(lambda img, d: big_drum(d, 1220, FL + 10, 0.85, hit))
    sc.under.append(lambda img, d: piano(d, 1660, FL + 10, 0.8))
    sc.over.append(lambda img, d: bells(d, Kd["x"] + 110, B.head_y(KS, Kd["feet"]) + 140, math.sin(t * 9) if u > 5.0 else 0.0, 0.8))
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("BAND DAY!", 1000, 300, 110, PURP, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True, look=(40, -10))
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    if u > 7.0: sc.word("BOOM! BOOM!", 1220, 420, 100, RED, u - 7.0)
    if u > 5.0: floating_notes(sc, 1220, 700, t, 3, 160)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Music Band!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: big_drum(d, cx, cy + 50, 0.42)
    elif k == 1: bells(d, cx - 25, cy, 0.0, 0.85); bells(d, cx + 35, cy + 10, 0.6, 0.85)
    elif k == 2: tuba(d, cx - 5, cy + 30, 0.33)
    elif k == 3: music_note(d, cx - 30, cy + 30, 0.9, BLUE, True)
    else: B.star(d, cx, cy, 55, YEL); music_note(d, cx + 30, cy + 20, 0.5, RED)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["DRUM", "BELLS", "HORN", "SING", "BAND SHOW!"], plan_icon, PURP))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= BAND SHOW!", 80, PURP, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

ADRX, ADS = 1300, 0.9
ADTOP = FL + 10 - 200 * ADS
@v
def V_arrive(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=330, look=(40, 0)); P.update(x=800, look=(40, 10), mirror=False); sc.A["frog"].update(x=470)
    hit = 0.0
    for st in DRUM_A:
        if st <= u < st + 0.35: hit = 1 - (u - st) / 0.35
    sc.under.append(lambda img, d: big_drum(d, ADRX, FL + 10, ADS, hit))
    if u < IN_A:
        if KNOCK_A < u < KNOCK_A + 1.4: sc.word("KNOCK, KNOCK!", 1500, 360, 90, ORANGE, u - KNOCK_A)
        Kd.update(look=(60, -10)); P.update(look=(60, 0))
    elif u < OPEN_A:
        if u < ON_A - 0.5:
            q = (u - IN_A) / (ON_A - 0.5 - IN_A); bx = 2150 - (2150 - ADRX - 260) * q; pm_ball(sc, bx, FL, (u - IN_A) * 420)
        elif u < ON_A:
            q = (u - ON_A + 0.5) / 0.5; bx, by = arc((ADRX + 260, FL), (ADRX, ADTOP + 15), q, 200); pm_ball(sc, bx, by, (u - IN_A) * 420)
        else:
            k = min(2, int((u - ON_A) / 0.6)); q = ((u - ON_A) % 0.6) / 0.6
            pm_ball(sc, ADRX, ADTOP + 15 - 220 * math.sin(math.pi * q), (u - IN_A) * 300)
            sc.word(["BOOM!", "BOOM!", "BOOM!"][k], 1300 + 150 * (k - 1), 300, 110, [RED, ORANGE, PURP][k], (u - ON_A) % 0.6)
        P.update(arm=170, arm_l=-170, mouth=0.9, brows=1); Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1)
        if u > IN_A + 0.6 and u < ON_A: sc.word("WHAT'S THAT?!", 900, 260, 100, PMC, u - IN_A - 0.6)
    else:
        q = u - OPEN_A
        if q < DOWN_A - OPEN_A:
            pm_at(sc, ADRX, ADTOP + 15 - 40 * abs(math.sin(min(q, 1.0) * 6)) * max(0, 1 - q), z=6, mirror=True, laugh=True, arm=170, arm_l=-170, look=(-30, 0))
        else:
            r = clamp((u - DOWN_A) / 0.6); px_, pf_ = arc((ADRX, ADTOP + 15), (1560, FL), r, 160)
            pm_at(sc, px_, pf_, z=6, mirror=True, laugh=q < 9.0, arm=170 if r < 1 or u > 12.6 else 95, arm_l=-170 if r < 1 or u > 12.6 else -30, look=(-30, 0))
        if q < 2.4: sc.word("POM IS BACK!", 1000, 260, 110, PMC, q)
        P.update(laugh=q > 1.0, arm=150 if u > 12.8 else 95, arm_l=-150 if u > 12.8 else -40)
        if q > 0.6: Kd.update(laugh=True, arm=150, arm_l=-150, feet=hop(u, 6, 30) if 10.6 < u < 12.6 else FL)
        if u > 11.6: sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    beat_hit = 1 - ((ph % 1.0) / 0.4) if (ph % 1.0) < 0.4 else 0.0
    sc.under.append(lambda img, d: big_drum(d, 1680, FL + 10, 0.8, beat_hit if li in (0, 7) else 0.0))
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Kd = sc.A["kid"]
    sc.over.append(lambda img, d: bells(d, Kd["x"] + 120, B.head_y(KS, Kd["feet"]) + 60, math.sin(ph * math.pi), 0.8))
    Pm = sc.A["pom"]; Pm.update(x=1080 + 30 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (3, 4):
        q = ((t - L1[3]["t0"]) / (8 * b * 2)) % 1.0; bx = 1250 + 200 * math.sin(q * 2 * math.pi)
        del sc.A["pom"]; pm_ball(sc, bx, FL, -260 * math.sin(q * 2 * math.pi) / (2 * math.pi * NS * S.PM_BALL_R / 360) * 0.6)
    if li in (6, 7):
        for nm in ("kid", "papa"): sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi)) * 60, arm=170, arm_l=-170)
    floating_notes(sc, 960, 620, t, 5, 700)

DRUM_X = [560, 760, 960, 1160, 1360]
DTOP = FL + 10 - 200 * 0.45
def count_ball(u):
    """Pom bouncing from drum to drum: returns (x, base)."""
    pts = [(380, FL)] + [(x, DTOP + 10) for x in DRUM_X] + [(1540, FL)]
    ts = [1.0] + COUNT_C + [7.6]
    if u <= ts[0]: return pts[0]
    for i in range(len(ts) - 1):
        if ts[i] <= u < ts[i + 1]:
            q = (u - ts[i]) / (ts[i + 1] - ts[i]); x, y = arc(pts[i], pts[i + 1], q, 200 if i else 260); return x, y
    return pts[-1]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc, pom=False)
    sc.A["kid"].update(look=(30, -10), x=130); sc.A["papa"].update(look=(30, -10), x=1790, mirror=True); sc.A["frog"].update(x=255)
    n = sum(1 for st in COUNT_C if u >= st)
    def drums_(img, d):
        for k, x in enumerate(DRUM_X):
            h_ = max(0.0, 1 - (u - COUNT_C[k]) / 0.35) if u >= COUNT_C[k] else 0.0
            big_drum(d, x, FL + 10, 0.45, h_, RC[k])
    sc.under.append(drums_)
    if u < 1.0: pm_at(sc, 380, FL, mirror=False, arm=150, arm_l=-150, laugh=True)
    elif u < 7.6:
        bx, by = count_ball(u); pm_ball(sc, bx, by, -(u - 1.0) * 300)
    else:
        q = u - 7.6; pm_at(sc, 1540, FL - 40 * abs(math.sin(q * 5)) * max(0, 1 - q), mirror=True, laugh=True, arm=170, arm_l=-170)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.2: sc.word(str(k + 1), DRUM_X[k], 340, 120, RC[k], u - st)
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: big_drum(d, x, cy + 30, 0.18, 0.0, RED)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 300), "5 BOOMS!", 110, RED, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)

# ---------------- TRY 1: the cymbals clang on Papa's own head = WOBBLY PAPA ----------------
CX1 = 960
def wob_amp(r): return 1.0 if r < 7.0 else max(0.25, 1 - (r - 7.0) / 4.0)
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=240); F.update(x=370); Pm.update(x=1680, mirror=True)
    badge_ui(sc, 1, "THE CYMBALS!", GOLD, None if u < 18.0 else False)
    hy = B.head_y(PS, FL)
    if u < CLANG1:
        if u < SWING1: gap = 330
        else: gap = 330 - (330 - 175) * ease(clamp((u - SWING1) / (CLANG1 - SWING1)) ** 2)
        P.update(x=CX1, mirror=False, arm=100, arm_l=-100, laugh=u < SWING1, look=(0, -10), mouth=0.6 if u > SWING1 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.over.append(lambda img, d: [cymbal(d, CX1 - gap, hy + 40, 105), cymbal(d, CX1 + gap, hy + 40, 105)])
        if u > SWING1: sc.word("READY...", 1450, 380, 90, GOLD, u - SWING1)
    else:
        r = u - CLANG1; k = wob_amp(r); jx = 16 * math.sin(u * 45) * k; x_ = CX1 + jx
        if r > 9.0: x_ += 260 * math.sin((r - 9.0) * 0.8)
        P.update(x=x_, mirror=False, tilt=7 * math.sin(u * 33) * k, arm=150 + 20 * math.sin(u * 30) * k, arm_l=-150 - 20 * math.sin(u * 30) * k,
                 mouth=0.9 if r < 2.0 else None, brows=1 if r < 2.0 else 0, laugh=r > 9.0, blink=r < 0.4)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.over.append(lambda img, d: [cymbal(d, x_ - 175, hy + 40, 105), cymbal(d, x_ + 175, hy + 40, 105)])
        sc.over.append(lambda img, d: wobble_lines(d, x_, hy + 120, t, k, 260))
        if r < 0.5: sc.shake = 7
        if r < 1.6: sc.word("CLANG!", 1450, 330, 140, GOLD, r)
        if r < 1.2: sc.over.append(lambda img, d: stars_round(d, x_, hy - 220, t, 4))
        if 1.6 < r < 5.6 and not sc.hook: sc.word("WOBBLY PAPA!", 960, 250, 120, ORANGE, r - 1.6)
        if r > 1.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.0: Pm.update(laugh=True, arm=170, arm_l=-170)
        if u > FROG1:
            q = u - FROG1; top = B.head_y(PS, FL) - 170
            fx, fy = arc((370, FL + 5), (x_, top), clamp(q / 0.8), 300)
            fj = 10 * math.sin(u * 50) if q > 0.8 else 0
            F.update(x=(fx if q < 0.8 else x_) + fj, feet=fy if q < 0.8 else top, z=9, noshadow=True, laugh=q > 0.8, arm=150, arm_l=-150, tilt=8 * math.sin(u * 40) if q > 0.8 else 0)
            if 1.0 < q < 3.0: sc.word("WOBBLE-OBBLE!", 1450, 230, 90, GREEN, q - 1.0)

# ---------------- TRY 2: the accordion stretches and snaps back round Papa = SQUEEZE PAPA ----------------
AX2 = 800
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330)
    badge_ui(sc, 2, "THE ACCORDION!", RED, None if u < 19.0 else False)
    hy = B.head_y(PS, FL); ay = hy + 160
    if u < PULL2:
        sq = 70 * math.sin(u * 5)
        P.update(x=AX2, mirror=False, arm=95, arm_l=-95, laugh=True)
        sc.over.append(lambda img, d: accordion(d, AX2 - 250 - sq, AX2 + 250 + sq, ay, 170))
        Pm.update(x=1500, mirror=True)
        if u > 0.3: sc.word("SQUEEZE...", 1450, 380, 90, RED, u - 0.3)
    elif u < SNAP2:
        q = ease(clamp((u - PULL2) / (SNAP2 - 0.4 - PULL2))); px_ = AX2 - 260 * q; rx = AX2 + 250 + 680 * q
        P.update(x=px_, mirror=False, arm=95, arm_l=-95, tilt=-10 * q, mouth=0.8, brows=1)
        Pm.update(x=rx + 70, mirror=True, arm=95, arm_l=-95, tilt=10 * q, laugh=True, run=1.0 if q < 1 else 0.0)
        sc.over.append(lambda img, d: accordion(d, px_ - 250, rx, ay, 170))
        sc.word("STRETCH!", 1100, 300, 120, ORANGE, u - PULL2)
        Kd.update(arm=150, arm_l=-150, look=(40, -10))
    else:
        r = u - SNAP2
        if r < 0.3:
            q = r / 0.3; lx = AX2 - 510; rx = (AX2 + 930) - (AX2 + 930 - (AX2 - 260 + 320)) * q
            P.update(x=AX2 - 260, mirror=False, arm=95, arm_l=-95, mouth=0.9, brows=1)
            sc.over.append(lambda img, d: accordion(d, lx, rx, ay, 170))
        else:
            sc.acc = True; x_ = AX2 - 260 + 260 * ease(clamp((r - 0.3) / 0.6))
            if r > 1.4: x_ = AX2 + 220 * math.sin((r - 1.4) * 0.55)
            stp = abs(math.sin((r - 0.3) * math.pi / 0.62))
            P.update(x=x_, feet=FL - 60 * math.sin(math.pi * clamp((r - 0.3) / 0.6)) if r < 0.9 else FL - 10 * stp, mirror=math.cos((r - 1.4) * 0.55) < 0 if r > 1.4 else False,
                     arm=150 + 15 * stp, arm_l=-150 - 15 * stp, mouth=0.9 if r < 2.0 else None, laugh=r > 5.0, brows=1 if r < 2.0 else 0)
            if P.get("mouth") is None: P.pop("mouth", None)
            if r > 1.4 and ((r - 1.4) % 0.62) < 0.25: sc.word("HONK!", x_ + 260, 500, 80, RED, ((r - 1.4) % 0.62))
            if 0.6 < r < 4.6 and not sc.hook: sc.word("SQUEEZE PAPA!", 960, 250, 120, RED, r - 0.6)
        if r < 2.0:
            q = clamp(r / 1.6); pm_ball(sc, 1580 + 200 * q, FL, -q * 500) if q < 1 else None
        if r >= 1.6 or r < 0: Pm.update(x=1780, mirror=True, laugh=True, arm=170, arm_l=-170)
        else: del sc.A["pom"]
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 12.8:
            q = r - 12.8; F.update(feet=FL + 5 - abs(math.sin(q * 4)) * 70, laugh=True, arm=150, arm_l=-150)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    hit = 0.0
    for k in range(3):
        st = 1.6 + 0.9 * k
        if st <= u < st + 0.35: hit = 1 - (u - st) / 0.35
    sc.under.append(lambda img, d: big_drum(d, 1680, FL + 10, 0.8, hit))
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "BOOM! BOOM!", 160, RED, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "TOOT! TOOT!", 160, GOLD, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "ROLL!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PMC, y=300))
    for nm in ("kid", "papa", "pom"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: sw = math.sin(u * 8); a_.update(arm=95 + 30 * sw, arm_l=-95 - 30 * sw, mouth=0.8)
        if 5.4 < u < 8.4: a_.update(arm=60, arm_l=-60, tilt=-10, feet=FL - 20 * abs(math.sin(u * 8)), mouth=0.9)
        if 9.4 < u < 13.4 and nm != "pom": a_.update(arm=170, arm_l=-170, tilt=20 * math.sin(u * 4), laugh=True)
    if 5.4 < u < 8.4: floating_notes(sc, 760, 560, t, 4, 400)
    if 9.4 < u < 13.4:
        del sc.A["pom"]; pm_ball(sc, 1170 + 120 * math.sin((u - 9.4) * 2), FL, -120 * math.sin((u - 9.4) * 2) / (math.pi * NS * S.PM_BALL_R / 90))

def drums_x(u):
    if 4.0 < u < 7.0:
        q = u - 4.0; return [x + 130 * math.sin(q * 3.3 + i * 2.1) for i, x in enumerate(DRUMS)]
    return list(DRUMS)
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Pm = sc.A["pom"]
    sc.A["papa"].update(x=390, look=(40, -20)); Pm.update(x=1650, look=(-30, 10), mirror=True); sc.A["kid"].update(x=150, look=(40, -20)); sc.A["frog"].update(x=270)
    wig = 10.4 < u < 11.0; dx_ = drums_x(u)
    def drs(img, d):
        for i, x in enumerate(dx_):
            wg = 10 * math.sin(t * 25) if (wig and i == 2) else 0.0
            big_drum(d, x + wg, FL + 10, 0.75, 1.0 if (i == 1 and 11.6 < u < 12.0) else 0.0, RED)
    sc.over.append(drs)
    top = FL + 10 - 150
    if 3.6 < u < 7.0:
        del sc.A["pom"]; q = u - 3.6; pm_ball(sc, 1650 - 1000 * (0.5 - 0.5 * math.cos(q * 1.85)), FL, q * 380, z=8)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (DRUMS[1], top - 20), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=dx_[1], feet=top - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)) - 10, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("PEEKABOO!", DRUMS[1], 380, 110, GREEN, u - 11.6)
    if 4.0 < u < 7.0: sc.word("MIX, MIX!", 960, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (900, 140), "Which drum is Froggy in?", 84, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, DRUMS[i], 600, 90, [RED, ORANGE, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", DRUMS[2], 560, 90, PINK, u - 10.4)
    if u > 13.6 and "pom" in sc.A: sc.A["pom"].update(laugh=True)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the big TUBA: BWAAAMP -> onto the couch = TUBA PAPA (hook) ----------------
TX3 = 640
SEATF = COUCHB - 170
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); Pm.update(x=1100, mirror=True)
    badge_ui(sc, 3, "THE TUBA!", GOLD, None if u < 20.0 else False)
    hy = B.head_y(PS, FL)
    if u < BLAST3:
        br = clamp((u - GO3) / (BLAST3 - GO3)) if u > GO3 else 0.0
        P.update(x=TX3, mirror=False, arm=60, arm_l=-60, tilt=-6 * br, brows=1 if br > 0.3 else 0, look=(10, -10), mouth=0.3 if u > GO3 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.mid.append(lambda img, d: tuba(d, TX3 + 120, hy + 160, 0.9))
        if GO3 < u < 1.4: sc.word("DEEP BREATH...", 1300, 300, 90, BLUE, u - GO3)
        if 1.4 < u < BLAST3: sc.word("toot?", TX3 + 220, 300, 70, GOLD, u - 1.4)
        Kd.update(look=(40, -20)); Pm.update(look=(-40, -20))
    elif u < LAND3:
        r = (u - BLAST3) / (LAND3 - BLAST3)
        x_, f_ = arc((TX3, FL), (COUCHX, SEATF), r, 520)
        P.update(x=x_, feet=f_, rot=-380 * r, cy=f_ - 270, mirror=False, mouth=0.9, brows=1, arm=170, arm_l=-170, noshadow=True)
        tx, ty = arc((TX3 + 120, hy + 160), (COUCHX, B.head_y(PS, SEATF)), r, 640)
        sc.over.append(lambda img, d: tuba(d, tx, ty, 0.9, 300 * r))
        if r < 0.5:
            q = r / 0.5
            sc.over.append(lambda img, d: [d.arc([TX3 + 170 - 120 * k - 300 * q, hy - 90 - 120 * k - 300 * q, TX3 + 170 + 120 * k + 300 * q, hy - 90 + 120 * k + 300 * q], 200, 340, fill=(255, 255, 255), width=10) for k in range(3)])
            sc.over.append(lambda img, d: [music_note(d, TX3 + 180 + 300 * math.cos(j * 1.1) * q, hy - 100 - 500 * q + 60 * math.sin(j * 2), 0.8, RC[j % 6], j % 2 == 0, 30 * j) for j in range(7)])
            sc.shake = 6
        sc.word("BWAAAMP!", 760, 220, 150, GOLD, u - BLAST3)
        Kd.update(arm=170, arm_l=-170, mouth=0.9, brows=1, look=(30, -40)); Pm.update(shock=True, arm=170, arm_l=-170, look=(30, -40))
    else:
        r = u - LAND3; sc.tuba = True
        f_ = SEATF + (40 * math.sin(math.pi * clamp(r / 0.3)) if r < 0.3 else 0) - (50 * math.sin(math.pi * clamp((r - 0.3) / 0.5)) if 0.3 < r < 0.8 else 0)
        P.update(x=COUCHX, feet=f_, mirror=True, arm=150 + 15 * math.sin(r * 4), arm_l=-150 - 15 * math.sin(r * 4), blink=r < 0.5,
                 mouth=0.8 if r < 1.6 else None, laugh=r > 6.0, tilt=5 * math.sin(r * 2.5), noshadow=True)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.5: sc.shake = 6; sc.over.append(lambda img, d: [music_note(d, COUCHX + 320 * math.cos(j), SEATF - 400 - 260 * r + 40 * math.sin(j * 3), 0.7, RC[j % 6]) for j in range(8)])
        if 0.4 < r < 4.4 and not sc.hook: sc.word("TUBA PAPA!", 900, 260, 130, GOLD, r - 0.4)
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 2.4: Pm.update(laugh=True, arm=170, arm_l=-170)
        for k in range(5):
            st = 8.0 + 2.2 * k - LAND3
            if st < r < st + 1.0: sc.word("TOOT!", COUCHX - 330, 330, 80, GOLD, r - st)
        if 12.0 < u:
            q = u - 12.0; hy2 = B.head_y(PS, SEATF)
            fx, fy = arc((330, FL + 5), (COUCHX1 - 10, COUCHB - 250), clamp(q / 0.8), 300)
            F.update(x=fx if q < 0.8 else COUCHX1 - 10, feet=fy if q < 0.8 else COUCHB - 250 - 30 * abs(math.sin(q * 5)), z=9, noshadow=True, laugh=q > 0.8)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: the toy piano, faster and faster -> the notes stick on him = NOTE PAPA ----------------
PIX = 960
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=200); F.update(x=330); Pm.update(x=1700, mirror=True)
    badge_ui(sc, 4, "THE PIANO!", PINK, None if u < 17.0 else False)
    hy = B.head_y(PS, FL)
    last = max([k for k, st in enumerate(PLINKS) if st <= u] or [-1])
    glow = (last * 5) % 12 if (last >= 0 and u - PLINKS[last] < 0.15) else -1
    sc.mid.append(lambda img, d: piano(d, PIX, FL + 10, 0.95, glow))
    if u < CRASH4:
        sp = 1.0 + 3.0 * clamp((u - GO4) / (CRASH4 - GO4)) if u > GO4 else 1.0
        sw = math.sin(u * 8 * sp)
        P.update(x=PIX, mirror=False, arm=60 + 25 * sw, arm_l=-60 + 25 * sw, laugh=u < 3.6, mouth=0.9 if u > 3.6 else None, look=(0, 20), brows=1 if u > 3.6 else 0)
        if P.get("mouth") is None: P.pop("mouth", None)
        nn = min(14, sum(1 for st in PLINKS if st <= u))
        sc.over.append(lambda img, d: [music_note(d, PIX + 380 * math.sin(u * 1.6 * sp + j * 0.9) * (0.5 + 0.5 * j / 14), hy - 60 + 160 * math.cos(u * 2.1 * sp + j * 1.3) - 40 * (j % 3), 0.7, RC[j % 6], j % 3 == 0, 30 * math.sin(u * 3 + j)) for j in range(nn)])
        if GO4 < u < 3.6: sc.word("FASTER!", 1450, 330, 110, PINK, u - GO4)
        if u > 3.6: Kd.update(arm=170, arm_l=-60, mouth=0.9, brows=1); sc.word("TOO FAST!", 1450, 330, 110, RED, u - 3.6)
    else:
        r = u - CRASH4; sc.notes = r > 0.25
        if r > 0.8: qx = ease(clamp((r - 0.8) / 0.7)); del sc.A["papa"]; P = sc.actor("papa", "papa", PIX + 340 * qx, FL - 120 * math.sin(math.pi * qx), PS, z=6)
        P.update(mirror=False, arm=150 if r > 1.0 else 95, arm_l=-150 if r > 1.0 else -95, blink=r < 0.5, laugh=r > 2.0, mouth=0.8 if r < 1.6 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 0.3:
            sc.over.append(lambda img, d: [music_note(d, PIX + 300 * math.cos(j) * (1 - r / 0.3), hy + 150 + 200 * math.sin(j * 2) * (1 - r / 0.3), 0.8, RC[j % 6]) for j in range(9)])
        if r < 0.5: sc.shake = 6
        if r < 1.4: sc.word("PLINK-A-PLONK!", 1400, 280, 110, PINK, r)
        if 1.4 < r < 5.4 and not sc.hook: sc.word("NOTE PAPA!", 960, 230, 130, BLUE, r - 1.4)
        if r > 1.0: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        Pm.update(laugh=r > 1.0, arm=170, arm_l=-170)
        if r > 3.6:
            q = r - 3.6; ky = FL + 10 - 240 * 0.95
            fx, fy = arc((330, FL + 5), (PIX - 170, ky), clamp(q / 0.8), 300)
            hopk = 40 * abs(math.sin(q * 4)) if q > 0.8 else 0
            F.update(x=fx if q < 0.8 else PIX - 170 + 60 * math.sin(q * 2), feet=fy if q < 0.8 else ky - hopk, z=9, noshadow=True, laugh=q > 0.8)
        if u > 15.6: P.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=860, feet=FL)
    sc.A["pom"].update(x=1150, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=560, arm=120, arm_l=-30); sc.A["frog"].update(x=680)
    sc.under.append(lambda img, d: big_drum(d, 1550, FL + 10, 0.8))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Pm = sc.A["pom"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    Pm.update(x=1100, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=820); Kd.update(x=520); sc.A["frog"].update(x=650)
    sc.ui.append(LK.steps_ui(u, STEPS))
    if 1.0 < u < 3.6:
        h_ = 0.3 * max(0.0, 1 - ((u - 1.4) % 0.5) / 0.3) if u > 1.4 else 0.0
        sc.under.append(lambda img, d: big_drum(d, 1450, FL + 10, 0.7, h_)); sc.word("soft... tap, tap", 1450, 560, 70, BLUE, u - 1.0)
        P.update(arm=150, arm_l=-150, laugh=True)
    elif 3.6 <= u < 5.4:
        sc.word("MY TURN, YOUR TURN!", 1250, 520, 70, ORANGE, u - 3.6)
        sc.over.append(lambda img, d: bells(d, Kd["x"] + 110, B.head_y(KS, FL) + 140, math.sin(u * 9), 0.8))
    elif 5.4 <= u < 7.4:
        Pm.update(arm=170, arm_l=-60, look=(-30, -20)); floating_notes(sc, 1250, 560, t, 3, 120); sc.word("LISTEN...", 1450, 400, 90, GREEN, u - 5.4)
    elif 7.4 <= u < 10.6: Pm.update(laugh=True, arm=170, arm_l=-170); sc.word("TOGETHER!", 1100, 300, 90, PURP, u - 7.4)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2 and "pom" in sc.A: sc.A["pom"].update(laugh=True, arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 5)))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 30, 1560, 210], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = 510 + 110 * k, 150
            if k < n: q = pop(t - CL_T[k], 0.3); music_note(d, x, y, 0.75 * (0.6 + 0.4 * q), RC[k % 6], k % 2 == 1)
            else: d.ellipse([x - 8, y - 38, x + 8, y - 22], fill=(215, 225, 240))
    sc.ui.append(row)
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    for nm, x in (("kid", 380), ("papa", 760)):
        sc.A[nm].update(x=x, laugh=True, arm=95 + 60 * math.sin(ph * math.pi), arm_l=-95 + 60 * math.sin(ph * math.pi), tilt=8 * math.sin(ph * math.pi), feet=FL - (40 if jump else 0))
    if L is not None and L["li"] == 3:
        del sc.A["pom"]; q = (t - L["t0"]) / (8 * b); pm_ball(sc, 1500 - 600 * math.sin(math.pi * q), FL, 360 * q * 2)
    else: sc.A["pom"].update(x=1150, laugh=True, arm=150 + 20 * math.sin(ph * math.pi), arm_l=-150, feet=FL - (40 if jump else 0))
    sc.A["frog"].update(x=560, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 510 + 110 * k, 320, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: the wind blows the song sheet away with Froggy on it ----------------
STX = 1350; STB = FL + 10; SHY = STB - 440 - 170
def sheet_xy(u):
    if u < BLOW_U: return STX, SHY, 0.0
    q = u - BLOW_U
    return STX + 80 * q * q + 60 * q, SHY - 140 * clamp(q / 1.5) + 30 * math.sin(q * 3), 12 * math.sin(q * 4)
@v
def V_twist(sc):
    u, t = sc.u, sc.t
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Pm = sc.A["pom"]
    P.update(x=680); Kd.update(x=380); Pm.update(x=1000, mirror=False); F.update(x=540)
    sc.under.append(lambda img, d: music_stand(d, STX, STB))
    sx, sy, srot = sheet_xy(u)
    if sx < W + 400: sc.mid.append(lambda img, d: sheet(d, sx, sy, 0.8, srot, u if u > BLOW_U else 0.0))
    if u < HOPIN_U: Kd.update(arm=150, arm_l=-40, laugh=True, look=(40, -20))
    elif u < HOPIN_U + 0.8: fx, fy = arc((540, FL + 5), (STX, SHY - 150), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif sx < W + 200:
        F.update(x=sx, feet=sy - 150, z=9, noshadow=True, arm=150, arm_l=-150, laugh=u < BLOW_U + 0.8, mouth=0.9 if u > BLOW_U + 0.8 else None, tilt=srot)
    else: F.update(nodraw=True)
    if F.get("mouth") is None: F.pop("mouth", None)
    if HOPIN_U + 0.8 < u < BLOW_U: sc.word("LA LA LA!", 1700, 520, 80, GREEN, u - HOPIN_U - 0.8)
    if u > BLOW_U - 0.3 and u < AWAY_U + 1:
        q = u - BLOW_U + 0.3
        sc.over.append(lambda img, d: [d.arc([200 + 500 * ((q * 0.8 + j * 0.3) % 1.4), 380 + 90 * j, 520 + 500 * ((q * 0.8 + j * 0.3) % 1.4), 470 + 90 * j], 200, 330, fill=(255, 255, 255), width=8) for j in range(3)])
    if u > BLOW_U:
        if u < BLOW_U + 1.8: sc.word("WHOOSH!", 900, 260, 140, BLUE, u - BLOW_U)
        elif u < AWAY_U + 1: sc.word("BYE-BYE, FROGGY!", 1150, 300, 100, GREEN, u - BLOW_U - 1.8)
        P.update(arm=170, arm_l=-60, look=(40, -40), brows=1, tilt=-6); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -40), laugh=False)
    if 11.0 < u < 13.4: Pm.update(laugh=True, arm=170, arm_l=-60)
    if u > 13.4:
        P.update(x=700 + 1500 * ease(clamp((u - 14.0) / 1.8)), run=1.0, tilt=8, mirror=False)
        Kd.update(x=400 + 1800 * ease(clamp((u - 14.2) / 1.8)), run=1.0, tilt=8, mirror=False)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 14.4) / 1.6)))
        Pm.update(x=1000 + 1300 * ease(clamp((u - 13.6) / 1.6)), run=1.0, mirror=False)

# ---------------- chase through the house ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def sheet_ahead(sc, x, u, t, z=0):
    y = 470 + 40 * math.sin(u * 1.7)
    sc.back.append(lambda img, d: sheet(d, x, y, 0.62, 10 * math.sin(u * 2), u))
    sc.actor("frog", "frog", x, y - 115, 0.42, z=z, noshadow=True, arm=150, arm_l=-150, laugh=True, tilt=10 * math.sin(u * 2))
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sheet_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], blocks, "back", "HOP!", ORANGE), ("duck", EV[1][1], streamers, "over", "DUCK!", GREEN),
           ("slide", EV[2][1], bubbles_floor, "under", "SPLASH!", BLUE), ("bump", EV[3][1], pillows, "mid", "POOF!", PINK)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.pillows = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("PILLOW PAPA!", 1450, 430, 110, PINK, u - su - 0.3)
    if u < 40.4: pm_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=False, run=1.0, arm=95, arm_l=-95, tilt=-8)
    else:
        q = u - 40.4; hx_ = PXC + 330 + 900 * ease(clamp((q - 0.6) / 4.0))
        if q < 0.6: pm_at(sc, PXC + 330, FL, z=5, mirror=False, arm=170, arm_l=-170, laugh=True)
        else: pm_ball(sc, hx_, FL, -(q - 0.6) * 700)
        if q < 2.4: sc.word("ROLY-POLY... ROLL!", 1100, 230, 96, PMC, q)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT SONG!", u + 0.3, RED, y=300))

def sock(d, cx, cy, s):
    pts = [(cx - 30 * s, cy - 80 * s), (cx + 30 * s, cy - 80 * s), (cx + 30 * s, cy + 20 * s), (cx + 80 * s, cy + 40 * s), (cx + 80 * s, cy + 80 * s), (cx - 30 * s, cy + 80 * s)]
    poly(d, pts, (120, 200, 255), 4)
    for k in range(3): d.line([(cx - 30 * s, cy - 70 * s + 18 * k * s), (cx + 30 * s, cy - 70 * s + 18 * k * s)], fill=(255, 255, 255), width=max(2, int(6 * s)))
def quiz_icon(d, i, cx, cy, s):
    if i == 0: big_drum(d, cx, cy + 80 * s, 0.5 * s, 0.0, RED)
    elif i == 1: FT.feather(d, cx, cy, 0.6, 3.0 * s)
    else: sock(d, cx, cy, s)
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED; sc.pillows = True
    sheet_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Which one goes BOOM?", 90, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Drum"), ("B", "Feather"), ("C", "Sock")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "THE DRUM! BOOM!", 100, RED, pop((u - 8.0) % 1, 0.25)))

LTOP = FL + 10 - 200 * 0.8
@v
def V_land(sc):
    u, t = sc.u, sc.t
    LPX, LKX = 1730, 1450
    hy = B.head_y(PS, FL)
    hit = max(0.0, 1 - (u - BOOM_U) / 0.4) if BOOM_U <= u < BOOM_U + 0.4 else 0.0
    sc.under.append(lambda img, d: big_drum(d, DRX, FL + 10, 0.8, hit))
    # the song sheet floats in from the left with Froggy riding it
    if u < CATCH_U:
        q = u / CATCH_U; sx = -300 + (CX_ + 300) * q; sy = CY_ + 60 * math.sin(u * 2)
        sc.mid.append(lambda img, d: sheet(d, sx, sy, 0.62, 10 * math.sin(u * 2), u))
        sc.actor("frog", "frog", sx, sy - 115, 0.42, z=7, noshadow=True, arm=150, arm_l=-150, mouth=0.8)
    # Pom rolls in, jumps on the drum: BOOM-BOING! up he goes and catches the sheet
    if u < BOOM_U - 0.5:
        q = u / (BOOM_U - 0.5); pm_ball(sc, -400 + (DRX - 250 + 400) * q, FL, -u * 600, z=6)
    elif u < BOOM_U:
        q = (u - BOOM_U + 0.5) / 0.5; bx, by = arc((DRX - 250, FL), (DRX, LTOP + 15), q, 160); pm_ball(sc, bx, by, -u * 600, z=6)
    elif u < CATCH_U:
        q = (u - BOOM_U) / (CATCH_U - BOOM_U); bx, by = arc((DRX, LTOP + 15), (CX_, CY_ + 260), q, 360); pm_ball(sc, bx, by, -u * 700, z=6)
        if q < 0.6: sc.word("BOOM-BOING!", DRX, 300, 110, RED, u - BOOM_U)
    elif u < LANDP_U:
        q = (u - CATCH_U) / (LANDP_U - CATCH_U); py = CY_ + 260 + (FL - CY_ - 260) * q * q
        pm_at(sc, CX_, py, z=6, mirror=True, arm=170, arm_l=-170, laugh=True, noshadow=True)
        sc.mid.append(lambda img, d: sheet(d, CX_, py - 560, 0.5, 0, u))
    else:
        r = u - LANDP_U; py = FL - 40 * abs(math.sin(min(r, 1.0) * 6)) * max(0, 1 - r)
        pm_at(sc, CX_, py, z=6, mirror=True, arm=170, arm_l=-170, laugh=True)
        sc.mid.append(lambda img, d: sheet(d, CX_, py - 560, 0.5, 6 * math.sin(u * 3), 0))
        if r < 1.6: sc.word("GOT IT!", CX_ - 420, 420, 110, PMC, r)
    # Froggy tumbles off and lands on Papa's head
    if CATCH_U <= u < HEAD_U:
        q = (u - CATCH_U) / (HEAD_U - CATCH_U); fx = CX_ + (LPX - CX_) * q; fy = CY_ - 115 - 120 * math.sin(math.pi * q) + (hy - 240 - CY_ + 115) * q
        sc.actor("frog", "frog", fx, fy, 0.5, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150, rot=360 * q * 2)
        if 0.25 < q < 0.6: sc.word("WHEEE!", fx, max(200, fy - 160), 100, GREEN, u - CATCH_U - 0.25 * (HEAD_U - CATCH_U))
    elif u >= HEAD_U:
        r = u - HEAD_U; sc.actor("frog", "frog", LPX, hy - 240 - 20 * abs(math.sin(r * 5)) * max(0, 1 - r / 3), 0.5, z=8, noshadow=True, laugh=True)
    sc.actor("papa", "papa", LPX, hop(u, 6, 30) if HEAD_U + 0.8 < u < HEAD_U + 3 else FL, PS, z=4, mirror=True, arm=170 if u > CATCH_U else 30, arm_l=-170 if u > CATCH_U else -30,
             laugh=u > HEAD_U + 0.6, look=(-40, -40), brows=1 if u < HEAD_U else 0)
    sc.actor("kid", "kid", LKX, hop(u, 7, 40) if HEAD_U + 0.8 < u < HEAD_U + 4 else FL, KS, z=5, mirror=True, arm=150 if u > 1.0 else 40, arm_l=-150 if u > 1.0 else -30, laugh=u > HEAD_U + 0.6, look=(-30, -40))
    sc.actor("star", "star", 1100 + 40 * math.sin(t), 200 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > HEAD_U + 1.4: sc.over.append(lambda img, d: [heart(d, 1560 + 90 * k, 480 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: the BAND SHOW - taking turns, then all together ----------------
def lights(d, t):
    d.line([(0, 60), (W / 2, 120), (W, 60)], fill=OUTL, width=3)
    for j in range(16):
        q = (j + 0.5) / 16; x = W * q; y = 60 + 60 * (1 - abs(2 * q - 1)) + 14
        on = (int(t * 4) + j) % 3 != 0; c = RC[j % 6] if on else (220, 220, 230)
        d.ellipse([x - 14, y - 10, x + 14, y + 26], fill=c, outline=OUTL, width=3)
@v
def V_final(sc):
    u, t = sc.u, sc.t
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Pm = sc.A["pom"]; F = sc.A["frog"]
    Kd.update(x=330, mirror=False); P.update(x=760, mirror=False); Pm.update(x=1160, mirror=True); F.update(x=1600)
    sc.under.append(lambda img, d: lights(d, t))
    allp = u > ALL_F
    def turn(nm): return any(st <= u < st + 2.2 for st, who in TURNS if who == nm) or allp
    ph = (u - ALL_F) / (60 / 124) if allp else u * 2
    hitP = (max(0.0, 1 - ((u - 3.0) % 0.45) / 0.3) if 3.0 < u < 4.8 else 0.0) if not allp else max(0.0, 1 - (ph % 2.0) / 0.5)
    sc.mid.append(lambda img, d: big_drum(d, 930, FL + 10, 0.55, hitP, BLUE))
    pom_drum = 1 if (5.0 <= u < 7.2) else 0
    hitN = (0.6 if 5.0 <= u < 7.2 else 0.0) if not allp else max(0.0, 1 - ((ph + 1) % 2.0) / 0.5)
    sc.under.append(lambda img, d: big_drum(d, 1260, FL + 10, 0.85, hitN))
    sc.mid.append(lambda img, d: piano(d, 1640, FL + 10, 0.7, int(u * 6) % 12 if turn("frog") else -1))
    if turn("kid"):
        sw = math.sin(u * 10); Kd.update(arm=150 + 20 * sw, arm_l=-60, laugh=True)
        sc.over.append(lambda img, d: bells(d, Kd["x"] + 110, B.head_y(KS, FL) + 80, sw, 0.8))
        if u < 2.6: sc.word("DING!", 330, 420, 100, GOLD, u - 0.6)
    else: sc.over.append(lambda img, d: bells(d, Kd["x"] + 110, B.head_y(KS, FL) + 200, 0.0, 0.8))
    if turn("papa"): sw = math.sin(u * 14); P.update(arm=60 + 40 * sw, arm_l=-60 + 40 * sw, laugh=True); (sc.word("BOOM!", 800, 380, 110, BLUE, u - 2.8) if 2.8 < u < 4.8 else None)
    if pom_drum:
        del sc.A["pom"]; q = (u - 5.0) / 2.2; pm_ball(sc, 1260 + 90 * math.sin(q * 6), FL + 10 - 170 + 15, -q * 900)
        sc.word("DRUM ROLL!", 1260, 300, 100, PMC, u - 5.0)
    elif "pom" in sc.A:
        sw = math.sin(u * 14 + 1); Pm.update(x=1260, feet=FL - 210 * 0.85 + 30 if allp else FL, z=6, arm=60 + 50 * sw, arm_l=-60 - 50 * sw, laugh=True)
        if not allp: Pm.update(x=1420, feet=FL)
    if turn("frog"):
        F.update(x=1640 - 150 + 300 * ((u * 1.2) % 1.0), feet=FL + 10 - 240 * 0.7 - 50 * abs(math.sin(u * 8)), z=9, noshadow=True, laugh=True)
        if 7.6 < u < 9.8: sc.word("PLINK!", 1640, 380, 100, PINK, u - 7.6)
    else: F.update(x=1800)
    if u < 1.8: sc.ui.append(lambda img, d: S.banner(d, W, "BAND SHOW!", u + 0.4, PURP, y=300))
    if allp:
        sc.A["star"].update(x=960 + 200 * math.sin(u * 1.3), feet=260, rot=0.3 * math.sin(u * 3))
        floating_notes(sc, 960, 600, t, 7, 800)
        if u < ALL_F + 2.4: sc.word("ALL TOGETHER!", 960, 250, 120, PURP, u - ALL_F)
        if u > WIN_F - 0.3:
            q = u - WIN_F + 0.3; sc.over.append(lambda img, d: K.confetti(d, 960, 260, q % 2.5, 40, seed=3))
            if q < 4.4: sc.word("WE'RE A BAND!", 960, 260, 130, GOLD, q)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc)
    for i, (nm, x) in enumerate((("kid", 420), ("papa", 780))):
        sw = math.sin(u * math.pi * 1.0 + i)
        sc.A[nm].update(x=x, arm=95 + 60 * sw, arm_l=-95 + 60 * sw, laugh=True, tilt=14 * sw, mirror=int(u * 2 + i) % 2 == 0)
        sc.A[nm].update(feet=FL - (30 if int(u * 2 + i) % 2 else 0))
    ph = (u % 4.0) / 4.0
    if ph < 0.5:
        del sc.A["pom"]; q = ph / 0.5; pm_ball(sc, 1180 + 300 * math.sin(math.pi * 2 * q), FL, -300 * math.sin(math.pi * 2 * q) / (math.pi * NS * S.PM_BALL_R / 180))
    else: sc.A["pom"].update(x=1180, laugh=True, arm=170, arm_l=-170, feet=FL - 40 * abs(math.sin(u * 6)))
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    sc.over.append(lambda img, d: [music_note(d, 100 + 250 * j + 50 * math.sin(u + j), (u * 160 + 190 * j) % 800 + 80, 0.6, RC[j % 6], j % 2 == 0) for j in range(8)])
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "ROLY-POLY DANCE!", u + 0.4, PMC, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["BOOM!", "ROLL!", "TOOT!"][j], 960, 200, 120, [RED, GREEN, GOLD][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    hit_ = max(0.0, 1 - (ph % 1.0) / 0.4)
    sc.under.append(lambda img, d: big_drum(d, 1600, FL + 10, 0.8, hit_))
    sc.under.append(lambda img, d: lights(d, t))
    for nm, x in (("kid", 420), ("papa", 780)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["pom"].update(x=1150 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, laugh=True, arm=150 + 20 * sw, arm_l=-150)
    sc.A["frog"].update(x=600, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BAND PARTY!", u + 0.4, PURP, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(x=780); sc.A["kid"].update(x=420); sc.A["frog"].update(x=600)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["pom"].update(x=1120, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Boom, boom... see you soon!", 64, PMC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _room_bg(cx, cy, blur=3):
    img = make_room().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 245, 235), (250, 210, 250), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=120)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def _notes(d, n=12, seed=3, y0=200, y1=900):
    rnd = random.Random(seed)
    for j in range(n): music_note(d, rnd.uniform(100, W - 140), rnd.uniform(y0, y1), rnd.uniform(0.8, 1.2), RC[j % 6], j % 3 == 0, rnd.uniform(-25, 25))
def thumb_a(path):
    """TUBA PAPA?! - Papa stuck in the big tuba (face peeking out of the bell), notes blasting out, Pom + Barsy laughing."""
    img = _room_bg(1000, 480); d = ImageDraw.Draw(img)
    _notes(d, 10, 5, 380, 820)
    _stick(img, B.char_layer("papa", 0.84, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1), 980, 1150, 12, rot=-6); d = ImageDraw.Draw(img)
    tuba_on(d, dict(x=980, s=0.84, feet=1150), 0.3)
    for k in range(3): d.arc([980 - 400 - 70 * k, 480 - 400 - 70 * k, 980 + 400 + 70 * k, 480 + 400 + 70 * k], 290 + 6 * k, 340 - 6 * k, fill=(255, 255, 255), width=12)
    S.pom_sticker(img, 0.5, 1700, 1060, 12, t=0.05, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    _stick(img, B.frog_img(0.5, 0.0), 1460, 560, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["TUBA", "PAPA?!"], 360, 30, [170, 180], [GOLD, RED])
    B.bubble(d, 1640, 90, "BWAAAMP!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """WOBBLY PAPA?! - the cymbals clang on Papa's head, wobble lines, stars, Pom on the drum."""
    img = _room_bg(1000, 480); d = ImageDraw.Draw(img)
    big_drum(d, 1660, 1090, 1.0, 1.0)
    L = B.char_layer("papa", 0.84, mirror=False, mouth=0.9, arm=150, arm_l=-150, brows=1).rotate(8, expand=True, resample=Image.BICUBIC)
    _stick(img, L, 960, 1140, 12); d = ImageDraw.Draw(img)
    hy = B.head_y(0.84, 1140) - 20
    for sx in (-1, 1): cymbal(d, 960 + sx * 200, hy + 40, 130)
    wobble_lines(d, 960, hy + 140, 0.3, 1.0, 360)
    stars_round(d, 960, hy - 270, 0.4, 4)
    B.big_text(d, (960, 330), "CLANG!", 120, GOLD, 1.0)
    S.pom_sticker(img, 0.42, 1660, 880, 10, t=0.1, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1100, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WOBBLY", "PAPA?!"], 360, 30, [150, 180], [ORANGE, RED])
    B.bubble(d, 1640, 90, "WOBBLE!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """NOTE PAPA?! - Papa covered in music notes behind the toy piano, notes flying everywhere."""
    img = _room_bg(1000, 480); d = ImageDraw.Draw(img)
    _notes(d, 14, 9, 300, 700)
    _stick(img, B.char_layer("papa", 0.84, mirror=False, mouth=0.9, arm=170, arm_l=-170, brows=1), 960, 1130, 12); d = ImageDraw.Draw(img)
    notes_on(d, dict(x=960, s=0.84, feet=1130), 0.3)
    piano(d, 960, 1180, 1.05, 4)
    S.pom_sticker(img, 0.5, 1720, 1070, 12, t=0.2, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.6, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1100, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["NOTE", "PAPA?!"], 360, 30, [170, 180], [BLUE, RED])
    B.bubble(d, 1640, 90, "PLINK!", PINK, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_music_band_mix_up", (W, H))
