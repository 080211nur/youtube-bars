"""Papa's Car Wash Mix-Up! (Meet Tula the Octopus) - 16:9 story cartoon, ~8 min (2026-12-21, first long video of the day).
TULA THE OCTOPUS debuts (teal octopus kid, lavender spots, 8 curly arms, coral flower; she does EIGHT things at once;
catchphrase "Eight arms... EIGHT HUGS!"; bloop-bloop bubble sound).
Setting: OUTDOORS - a sunny American driveway (house, garage, white fence, hose reel, the family car all muddy after a
trip) and a scrolling chase down the street (sidewalk, lemonade stand, sprinklers, mailboxes).
Story: the car is SO muddy -> PLAN soap / scrub / rinse / dry = SHINY -> the water bucket goes bloop-bloop... WHO'S THAT?!
Tula pops out and gives an eight-arm hug -> SONG 1 "Scrub-a-Dub Car" -> Tula holds 5 sponges (count) -> TRY 1 the hose
goes wild like a snake = WET PAPA -> TRY 2 the spinning brush spins Papa = SPINNY PAPA -> call & response (SCRUB! RINSE!
SHINE!) -> which sponge is Froggy? -> TRY 3 the WHOLE soap bottle: a FOAM MOUNTAIN = FOAM PAPA, a foam snowman (hook)
-> sub BONK -> TRY 4 the big fan blows the towels: TOWEL PAPA -> sad -> Tula: RINSE first / a LITTLE soap / scrub in
CIRCLES / TOGETHER -> SONG 2 "Ten Shiny Spots" -> TWIST Froggy rides the wheeled bucket down the driveway -> CHASE (kiddie
pool HOP, low branch DUCK, sprinkler SLIDE, mailbox BONK + flower-pot hat) -> QUIZ "What makes the car clean?" -> Tula
grabs the bucket with her long arms, Froggy splashes into the kiddie pool -> wash together, SHINY car -> wiggle dance
-> reprise party -> outro.
Hook (first 5 s): FOAM PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import bike as BK
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk, plop, clack, squeak = TY.whoa, TY.chimes, TY.bonk, TY.plop, TY.clack, TY.squeak

W, H = 1920, 1080
FL = 950
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
TX, TS = 1500, 0.42
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 140, 155); PINK = (240, 100, 160); BROWN = (150, 95, 55); MUD = (140, 95, 55)
CARC = (230, 70, 60); CARC2 = (190, 45, 45); WATER = (120, 200, 255); FOAM = (250, 252, 255)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Mud ~dy car, oh what a sight,", "G4 C5 E5 E5 D5 C5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's get scrub ~bing, make it bright!", "A4 D5 F5 F5 E5 D5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Soap and wa ~ter, splish and splash,", "G5 G5 E5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Tu ~la's arms go dash, dash, dash!", "F5 E5 D5 C5 D5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Scrub the doors and scrub the wheels,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Bub ~bles ev ~'ry ~where, it feels", "F5 F5 A5 A5 B5 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Like a part ~y, look at that,", "G5 E5 C6 G5 A5 F5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Shin ~y car and shin ~y hat!", "E5 F5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, scrub a spot a ~way,", "E5 G5 C6 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, shin ~y, hip hoo ~ray!", "D5 F5 B5 B5 A5 G5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, bub ~bles on the door,", "C5 E5 A5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Tu ~la wig ~gles, scrub some more!", "D5 E5 F5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the wheels go round,", "A5 G5 F5 E5 D5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, no mud is found!", "G5 F5 E5 D5 C5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten shin ~y spots, one, two, three,", "C6 A5 G5 E5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Spark ~ly clean for you and me!", "C6 B5 A5 G5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Wash ~ing time with Tu ~la, yay!", "E5 F5 G5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 108, 112, 120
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
POUR_U, GROW_U, BURST_U, TUL3_U, OFF_U = 1.4, 3.4, 7.0, 13.0, 14.6          # try3
HOOK_BEAT, HOOK_U = "try3", BURST_U + 1.6
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Eww! The car is SO muddy!"), ("open", 3.6, "papa", "Car wash time!"), ("open", 6.4, "kid", "Mud, mud, everywhere!"),
    ("open", 9.2, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "First soap, then scrub..."), ("plan", 4.4, "kid", "...rinse and dry!"), ("plan", 8.4, "star", "A shiny car!"),
    ("meet", 0.8, "kid", "The bucket is bubbling!"), ("meet", 2.8, "papa", "Bloop, bloop?"), ("meet", 5.0, "kid", "WHO'S THAT?!"),
    ("meet", 6.6, "tula", "Eight arms... EIGHT HUGS!"), ("meet", 9.6, "tula", "I'm Tula! I can help!"), ("meet", 12.6, "kid", "Hi, Tula!"),
    ("count", 0.6, "tula", "I have sponges!"), ("count", 9.0, "kid", "FIVE sponges!"),
    ("try1", 0.6, "papa", "The hose! Easy!"), ("try1", 4.0, "kid", "Papa, it's wiggling!"), ("try1", 8.4, "papa", "Whoa! Stop, hose!"),
    ("try1", 11.6, "tula", "A WET PAPA!"), ("try1", 16.2, "kid", "Drip, drip, Papa!"), ("try1", 18.4, "papa", "I meant to do that!"),
    ("try2", 0.6, "papa", "The super brush!"), ("try2", 4.0, "kid", "It's spinning Papa!"), ("try2", 11.4, "kid", "Papa is a top!"),
    ("try2", 13.6, "tula", "A SPINNY PAPA!"), ("try2", 16.6, "papa", "The car is spinning..."),
    ("callresp", 0.6, "tula", "Wash with us!"), ("callresp", 4.6, "tula", "Now RINSE!"), ("callresp", 8.6, "kid", "And SHINE!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "tula", "He's with the sponges!"), ("froggy", 7.0, "tula", "Which one is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Squish!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "MORE soap! All of it!"), ("try3", 3.8, "kid", "Papa, too many bubbles!"), ("try3", 5.4, "papa", "Where's the car?"),
    ("try3", 10.4, "kid", "Papa is a FOAM PAPA!"), ("try3", 12.4, "tula", "Eight arms... scoop, scoop!"), ("try3", 15.6, "papa", "Thank you, Tula!"), ("try3", 18.6, "kid", "A bubble beard!"),
    ("try4", 0.6, "papa", "Now we dry it! Fan on!"), ("try4", 3.6, "kid", "Papa, the towels!"), ("try4", 10.4, "kid", "A towel Papa!"),
    ("try4", 12.4, "tula", "Peek-a-boo, Papa!"), ("try4", 15.4, "papa", "Who turned off the lights?"),
    ("sad", 1.0, "papa", "Washing is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "tula", "I know car wash tricks!"), ("lesson", 3.6, "tula", "Rinse first, a little soap..."), ("lesson", 7.2, "tula", "...scrub in circles!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "tula", "Let's count spots!"),
    ("twist", 0.6, "kid", "Almost shiny!"), ("twist", 2.6, "frog", "Ribbit! Bucket ride!"), ("twist", 5.6, "kid", "Froggy! The bucket!"),
    ("twist", 8.6, "papa", "It's rolling away!"), ("twist", 11.6, "tula", "My arms are long!"), ("twist", 13.8, "tula", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "tula", "A pool! HOP!"), ("chase", 12.4, "kid", "A low branch!"),
    ("chase", 16.6, "tula", "DUCK!"), ("chase", 22.0, "kid", "The sprinkler! Uh-oh!"), ("chase", 27.4, "papa", "Slippy!"),
    ("chase", 31.4, "tula", "The mailbox! Look out!"), ("chase", 36.6, "papa", "A flower hat!"), ("chase", 39.4, "tula", "Long arms... GOT IT!"),
    ("chase", 44.0, "kid", "There he is!"),
    ("land", 0.8, "kid", "Go, Tula, go!"), ("land", 2.4, "tula", "Got the bucket!"), ("land", 5.8, "frog", "Ribbit! Splash!"),
    ("land", 10.8, "papa", "Hooray for Tula!"), ("land", 14.2, "kid", "Eight-arm hug!"),
    ("final", 0.6, "tula", "Now, all together!"), ("final", 4.0, "kid", "Scrub in circles!"), ("final", 9.6, "papa", "So shiny!"),
    ("final", 13.4, "kid", "We did it together!"),
    ("dance", 1.8, "tula", "Wiggle dance!"), ("dance", 5.0, "kid", "Wiggle, wiggle!"), ("dance", 9.2, "papa", "Eight arms? I have two!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
_mrnd = random.Random(9)
MUD_SPOTS = [(_mrnd.uniform(-300, 300), _mrnd.uniform(-170, -40), _mrnd.uniform(16, 34)) for _ in range(18)]
def car(d, x, base, s=1.0, mud=1.0, shine=0.0, t=0.0, foam=0.0, col=CARC):
    """family car, side view, facing LEFT; mud 0..1 = how many mud spots stay; shine adds sparkles."""
    def R(px, py): return (x + px * s, base + py * s)
    body = [R(-360, -60), R(-350, -130), R(-250, -150), R(-170, -250), R(120, -255), R(210, -160), R(340, -140), R(360, -60), R(330, -30), R(-330, -30)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + [body[0]], fill=OUTL, width=max(3, int(7 * s)))
    for wx0, wx1 in ((-150, -20), (5, 115)):
        d.polygon([R(wx0, -150), R(wx0 + 18, -235), R(wx1 - 10, -238), R(wx1 + 20 if wx1 > 100 else wx1, -150)], fill=(190, 225, 250), outline=OUTL)
    d.line([R(-10, -150), R(-10, -50)], fill=CARC2, width=max(2, int(4 * s)))
    d.rounded_rectangle([R(-370, -95)[0], R(-370, -95)[1], R(-340, -75)[0], R(-340, -75)[1]], radius=4, fill=YEL, outline=OUTL)
    d.rounded_rectangle([R(330, -110)[0], R(330, -110)[1], R(360, -88)[0], R(360, -88)[1]], radius=4, fill=RED, outline=OUTL)
    for wx in (-220, 220):
        c = R(wx, -30); r = 62 * s; d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(50, 50, 60), outline=OUTL, width=4)
        r2 = 30 * s; d.ellipse([c[0] - r2, c[1] - r2, c[0] + r2, c[1] + r2], fill=(200, 205, 215), outline=OUTL, width=3)
    n = int(len(MUD_SPOTS) * clamp(mud) + 0.5)
    for (mx, my, mr) in MUD_SPOTS[:n]:
        c = R(mx, my); d.ellipse([c[0] - mr * s, c[1] - mr * 0.8 * s, c[0] + mr * s, c[1] + mr * 0.8 * s], fill=MUD)
    if shine > 0:
        for k in range(6):
            c = R(-280 + 110 * k, -120 - 60 * (k % 2)); B.star(d, c[0], c[1], (18 + 14 * abs(math.sin(t * 4 + k))) * s * shine, (255, 255, 220))
    if foam > 0: foam_pile(d, x, base, 1.3 * s * foam, t)
def foam_pile(d, x, base, s=1.0, t=0.0, seed=4):
    rnd = random.Random(seed)
    for k in range(26):
        fx = x + rnd.uniform(-330, 330) * s; fy = base - rnd.uniform(0, 330) * s * (1 - abs(fx - x) / (420 * s + 1)) - 20
        r = rnd.uniform(40, 80) * s * (1 + 0.04 * math.sin(t * 3 + k))
        d.ellipse([fx - r - 4, fy - r - 4, fx + r + 4, fy + r + 4], fill=(170, 200, 230)); d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=FOAM)
        d.ellipse([fx - r * 0.5, fy - r * 0.6, fx - r * 0.1, fy - r * 0.25], fill=(220, 240, 255))
def bubbles(d, x, y, t, n=8, spread=200, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * 0.6 + k / n) % 1; bx = x + rnd.uniform(-spread, spread) + 20 * math.sin(t * 2 + k); by = y - 300 * ph; r = 10 + 14 * rnd.random()
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(140, 190, 235), width=3, fill=(235, 248, 255))
        d.ellipse([bx - r * 0.5, by - r * 0.6, bx - r * 0.1, by - r * 0.3], fill=(255, 255, 255))
def bucket(d, x, base, s=1.0, water=True, wheels=False, t=0.0, bub=False):
    d.polygon([(x - 90 * s, base - 170 * s), (x + 90 * s, base - 170 * s), (x + 70 * s, base), (x - 70 * s, base)], fill=(80, 140, 230), outline=OUTL)
    d.line([(x - 90 * s, base - 170 * s), (x + 90 * s, base - 170 * s), (x + 70 * s, base), (x - 70 * s, base), (x - 90 * s, base - 170 * s)], fill=OUTL, width=max(3, int(6 * s)))
    d.rectangle([x - 86 * s, base - 120 * s, x + 86 * s, base - 100 * s], fill=YEL)
    d.arc([x - 90 * s, base - 260 * s, x + 90 * s, base - 90 * s], 200, 340, fill=OUTL, width=max(3, int(6 * s)))
    if water: d.ellipse([x - 86 * s, base - 186 * s, x + 86 * s, base - 154 * s], fill=WATER, outline=OUTL, width=3)
    if bub: bubbles(d, x, base - 180 * s, t, 6, 60 * s, 3)
    if wheels:
        for sx in (-1, 1):
            c = (x + sx * 55 * s, base + 18 * s); r = 20 * s; d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(60, 60, 70), outline=OUTL, width=3)
def sponge(d, x, y, s=1.0, col=YEL, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    pts = [R(-55, -32), R(55, -32), R(55, 32), R(-55, 32)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(2, int(5 * s)))
    for k in range(5):
        c = R(-36 + 18 * k, -8 + 14 * (k % 2)); r = 5 * s; d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=tuple(int(v * 0.8) for v in col))
def hose_reel(d, x, base):
    d.rectangle([x - 14, base - 200, x + 14, base], fill=(90, 160, 90), outline=OUTL, width=4)
    d.ellipse([x - 90, base - 260, x + 90, base - 80], fill=(70, 170, 80), outline=OUTL, width=6)
    for r in (70, 52, 34): d.ellipse([x - r, base - 170 - r, x + r, base - 170 + r], outline=(40, 120, 50), width=8)
def hose(d, pts, t):
    d.line(pts, fill=OUTL, width=30, joint="curve"); d.line(pts, fill=(70, 170, 80), width=20, joint="curve")
def spray(d, x, y, ang, t, L=420, n=14):
    for k in range(n):
        q = ((t * 3 + k / n) % 1); a = ang + 0.25 * math.sin(k * 2.3)
        px, py = x + L * q * math.cos(a), y + L * q * math.sin(a) + 120 * q * q; r = 8 + 10 * q
        d.ellipse([px - r, py - r, px + r, py + r], fill=WATER, outline=(70, 150, 220), width=2)
def drips(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 120 * s
    for k in range(6):
        ph = (t * 1.5 + k * 0.23) % 1; dx = -150 + 60 * k; y = top + 60 + 300 * ph
        d.polygon([(x + dx, y - 16), (x + dx - 9, y + 4), (x + dx + 9, y + 4)], fill=WATER); d.ellipse([x + dx - 9, y - 4, x + dx + 9, y + 14], fill=WATER, outline=(70, 150, 220), width=2)
def spin_brush(d, x, y, t, s=1.0, on=True):
    a = t * 30 if on else 0
    for k in range(10):
        aa = a + k * math.pi / 5; d.line([(x, y), (x + 80 * s * math.cos(aa), y + 80 * s * math.sin(aa))], fill=(255, 120, 160), width=max(6, int(16 * s)))
    d.ellipse([x - 26 * s, y - 26 * s, x + 26 * s, y + 26 * s], fill=YEL, outline=OUTL, width=4)
    d.line([(x, y), (x - 160 * s, y + 70 * s)], fill=OUTL, width=max(8, int(20 * s))); d.line([(x, y), (x - 160 * s, y + 70 * s)], fill=(120, 120, 140), width=max(5, int(12 * s)))
def fan(d, x, base, t, on=True):
    d.rectangle([x - 12, base - 260, x + 12, base - 20], fill=(150, 150, 165), outline=OUTL, width=4)
    d.ellipse([x - 90, base - 30, x + 90, base + 10], fill=(150, 150, 165), outline=OUTL, width=4)
    cy = base - 340; d.ellipse([x - 130, cy - 130, x + 130, cy + 130], fill=(235, 240, 250), outline=OUTL, width=6)
    a = t * 25 if on else 0.3
    for k in range(3):
        aa = a + k * 2 * math.pi / 3
        d.polygon([(x, cy), (x + 110 * math.cos(aa - 0.3), cy + 110 * math.sin(aa - 0.3)), (x + 110 * math.cos(aa + 0.3), cy + 110 * math.sin(aa + 0.3))], fill=(110, 190, 250), outline=OUTL)
    d.ellipse([x - 20, cy - 20, x + 20, cy + 20], fill=YEL, outline=OUTL, width=3)
    for k in range(6): d.line([(x - 120 + 40 * k, cy - 120), (x - 120 + 40 * k, cy + 120)], fill=(150, 150, 165), width=2)
def towel(d, x, y, s=1.0, col=PINK, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    pts = [R(-90, -60), R(90, -60), R(80, 70), R(-80, 70)]
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(3, int(5 * s)))
    d.line([R(-85, 40), R(80, 40)], fill=(255, 255, 255), width=max(4, int(10 * s)))
def towel_mummy(d, a):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k, col in enumerate((PINK, (110, 190, 250), YEL, (150, 220, 150))):
        y = hy - 120 + 110 * k
        d.rounded_rectangle([x - 200, y - 60, x + 200, y + 60], radius=30, fill=col, outline=OUTL, width=6)
        d.line([(x - 190, y + 30), (x + 190, y + 30)], fill=(255, 255, 255), width=10)
    for sx in (-1, 1): d.ellipse([x + sx * 60 - 30, hy - 40, x + sx * 60 + 30, hy + 20], fill=(255, 255, 255), outline=OUTL, width=4); d.ellipse([x + sx * 60 - 12, hy - 22, x + sx * 60 + 12, hy + 2], fill=OUTL)
def foam_snowman(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    foam_pile(d, x, a["feet"] + 10, 1.0, t, 8)
    for (dy, r) in ((-40, 190), (-250, 150)):
        y = hy + 300 + dy if dy == -40 else hy - 10
        d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], fill=(170, 200, 230)); d.ellipse([x - r, y - r, x + r, y + r], fill=FOAM)
    for sx in (-1, 1): d.ellipse([x + sx * 55 - 34, hy - 50, x + sx * 55 + 34, hy + 18], fill=(255, 255, 255), outline=OUTL, width=5); d.ellipse([x + sx * 55 - 14, hy - 26, x + sx * 55 + 14, hy + 2], fill=OUTL)
    d.polygon([(x - 50, hy + 140), (x, hy + 112), (x + 50, hy + 140), (x + 50, hy + 112), (x, hy + 140), (x - 50, hy + 112)], fill=RED, outline=OUTL)
    bubbles(d, x, hy - 120, t, 6, 160, 5)
def pot_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 205 * s
    d.polygon([(x - 70, top - 40), (x + 70, top - 40), (x + 52, top + 50), (x - 52, top + 50)], fill=(215, 110, 60), outline=OUTL)
    d.line([(x - 70, top - 40), (x + 70, top - 40), (x + 52, top + 50), (x - 52, top + 50), (x - 70, top - 40)], fill=OUTL, width=5)
    for k in range(3):
        fx = x - 40 + 40 * k; d.line([(fx, top - 40), (fx, top - 110)], fill=(60, 150, 70), width=6)
        for j in range(5): aa = j * 1.26; d.ellipse([fx + 18 * math.cos(aa) - 14, top - 110 + 18 * math.sin(aa) - 14, fx + 18 * math.cos(aa) + 14, top - 110 + 18 * math.sin(aa) + 14], fill=RC[k], outline=OUTL, width=2)
        d.ellipse([fx - 8, top - 118, fx + 8, top - 102], fill=YEL)
def kiddie_pool(d, x, base, s=1.0, t=0.0, splash=0.0):
    d.ellipse([x - 220 * s, base - 70 * s, x + 220 * s, base + 30 * s], fill=(120, 200, 255), outline=OUTL, width=6)
    d.ellipse([x - 190 * s, base - 55 * s, x + 190 * s, base + 10 * s], fill=(170, 225, 255))
    for k in range(8): d.arc([x - 220 * s, base - 70 * s, x + 220 * s, base + 30 * s], 180 + 22 * k, 192 + 22 * k, fill=RC[k % 6], width=max(6, int(14 * s)))
    if splash > 0:
        for k in range(10):
            a = math.pi + k * math.pi / 9; L_ = 180 * splash
            px, py = x + L_ * math.cos(a) * 1.4, base - 40 + L_ * math.sin(a) * 1.2
            d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=WATER, outline=(70, 150, 220), width=2)

# ---------------- the driveway ----------------
def sky(d):
    for y in range(0, 840, 4): c = min(235, int(165 + 70 * y / 620)); d.rectangle([0, y, W, y + 4], fill=(c - 40, min(255, c + 10), 255))
def make_drive():
    img = Image.new("RGB", (W, H), (150, 210, 255)); d = ImageDraw.Draw(img); sky(d)
    K.sun(d, 1760, 120, 70, 0.0)
    for (x, y, s) in ((300, 140, 0.6), (980, 90, 0.5), (1450, 170, 0.45)): K.cloud(d, x, y, s)
    # house + garage
    d.rectangle([60, 260, 900, 830], fill=(255, 235, 200), outline=OUTL, width=6)
    d.polygon([(30, 270), (480, 70), (930, 270)], fill=(200, 90, 80), outline=OUTL)
    d.rectangle([560, 440, 880, 830], fill=(245, 245, 250), outline=OUTL, width=6)
    for k in range(6): d.line([(560, 470 + 60 * k), (880, 470 + 60 * k)], fill=(200, 200, 210), width=4)
    d.rectangle([140, 470, 320, 640], fill=(170, 220, 255), outline=OUTL, width=6); d.line([(230, 470), (230, 640)], fill=(255, 255, 255), width=6)
    d.rectangle([380, 560, 500, 830], fill=(120, 170, 230), outline=OUTL, width=6); d.ellipse([470, 690, 490, 710], fill=YEL, outline=OUTL)
    # fence + bushes + tree
    for k in range(18):
        x = 940 + 55 * k; d.polygon([(x, 830), (x, 640), (x + 20, 615), (x + 40, 640), (x + 40, 830)], fill=(255, 255, 255), outline=OUTL)
    d.rectangle([930, 700, W, 718], fill=(255, 255, 255), outline=OUTL, width=3)
    BK.tree(d, 1650, 830, 1.0, (90, 180, 80))
    for x in (1050, 1300, 1840): BK.bush(d, x, 840, 0.8)
    hose_reel(d, 1000, 840)
    # lawn + driveway
    d.rectangle([0, 830, W, H], fill=(120, 200, 90)); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    d.polygon([(280, 832), (1380, 832), (1480, H), (180, H)], fill=(200, 200, 205), outline=OUTL)
    for k in range(5): d.line([(270 + 30 * k, 870 + 45 * k), (1390 + 20 * k, 870 + 45 * k)], fill=(185, 185, 192), width=3)
    K.flowers(d, W, 1040, 1075, seed=5, n=10)
    return img
DRIVE = make_drive()
CARX = 1180

TILE_KIND = ["street", "lemon", "street", "mail", "street", "lemon"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); sky(d)
    for (x, y, s) in ((300 + 400 * (i % 2), 140, 0.55), (1300, 110, 0.45)): K.cloud(d, x, y, s)
    for k in range(2):
        hx = 200 + 900 * k + 200 * (i % 2); col = [(255, 220, 180), (200, 230, 255), (230, 255, 210)][(i + k) % 3]
        d.rectangle([hx, 380, hx + 560, 820], fill=col, outline=OUTL, width=6); d.polygon([(hx - 30, 390), (hx + 280, 220), (hx + 590, 390)], fill=[(110, 150, 220), (200, 90, 80), (120, 180, 110)][(i + k) % 3], outline=OUTL)
        for j in range(2): d.rectangle([hx + 60 + 300 * j, 480, hx + 200 + 300 * j, 600], fill=(170, 220, 255), outline=OUTL, width=5)
        d.rectangle([hx + 240, 640, hx + 330, 820], fill=(150, 100, 60), outline=OUTL, width=5)
    if kind == "lemon":
        x = 1500; d.rectangle([x - 160, 650, x + 160, 830], fill=YEL, outline=OUTL, width=6)
        d.rectangle([x - 180, 520, x + 180, 560], fill=PINK, outline=OUTL, width=5); B.big_text(d, (x, 610), "LEMONADE", 46, BLUE, 1.0)
        for k in range(3): d.rectangle([x - 100 + 80 * k, 600, x - 60 + 80 * k, 650], fill=(255, 245, 160), outline=OUTL, width=3)
    for x in range(0, W, 480): BK.bush(d, x + 120, 840, 0.7)
    d.rectangle([0, 830, W, 900], fill=(120, 200, 90)); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    d.rectangle([0, 900, W, H], fill=(215, 215, 220)); d.line([(0, 900), (W, 900)], fill=OUTL, width=4)
    for k in range(8): d.line([(k * 260, 900), (k * 260 - 40, H)], fill=(190, 190, 198), width=3)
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
STREET = make_tile("street", 1)

# ---------------- audio ----------------
def bloop(mix, st, amp=0.2, n=3): S.tula_bloop_sfx(mix, st, amp, n)
def water(mix, a, b, amp=0.04, seed=1):
    t = a; rnd = random.Random(seed)
    while t < b: mix.pop(t, amp * (0.5 + rnd.random())); t += 0.07 + 0.05 * rnd.random()
def scrub(mix, a, b, amp=0.06):
    t = a
    while t < b: mix.add(t, S.whoosh(0.12, amp, True, seed=int(t * 10) % 40 + 1)); t += 0.22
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); mix.add(T + 1.6, whoa(2), 0.5, mouth="kid")
    for k in range(3): mix.thud(T + 6.8 + 0.4 * k, 0.15)
    mix.add(T + 10.2, B.word_yay(), 0.6, mouth="kid")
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
    ST.bed(mix, T, T + POP_U, "sneaky", 0.34)
    for k in range(3): bloop(mix, T + 0.6 + 1.1 * k, 0.16 + 0.03 * k, 2 + k)
    mix.riser(T + 3.2, 1.4, 0.12); mix.add(T + POP_U, S.whistle_slide(400, 1400, 0.4, 0.12)); water(mix, T + POP_U, T + POP_U + 0.8, 0.12)
    mix.boing(T + POP_U + 0.1, 0.4); mix.gong(T + POP_U + 0.2, 0.1)
    ST.bed(mix, T + POP_U + 0.4, T + 16, "happy", 0.34, 116); chimes(mix, T + 8.0, 0.12)
    for k in range(8): mix.pop(T + 7.2 + 0.12 * k, 0.12)
    mix.add(T + 13.6, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["tula"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 3: bloop(mix, L["t0"] + 2.4, 0.1, 3)
        if L["li"] == 2: water(mix, L["t0"] + 2.0, L["t0"] + 3.0, 0.06)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): squeak(mix, T + st, 0.12); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
WILD_U, SOAK_U = 3.2, 7.0
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + WILD_U, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    water(mix, T + 1.6, T + SOAK_U + 1.5, 0.06, 3); ST.bed(mix, T + WILD_U, T + SOAK_U + 1.0, "chase", 0.32)
    for k in range(5): mix.add(T + WILD_U + 0.7 * k, S.whistle_slide(500 + 200 * (k % 2), 900 - 200 * (k % 2), 0.4, 0.06))
    mix.add(T + SOAK_U, S.whoosh(0.8, 0.5, False, seed=12)); water(mix, T + SOAK_U, T + SOAK_U + 1.2, 0.2, 5); mix.add(T + SOAK_U + 0.2, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + SOAK_U + 1.6, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.tone(T + 15.0 + 0.3 * k, 1200 - 60 * k, 0.05, 0.05, "toy")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
GRAB2, SPIN2, STOP2 = 2.2, 3.6, 9.4
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + SPIN2, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    t = T + GRAB2
    while t < T + STOP2: mix.tone(t, 160 + 40 * ((t - T) / 7), 0.1, 0.05, "bass"); t += 0.1
    mix.riser(T + SPIN2, STOP2 - SPIN2, 0.12); mix.add(T + SPIN2 + 0.2, whoa(4), 0.8, mouth="papa"); ST.bed(mix, T + SPIN2, T + STOP2, "chase", 0.34)
    mix.thud(T + STOP2, 0.5); mix.boing(T + STOP2 + 0.1, 0.4)
    ST.bed(mix, T + STOP2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 11.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    scrub(mix, T + 1.4, T + 4.4, 0.08); water(mix, T + 5.4, T + 8.4, 0.06)
    chimes(mix, T + 9.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [860, 1080, 1300]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    squeak(mix, T + 10.6, 0.14); mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + POUR_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(int((GROW_U - POUR_U) / 0.15)): mix.tone(T + POUR_U + 0.15 * k, 300 - 6 * k, 0.1, 0.06, "bass")
    ST.bed(mix, T + GROW_U, T + BURST_U, "sneaky", 0.34, 100); mix.riser(T + GROW_U, BURST_U - GROW_U, 0.14)
    for k in range(int((BURST_U - GROW_U) / 0.12)): mix.pop(T + GROW_U + 0.12 * k, 0.05 + 0.1 * k / 30)
    mix.boing(T + BURST_U, 0.9); S.hit(mix, T + BURST_U, 0.6); mix.add(T + BURST_U + 0.1, whoa(), 0.8, mouth="papa")
    for k in range(14): mix.pop(T + BURST_U + 0.3 + 0.1 * k, 0.18)
    ST.bed(mix, T + BURST_U + 2.2, T + TUL3_U, "happy", 0.3, 112); mix.add(T + 10.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    bloop(mix, T + TUL3_U - 0.4, 0.2, 3); scrub(mix, T + TUL3_U, T + OFF_U, 0.1)
    chimes(mix, T + OFF_U + 0.2, 0.12); ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
FAN_U, BLOW_U, WRAP_U = 2.0, 4.4, 7.6
FANX = 1450
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + FAN_U, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    t = T + FAN_U
    while t < T + WRAP_U + 1.0: mix.add(t, S.whoosh(0.3, 0.06, False, seed=int(t * 7) % 30 + 1)); t += 0.25
    ST.bed(mix, T + BLOW_U, T + WRAP_U, "chase", 0.34)
    for k in range(4): mix.add(T + BLOW_U + 0.8 * k, S.whistle_slide(900, 500, 0.3, 0.06)); mix.thud(T + BLOW_U + 0.8 * k + 0.3, 0.2)
    mix.boing(T + WRAP_U, 0.5); ST.bed(mix, T + WRAP_U + 0.8, T + 19, "happy", 0.3, 116); mix.add(T + 10.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("RINSE first", 1.0, 3.0), ("a LITTLE soap", 3.6, 5.0), ("scrub in CIRCLES", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); bloop(mix, T + 0.2, 0.12, 2)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    water(mix, T + 1.4, T + 2.8, 0.05); scrub(mix, T + 5.4, T + 7.0, 0.06); bloop(mix, T + 18.8, 0.12, 2)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["tula"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): squeak(mix, ht, 0.1); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); plop(mix, T + HOPC_U + 0.7, 0.3)
    mix.add(T + ROLLC_U, S.whistle_slide(300, 900, 0.8, 0.1))
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); bloop(mix, T + 11.4, 0.18, 3); bloop(mix, T + 14.6, 0.16, 2)
POOL_U, BR_U, SPR_U, MAIL_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = POOL_U + PAPA_LAG; mix.boing(T + bu, 0.5); water(mix, T + bu + 0.9, T + bu + 1.4, 0.12)
    gu = BR_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = SPR_U + PAPA_LAG; water(mix, T + tu - 0.4, T + tu + 1.4, 0.08); mix.add(T + tu, S.whistle_slide(500, 1300, 1.0, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = MAIL_U + PAPA_LAG; bonk(mix, T + su, 0.7)
    bloop(mix, T + 39.4, 0.2, 3); mix.add(T + 39.8, S.whoosh(0.6, 0.3, True, seed=9)); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
POOLX = 1500
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    bloop(mix, T + JUMP_U - 0.4, 0.2, 2); mix.add(T + JUMP_U, S.whistle_slide(400, 1200, 1.0, 0.1)); mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    mix.boing(T + STOP_U + 0.3, 0.5); water(mix, T + STOP_U + 0.9, T + STOP_U + 1.6, 0.18)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
SHINE_U = 9.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + SHINE_U, "happy", 0.32, 112)
    water(mix, T + 1.0, T + 2.6, 0.05); scrub(mix, T + 3.0, T + 6.0, 0.07); water(mix, T + 6.2, T + 8.2, 0.06)
    mix.gong(T + SHINE_U, 0.15); chimes(mix, T + SHINE_U + 0.2, 0.16)
    for k in range(6): mix.tone(T + SHINE_U + 0.4 + 0.15 * k, 1800 + 150 * k, 0.08, 0.06, "glock")
    mix.add(T + SHINE_U + 0.8, B.word_yay(), 1.0, mouth="kid"); ST.bed(mix, T + SHINE_U + 1.0, T + 18, "happy", 0.34, 116)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): bloop(mix, T + k, 0.06, 2)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("C", "F", "G", "C"))
    e = L3[-1]["t1"]; ST.bed(mix, e, T + TL.dur["party"], "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); bloop(mix, e + 3.0, 0.16, 3); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_outro(mix, T):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    bloop(mix, T + 9.0, 0.16, 3)

MOUTH = {}

# ---------------- scene helpers ----------------
def tula_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("tula", "tula", x, feet, TS, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, tula=None):
    t = sc.t; br = math.sin(t * 2.2)
    if tula is None: tula = sc.te >= TL["meet"] + POP_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 520 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if tula: tula_at(sc, TX, FL, z=3, arm=30 + 8 * br, wiggle=0.2)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def car_under(sc, mud=1.0, shine=0.0, foam=0.0, x=CARX):
    t = sc.t; sc.under.append(lambda img, d: car(d, x, FL + 20, 1.0, mud, shine, t, foam))

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); Kd = sc.A["kid"]; P = sc.A["papa"]; car_under(sc)
    sc.under.append(lambda img, d: bucket(d, 980, FL + 10, 0.9))
    if u < 3.4: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.8 if u > 0.8 else None, look=(30, 0))
    if Kd.get("mouth") is None: Kd.pop("mouth", None)
    if 3.6 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.4 < u < 9.0: Kd.update(arm=170, arm_l=-170, brows=1)
    if u > 9.2: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Car Wash Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)
    if 1.0 < u < 3.0: sc.word("MUDDY!", 1300, 420, 140, BROWN, u - 1.0)

@v
def V_sub(sc): cast(sc, tula=False); car_under(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: bubbles(d, cx, cy + 40, 0.3, 5, 30, 4)
        elif k == 1: sponge(d, cx, cy, 0.7)
        elif k == 2: spray(d, cx - 40, cy - 20, 0.5, 0.4, 80, 8)
        elif k == 3: towel(d, cx, cy, 0.45)
        else: car(d, cx, cy + 30, 0.13, 0.0, 1.0, 0.3)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["SOAP", "SCRUB", "RINSE", "DRY", "SHINY!"][k], 36, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); car_under(sc)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 330, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1360, 600), "= SHINY CAR!", 90, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

MBX = 1000
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); P = sc.A["papa"]; Kd = sc.A["kid"]; car_under(sc, x=CARX + 250)
    sh = 6 * math.sin(u * 30) if 2.4 < u < POP_U else 0
    sc.under.append(lambda img, d: bucket(d, MBX + sh, FL + 10, 1.2, True, False, t, u < POP_U + 1))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, 10), brows=1 if 0.6 < u < POP_U + 1 else 0)
    if u < POP_U:
        if 0.6 < u < 2.2: sc.word("BLOOP!", MBX, 520, 100, TEAL, u - 0.6)
        if 2.2 < u < 4.0: sc.word("BLOOP, BLOOP!", MBX, 470, 110, TEAL, u - 2.2)
    else:
        q = u - POP_U
        if q < 0.6:
            fx, fy = arc((MBX, FL - 120), (MBX + 160, FL), q / 0.6, 380)
            tula_at(sc, fx, fy, arm=170, arm_l=-170, shock=True, z=6, noshadow=True)
            sc.over.append(lambda img, d: bubbles(d, MBX, FL - 200, t, 12, 160, 7))
            sc.word("SPLASH!", MBX, 330, 140, BLUE, q)
        else:
            hugk = clamp((u - 6.4) / 0.3) * (1 - clamp((u - 8.6) / 0.4))
            tula_at(sc, MBX + 160, FL, hug=hugk, laugh=6.4 < u < 9.0 or u > 12.6, arm=160 if u < 6.4 else 95, arm_l=-60, wink=10.0 < u < 10.8, wiggle=0.5)
            if 0.6 < q < 2.2: sc.word("WHO'S THAT?!", 960, 250, 120, PURP, q - 0.6)
            if 5.0 < u < 9.6: sc.ui.append(lambda img, d: ST.name_card(d, 1300, 200, "TULA", "the Octopus!", u - 5.0, TEAL))
            if 6.6 < u < 9.0: sc.word("EIGHT HUGS!", 1560, 620, 90, PINK, u - 6.6)
            if u > 12.6: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)
            if 7.2 < u < 9.0: sc.over.append(lambda img, d: [heart(d, MBX + 160 + 200 * math.cos(k * 0.8 + u), 520 + 80 * math.sin(k * 0.8 + u), 24) for k in range(8)])

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    q = clamp((t - L1[0]["t0"]) / (L1[-1]["t1"] - L1[0]["t0"])); car_under(sc, 1 - 0.5 * q)
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Tu = sc.A["tula"]; Tu.update(x=1500, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, wiggle=0.8)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 3: Tu.update(hug=0.8)
    sc.over.append(lambda img, d: bubbles(d, 1000, 700, t, 14, 700, 3))

CNT_X = [1380, 1450, 1520, 1590, 1660]
@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]; car_under(sc, 0.5)
    sc.A["papa"].update(x=560, look=(30, 10)); sc.A["kid"].update(x=240, look=(30, 10)); Tu.update(x=1520, wiggle=0.5)
    def five(img, d):
        for k, st in enumerate(COUNT_C):
            q = clamp((u - st) / 0.3)
            if q <= 0: continue
            ang = math.pi * (1.15 + 0.175 * k); r = 230
            sponge(d, 1520 + r * math.cos(ang) * 1.2 * q, FL - 230 + r * math.sin(ang) * q, 0.8, RC[k], 0.3 * math.sin(u * 3 + k))
    sc.over.append(five)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), 1520, 300, 110, TEAL, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: sponge(d, x, 100, 0.45, RC[k])
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 sponges!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Tu.update(laugh=True, hug=0.7)

# ---------------- TRY 1: the wild hose -> WET PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; car_under(sc, 0.5)
    badge_ui(sc, 1, "THE HOSE!", BLUE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Tu.update(x=1700)
    px = PX + (60 * math.sin((u - WILD_U) * 4) if WILD_U < u < SOAK_U else 0); P.update(x=px, mirror=True)
    hy = B.head_y(PS, FL)
    if u < SOAK_U + 0.6:
        wl = clamp((u - WILD_U) / 0.5) if u > WILD_U else 0
        nx = px + 160 + wl * 160 * math.sin(u * 7); ny = FL - 260 + wl * 140 * math.cos(u * 5)
        if u > SOAK_U - 0.6: nx, ny = px + 60, hy - 120
        pts = [(1000, FL - 30), (900, FL + 30), (px + 60, FL - 40), (nx, ny)]
        sc.under.append(lambda img, d: hose(d, pts, t))
        if u > 1.6:
            ang = -0.2 + wl * 2.4 * math.sin(u * 6) if u < SOAK_U - 0.6 else -math.pi / 2 - 0.4
            sc.over.append(lambda img, d: spray(d, nx, ny, ang, t, 420, 16))
        P.update(arm=95 + (40 * math.sin(u * 7) if wl else 0), arm_l=-60, look=(40, 0))
        if WILD_U < u < SOAK_U:
            P.update(brows=1, mouth=0.9, tilt=10 * math.sin(u * 6)); Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
            if u < WILD_U + 1.6: sc.word("WIGGLE!", 960, 300, 120, GREEN, u - WILD_U)
        if u >= SOAK_U - 0.6: P.update(look=(0, -40), mouth=1.0, brows=1)
        if SOAK_U < u < SOAK_U + 1.0: sc.word("SPLOOSH!", px, 260, 150, BLUE, u - SOAK_U); sc.shake = 8 * (1 - (u - SOAK_U))
    else: sc.under.append(lambda img, d: hose(d, [(1000, FL - 30), (900, FL + 30), (px + 200, FL + 10)], t))
    if u > SOAK_U:
        sc.wet = True; q = u - SOAK_U
        if 2.6 < q < 5.6: sc.word("WET PAPA!", 1150, 250, 130, BLUE, q - 2.6)
        P.update(brows=1 if q < 4 else 0, arm=60, arm_l=-60, laugh=u > 18.4)
        if q > 3.6: cheer(sc, "kid", u) if q < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.4: Tu.update(laugh=True, hug=0.6)
        if u > 18.4: P.update(arm=150, arm_l=-150)

# ---------------- TRY 2: the spinning brush -> SPINNY PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; car_under(sc, 0.4)
    badge_ui(sc, 2, "SUPER BRUSH!", PINK, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Tu.update(x=1700)
    hy = B.head_y(PS, FL)
    if u < SPIN2:
        P.update(x=760, arm=95, arm_l=-60, look=(40, 0), laugh=u < 2.0)
        on = u > GRAB2; sc.over.append(lambda img, d: spin_brush(d, 960, FL - 260 + (6 * math.sin(u * 50) if on else 0), t, 1.0, on))
        if on: sc.word("BZZZZ!", 980, 420, 100, PINK, u - GRAB2)
    elif u < STOP2:
        q = u - SPIN2; sp = 4 + 10 * min(1, q / 2)
        P.update(x=760 + 80 * math.sin(q * 2), mirror=int(q * sp) % 2 == 0, arm=170, arm_l=-170, mouth=0.9, brows=1, feet=FL - abs(math.sin(q * 6)) * 40)
        bx = P["x"] + 200 * math.cos(q * sp); by = hy + 100 + 60 * math.sin(q * sp)
        sc.over.append(lambda img, d: spin_brush(d, bx, by, t, 1.0, True))
        sc.over.append(lambda img, d: [d.arc([P["x"] - 260, hy - 80, P["x"] + 260, hy + 300], (q * 600 + 120 * j) % 360, (q * 600 + 120 * j + 70) % 360, fill=(255, 255, 255), width=12) for j in range(3)])
        if q < 1.6: sc.word("WHOA!", 960, 260, 140, ORANGE, q)
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9); Tu.update(look=(int(-40 * math.cos(u * 2)), 0))
    else:
        q = u - STOP2; P.update(x=760, brows=1 if q < 3 else 0, arm=60, arm_l=-60, tilt=12 * math.sin(q * 3) * max(0, 1 - q / 4), laugh=q > 7)
        sc.under.append(lambda img, d: spin_brush(d, 1000, FL - 20, t, 0.9, False))
        if q < 4.0: sc.over.append(lambda img, d: ST.dizzy(d, 760, hy - 260, t, 100, 5))
        if 1.6 < q < 4.6: sc.word("SPINNY PAPA!", 1150, 250, 120, PINK, q - 1.6)
        if q > 1.2: cheer(sc, "kid", u) if q < 3.4 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 3.6: Tu.update(laugh=True, hug=0.6)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]; Tu.update(x=1550); car_under(sc, 0.4, 1.0 if u > 9.4 else 0.0)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "SCRUB!", 160, PINK, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "RINSE!", 160, BLUE, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 10))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "SHINE!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "WASH WITH US!", u + 0.6, TEAL, y=300))
    for nm in ("kid", "papa", "tula"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=95 + 50 * math.sin(u * 12), arm_l=-60 - 30 * math.sin(u * 12))
        if 5.4 < u < 8.4: a_.update(arm=150 + 20 * math.sin(u * 8), arm_l=-60, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))
    if 5.4 < u < 8.4: sc.over.append(lambda img, d: spray(d, 960, 420, 0.4, t, 360, 14))

# ---------------- which sponge is Froggy? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Tu = sc.A["tula"]; car_under(sc, 0.4, x=CARX + 300)
    sc.A["papa"].update(x=620, look=(40, 20)); Tu.update(x=1720, look=(-30, 20)); sc.A["kid"].update(look=(40, 20))
    sq = 10.4 < u < 11.0
    def sp3(img, d):
        for i, x in enumerate(FRX):
            if i == 1 and u > 2.0 and u < 11.6: continue
            sponge(d, x, FL - 40 - (12 if (sq and i == 0) else 0), 1.6, (80, 190, 90))
    sc.mid.append(sp3)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6:
        F.update(x=FRX[1], feet=FL + 5, z=2, rot=0.0)
        sc.over.append(lambda img, d: d.rectangle([FRX[1] - 90, FL - 100, FRX[1] + 90, FL - 20], fill=(80, 190, 90), outline=OUTL, width=6))
    else:
        F.update(x=FRX[1], feet=FL + 5 - 90 * math.sin(math.pi * clamp((u - 11.6) / 0.5)), z=6)
        sc.word("RIBBIT!", FRX[1], 470, 110, GREEN, u - 11.6)
    if 4.0 < u < 7.0: sc.word("SQUISH, SQUISH!", 1080, 300, 100, GREEN, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which one is Froggy?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], FL - 230, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 30))
    if sq: sc.word("SQUEAK!", FRX[0], 600, 100, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: ALL the soap -> FOAM MOUNTAIN, FOAM PAPA (hook) ----------------
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]
    badge_ui(sc, 3, "ALL THE SOAP!", PURP, None if u < 20.0 else False)
    Kd.update(x=220, look=(30, -10)); sc.A["frog"].update(x=400); Tu.update(x=1740)
    fk = 0.0 if u < GROW_U else (0.25 + 0.75 * clamp((u - GROW_U) / (BURST_U - GROW_U))) if u < BURST_U else (1.6 if u < TUL3_U else 1.6 * (1 - clamp((u - TUL3_U) / (OFF_U - TUL3_U))))
    car_under(sc, 0.3, 0.0, min(1.0, fk))
    if fk > 1.0: sc.under.append(lambda img, d: foam_pile(d, 960, FL + 30, 2.2 * (fk - 0.6) / 1.0, t, 6))
    hy = B.head_y(PS, FL)
    if u < GROW_U:
        P.update(x=820, arm=150, arm_l=-60, look=(40, 30), laugh=u < POUR_U)
        sc.over.append(lambda img, d: d.rounded_rectangle([880, hy + 20, 960, hy + 200], radius=18, fill=PINK, outline=OUTL, width=5))
        if u > POUR_U: sc.over.append(lambda img, d: [d.ellipse([960 + 6 * k, hy + 210 + 40 * k - 10, 980 + 6 * k, hy + 230 + 40 * k], fill=PINK) for k in range(6)])
        if u > POUR_U: sc.word("GLUG, GLUG!", 1250, 470, 100, PINK, u - POUR_U)
    elif u < BURST_U:
        P.update(x=820, arm=60, arm_l=-60, brows=1, mouth=0.7, look=(40, 0))
        sc.over.append(lambda img, d: bubbles(d, CARX, FL - 300, t, int(6 + 14 * fk), 400, 5))
        if u > 3.8: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
        if u > 5.0: sc.word("BUBBLES!", 1200, 260, 120, BLUE, u - 5.0)
    elif u < OFF_U:
        q = u - BURST_U
        P.update(x=820, z=6); sc.foamman = True
        if q < 0.9: sc.word("WHOOMP!", 960, 220, 170, BLUE, q); sc.shake = 12 * (1 - q / 0.9); sc.flash = 0.4 * (1 - q / 0.3) if q < 0.3 else 0.0
        if 1.4 < q < 4.4 and not sc.hook: sc.word("FOAM PAPA!", 1300, 250, 130, BLUE, q - 1.4)
        if q > 2.0: cheer(sc, "kid", u) if u < 11.6 else Kd.update(arm=150, arm_l=-150, laugh=True)
        if u > TUL3_U - 0.6:
            Tu.update(x=1100 + 80 * math.sin(u * 4), hug=1.0, wiggle=1.0, laugh=True, z=7)
            if u > TUL3_U: sc.word("SCOOP, SCOOP!", 1250, 330, 100, TEAL, u - TUL3_U)
            sc.foamman = u < OFF_U - 0.4
    else:
        q = u - OFF_U; sc.beard = True
        P.update(x=820, arm=150, arm_l=-150, laugh=q > 1.6)
        tula_at(sc, 1150, FL, hug=0.8 if q < 1.4 else 0.0, arm=170, arm_l=-60, laugh=True)
        if 3.4 < q < 6.4: sc.word("BUBBLE BEARD!", 1150, 250, 110, PURP, q - 3.4)
        if q > 3.8: cheer(sc, "kid", u)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; car_under(sc, 0.3); sc.beard = True
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: the big fan -> TOWEL PAPA ----------------
TOWELS = [(1500, 560, PINK), (1600, 600, (110, 190, 250)), (1700, 560, YEL), (1800, 600, (150, 220, 150))]
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; car_under(sc, 0.2)
    badge_ui(sc, 4, "THE BIG FAN!", ORANGE, None if u < 17.0 else False)
    Kd.update(x=200); sc.A["frog"].update(x=330); Tu.update(x=1240, look=(30, 0))
    on = u > FAN_U; px = 640; P.update(x=px)
    sc.mid.append(lambda img, d: fan(d, 960, FL + 10, t, on))
    sc.under.append(lambda img, d: d.line([(1440, 520), (1900, 520)], fill=OUTL, width=4))
    hy = B.head_y(PS, FL)
    def towels(img, d):
        for k, (x0, y0, col) in enumerate(TOWELS):
            tk = BLOW_U + 0.8 * k
            if u < tk: towel(d, x0, y0, 1.0, col, 0.1 * math.sin(t * 4 + k) * (1 if on else 0)); continue
            q = clamp((u - tk) / 0.6)
            if q < 1: x = x0 + (px - x0) * ease(q); y = y0 + (hy - 120 + 110 * k - y0) * q - 200 * math.sin(math.pi * q); towel(d, x, y, 1.0, col, q * 8)
    sc.over.append(towels)
    if on and u < WRAP_U: sc.over.append(lambda img, d: [d.line([(1100 + 120 * k, 400 + 60 * k), (1300 + 120 * k, 380 + 60 * k)], fill=(255, 255, 255), width=8) for k in range(4)])
    if u < FAN_U: P.update(arm=150, arm_l=-40, laugh=True)
    elif u < WRAP_U:
        P.update(arm=95, arm_l=-60, brows=1, mouth=0.7, look=(40, 0))
        if u < FAN_U + 1.6: sc.word("WHOOOSH!", 1300, 300, 120, BLUE, u - FAN_U)
        if u > BLOW_U: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
        sc.towelk = sum(1 for k in range(4) if u > BLOW_U + 0.8 * k + 0.6)
    else:
        q = u - WRAP_U; sc.towelk = 4
        if q < 1.0: sc.word("FLOMP!", px, 300, 140, PINK, q)
        if 1.4 < q < 4.4: sc.word("TOWEL PAPA!", 1150, 250, 120, PINK, q - 1.4)
        P.update(arm=150 + 20 * math.sin(q * 4), arm_l=-150, tilt=6 * math.sin(q * 3))
        if q > 2.0: cheer(sc, "kid", u) if q < 4.0 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.0: Tu.update(laugh=True, hug=0.7)
        if q > 9.6: sc.towelk = 4 - int(clamp((q - 9.6) / 1.4) * 4)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); car_under(sc, 0.2)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["tula"].update(look=(-10, 20), brows=2, x=1600)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30); sc.A["frog"].update(x=230)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]; P = sc.A["papa"]; Kd = sc.A["kid"]; car_under(sc, 0.2)
    Tu.update(x=1600, arm=150, arm_l=-40, look=(-10, 10)); P.update(x=700, look=(30, 10)); Kd.update(x=300)
    def steps(img, d):
        if u > 10.6: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 40, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    sc.ui.append(steps)
    if 1.0 < u < 3.6: sc.over.append(lambda img, d: spray(d, 1450, FL - 300, math.pi + 0.3, t, 380, 12)); Tu.update(arm=95)
    elif 3.6 <= u < 5.4: sc.over.append(lambda img, d: bubbles(d, 1350, FL - 200, t, 4, 60, 2)); Tu.update(arm=95, laugh=True)
    elif 5.4 <= u < 7.4:
        cx_, cy_ = 1280 + 60 * math.cos(u * 8), FL - 180 + 40 * math.sin(u * 8)
        sc.over.append(lambda img, d: sponge(d, cx_, cy_, 0.9, YEL, u * 2)); sc.word("CIRCLES!", 1300, 400, 90, TEAL, u - 5.4)
    elif 7.4 <= u < 10.6: Tu.update(hug=1.0, laugh=True)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Tu.update(laugh=True, hug=0.6, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    car_under(sc, 0.2 * (1 - n / 10), n / 10)
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["tula"].update(x=1650, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, wiggle=0.8, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9:
            x, y = CARX - 280 + 62 * k, FL - 120 - 60 * (k % 2)
            sc.word(str(k + 1), x, 400, 100, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
            sc.over.append(lambda img, d, x=x, y=y, q=t - ht: B.star(d, x, y, 40 * pop(q, 0.3), (255, 255, 220)))
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: B.star(d, x, 94, 22, YEL)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the wheeled bucket down the driveway ----------------
TRB = 1000
def bk_x(u): return TRB + (0 if u < ROLLC_U else 70 * (u - ROLLC_U) ** 2 + 90 * (u - ROLLC_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Tu = sc.A["tula"]; car_under(sc, 0.0, 0.6, x=CARX + 300)
    Tu.update(x=1750); x = bk_x(u)
    if u < 2.0: cheer(sc, "kid", u)
    elif HOPC_U <= u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), (x, FL - 160), (u - HOPC_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 300:
        sc.mid.append(lambda img, d: bucket(d, x, FL + 10, 1.0, True, True, t, False))
        if u > HOPC_U + 0.9: F.update(x=x, feet=FL - 160 + 4 * math.sin(t * 10), z=7, noshadow=True, s=0.45)
        if ROLLC_U < u: sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, x - 160, FL - 80, 1, 2, 100))
    else: F.update(nodraw=True)
    if ROLLC_U < u < ROLLC_U + 1.4: sc.word("WHEEE!", 1300, 300, 130, RED, u - ROLLC_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: Tu.update(hug=1.0, laugh=True)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=520 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        Tu.update(x=1750 + 400 * ease(clamp((u - 14.4) / 1.0)), wiggle=1.0, mirror=False)

# ---------------- chase down the street ----------------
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
def frog_bucket(sc, x, t):
    sc.mid.append(lambda img, d: bucket(d, x, FL + 10, 1.0, True, True, t))
    sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, x - 160, FL - 80, 1, 2, 100))
    return sc.actor("frog", "frog", x, FL - 160 + 4 * math.sin(t * 10), 0.45, z=7, noshadow=True)
def low_branch(d, x, t):
    d.rectangle([x + 300, 200, x + 380, FL], fill=(150, 100, 60), outline=OUTL, width=6)
    d.polygon([(x + 330, 520), (x - 380, 600 + 10 * math.sin(t * 2)), (x - 380, 640), (x + 330, 580)], fill=(150, 100, 60), outline=OUTL)
    for k in range(7): BK.bush(d, x - 340 + 110 * k, 640 + 10 * math.sin(t * 2 + k), 0.5)
    for (bx, by, s) in ((x + 340, 230, 1.6), (x + 200, 300, 1.2)):
        d.ellipse([bx - 180 * s / 1.6, by - 150 * s / 1.6, bx + 180 * s / 1.6, by + 150 * s / 1.6], fill=(90, 180, 80), outline=OUTL, width=6)
def sprinkler(d, x, t):
    d.ellipse([x - 300, FL - 10, x + 300, FL + 50], fill=(150, 210, 255), outline=(90, 160, 230), width=4)
    d.rectangle([x - 16, FL - 60, x + 16, FL + 10], fill=(90, 160, 90), outline=OUTL, width=4)
    a = 1.2 * math.sin(t * 2)
    for k in range(8): spray(d, x, FL - 60, -math.pi / 2 + a + (k - 4) * 0.12, t + k * 0.1, 300, 4)
def mailbox(d, x, k):
    d.rectangle([x - 10, 640, x + 10, FL], fill=(150, 100, 60), outline=OUTL, width=4)
    tilt = 0.4 * k
    d.rounded_rectangle([x - 90, 560 - 20 * k, x + 90, 650 - 20 * k], radius=40, fill=(70, 120, 220), outline=OUTL, width=6)
    d.rectangle([x + 70, 520 - 40 * k, x + 84, 590 - 20 * k], fill=RED, outline=OUTL, width=3)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_bk(u); frog_bucket(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(POOL_U); bu = POOL_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: kiddie_pool(d, xb, FL + 10, 1.0, t, clamp(u - bu - 0.9) if u > bu + 0.9 else 0))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, TEAL, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(BR_U); gu = BR_U + PAPA_LAG
    if -700 < xg < W + 700: sc.mid.append(lambda img, d: low_branch(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(SPR_U); tu = SPR_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: sprinkler(d, xw, t))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 200, 240, 120, BLUE, u - tu + 0.2)
    xs = at(MAIL_U); su = MAIL_U + PAPA_LAG
    if -500 < xs < W + 500:
        dk = clamp((u - su) / 0.3) * (1 - clamp((u - su - 0.6) / 0.6)); sc.mid.append(lambda img, d: mailbox(d, xs + 60, dk))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.5: sc.pothat = True
    tx = PXC + 330 + 20 * math.sin(u * 2); tkw = dict(wiggle=1.0, mirror=False, z=3)
    if 39.4 < u:
        tkw["hug"] = clamp((u - 39.4) / 0.4); tkw["z"] = 7
        if u < 41.0: sc.word("LONG ARMS... GOT IT!", 1250, 250, 80, TEAL, u - 39.4)
    tula_at(sc, tx, FL - abs(math.sin(u * 9)) * 20, **tkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: TY.ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT BUCKET!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_bk(min(u + 2.0, 44.0)), WX + 300); frog_bucket(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.pothat = True
    tula_at(sc, PXC + 330, FL, wiggle=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: bucket(d, cx, cy + 70 * s, 0.5 * s, True, False, 0.3, False); bubbles(d, cx, cy - 10, 0.4, 4, 40, 2)
        elif i == 1: d.ellipse([cx - 70 * s, cy - 30 * s, cx + 70 * s, cy + 50 * s], fill=MUD, outline=OUTL, width=4)
        else:
            d.rounded_rectangle([cx - 30 * s, cy - 70 * s, cx + 30 * s, cy + 70 * s], radius=int(12 * s), fill=RED, outline=OUTL, width=4)
            d.rectangle([cx - 14 * s, cy - 92 * s, cx + 14 * s, cy - 70 * s], fill=(255, 255, 255), outline=OUTL, width=3)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What makes the car clean?", 86, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Soap & water"), ("B", "Mud"), ("C", "Ketchup")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "SOAP and WATER!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "street"
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (POOLX - 420 - 1100) * (1 - (1 - q) ** 2)
    else: bx = POOLX - 420
    spl = clamp((u - STOP_U - 0.9) / 0.6) * (1 - clamp((u - STOP_U - 1.6) / 0.6))
    sc.under.append(lambda img, d: kiddie_pool(d, POOLX, FL + 10, 1.0, t, spl))
    sc.mid.append(lambda img, d: bucket(d, bx, FL + 10, 1.0, True, True, t))
    top = (bx, FL - 160)
    if u < STOP_U + 0.3: sc.actor("frog", "frog", top[0], top[1], 0.45, z=7, noshadow=True)
    else:
        q = u - STOP_U - 0.3; fx, fy = arc(top, (POOLX, FL - 20), clamp(q / 0.6), 260)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 20 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45 if q < 0.6 else FS, z=6, noshadow=True)
        if 0.6 < q < 1.8: sc.word("SPLASH!", POOLX, 300, 120, BLUE, q - 0.6)
        if 1.8 < q < 3.8: sc.word("POOL PARTY!", 960, 300, 100, GREEN, q - 1.8)
    if u < GRAB_U: tula_at(sc, 200 + (bx - 420) * ease(u / GRAB_U), FL - 30 * abs(math.sin(u * 16)), mirror=False, wiggle=1.0, z=7, hug=clamp((u - GRAB_U + 0.5) / 0.4))
    else: tula_at(sc, bx - 240, FL, mirror=False, arm=95 if u < STOP_U else 150, arm_l=-95 if u < STOP_U else -150, laugh=u > STOP_U + 1.0, hug=0.8 if u > 14.0 else 0.0, z=7)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1100, 380, 100, TEAL, u - GRAB_U)
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.pothat = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 600 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, TULA, GO!", u + 0.6, TEAL, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]
    P.update(x=560); Kd.update(x=260); Tu.update(x=1640); sc.A["frog"].update(x=420)
    car_under(sc, 0.3 * (1 - clamp((u - 3.0) / 3.0)), clamp((u - SHINE_U) / 0.5))
    if u < SHINE_U:
        for nm in ("kid", "papa", "tula"): sc.A[nm].update(arm=95 + 45 * math.sin(u * 9 + len(nm)), arm_l=-60, look=(30, 20) if nm != "tula" else (-30, 20))
        if 1.0 < u < 2.6: sc.over.append(lambda img, d: spray(d, 1450, FL - 280, math.pi + 0.2, t, 380, 14)); sc.word("RINSE!", 1000, 230, 100, BLUE, u - 1.0)
        if 3.0 < u < 6.0: sc.word("CIRCLES!", 1000, 230, 100, PINK, u - 3.0); sc.over.append(lambda img, d: bubbles(d, CARX, FL - 260, t, 10, 300, 6))
        if 6.2 < u < 8.2: sc.over.append(lambda img, d: spray(d, 1450, FL - 280, math.pi + 0.2, t, 380, 14))
    else:
        q = u - SHINE_U
        if q < 1.0: sc.word("SPARKLE!", 1180, 300, 150, YEL, q)
        for nm in ("kid", "papa"): cheer(sc, nm, u)
        Tu.update(hug=1.0, laugh=True, feet=hop(u, 5, 30))
        if q > 3.8: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "TA-DA!", 160, pop(q - 3.8, 0.3)))
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, q * 0.6, 40, seed=3))

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); car_under(sc, 0.0, 1.0)
    for i, (nm, x) in enumerate((("kid", 300), ("papa", 700), ("tula", 1650))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (14 if st % 2 else 0))
    sc.A["tula"].update(wiggle=1.0, hug=0.5 + 0.5 * math.sin(u * 4))
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.over.append(lambda img, d: bubbles(d, 960, 800, t, 16, 900, 8))
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "WIGGLE DANCE!", u + 0.4, TEAL, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 1300, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); car_under(sc, 0.0, 1.0)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        sc.A[nm].update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["tula"].update(x=1650 + 60 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, hug=0.5 + 0.5 * sw, laugh=True, wiggle=1.0)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: bubbles(d, 960, 700, t, 12, 900, 9))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BUBBLE PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); car_under(sc, 0.0, 1.0)
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["tula"].update(x=1650, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, wiggle=0.5)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Tula will be back! EIGHT HUGS!", 70, TEAL, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["tula"].update(hug=1.0)

# ---------------- render ----------------
def beard(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k in range(7):
        bx = x - 90 + 30 * k; by = hy + 150 + 30 * math.sin(k * 1.3); r = 34 + 6 * (k % 3)
        d.ellipse([bx - r - 3, by - r - 3, bx + r + 3, by + r + 3], fill=(170, 200, 230)); d.ellipse([bx - r, by - r, bx + r, by + r], fill=FOAM)
    top = hy - 200 * s
    for k in range(3): d.ellipse([x - 70 + 50 * k - 40, top - 30 - 20 * (k == 1), x - 70 + 50 * k + 40, top + 40], fill=FOAM, outline=(170, 200, 230), width=3)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "drive"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.wet = False; sc.foamman = False; sc.beard = False; sc.towelk = 0; sc.pothat = False
    V[beat](sc)
    if sc.bg == "drive": img = DRIVE.copy()
    elif sc.bg == "street": img = STREET.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 20 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (90, 150, 70))
    for a in acts:
        if a.get("nodraw"): continue
        if a["kind"] == "papa" and sc.foamman: foam_snowman(d, a, t); continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.wet: drips(d, a, t)
            if sc.beard: beard(d, a, t)
            if sc.towelk >= 4: towel_mummy(d, a)
            elif sc.towelk > 0:
                hy = B.head_y(a["s"], a["feet"])
                for k in range(sc.towelk): d.rounded_rectangle([a["x"] - 200, hy + 210 - 110 * k - 60, a["x"] + 200, hy + 210 - 110 * k + 60], radius=30, fill=TOWELS[k][2], outline=OUTL, width=6)
            if sc.pothat: pot_hat(d, a)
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
                if who == "papa" and (sc.beard or sc.pothat or sc.foamman or sc.towelk): hy -= 120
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
        img = ST.hook_ui(img, t, "FOAM PAPA!", BLUE, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _drive_bg(cx, cy, blur=3):
    img = DRIVE.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """FOAM PAPA?! - a giant foam snowman Papa, the car buried in bubbles, Tula hugging, Barsy laughing."""
    img = _drive_bg(900, 560); d = ImageDraw.Draw(img)
    car(d, 1400, 1080, 1.3, 0.2, 0.0, 0.3, 1.0)
    foam_snowman(d, dict(x=860, feet=1180, s=0.95), 0.4)
    bubbles(d, 960, 700, 0.3, 24, 900, 4)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 230, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.tula_sticker(img, 0.55, 1650, 1080, 14, t=0.3, hug=1.0, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FOAM", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), BLUE])
    B.bubble(d, 1640, 90, "WHOOMP!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """WHO'S THAT?! - Tula bursting out of the bucket with a splash, everyone shocked."""
    img = _drive_bg(1000, 520); d = ImageDraw.Draw(img)
    bucket(d, 1000, 1080, 1.8, True); spray(d, 1000, 760, -math.pi / 2, 0.2, 380, 20)
    S.tula_sticker(img, 0.62, 1000, 840, 14, t=0.2, arm=170, arm_l=-170, shock=True); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-60, mirror=True), 380, 1180, 14); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mouth=1.0, brows=1, arm=170, arm_l=-170), 1640, 1120, 12, rot=-6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHO'S", "THAT?!"], 330, 30, [190, 190], [(255, 255, 255), TEAL])
    B.bubble(d, 1700, 90, "BLOOP!", PURP, 1.1)
    return S.thumb_save(img, path)
def thumb_c(path):
    """WET PAPA - the wild hose spraying Papa, Tula holding 8 sponges."""
    img = _drive_bg(960, 540); d = ImageDraw.Draw(img)
    car(d, 1450, 1080, 1.2, 0.6)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170), 820, 1180, 14, rot=8); d = ImageDraw.Draw(img)
    drips(d, dict(x=820, feet=1180, s=0.95), 0.3); spray(d, 1200, 300, math.pi - 0.3, 0.3, 500, 24)
    hose(d, [(1500, 1080), (1350, 900), (1250, 500), (1200, 300)], 0.0)
    S.tula_sticker(img, 0.5, 1720, 1080, 14, t=0.3, laugh=True, hug=0.8); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WET", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), BLUE])
    B.bubble(d, 1680, 90, "SPLOOSH!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_b(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_car_wash_mix_up", (W, H))
