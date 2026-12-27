"""Papa's Pancake Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-21, second long video of the day, with TULA THE OCTOPUS).
Setting: a sunny American breakfast kitchen (yellow walls, morning window, stove with a frying pan, fridge, back door) and a
scrolling chase through the BACKYARD (sandbox, swing set, garden, puddles, a big tree, picnic blanket).
Story: tummy rumble -> PLAN flour / milk / egg / mix / flip = PANCAKES -> knock knock, bloop-bloop: Tula comes for breakfast
with blueberries -> SONG 1 "Flip-Flop Pancakes" -> 5 blueberries make a smiley pancake (count) -> TRY 1 the flour bag goes
POOF = FLOUR PAPA (achoo!) -> TRY 2 egg juggling, CRACK = EGG HAT PAPA -> call & response (MIX! FLIP! YUM!) -> which pancake
is Froggy hiding under? -> TRY 3 the BIG flip: the pancake sticks to the ceiling... and drops on Papa = PANCAKE PAPA (hook)
-> sub BONK -> TRY 4 too much syrup: plates stuck to his hands = STICKY PAPA -> sad -> Tula: MEASURE / crack GENTLY / SMALL
flips / TOGETHER -> SONG 2 "Ten Tall Pancakes" -> TWIST a pancake rolls away like a wheel with Froggy on top -> CHASE in the
backyard (sandbox HOP, swing DUCK, puddle SLIDE, tree BONK + bird-nest hat) -> QUIZ "What goes on top of pancakes?" -> Tula
catches the pancake with a plate, Froggy lands on the picnic blanket -> cook together: TEN-pancake TA-DA -> flip-flop dance
-> reprise party -> outro.
Hook (first 5 s): the pancake drops off the ceiling onto Papa = PANCAKE PAPA! -> "How did THIS happen?!"."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import bike as BK
import cookies as CK
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk, plop, clack, squeak = TY.whoa, TY.chimes, TY.bonk, TY.plop, TY.clack, TY.squeak
achoo, splat, poof, ding = CK.achoo, CK.splat, CK.poof, CK.ding

W, H = 1920, 1080
FL = 950
PX, PS = 700, 0.74
BX, KS = 300, 0.62
FX, FS = 480, 0.5
TX, TS = 1500, 0.42
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 140, 155); PINK = (240, 100, 160); BROWN = (150, 95, 55)
CAKE = (240, 180, 90); CAKE2 = (205, 135, 60); SYRUP = (170, 95, 30); BERRY = (70, 80, 190); BUTTER = (255, 235, 130)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]

mel = S.mel
SONG1 = [
    mel("Pan ~cakes in the morn ~ing sun,", "E5 D5 C5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Mix and pour, it's so much fun!", "F5 E5 D5 F5 A5 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Flip it, flop it, up it goes,", "C6 A5 B5 G5 A5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Gold ~en yum ~my, Tu ~la knows!", "E5 G5 F5 A5 G5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("But ~ter, ber ~ries, syr ~up too,", "G5 G5 A5 A5 B5 B5 C6", ".5 .5 .5 .5 1 1 4"),
    mel("One for me and one for you!", "A5 G5 F5 E5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Stack them high and say hoo ~ray,", "E5 F5 G5 A5 B5 C6 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Pan ~cake par ~ty, yum, all day!", "A5 G5 E5 F5 D5 B4 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, pan ~cakes on the plate,", "C5 D5 E5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, stack them, this is great!", "D5 E5 F5 A5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, flip ~ping high and low,", "E5 F5 G5 B5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Tu ~la wig ~gles, here we go!", "G5 A5 B5 C6 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the stack is tall,", "C6 B5 A5 G5 A5 B5 C6", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, don't let them fall!", "A5 G5 F5 E5 F5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Ten tall pan ~cakes, one, two, three,", "G5 E5 C6 A5 G5 A5 B5", ".5 .5 .5 .5 1 1 4"),
    mel("Yum ~my break ~fast, you and me!", "C6 G5 A5 E5 F5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Break ~fast time with Tu ~la, yay!", "A5 G5 E5 F5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 110, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 14.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 18.0), ("dance", 15.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
FLIP_U, CEIL_U, DROP_U, TUL3_U, OFF_U = 2.0, 2.8, 6.8, 13.0, 14.4          # try3
HOOK_BEAT, HOOK_U = "try3", DROP_U - 0.5
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Grrr! My tummy is rumbling!"), ("open", 3.8, "papa", "Pancake time!"), ("open", 6.6, "kid", "Yay! Big fluffy pancakes!"),
    ("open", 9.4, "papa", "Easy! Watch me!"),
    ("plan", 0.6, "papa", "Flour, milk and an egg..."), ("plan", 4.6, "kid", "...mix and flip!"), ("plan", 8.6, "star", "Yummy pancakes!"),
    ("meet", 0.8, "kid", "Knock, knock? Who's there?"), ("meet", 3.6, "tula", "Bloop-bloop! It's me!"), ("meet", 6.0, "tula", "Eight arms... EIGHT HUGS!"),
    ("meet", 9.0, "tula", "I brought blueberries!"), ("meet", 11.6, "kid", "Hi, Tula!"),
    ("count", 0.6, "tula", "Let's make a happy face!"), ("count", 9.0, "kid", "FIVE blueberries!"),
    ("try1", 0.6, "papa", "Flour! Easy!"), ("try1", 3.4, "kid", "Papa, not so fast!"), ("try1", 7.6, "tula", "A FLOUR PAPA!"),
    ("try1", 11.0, "kid", "Papa is a snowman!"), ("try1", 14.6, "papa", "Ah... ah..."), ("try1", 17.6, "kid", "Bless you, Papa!"),
    ("try2", 0.6, "papa", "Eggs! I can juggle!"), ("try2", 3.6, "kid", "Papa, be careful!"), ("try2", 8.6, "kid", "Papa has an egg hat!"),
    ("try2", 11.4, "tula", "I caught two!"), ("try2", 15.0, "papa", "Egg-cellent..."), ("try2", 17.8, "kid", "Silly Papa!"),
    ("callresp", 0.6, "tula", "Cook with us!"), ("callresp", 4.6, "tula", "Now FLIP!"), ("callresp", 8.6, "kid", "And YUM!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "tula", "He's under a pancake!"), ("froggy", 7.0, "tula", "Which one is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Pancake blanket!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "The BIG flip! Watch!"), ("try3", 3.4, "kid", "It's stuck on the ceiling!"), ("try3", 5.2, "papa", "Where did it go?"),
    ("try3", 8.6, "kid", "Papa is a PANCAKE PAPA!"), ("try3", 11.0, "papa", "It's warm and fluffy!"), ("try3", 13.0, "tula", "I've got a plate!"),
    ("try3", 15.6, "papa", "Thank you, Tula!"), ("try3", 18.6, "kid", "Pancake face!"),
    ("try4", 0.6, "papa", "Now some syrup!"), ("try4", 3.6, "kid", "That's too much!"), ("try4", 9.0, "kid", "The plates are stuck!"),
    ("try4", 11.6, "tula", "A STICKY PAPA!"), ("try4", 14.8, "papa", "I'm stuck like glue!"),
    ("sad", 1.0, "papa", "Pancakes are too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "tula", "I know pancake tricks!"), ("lesson", 3.6, "tula", "Measure... crack gently..."), ("lesson", 7.2, "tula", "...and small flips!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "tula", "Let's stack ten!"),
    ("twist", 0.6, "kid", "So many pancakes!"), ("twist", 2.6, "frog", "Ribbit! Pancake ride!"), ("twist", 5.6, "kid", "Froggy! The pancake!"),
    ("twist", 8.6, "papa", "It's rolling away!"), ("twist", 11.6, "tula", "My arms are long!"), ("twist", 13.8, "tula", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "tula", "The sandbox! HOP!"), ("chase", 12.4, "kid", "The swing!"),
    ("chase", 16.6, "tula", "DUCK!"), ("chase", 22.0, "kid", "A puddle! Uh-oh!"), ("chase", 27.4, "papa", "Slippy!"),
    ("chase", 31.4, "tula", "The tree! Look out!"), ("chase", 36.6, "papa", "A nest hat!"), ("chase", 39.4, "tula", "Long arms... GOT IT!"),
    ("chase", 44.0, "kid", "There he is!"),
    ("land", 0.8, "kid", "Go, Tula, go!"), ("land", 2.4, "tula", "On my plate!"), ("land", 5.8, "frog", "Ribbit! Picnic!"),
    ("land", 10.8, "papa", "Hooray for Tula!"), ("land", 14.2, "kid", "Eight-arm hug!"),
    ("final", 0.6, "tula", "Now, all together!"), ("final", 4.0, "kid", "Small flips!"), ("final", 9.6, "papa", "Ten tall pancakes!"),
    ("final", 13.4, "kid", "We did it together!"),
    ("dance", 1.8, "tula", "Flip-flop dance!"), ("dance", 5.0, "kid", "Flip! Flop!"), ("dance", 9.2, "papa", "I'm a pancake!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def pancake(d, x, y, r, tilt=0.35, rot=0.0, berries=0, face=False, butter=False, syrup=False, col=CAKE):
    """flat pancake, seen a little from above (tilt = height/width)."""
    h = r * tilt; th = max(6, r * 0.12)
    d.ellipse([x - r, y - h + th, x + r, y + h + th], fill=CAKE2, outline=OUTL, width=max(2, int(r / 40)))
    d.ellipse([x - r, y - h, x + r, y + h], fill=col, outline=OUTL, width=max(2, int(r / 40)))
    d.ellipse([x - r * 0.75, y - h * 0.7, x + r * 0.75, y + h * 0.7], fill=(250, 200, 110))
    if syrup:
        d.ellipse([x - r * 0.6, y - h * 0.55, x + r * 0.6, y + h * 0.55], fill=SYRUP)
        for k in range(3): dx = -r * 0.5 + r * 0.5 * k; d.rounded_rectangle([dx + x - 8, y, dx + x + 8, y + h + th + 18 + 10 * k], radius=8, fill=SYRUP)
    if butter: d.rounded_rectangle([x - r * 0.18, y - h * 0.5 - r * 0.1, x + r * 0.18, y - h * 0.5 + r * 0.12], radius=6, fill=BUTTER, outline=OUTL, width=2)
    for k in range(berries):
        a = k * 2.4; bx, by = x + r * 0.5 * math.cos(a), y + h * 0.5 * math.sin(a); rb = max(5, r * 0.09)
        d.ellipse([bx - rb, by - rb, bx + rb, by + rb], fill=BERRY, outline=OUTL, width=2)
def face_cake(d, x, y, r, n, t=0.0):
    """a pancake seen from the top; n blueberries make a smiley face (2 eyes + 3 smile)."""
    d.ellipse([x - r - 8, y - r - 8, x + r + 8, y + r + 8], fill=(255, 255, 255), outline=OUTL, width=6)
    d.ellipse([x - r, y - r, x + r, y + r], fill=CAKE, outline=OUTL, width=5)
    d.ellipse([x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8], fill=(250, 200, 110))
    spots = [(-0.35, -0.25), (0.35, -0.25), (-0.4, 0.25), (0.0, 0.42), (0.4, 0.25)]
    for k in range(min(n, 5)):
        bx, by = x + r * spots[k][0], y + r * spots[k][1]; rb = r * 0.11
        d.ellipse([bx - rb, by - rb, bx + rb, by + rb], fill=BERRY, outline=OUTL, width=3); d.ellipse([bx - rb * 0.4, by - rb * 0.6, bx, by - rb * 0.2], fill=(160, 170, 255))
def stack(d, x, base, n, r=150, t=0.0, syrup=True):
    for k in range(n): pancake(d, x + 3 * math.sin(k * 1.7 + t), base - 26 * k, r, 0.3)
    if n > 0 and syrup: pancake(d, x, base - 26 * (n - 1), r, 0.3, syrup=True, butter=True)
def plate(d, x, y, r=170):
    d.ellipse([x - r, y - r * 0.3, x + r, y + r * 0.3], fill=(255, 255, 255), outline=OUTL, width=5); d.ellipse([x - r * 0.7, y - r * 0.2, x + r * 0.7, y + r * 0.2], outline=(200, 210, 230), width=3)
def pan(d, x, y, s=1.0, rot=0.0):
    """frying pan, handle to the LEFT (x,y = pan centre)."""
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    d.line([R(-110, 0), R(-260, 10)], fill=OUTL, width=max(10, int(26 * s))); d.line([R(-110, 0), R(-255, 10)], fill=(150, 90, 50), width=max(6, int(16 * s)))
    pts = [R(-120, -10), R(120, -10), R(100, 40), R(-100, 40)]
    d.polygon(pts, fill=(60, 60, 75), outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(3, int(6 * s)))
    c = R(0, -10); d.ellipse([c[0] - 120 * s, c[1] - 26 * s, c[0] + 120 * s, c[1] + 26 * s], fill=(90, 90, 105), outline=OUTL, width=max(3, int(5 * s)))
def egg(d, x, y, s=1.0, rot=0.0):
    d.ellipse([x - 34 * s, y - 44 * s, x + 34 * s, y + 44 * s], fill=(255, 250, 240), outline=OUTL, width=max(2, int(4 * s)))
    d.ellipse([x - 18 * s, y - 30 * s, x - 4 * s, y - 10 * s], fill=(255, 255, 255))
def syrup_bottle(d, x, y, s=1.0, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [R(-45, 90), R(45, 90), R(50, -30), R(25, -70), R(-25, -70), R(-50, -30)]
    d.polygon(body, fill=SYRUP, outline=OUTL); d.line(body + [body[0]], fill=OUTL, width=max(3, int(5 * s)))
    cap = [R(-16, -70), R(16, -70), R(10, -100), R(-10, -100)]; d.polygon(cap, fill=RED, outline=OUTL)
    c = R(0, 15); d.ellipse([c[0] - 30 * s, c[1] - 24 * s, c[0] + 30 * s, c[1] + 24 * s], fill=(255, 245, 220), outline=OUTL, width=3)
    heart(d, c[0], c[1], 12 * s, RED)
def bowl(d, x, base, s=1.0, batter=1.0, t=0.0, spoon=0.0):
    d.chord([x - 130 * s, base - 150 * s, x + 130 * s, base + 10 * s], 0, 180, fill=(110, 170, 240), outline=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - 130 * s, base - 92 * s, x + 130 * s, base - 58 * s], fill=(250, 225, 160) if batter > 0 else (200, 225, 250), outline=OUTL, width=max(3, int(5 * s)))
    if spoon:
        a = t * 8; sx_ = x + 60 * s * math.cos(a); d.line([(sx_, base - 80 * s), (sx_ + 40 * s, base - 230 * s)], fill=OUTL, width=max(8, int(18 * s)))
        d.line([(sx_, base - 80 * s), (sx_ + 40 * s, base - 230 * s)], fill=(200, 150, 90), width=max(5, int(10 * s)))
def wheel(d, x, base, r, ang):
    cy = base - r
    d.ellipse([x - r - 6, cy - r - 6, x + r + 6, cy + r + 6], fill=CAKE2, outline=OUTL, width=6)
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=CAKE, outline=OUTL, width=4)
    d.ellipse([x - r * 0.8, cy - r * 0.8, x + r * 0.8, cy + r * 0.8], fill=(250, 200, 110))
    for k in range(5):
        a = ang + k * 1.256; bx, by = x + r * 0.5 * math.cos(a), cy + r * 0.5 * math.sin(a)
        d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=BERRY, outline=OUTL, width=2)
def flour_coat(img, a, k=1.0):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    rnd = random.Random(3)
    for j in range(22):
        bx = x + rnd.uniform(-200, 200); by = rnd.uniform(hy - 220, a["feet"] - 40); r = rnd.uniform(50, 100)
        ld.ellipse([bx - r, by - r, bx + r, by + r], fill=(255, 255, 255, int(190 * k)))
    img = Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB"); d = ImageDraw.Draw(img)
    if k > 0.5:
        for sx in (-1, 1): d.ellipse([x + sx * 55 - 28, hy - 46, x + sx * 55 + 28, hy + 10], fill=(255, 255, 255), outline=OUTL, width=4); d.ellipse([x + sx * 55 - 11, hy - 28, x + sx * 55 + 11, hy - 6], fill=OUTL)
    return img
def egg_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 175 * s
    d.ellipse([x - 120, top - 30, x + 120, top + 40], fill=(255, 255, 255), outline=(200, 200, 200), width=3)
    d.ellipse([x - 48, top - 40, x + 48, top + 30], fill=(255, 190, 30), outline=OUTL, width=4); d.ellipse([x - 26, top - 30, x - 6, top - 12], fill=(255, 235, 150))
    for sx in (-1, 1): d.polygon([(x + sx * 110, top - 20), (x + sx * 150, top - 70), (x + sx * 170, top - 20), (x + sx * 150, top)], fill=(255, 250, 240), outline=OUTL)
    for k in range(3):
        ph = (t * 0.8 + k * 0.33) % 1; dx = -90 + 90 * k; y = top + 30 + 140 * ph
        d.ellipse([x + dx - 12, y - 12, x + dx + 12, y + 18], fill=(255, 255, 255), outline=(210, 210, 210), width=2)
def cake_face(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    r = 230; cy = hy - 10
    d.ellipse([x - r - 8, cy - r * 0.95 - 8, x + r + 8, cy + r * 0.95 + 8], fill=CAKE2, outline=OUTL, width=6)
    d.ellipse([x - r, cy - r * 0.95, x + r, cy + r * 0.95], fill=CAKE, outline=OUTL, width=4)
    d.ellipse([x - r * 0.8, cy - r * 0.75, x + r * 0.8, cy + r * 0.75], fill=(250, 200, 110))
    for sx in (-1, 1):
        d.ellipse([x + sx * 70 - 36, cy - 60, x + sx * 70 + 36, cy + 12], fill=(255, 255, 255), outline=OUTL, width=5)
        d.ellipse([x + sx * 70 - 15, cy - 40 + 4 * math.sin(t * 3), x + sx * 70 + 15, cy - 10 + 4 * math.sin(t * 3)], fill=OUTL)
    for k in range(4):
        dx = -150 + 100 * k; L_ = 40 + 30 * ((t * 0.7 + k * 0.3) % 1)
        d.rounded_rectangle([x + dx - 10, cy + r * 0.7, x + dx + 10, cy + r * 0.7 + L_], radius=10, fill=SYRUP)
def sticky_hands(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k, (dx, dy) in enumerate(((-260, 150), (260, 150))):
        px, py = x + dx + 20 * math.sin(t * 9 + k * 2), hy + dy + 20 * math.cos(t * 9 + k * 2)
        d.ellipse([px - 110, py - 40, px + 110, py + 40], fill=(255, 255, 255), outline=OUTL, width=5)
        d.ellipse([px - 75, py - 24, px + 75, py + 24], outline=(200, 210, 230), width=3)
        for j in range(2): d.rounded_rectangle([px - 40 + 60 * j, py + 20, px - 26 + 60 * j, py + 60 + 20 * j], radius=8, fill=SYRUP)
    for j in range(3): d.rounded_rectangle([x - 70 + 60 * j, hy + 120, x - 56 + 60 * j, hy + 170 + 15 * j], radius=8, fill=SYRUP)
def spatula_head(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 150 * s
    d.line([(x + 10, top), (x + 40, top - 200)], fill=OUTL, width=20); d.line([(x + 10, top), (x + 40, top - 200)], fill=RED, width=12)
    d.rounded_rectangle([x - 50, top - 30, x + 70, top + 40], radius=10, fill=(200, 205, 220), outline=OUTL, width=5)
def nest_hat(d, a):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 190 * s
    d.ellipse([x - 120, top - 40, x + 120, top + 50], fill=(160, 110, 60), outline=OUTL, width=5)
    for k in range(9): aa = k * 0.7; d.arc([x - 120 + 10 * math.cos(aa), top - 40, x + 120, top + 50], 180 + 20 * k, 230 + 20 * k, fill=(120, 80, 40), width=5)
    for k in range(3): d.ellipse([x - 60 + 40 * k, top - 60, x - 28 + 40 * k, top - 18], fill=(150, 210, 240), outline=OUTL, width=3)
    d.ellipse([x - 130, top - 10, x + 130, top + 50], outline=(120, 80, 40), width=8)

# ---------------- the breakfast kitchen ----------------
CTOP = 640; CX0, CX1 = 1000, 1900; STX = 1320; DOORX = 1780
def make_kitchen():
    img = Image.new("RGB", (W, H), (255, 236, 170)); d = ImageDraw.Draw(img)
    for x in range(0, W, 90): d.rectangle([x, 0, x + 45, 800], fill=(255, 228, 150))
    # morning window
    x0, y0, x1, y1 = 260, 130, 720, 470
    sky = B.gradient(x1 - x0, y1 - y0, (140, 200, 255), (220, 240, 255)).convert("RGB"); img.paste(sky, (x0, y0)); d = ImageDraw.Draw(img)
    d.ellipse([x0 + 40, y0 + 40, x0 + 140, y0 + 140], fill=(255, 220, 80)); d.chord([x0 - 60, y1 - 90, x1 + 60, y1 + 90], 180, 360, fill=(120, 200, 100))
    BK.tree(d, x1 - 110, y1 - 20, 0.5, (90, 180, 80))
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=8); d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=10)
    d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=(255, 255, 255), width=10)
    d.rectangle([x0 - 30, y1, x1 + 30, y1 + 22], fill=(255, 255, 255), outline=OUTL, width=4)
    for k in range(3): d.ellipse([x0 + 60 + 140 * k, y1 - 50, x0 + 110 + 140 * k, y1], fill=RC[k], outline=OUTL, width=3)
    for sx, xx in ((-1, x0 - 26), (1, x1 + 26)):
        d.polygon([(xx - 50, y0 - 40), (xx + 50, y0 - 40), (xx + 34 * sx + 24, y1 + 50), (xx - 34 + 34 * sx, y1 + 50)], fill=(120, 190, 235), outline=OUTL)
        for j in range(4): d.ellipse([xx - 8 + 6 * j * sx, y0 + 10 + 80 * j, xx + 8 + 6 * j * sx, y0 + 26 + 80 * j], fill=(255, 255, 255))
    d.rectangle([x0 - 90, y0 - 52, x1 + 90, y0 - 34], fill=(170, 110, 60), outline=OUTL, width=3)
    # fridge (left edge)
    d.rounded_rectangle([-40, 150, 170, 800], radius=26, fill=(235, 245, 250), outline=OUTL, width=6); d.line([(-40, 400), (170, 400)], fill=OUTL, width=5)
    d.rectangle([140, 260, 154, 360], fill=(170, 180, 200), outline=OUTL, width=3); d.rectangle([140, 440, 154, 560], fill=(170, 180, 200), outline=OUTL, width=3)
    for k, c in enumerate(RC[:3]): B.star(d, 40 + 40 * k, 470 + 30 * (k % 2), 18, c)
    # back door (right)
    d.rectangle([DOORX - 110, 260, DOORX + 110, 800], fill=(110, 170, 230), outline=OUTL, width=6)
    d.rectangle([DOORX - 80, 300, DOORX + 80, 460], fill=(200, 235, 255), outline=OUTL, width=5); d.line([(DOORX, 300), (DOORX, 460)], fill=(255, 255, 255), width=6)
    d.ellipse([DOORX - 90, 540, DOORX - 66, 564], fill=YEL, outline=OUTL)
    # counter + stove
    d.rectangle([CX0, CTOP + 26, DOORX - 120, 800], fill=(250, 160, 120), outline=OUTL, width=5)
    for k in range(5):
        x = CX0 + 16 + k * 130
        if x + 120 > DOORX - 120: break
        d.rectangle([x, CTOP + 44, x + 116, 786], fill=(255, 185, 150), outline=OUTL, width=4); d.ellipse([x + 50, CTOP + 70, x + 66, CTOP + 86], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rounded_rectangle([CX0 - 16, CTOP, DOORX - 104, CTOP + 30], radius=8, fill=(255, 255, 255), outline=OUTL, width=5)
    d.rectangle([STX - 170, CTOP - 12, STX + 170, CTOP + 4], fill=(70, 75, 92), outline=OUTL, width=3)
    d.polygon([(STX - 150, 300), (STX + 150, 300), (STX + 110, 230), (STX - 110, 230)], fill=(205, 210, 222), outline=OUTL)
    d.rectangle([STX - 40, 0, STX + 40, 232], fill=(205, 210, 222), outline=OUTL, width=5)
    # shelf with jars + clock
    d.rectangle([CX0 + 300, 400, CX0 + 620, 416], fill=(170, 110, 60), outline=OUTL, width=4)
    for k, (col, h) in enumerate([(RED, 70), (YEL, 56), (GREEN, 80), (PURP, 64)]):
        x = CX0 + 320 + k * 75; d.rounded_rectangle([x, 400 - h, x + 52, 400], radius=12, fill=(235, 245, 255), outline=OUTL, width=4)
        d.rounded_rectangle([x + 6, 400 - h * 0.7, x + 46, 396], radius=10, fill=col)
    d.ellipse([960, 80, 1080, 200], fill=(255, 255, 255), outline=OUTL, width=6); d.line([(1020, 140), (1020, 100)], fill=OUTL, width=5); d.line([(1020, 140), (1050, 150)], fill=OUTL, width=5)
    # floor
    d.rectangle([0, 800, W, H], fill=(250, 245, 235))
    for j, y in enumerate(range(800, H, 70)):
        for i, x in enumerate(range(-70 * (j % 2), W, 140)): d.rectangle([x, y, x + 70, y + 70], fill=(240, 150, 140))
    d.rectangle([0, 790, W, 806], fill=(255, 255, 255), outline=OUTL, width=4)
    return img
KITCHEN = make_kitchen()

# ---------------- the backyard (chase) ----------------
def sky(d):
    for y in range(0, 840, 4): c = min(235, int(165 + 70 * y / 620)); d.rectangle([0, y, W, y + 4], fill=(c - 40, min(255, c + 10), 255))
def fence(d, x0, x1):
    for x in range(int(x0), int(x1), 55): d.polygon([(x, 830), (x, 600), (x + 20, 575), (x + 40, 600), (x + 40, 830)], fill=(255, 255, 255), outline=OUTL)
    d.rectangle([x0, 660, x1, 676], fill=(255, 255, 255), outline=OUTL, width=3)
TILE_KIND = ["yard", "garden", "yard", "swingset", "garden", "yard"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img); sky(d)
    for (x, y, s) in ((300 + 400 * (i % 2), 140, 0.55), (1300, 110, 0.45)): K.cloud(d, x, y, s)
    fence(d, 0, W)
    if kind == "yard":
        BK.tree(d, 500 + 300 * (i % 2), 830, 0.9, (90, 180, 80))
        d.rectangle([1250, 560, 1650, 830], fill=(230, 90, 80), outline=OUTL, width=6); d.polygon([(1220, 570), (1450, 430), (1680, 570)], fill=(180, 60, 60), outline=OUTL)
        d.rectangle([1400, 680, 1500, 830], fill=(120, 70, 40), outline=OUTL, width=5)
    elif kind == "garden":
        for k in range(5):
            x = 200 + 330 * k; d.ellipse([x - 140, 780, x + 140, 840], fill=(140, 95, 55), outline=OUTL, width=4)
            for j in range(3):
                fx = x - 80 + 80 * j; d.line([(fx, 800), (fx, 720)], fill=(60, 150, 70), width=6)
                d.ellipse([fx - 22, 690, fx + 22, 734], fill=[ORANGE, RED, PURP][(k + j) % 3], outline=OUTL, width=3)
    else:
        for x0 in (300, 1200):
            d.line([(x0, 830), (x0 + 100, 450)], fill=(230, 90, 80), width=18); d.line([(x0 + 400, 830), (x0 + 300, 450)], fill=(230, 90, 80), width=18)
            d.line([(x0 + 60, 450), (x0 + 340, 450)], fill=(230, 90, 80), width=18)
            for sx in (150, 250): d.line([(x0 + sx, 450), (x0 + sx, 700)], fill=OUTL, width=4)
            d.rectangle([x0 + 130, 700, x0 + 270, 718], fill=YEL, outline=OUTL, width=3)
    for x in range(0, W, 480): BK.bush(d, x + 120, 840, 0.7)
    d.rectangle([0, 830, W, H], fill=(120, 200, 90)); d.line([(0, 832), (W, 832)], fill=OUTL, width=5)
    rnd = random.Random(i)
    for k in range(30): gx_ = rnd.uniform(0, W); gy_ = rnd.uniform(860, H); d.line([(gx_, gy_), (gx_ - 6, gy_ - 16)], fill=(90, 170, 70), width=4)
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
YARD = make_tile("yard", 1)

# ---------------- audio ----------------
def bloop(mix, st, amp=0.2, n=3): S.tula_bloop_sfx(mix, st, amp, n)
def sizzle(mix, a, b, amp=0.03):
    t = a
    while t < b: mix.add(t, S.whoosh(0.25, amp, True, seed=int(t * 13) % 40 + 1)); t += 0.2
def flipsfx(mix, st, amp=0.3): mix.add(st, S.whistle_slide(500, 1300, 0.35, amp * 0.4)); mix.pop(st + 0.35, amp)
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k in range(6): mix.tone(T + 0.6 + 0.12 * k, 90 + 15 * (k % 2), 0.12, 0.12, "bass")
    mix.add(T + 4.2, B.word_yay(), 0.6, mouth="kid"); mix.add(T + 7.6, B.word_yay(), 0.8, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 3.2, 4.6, 6.2, 8.0)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6", "E6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
KNOCK_U, ENTER_U = 0.4, 3.0
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + ENTER_U, "sneaky", 0.32)
    for k in range(3): mix.tone(T + KNOCK_U + 0.25 * k, 300, 0.08, 0.3, "wood")
    for k in range(2): bloop(mix, T + 1.6 + 0.6 * k, 0.16, 2)
    mix.add(T + ENTER_U, S.whistle_slide(400, 1200, 0.4, 0.1)); mix.boing(T + ENTER_U + 0.2, 0.3)
    ST.bed(mix, T + ENTER_U + 0.3, T + 14, "happy", 0.34, 116)
    for k in range(8): mix.pop(T + 6.4 + 0.12 * k, 0.12)
    mix.add(T + 12.4, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["tula"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] == 2: flipsfx(mix, L["t0"] + 0.4, 0.2)
        if L["li"] == 3: bloop(mix, L["t0"] + 2.4, 0.1, 3)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): plop(mix, T + st, 0.25); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
POUR1, POOF1, SNZ1 = 2.6, 5.0, 15.8
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + POUR1, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.riser(T + POUR1, POOF1 - POUR1, 0.1); ST.bed(mix, T + POUR1, T + POOF1, "sneaky", 0.3)
    poof(mix, T + POOF1, 0.7); mix.add(T + POOF1 + 0.2, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + POOF1 + 1.2, T + 21, "happy", 0.3, 112); mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(T + SNZ1, achoo(), 1.0, mouth="papa"); poof(mix, T + SNZ1 + 0.5, 0.5)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
JUG2, CRACK2 = 2.2, 6.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + JUG2, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    ST.bed(mix, T + JUG2, T + CRACK2, "chase", 0.32)
    for k in range(int((CRACK2 - JUG2) / 0.4)): mix.tone(T + JUG2 + 0.4 * k, 700 + 100 * (k % 3), 0.08, 0.06, "wood")
    mix.add(T + CRACK2 - 0.3, S.whistle_slide(1200, 400, 0.3, 0.1)); mix.tone(T + CRACK2, 1800, 0.06, 0.3, "wood"); splat(mix, T + CRACK2 + 0.05, 0.5)
    mix.add(T + CRACK2 + 0.2, whoa(2), 0.8, mouth="papa"); mix.pop(T + CRACK2 + 0.5, 0.3); mix.pop(T + CRACK2 + 0.9, 0.3)
    ST.bed(mix, T + CRACK2 + 0.8, T + 21, "happy", 0.3, 112); mix.add(T + 9.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(6): mix.tone(T + 1.4 + 0.5 * k, 500, 0.1, 0.06, "wood")
    for k in range(3): flipsfx(mix, T + 5.4 + k, 0.2)
    chimes(mix, T + 9.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [880, 1100, 1320]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); plop(mix, T + 2.0, 0.3)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); flipsfx(mix, T + 11.6, 0.3); chimes(mix, T + 12.0, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + FLIP_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5); sizzle(mix, T, T + FLIP_U, 0.04)
    mix.add(T + FLIP_U, S.whistle_slide(400, 1600, 0.8, 0.14)); mix.add(T + CEIL_U, S.whoosh(0.3, 0.3)); splat(mix, T + CEIL_U + 0.05, 0.4)
    ST.bed(mix, T + CEIL_U + 0.4, T + DROP_U, "sneaky", 0.34, 100)
    for k in range(5): mix.tone(T + 3.6 + 0.6 * k, 900 - 60 * k, 0.15, 0.06, "toy")
    mix.add(T + DROP_U - 0.6, S.whistle_slide(1400, 300, 0.6, 0.14)); splat(mix, T + DROP_U, 0.8); S.hit(mix, T + DROP_U, 0.5)
    mix.add(T + DROP_U + 0.2, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + DROP_U + 1.4, T + TUL3_U, "happy", 0.3, 112); mix.add(T + 9.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    bloop(mix, T + TUL3_U - 0.4, 0.2, 3); mix.pop(T + OFF_U, 0.5); chimes(mix, T + OFF_U + 0.2, 0.12)
    ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
SQZ4, STICK4, SPAT4 = 2.0, 5.2, 8.0
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + SQZ4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(int((STICK4 - SQZ4) / 0.3)): mix.tone(T + SQZ4 + 0.3 * k, 220 - 8 * k, 0.15, 0.08, "bass")
    ST.bed(mix, T + STICK4, T + SPAT4 + 1.0, "chase", 0.32)
    for k in range(6): mix.add(T + STICK4 + 0.5 * k, S.whistle_slide(700, 500, 0.2, 0.05)); mix.thud(T + STICK4 + 0.5 * k + 0.2, 0.15)
    mix.boing(T + SPAT4, 0.5); ST.bed(mix, T + SPAT4 + 1.0, T + 19, "happy", 0.3, 116); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("MEASURE the flour", 1.0, 3.0), ("crack eggs GENTLY", 3.6, 5.0), ("SMALL flips", 5.4, 7.0), ("TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); bloop(mix, T + 0.2, 0.12, 2)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    mix.tone(T + 4.2, 1500, 0.05, 0.15, "wood"); flipsfx(mix, T + 5.8, 0.2); bloop(mix, T + 18.8, 0.12, 2)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["tula"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): plop(mix, ht, 0.2); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); plop(mix, T + HOPC_U + 0.7, 0.3)
    mix.add(T + ROLLC_U, S.whistle_slide(300, 900, 0.8, 0.1))
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); bloop(mix, T + 11.4, 0.18, 3); bloop(mix, T + 14.6, 0.16, 2)
SAND_U, SWING_U, PUD_U, TREE_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = SAND_U + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.4, 0.2, True, seed=7))
    gu = SWING_U + PAPA_LAG; mix.add(T + gu - 0.4, S.whoosh(0.6, 0.3)); mix.add(T + gu + 0.2, S.whoosh(0.6, 0.2))
    tu = PUD_U + PAPA_LAG; plop(mix, T + tu - 0.2, 0.4); mix.add(T + tu, S.whistle_slide(500, 1300, 1.0, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = TREE_U + PAPA_LAG; bonk(mix, T + su, 0.7); mix.pop(T + su + 0.5, 0.3)
    bloop(mix, T + 39.4, 0.2, 3); mix.add(T + 39.8, S.whoosh(0.6, 0.3, True, seed=9)); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
BLX = 1500
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    bloop(mix, T + JUMP_U - 0.4, 0.2, 2); mix.add(T + JUMP_U, S.whistle_slide(400, 1200, 1.0, 0.1)); mix.tone(T + GRAB_U, 1500, 0.08, 0.2, "wood"); chimes(mix, T + GRAB_U + 0.2, 0.12)
    mix.boing(T + STOP_U + 0.3, 0.5); plop(mix, T + STOP_U + 0.9, 0.4)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
TADA_U = 9.0
FIN_T = [1.0, 1.8, 2.6, 3.4, 4.2, 5.0, 5.8, 6.6, 7.4, 8.2]
@a
def A_final(mix, T):
    ST.bed(mix, T, T + TADA_U, "happy", 0.32, 112); sizzle(mix, T, T + TADA_U, 0.03)
    for k, st in enumerate(FIN_T): flipsfx(mix, T + st - 0.3, 0.15); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    mix.gong(T + TADA_U, 0.15); chimes(mix, T + TADA_U + 0.2, 0.16)
    mix.add(T + TADA_U + 0.8, B.word_yay(), 1.0, mouth="kid"); ST.bed(mix, T + TADA_U + 1.0, T + 18, "happy", 0.34, 116)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): flipsfx(mix, T + k + 0.5, 0.08)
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
    if tula is None: tula = sc.te >= TL["meet"] + ENTER_U
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 520 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if tula: tula_at(sc, TX, FL, z=3, arm=30 + 8 * br, wiggle=0.2)
def hand(a, side=1):
    """approximate front-hand spot for an actor (side 1 = the hand in front, toward +x when mirrored)."""
    hy = B.head_y(a["s"], a["feet"]); return a["x"] + side * 230 * a["s"] / 0.74, hy + 250 * a["s"] / 0.74
def stove_pan(sc, cake=None, t=0.0):
    def f(img, d):
        pan(d, STX + 40, CTOP - 30, 0.9)
        if cake: pancake(d, STX + 40, CTOP - 46, 90, 0.25)
    sc.under.append(f)
V = {}
def v(f): V[f.__name__[2:]] = f; return f

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); Kd = sc.A["kid"]; P = sc.A["papa"]; stove_pan(sc)
    if u < 3.4:
        Kd.update(arm=60, arm_l=-60, brows=1, look=(0, 20), tilt=4 * math.sin(u * 20) if u < 1.6 else 0)
        if u < 1.8: sc.word("GRRR!", BX + 260, 560, 120, ORANGE, u)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.6 < u < 9.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))
    if u > 9.4: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Pancake Morning!", 120, pop(u - 3.8, 0.4) * (1 - clamp((u - 6.4) / 0.4))) if 3.8 < u < 6.8 else None)

@v
def V_sub(sc): cast(sc, tula=False); stove_pan(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0: CK.flour_bag(d, cx, cy + 45, 0.42)
        elif k == 1: CK.milk(d, cx, cy + 10, 0.5)
        elif k == 2: egg(d, cx, cy, 0.8)
        elif k == 3: bowl(d, cx, cy + 40, 0.38, 1.0, 0.3, 1.0)
        else: pan(d, cx + 20, cy + 10, 0.3); pancake(d, cx + 20, cy - 25, 30, 0.3)
        if k == step: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), ["FLOUR", "MILK", "EGG", "MIX", "FLIP"][k], 36, BLUE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); stove_pan(sc)
    step = -1 if u < 1.6 else (0 if u < 3.2 else (1 if u < 4.6 else (2 if u < 6.2 else (3 if u < 8.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 330, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1360, 600), "= PANCAKES!", 90, ORANGE, pop(u - 10.0, 0.3)))
        sc.over.append(lambda img, d: stack(d, 1360, 760, 4, 120, t)); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); P = sc.A["papa"]; Kd = sc.A["kid"]; stove_pan(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, 0))
    if u < ENTER_U:
        sh = 6 * math.sin(u * 40) if (KNOCK_U < u < KNOCK_U + 0.8) else 0
        sc.under.append(lambda img, d: d.rectangle([DOORX - 110 + sh, 260, DOORX + 110 + sh, 266], fill=OUTL))
        if KNOCK_U < u < 1.6: sc.word("KNOCK, KNOCK!", DOORX - 200, 230, 90, BROWN, u - KNOCK_U)
        if 1.6 < u < 3.0: sc.word("BLOOP-BLOOP!", DOORX - 200, 230, 90, TEAL, u - 1.6)
        Kd.update(brows=1)
    else:
        q = u - ENTER_U
        sc.under.append(lambda img, d: d.polygon([(DOORX - 110, 260), (DOORX - 110, 800), (DOORX - 210, 840), (DOORX - 210, 230)], fill=(110, 170, 230), outline=OUTL))
        sc.under.append(lambda img, d: d.rectangle([DOORX - 104, 266, DOORX + 104, 796], fill=(150, 215, 255)))
        tx = DOORX - 30 - 360 * ease(clamp(q / 1.2))
        hugk = clamp((u - 6.0) / 0.3) * (1 - clamp((u - 8.4) / 0.4))
        tula_at(sc, tx, FL - abs(math.sin(q * 8)) * 20 * (q < 1.2), hug=hugk, laugh=u > 5.8, arm=150, arm_l=-60, wiggle=0.5)
        if u > 8.8:
            hx, hy_ = tx - 150, FL - 330
            sc.over.append(lambda img, d: [d.ellipse([hx - 70, hy_ - 20, hx + 70, hy_ + 40], fill=(255, 220, 150), outline=OUTL, width=4)] + [d.ellipse([hx - 50 + 25 * j - 12, hy_ - 30 - 8 * (j % 2), hx - 50 + 25 * j + 12, hy_ - 6 - 8 * (j % 2)], fill=BERRY, outline=OUTL, width=2) for j in range(5)])
        if 6.0 < u < 8.4: sc.word("EIGHT HUGS!", 1150, 300, 100, PINK, u - 6.0); sc.over.append(lambda img, d: [heart(d, tx + 200 * math.cos(k * 0.8 + u), 520 + 80 * math.sin(k * 0.8 + u), 24) for k in range(8)])
        if u > 11.6: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Tu = sc.A["tula"]; Tu.update(x=1500, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, wiggle=0.8)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 3: Tu.update(hug=0.8)
    fy = CTOP - 50 - 220 * abs(math.sin(ph * math.pi / 2))
    sc.under.append(lambda img, d: (pan(d, STX + 40, CTOP - 30, 0.9), pancake(d, STX + 40, fy, 90, 0.3, rot=ph)))
    stack_n = min(6, int(clamp((t - L1[0]["t0"]) / (L1[-1]["t1"] - L1[0]["t0"])) * 7))
    sc.under.append(lambda img, d: (plate(d, 1080, CTOP - 4, 130), stack(d, 1080, CTOP - 20, stack_n, 110, t)))

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]; stove_pan(sc)
    sc.A["papa"].update(x=560, look=(30, -20)); sc.A["kid"].update(x=240, look=(30, -20)); Tu.update(x=1560, wiggle=0.5, look=(-30, -20))
    n = sum(1 for st in COUNT_C if u >= st)
    def big(img, d):
        face_cake(d, 1060, 360, 210, n, t)
        for k, st in enumerate(COUNT_C):
            if st - 0.4 < u < st:
                q = (u - st + 0.4) / 0.4; spots = [(-0.35, -0.25), (0.35, -0.25), (-0.4, 0.25), (0.0, 0.42), (0.4, 0.25)]
                tx_, ty_ = 1060 + 210 * spots[k][0], 360 + 210 * spots[k][1]; bx = 1440 + (tx_ - 1440) * q; by = 560 + (ty_ - 560) * q - 160 * math.sin(math.pi * q)
                d.ellipse([bx - 22, by - 22, bx + 22, by + 22], fill=BERRY, outline=OUTL, width=3)
    sc.ui.append(big)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.2: sc.word(str(k + 1), 1440, 180, 110, BERRY, u - st); Tu.update(arm=150, arm_l=-40)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (1060, 640), "A happy pancake!", 80, ORANGE, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Tu.update(laugh=True, hug=0.7)

# ---------------- TRY 1: flour -> FLOUR PAPA ----------------
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; stove_pan(sc)
    badge_ui(sc, 1, "THE FLOUR!", BLUE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Tu.update(x=1620)
    hx, hy_ = hand(P)
    sc.under.append(lambda img, d: bowl(d, 1000, CTOP + 4, 0.8, 0.0))
    if u < POOF1:
        rot = -1.6 * ease(clamp((u - POUR1) / 1.2)) if u > POUR1 else 0.0
        P.update(arm=120, arm_l=-60, look=(40, 10), laugh=u < POUR1)
        sc.over.append(lambda img, d: CK.flour_bag(d, hx + 60, hy_ + 60, 0.8, rot))
        if u > POUR1 + 0.6:
            q = u - POUR1 - 0.6; sc.over.append(lambda img, d: CK.puffs(d, hx + 160, hy_ + 40, min(1.0, q / 1.8), 9, 160))
            Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
        if POUR1 < u < POUR1 + 1.4: sc.word("WHOOSH!", 1100, 300, 110, BLUE, u - POUR1)
    else:
        q = u - POOF1; sc.flour = 1.0 if u < SNZ1 + 0.4 else 0.35
        if q < 1.2: sc.over.append(lambda img, d: CK.puffs(d, P["x"], hy_ - 140, 0.4 + q, 12, 260)); sc.word("POOF!", 960, 220, 170, BLUE, q); sc.shake = 8 * (1 - q / 1.2)
        if 2.4 < q < 5.4: sc.word("FLOUR PAPA!", 1250, 250, 130, BLUE, q - 2.4)
        P.update(arm=60, arm_l=-60, brows=1 if q < 4 else 0)
        if q > 3.6: cheer(sc, "kid", u) if q < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 2.4: Tu.update(laugh=True, hug=0.6)
        if SNZ1 - 1.2 < u < SNZ1: P.update(look=(0, -30), tilt=-10 * (u - SNZ1 + 1.2), mouth=0.6)
        if SNZ1 < u < SNZ1 + 1.4:
            P.update(tilt=12, mouth=1.0); sc.word("ACHOO!", P["x"] + 260, 300, 140, ORANGE, u - SNZ1)
            sc.over.append(lambda img, d: CK.puffs(d, P["x"] + 200, hy_ - 200, (u - SNZ1) / 1.4, 10, 240))
        if u > SNZ1 + 1.6: P.update(laugh=True, arm=150, arm_l=-150)

# ---------------- TRY 2: egg juggling -> EGG HAT PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; stove_pan(sc)
    badge_ui(sc, 2, "EGG JUGGLE!", ORANGE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Tu.update(x=1560)
    hy = B.head_y(PS, FL); px = P["x"]
    sc.under.append(lambda img, d: bowl(d, 1000, CTOP + 4, 0.8, 0.5))
    if u < JUG2:
        P.update(arm=120, arm_l=-60, laugh=True)
        sc.over.append(lambda img, d: [egg(d, px + 160 + 40 * k, hy + 230 - 10 * k) for k in range(3)])
    elif u < CRACK2:
        q = u - JUG2; P.update(arm=120 + 40 * math.sin(q * 8), arm_l=-120 - 40 * math.sin(q * 8), look=(0, -40), mouth=0.5, brows=1 if q > 2.4 else 0)
        sp = 1.0 + 0.6 * q / (CRACK2 - JUG2)
        def eggs(img, d):
            for k in range(3):
                ph = (q * sp * 1.2 + k / 3) % 1; ex = px - 130 + 260 * ph if (int(q * sp * 1.2 + k / 3) % 2 == 0) else px + 130 - 260 * ph
                ey = hy - 60 - 320 * math.sin(math.pi * ph) * (1 + 0.4 * q / 4)
                if u > CRACK2 - 0.6 and k == 0: ex, ey = px, hy - 600 + 600 * ((u - CRACK2 + 0.6) / 0.6)
                egg(d, ex, ey, 1.0)
        sc.over.append(eggs)
        if q > 1.4: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
        if q < 1.6: sc.word("TOSS!", 1150, 300, 110, ORANGE, q)
    else:
        q = u - CRACK2; sc.egg = True
        if q < 1.0: sc.word("CRACK!", px, 180, 150, YEL, q); sc.shake = 8 * (1 - q)
        P.update(brows=1 if q < 3 else 0, arm=60, arm_l=-60, look=(0, -30) if q < 2 else (10, 4), laugh=u > 15.0)
        if q < 2.6:
            def catch(img, d):
                for k in range(2):
                    cq = clamp((q - 0.3 * k) / 0.8); ex = px + 200 + (1350 - px - 200) * cq; ey = hy - 300 + (FL - 420 - hy + 300) * cq - 200 * math.sin(math.pi * cq)
                    egg(d, ex, ey, 1.0)
            sc.over.append(catch); Tu.update(arm=170, arm_l=-170, look=(-30, -40))
        else:
            Tu.update(arm=150, arm_l=-150, laugh=True)
            sc.over.append(lambda img, d: [egg(d, Tu["x"] - 120 + 240 * k, FL - 470) for k in range(2)])
        if 1.8 < q < 4.8: sc.word("EGG HAT PAPA!", 1150, 250, 110, ORANGE, q - 1.8)
        if q > 2.4: cheer(sc, "kid", u) if q < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]; Tu.update(x=1550)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "MIX!", 160, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "FLIP!", 160, ORANGE, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 10))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "YUM!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "COOK WITH US!", u + 0.6, TEAL, y=300))
    if 1.4 < u < 4.4: sc.under.append(lambda img, d: bowl(d, 1080, CTOP + 4, 0.8, 1.0, t, 1.0))
    else: sc.under.append(lambda img, d: bowl(d, 1080, CTOP + 4, 0.8, 1.0))
    fy = CTOP - 50 - (200 * abs(math.sin((u - 5.4) * math.pi)) if 5.4 < u < 8.4 else 0)
    sc.under.append(lambda img, d: (pan(d, STX + 40, CTOP - 30, 0.9), pancake(d, STX + 40, fy, 90, 0.3)))
    if u > 9.4: sc.under.append(lambda img, d: (plate(d, 1650, CTOP - 4, 120), stack(d, 1650, CTOP - 20, 4, 100, t)))
    for nm in ("kid", "papa", "tula"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=95 + 50 * math.sin(u * 12), arm_l=-60 - 30 * math.sin(u * 12))
        if 5.4 < u < 8.4: a_.update(arm=150 + 20 * math.sin(u * 2 * math.pi), arm_l=-60, laugh=True, feet=FL - 30 * abs(math.sin((u - 5.4) * math.pi)))
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))

# ---------------- which pancake is Froggy under? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; Tu = sc.A["tula"]; stove_pan(sc)
    sc.A["papa"].update(x=620, look=(40, 20)); Tu.update(x=1720, look=(-30, 20)); sc.A["kid"].update(look=(40, 20))
    hide = 2.0 < u < 11.6; wig = 10.4 < u < 11.6
    def cakes(img, d):
        for i, x in enumerate(FRX):
            y = FL - 30 - (40 if (i == 1 and hide) else 0) - (25 * abs(math.sin(u * 14)) if (i == 1 and wig) else 0)
            if i == 1 and u > 11.6:
                q = clamp((u - 11.6) / 0.5); pancake(d, x + 220 * q, y - 200 * math.sin(math.pi * q), 140, 0.35, rot=q * 3)
            else: pancake(d, x, y, 140, 0.35)
    sc.mid.append(cakes)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL + 5), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(x=FRX[1], feet=FL + 5, z=2, nodraw=True)
    else:
        F.update(x=FRX[1], feet=FL + 5 - 90 * math.sin(math.pi * clamp((u - 11.6) / 0.5)), z=6)
        sc.word("RIBBIT!", FRX[1], 470, 110, GREEN, u - 11.6)
    if 4.0 < u < 7.0: sc.word("WIGGLE, WIGGLE!", 1100, 300, 100, GREEN, u - 4.0)
    if 4.0 < u < 7.0: sc.under.append(lambda img, d: None)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which one is Froggy?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], FL - 230, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 30))
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the BIG flip -> ceiling -> PANCAKE PAPA (hook) ----------------
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]
    badge_ui(sc, 3, "THE BIG FLIP!", PURP, None if u < 20.0 else False)
    Kd.update(x=220); sc.A["frog"].update(x=400); Tu.update(x=1600)
    P.update(x=820); hx, hy_ = hand(P); hy = B.head_y(PS, FL); px = 820
    CX, CY = px + 40, 40
    if u < FLIP_U:
        P.update(arm=110, arm_l=-60, look=(40, 10), laugh=True)
        sc.over.append(lambda img, d: (pan(d, hx + 130, hy_, 0.9), pancake(d, hx + 130, hy_ - 16, 90, 0.25)))
    elif u < DROP_U:
        P.update(arm=170 if u < FLIP_U + 0.5 else 120, arm_l=-60, look=(0, -60), brows=1 if u > CEIL_U else 0, mouth=0.7 if u > 3.4 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        sc.over.append(lambda img, d: pan(d, hx + 130, hy_ - (150 if u < FLIP_U + 0.5 else 0), 0.9))
        if u < CEIL_U:
            q = (u - FLIP_U) / (CEIL_U - FLIP_U); cx_, cy_ = hx + 130 + (CX - hx - 130) * q, hy_ - 16 + (CY - hy_ + 16) * ease(q)
            sc.over.append(lambda img, d: pancake(d, cx_, cy_, 90, 0.25 + 0.6 * q))
            sc.word("FLIP!", 1150, 400, 130, ORANGE, u - FLIP_U)
        else:
            q = u - CEIL_U; sq = 1 + 0.05 * math.sin(q * 3)
            sc.over.append(lambda img, d: pancake(d, CX, CY + 6 * math.sin(q * 2), 120 * sq, 0.35))
            if q < 1.0: sc.word("SPLAT!", CX + 260, 200, 120, ORANGE, q)
            for nm in ("kid", "tula"): sc.A[nm].update(look=(0, -60), brows=1)
            Kd.update(arm=170, arm_l=-60)
            if u > DROP_U - 0.6:
                dq = (u - DROP_U + 0.6) / 0.6; sc.over.pop()
                sc.over.append(lambda img, d: pancake(d, CX - 40 * dq, CY + (hy - 30 - CY) * dq * dq, 120 + 110 * dq, 0.35 + 0.6 * dq))
    elif u < OFF_U:
        q = u - DROP_U; sc.cakeface = True
        if q < 0.9: sc.word("FLOMP!", 960, 220, 170, ORANGE, q); sc.shake = 12 * (1 - q / 0.9); sc.flash = 0.4 * (1 - q / 0.3) if q < 0.3 else 0.0
        if 1.2 < q < 4.4 and not sc.hook: sc.word("PANCAKE PAPA!", 1250, 230, 120, ORANGE, q - 1.2)
        P.update(arm=150 + 20 * math.sin(q * 4), arm_l=-150 - 20 * math.sin(q * 4), tilt=6 * math.sin(q * 3))
        if q > 1.6: cheer(sc, "kid", u) if u < 11.6 else Kd.update(arm=150, arm_l=-150, laugh=True)
        if u > TUL3_U - 0.8:
            Tu.update(x=1100 + 80 * clamp((u - TUL3_U + 0.8) / 0.8), arm=170, arm_l=-60, laugh=True, z=7)
            sc.over.append(lambda img, d: plate(d, Tu["x"] - 180, hy - 220, 120))
    else:
        q = u - OFF_U
        P.update(arm=150, arm_l=-150, laugh=q > 1.2); sc.crumbs = q < 6
        tula_at(sc, 1150, FL, hug=0.8 if q < 1.4 else 0.0, arm=170, arm_l=-60, laugh=True)
        sc.over.append(lambda img, d: (plate(d, 1150 - 180, B.head_y(PS, FL) - 220, 120), pancake(d, 1150 - 180, B.head_y(PS, FL) - 240, 100, 0.3, syrup=True)))
        if 1.2 < q < 4.2: sc.word("POP!", px + 260, 330, 110, PURP, q - 1.2)
        if q > 3.8: cheer(sc, "kid", u)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; stove_pan(sc)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: too much syrup -> STICKY PAPA ----------------
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; stove_pan(sc)
    badge_ui(sc, 4, "THE SYRUP!", BROWN, None if u < 17.0 else False)
    Kd.update(x=220); sc.A["frog"].update(x=360); Tu.update(x=1620, look=(-30, 0))
    hx, hy_ = hand(P); hy = B.head_y(PS, FL)
    pud = clamp((u - SQZ4) / (STICK4 - SQZ4))
    sc.under.append(lambda img, d: (plate(d, 1080, CTOP - 4, 150), stack(d, 1080, CTOP - 20, 3, 120, t, False),
                                     (d.ellipse([1080 - 130 - 60 * pud, CTOP - 40 - 20 * pud, 1080 + 130 + 60 * pud, CTOP + 10 + 10 * pud], fill=SYRUP), [d.rounded_rectangle([1000 + 70 * j, CTOP, 1016 + 70 * j, CTOP + 20 + 80 * pud * (1 + j % 2)], radius=8, fill=SYRUP) for j in range(4)]) if pud > 0 else None))
    if u < STICK4:
        rot = -2.4 * ease(clamp((u - SQZ4) / 0.6)) if u > SQZ4 else 0.0
        P.update(arm=110, arm_l=-60, look=(40, 20), laugh=u < SQZ4)
        sc.over.append(lambda img, d: syrup_bottle(d, hx + 120, hy_ - 20, 0.9, rot))
        if u > SQZ4 + 0.4: sc.over.append(lambda img, d: d.line([(hx + 150, hy_ - 60), (hx + 230, hy_ - 20), (1080, CTOP - 70)], fill=SYRUP, width=18, joint='curve'))
        if SQZ4 < u < SQZ4 + 1.6: sc.word("GLUG, GLUG!", 1250, 330, 100, BROWN, u - SQZ4)
        if u > 3.6: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    else:
        q = u - STICK4; sc.sticky = True
        P.update(arm=95 + 40 * math.sin(q * 9), arm_l=-95 - 40 * math.sin(q * 9), brows=1 if q < 6 else 0, mouth=0.6 if q < 2.4 else None, tilt=6 * math.sin(q * 6))
        if P.get("mouth") is None: P.pop("mouth", None)
        if q < 1.6: sc.word("SHAKE, SHAKE!", 1150, 300, 100, BROWN, q)
        if u > SPAT4: sc.spatula = True
        if SPAT4 < u < SPAT4 + 1.0: sc.word("BOING!", P["x"], 200, 120, PINK, u - SPAT4)
        if 6.4 < u - 0 < 9.0 and u > 6.4: pass
        if 11.6 < u < 14.6: sc.word("STICKY PAPA!", 1250, 250, 120, BROWN, u - 11.6)
        if u > 9.0: cheer(sc, "kid", u) if u < 12 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > 11.0: Tu.update(laugh=True, hug=0.7)
        if u > 14.8: P.update(laugh=True)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); stove_pan(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["tula"].update(look=(-10, 20), brows=2, x=1600)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30); sc.A["frog"].update(x=230)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]; P = sc.A["papa"]; Kd = sc.A["kid"]; stove_pan(sc)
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
    if 1.0 < u < 3.6: sc.over.append(lambda img, d: (CK.flour_bag(d, 1350, FL - 330, 0.5, -0.9), d.ellipse([1240, FL - 300, 1280, FL - 270], fill=(255, 255, 255)))); Tu.update(arm=95)
    elif 3.6 <= u < 5.4:
        sc.over.append(lambda img, d: egg(d, 1350, FL - 330, 1.2)); Tu.update(arm=95, laugh=True)
        if u > 4.2: sc.word("tap, tap!", 1350, 420, 70, ORANGE, u - 4.2)
    elif 5.4 <= u < 7.4:
        fy = FL - 330 - 80 * abs(math.sin((u - 5.4) * math.pi * 1.5))
        sc.over.append(lambda img, d: (pan(d, 1330, FL - 300, 0.7), pancake(d, 1330, fy, 70, 0.3))); sc.word("SMALL FLIPS!", 1300, 400, 80, TEAL, u - 5.4)
    elif 7.4 <= u < 10.6: Tu.update(hug=1.0, laugh=True)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Tu.update(laugh=True, hug=0.6, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    stove_pan(sc)
    sc.under.append(lambda img, d: (plate(d, 1100, CTOP - 4, 150), stack(d, 1100, CTOP - 20, n, 120, t)))
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["tula"].update(x=1650, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, wiggle=0.8, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), 1100, CTOP - 120 - 26 * k - 80, 100, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: pancake(d, x, 94, 26, 0.35)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: a pancake rolls away like a wheel with Froggy on top ----------------
TRB = 1100; WR = 110
def wk_x(u): return TRB + (0 if u < ROLLC_U else 70 * (u - ROLLC_U) ** 2 + 90 * (u - ROLLC_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Tu = sc.A["tula"]; stove_pan(sc)
    Tu.update(x=1500); x = wk_x(u)
    sc.under.append(lambda img, d: (plate(d, 1300, CTOP - 4, 150), stack(d, 1300, CTOP - 20, 8, 120, t)))
    if u < 2.0: cheer(sc, "kid", u)
    elif HOPC_U <= u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), (x, FL - 2 * WR), (u - HOPC_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 300:
        ang = (x - TRB) / WR
        sc.mid.append(lambda img, d: wheel(d, x, FL + 10, WR, ang))
        if u > HOPC_U + 0.9: F.update(x=x, feet=FL - 2 * WR + 10 + 4 * math.sin(t * 10), z=7, noshadow=True, s=0.45, rot=0.0)
        if ROLLC_U < u: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 160, FL - 80, 1, 2, 100))
    else: F.update(nodraw=True)
    if ROLLC_U < u < ROLLC_U + 1.4: sc.word("ROLL, ROLL!", 1300, 300, 120, ORANGE, u - ROLLC_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: Tu.update(hug=1.0, laugh=True)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=520 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        Tu.update(x=1500 + 600 * ease(clamp((u - 14.4) / 1.0)), wiggle=1.0, mirror=False)

# ---------------- chase through the backyard ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_wk(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_wheel(sc, x, t):
    sc.mid.append(lambda img, d: wheel(d, x, FL + 10, WR, t * 6))
    sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 160, FL - 80, 1, 2, 100))
    return sc.actor("frog", "frog", x, FL - 2 * WR + 10 + 4 * math.sin(t * 10), 0.45, z=7, noshadow=True)
def sandbox(d, x):
    d.polygon([(x - 260, FL + 30), (x + 260, FL + 30), (x + 220, FL - 40), (x - 220, FL - 40)], fill=(245, 215, 140), outline=OUTL)
    d.line([(x - 260, FL + 30), (x + 260, FL + 30)], fill=(200, 120, 70), width=16); d.line([(x - 220, FL - 40), (x + 220, FL - 40)], fill=(200, 120, 70), width=10)
    d.chord([x - 120, FL - 100, x + 20, FL - 10], 180, 360, fill=(235, 200, 120), outline=OUTL, width=3)
    d.polygon([(x + 100, FL - 30), (x + 150, FL - 30), (x + 140, FL - 80), (x + 110, FL - 80)], fill=RED, outline=OUTL)
def swing(d, x, t):
    d.line([(x - 300, FL), (x - 200, 380)], fill=(230, 90, 80), width=20); d.line([(x + 300, FL), (x + 200, 380)], fill=(230, 90, 80), width=20)
    d.line([(x - 220, 380), (x + 220, 380)], fill=(230, 90, 80), width=20)
    a = 0.6 * math.sin(t * 3); L_ = 300; sx, sy = x + L_ * math.sin(a), 380 + L_ * math.cos(a)
    for dx in (-50, 50): d.line([(x + dx, 380), (sx + dx, sy)], fill=OUTL, width=5)
    d.rounded_rectangle([sx - 70, sy - 10, sx + 70, sy + 12], radius=6, fill=YEL, outline=OUTL, width=4)
def puddle(d, x):
    d.ellipse([x - 280, FL - 30, x + 280, FL + 40], fill=(150, 200, 250), outline=(90, 150, 220), width=5)
    d.ellipse([x - 180, FL - 15, x - 40, FL + 5], fill=(200, 230, 255))
def big_tree(d, x):
    d.rectangle([x - 50, 300, x + 50, FL], fill=(150, 100, 60), outline=OUTL, width=6)
    d.line([(x, 480), (x - 260, 380)], fill=(150, 100, 60), width=30)
    for (bx, by, r) in ((x, 240, 220), (x - 220, 330, 150), (x + 200, 320, 160)): d.ellipse([bx - r, by - r * 0.8, bx + r, by + r * 0.8], fill=(90, 180, 80), outline=OUTL, width=6)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_wk(u); frog_wheel(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(SAND_U); bu = SAND_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: sandbox(d, xb))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, TEAL, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(SWING_U); gu = SWING_U + PAPA_LAG
    if -700 < xg < W + 700: sc.mid.append(lambda img, d: swing(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(PUD_U); tu = PUD_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: puddle(d, xw))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.4: sc.word("SPLISH!", PXC + 200, 240, 120, BLUE, u - tu + 0.2)
    xs = at(TREE_U); su = TREE_U + PAPA_LAG
    if -600 < xs < W + 600: sc.back.append(lambda img, d: big_tree(d, xs + 60))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.5: sc.nest = True
    tx = PXC + 330 + 20 * math.sin(u * 2); tkw = dict(wiggle=1.0, mirror=False, z=3)
    if 39.4 < u:
        tkw["hug"] = clamp((u - 39.4) / 0.4); tkw["z"] = 7
        if u < 41.0: sc.word("LONG ARMS... GOT IT!", 1250, 250, 80, TEAL, u - 39.4)
    tula_at(sc, tx, FL - abs(math.sin(u * 9)) * 20, **tkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT PANCAKE!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_wk(min(u + 2.0, 44.0)), WX + 300); frog_wheel(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.nest = True
    tula_at(sc, PXC + 330, FL, wiggle=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: pancake(d, cx, cy + 10, 70 * s, 0.35, berries=4, syrup=True, butter=True)
        elif i == 1:
            for k in range(2):
                ox = cx - 30 * s + 60 * s * k
                d.polygon([(ox - 18 * s, cy - 60 * s), (ox + 18 * s, cy - 60 * s), (ox + 18 * s, cy + 20 * s), (ox + 45 * s, cy + 40 * s), (ox + 40 * s, cy + 60 * s), (ox - 18 * s, cy + 60 * s)], fill=RC[k + 1], outline=OUTL)
        else:
            for k in range(3): r = (30 - 4 * k) * s; d.ellipse([cx - 60 * s + 55 * k * s - r, cy + 20 * s - r, cx - 60 * s + 55 * k * s + r, cy + 20 * s + r], fill=(150, 150, 160), outline=OUTL, width=4)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What goes on top of pancakes?", 80, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Berries & syrup"), ("B", "Socks"), ("C", "Rocks")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "BERRIES and SYRUP!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

def blanket(d, x, base):
    d.polygon([(x - 300, base + 30), (x + 300, base + 30), (x + 240, base - 50), (x - 240, base - 50)], fill=(240, 80, 80), outline=OUTL)
    for k in range(5): d.line([(x - 270 + 120 * k, base + 30), (x - 220 + 105 * k, base - 50)], fill=(255, 255, 255), width=10)
    d.line([(x - 270, base - 10), (x + 270, base - 10)], fill=(255, 255, 255), width=10)
    d.rounded_rectangle([x + 120, base - 150, x + 260, base - 40], radius=14, fill=(200, 150, 90), outline=OUTL, width=5); d.arc([x + 140, base - 210, x + 240, base - 100], 180, 360, fill=OUTL, width=6)
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "yard"
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (BLX - 420 - 1100) * (1 - (1 - q) ** 2)
    else: bx = BLX - 420
    sc.under.append(lambda img, d: blanket(d, BLX, FL + 10))
    if u < GRAB_U: sc.mid.append(lambda img, d: wheel(d, bx, FL + 10, WR, bx / WR))
    else: sc.mid.append(lambda img, d: (plate(d, bx, FL - 230, 150), pancake(d, bx, FL - 250, 110, 0.3)))
    top = (bx, FL - 2 * WR + 10) if u < GRAB_U else (bx, FL - 260)
    if u < STOP_U + 0.3: sc.actor("frog", "frog", top[0], top[1], 0.45, z=7, noshadow=True)
    else:
        q = u - STOP_U - 0.3; fx, fy = arc(top, (BLX, FL - 10), clamp(q / 0.6), 260)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 10 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45 if q < 0.6 else FS, z=6, noshadow=True)
        if 0.6 < q < 1.8: sc.word("BOING!", BLX, 300, 120, GREEN, q - 0.6)
        if 1.8 < q < 3.8: sc.word("PICNIC TIME!", 960, 300, 100, ORANGE, q - 1.8)
    if u < GRAB_U: tula_at(sc, 200 + (bx - 420) * ease(u / GRAB_U), FL - 30 * abs(math.sin(u * 16)), mirror=False, wiggle=1.0, z=7, hug=clamp((u - GRAB_U + 0.5) / 0.4))
    else: tula_at(sc, bx - 240, FL, mirror=False, arm=95 if u < STOP_U else 150, arm_l=-95 if u < STOP_U else -150, laugh=u > STOP_U + 1.0, hug=0.8 if u > 14.0 else 0.0, z=5)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1100, 380, 100, TEAL, u - GRAB_U)
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.nest = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 600 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, TULA, GO!", u + 0.6, TEAL, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]
    P.update(x=560); Kd.update(x=260); Tu.update(x=1640); sc.A["frog"].update(x=420)
    n = sum(1 for st in FIN_T if u >= st)
    sc.under.append(lambda img, d: (plate(d, 1080, CTOP - 4, 160), stack(d, 1080, CTOP - 20, n, 130, t, n >= 10)))
    stove_pan(sc)
    if u < TADA_U:
        for nm in ("kid", "papa", "tula"): sc.A[nm].update(arm=95 + 45 * math.sin(u * 9 + len(nm)), arm_l=-60, look=(30, 0) if nm != "tula" else (-30, 0))
        for k, st in enumerate(FIN_T):
            if st - 0.6 < u < st:
                q = (u - st + 0.6) / 0.6; fx = STX + 40 + (1080 - STX - 40) * q; fy = CTOP - 50 - 220 * math.sin(math.pi * q)
                sc.over.append(lambda img, d, fx=fx, fy=fy, q=q: pancake(d, fx, fy, 100, 0.3, rot=q * 6))
            if st < u < st + 0.8: sc.word(str(k + 1), 1080, CTOP - 140 - 26 * k - 60, 90, RC[k % 6], u - st)
    else:
        q = u - TADA_U
        if q < 1.0: sc.word("TEN!", 1080, 200, 150, ORANGE, q)
        for nm in ("kid", "papa"): cheer(sc, nm, u)
        Tu.update(hug=1.0, laugh=True, feet=hop(u, 5, 30))
        if q > 3.8: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 180, "TA-DA!", 160, pop(q - 3.8, 0.3)))
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, q * 0.6, 40, seed=3))

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); stove_pan(sc)
    sc.under.append(lambda img, d: (plate(d, 1080, CTOP - 4, 160), stack(d, 1080, CTOP - 20, 10, 130, t)))
    for i, (nm, x) in enumerate((("kid", 300), ("papa", 700), ("tula", 1650))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (40 if st % 2 else 0))
    sc.A["tula"].update(wiggle=1.0, hug=0.5 + 0.5 * math.sin(u * 4))
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "FLIP-FLOP DANCE!", u + 0.4, ORANGE, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["FLIP!", "FLOP!", "FLIP!"][j], 1300, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); stove_pan(sc)
    sc.under.append(lambda img, d: (plate(d, 1080, CTOP - 4, 160), stack(d, 1080, CTOP - 20, 10, 130, t)))
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        sc.A[nm].update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["tula"].update(x=1650 + 60 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, hug=0.5 + 0.5 * sw, laugh=True, wiggle=1.0)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "PANCAKE PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); stove_pan(sc)
    sc.under.append(lambda img, d: (plate(d, 1080, CTOP - 4, 160), stack(d, 1080, CTOP - 20, 10, 130, t)))
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["tula"].update(x=1650, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, wiggle=0.5)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Tula will be back! EIGHT HUGS!", 70, TEAL, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["tula"].update(hug=1.0)

# ---------------- render ----------------
def crumbs(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    for k in range(7): bx = x - 120 + 40 * k; by = hy - 160 + 40 * math.sin(k * 2.1); d.ellipse([bx - 12, by - 8, bx + 12, by + 8], fill=CAKE, outline=OUTL, width=2)
    for k in range(3): d.rounded_rectangle([x - 60 + 60 * k - 8, hy - 120, x - 60 + 60 * k + 8, hy - 60 + 15 * k], radius=8, fill=SYRUP)
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "kitchen"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.flour = 0.0; sc.egg = False; sc.cakeface = False; sc.crumbs = False; sc.sticky = False; sc.spatula = False; sc.nest = False
    V[beat](sc)
    if sc.bg == "kitchen": img = KITCHEN.copy()
    elif sc.bg == "yard": img = YARD.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 20 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (200, 140, 120) if sc.bg == "kitchen" else (90, 150, 70))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.flour > 0: img = flour_coat(img, a, sc.flour); d = ImageDraw.Draw(img)
            if sc.egg: egg_hat(d, a, t)
            if sc.cakeface: cake_face(d, a, t)
            if sc.crumbs: crumbs(d, a, t)
            if sc.sticky: sticky_hands(d, a, t)
            if sc.spatula: spatula_head(d, a)
            if sc.nest: nest_hat(d, a)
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
                if a_ is None or a_.get("hide") or a_.get("nodraw"):
                    if who == "frog": a_ = sc.A.get("kid")
                    else: continue
                    if a_ is None: continue
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.egg or sc.cakeface or sc.nest or sc.spatula): hy -= 120
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 880, 520
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.6,), 34)
        img = ST.hook_ui(img, t, "PANCAKE PAPA!", ORANGE, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _kit_bg(cx, cy, blur=3):
    img = KITCHEN.copy().filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 225, 150), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=140)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """PANCAKE PAPA?! - a giant pancake flopped over Papa's face (eyes peeking), Barsy laughing, Tula with a plate."""
    img = _kit_bg(900, 560); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, arm=170, arm_l=-170, mirror=True), 880, 1180, 14); d = ImageDraw.Draw(img)
    cake_face(d, dict(x=880, feet=1180, s=0.95), 0.4)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.tula_sticker(img, 0.5, 1660, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-60); d = ImageDraw.Draw(img)
    stack(d, 1500, 640, 6, 120, 0.2)
    S.thumb_words(d, ["PANCAKE", "PAPA?!"], 360, 30, [140, 190], [(255, 255, 255), ORANGE])
    B.bubble(d, 1660, 90, "FLOMP!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """FLOUR PAPA - Papa all white in a flour cloud, sneezing."""
    img = _kit_bg(900, 540); d = ImageDraw.Draw(img)
    CK.puffs(d, 880, 520, 0.9, 12, 300)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 880, 1180, 14); d = ImageDraw.Draw(img)
    img = flour_coat(img, dict(x=880, feet=1180, s=0.95), 1.0); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.tula_sticker(img, 0.5, 1660, 1080, 14, t=0.3, laugh=True, hug=0.8); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["FLOUR", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), BLUE])
    B.bubble(d, 1660, 90, "ACHOO!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """STICKY PAPA - plates stuck to his hands, spatula on his head, syrup everywhere."""
    img = _kit_bg(960, 540); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=95, arm_l=-95, mirror=True), 880, 1180, 14); d = ImageDraw.Draw(img)
    a = dict(x=880, feet=1180, s=0.95); sticky_hands(d, a, 0.2); spatula_head(d, a)
    S.tula_sticker(img, 0.5, 1680, 1080, 14, t=0.3, laugh=True, hug=0.8); d = ImageDraw.Draw(img)
    syrup_bottle(d, 1400, 560, 1.4, -0.4)
    S.thumb_words(d, ["STICKY", "PAPA?!"], 330, 30, [180, 190], [(255, 255, 255), BROWN])
    B.bubble(d, 1660, 90, "GLUG!", BROWN, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_pancake_mix_up", (W, H))
