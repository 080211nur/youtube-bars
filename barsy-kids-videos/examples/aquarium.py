"""Papa's Aquarium Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-21, third long video of the day, with TULA THE OCTOPUS).
Setting: a big city AQUARIUM (special place): the main hall with a giant glass tank full of swimming fish, a touch pool,
a gift shop with plush sea animals, a sea lion pool, and a scrolling chase through the halls (glass tunnel, glowing
jellyfish columns, penguin window).
Story: field trip! Tula is the guide ("I know ALL the fish!") -> PLAN look / touch / learn / have fun -> SONG 1
"Blub-Blub Fishy Day" -> count 5 fish -> TRY 1 the touch pool: a crab pinch, a starfish on his face = STARFISH PAPA ->
TRY 2 gift shop: the shark hat gets stuck = SHARK PAPA -> call & response (LOOK! TOUCH! WOW!) -> which green plush is
Froggy? -> TRY 3 the giant bubble button: Papa floats away inside a GIANT BUBBLE = BUBBLE PAPA (hook) -> sub BONK -> TRY 4
copying the sea lion: the ball bonks his head = SEAL PAPA "arf arf!" -> sad -> Tula: LOOK with your eyes / GENTLE two
fingers / QUIET voices / STAY TOGETHER -> SONG 2 "Bubbles Count to Ten" -> TWIST Froggy floats away on a fish balloon ->
CHASE (bench HOP, whale model DUCK, wet floor SLIDE, glass BONK + plush jellyfish hat) -> QUIZ "Where do fish live?" ->
Tula grabs the string with her long arm, Froggy drops onto a pile of soft plush whales -> final: Tula's bloop-bloop and
the fish swim into a big HEART -> fishy wiggle dance -> reprise party -> outro.
Hook (first 5 s): Papa floating in a giant bubble = BUBBLE PAPA! -> "How did THIS happen?!"."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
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
YEL = (255, 205, 60); TEAL = (20, 140, 155); PINK = (240, 100, 160); BROWN = (150, 95, 55)
WATER1, WATER2 = (60, 150, 220), (25, 80, 170)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]
FISHC = [(255, 200, 40), (255, 120, 160), (120, 220, 255), (255, 150, 50), (170, 120, 240), (120, 230, 150)]

mel = S.mel
SONG1 = [
    mel("Blub, blub, fish ~ies swim ~ming by,", "C5 C5 G5 E5 F5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Wave your fins and say good ~bye!", "D5 D5 A5 F5 G5 E5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Bub ~bles float up, one, two, three,", "E5 G5 C6 B5 A5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Tu ~la knows the whole big sea!", "F5 A5 G5 E5 D5 C5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Star ~fish, tur ~tle, ti ~ny shell,", "G5 A5 B5 C6 A5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Jel ~ly ~fish glow, oh so well,", "E5 F5 G5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Look and learn and smile so wide,", "C6 B5 A5 G5 E5 F5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Fish ~y day with friends in ~side!", "A5 G5 F5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, bub ~bles float up high,", "G4 C5 E5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, pop them, you and I!", "A4 D5 F5 A5 B5 A5 F5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, shin ~y, round and blue,", "B4 E5 G5 B5 C6 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Tu ~la blows a bub ~ble too!", "C6 B5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, they twirl and spin,", "E5 F5 G5 A5 B5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, let's pop a ~gain!", "F5 G5 A5 B5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Pop, pop, pop, we count to ten,", "G5 G5 G5 E5 F5 D5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Bub ~bles, bub ~bles, come a ~gain!", "C6 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Aq ~ua ~ri ~um fun, hoo ~ray!", "A5 G5 F5 E5 D5 B4 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 106, 112, 120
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
PRESS_U, GROW_U, LIFT_U, TUL3_U, OFF_U = 1.6, 2.4, 4.6, 13.0, 14.6          # try3
HOOK_BEAT, HOOK_U = "try3", LIFT_U + 1.0
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "We're at the AQUARIUM!"), ("open", 3.8, "papa", "So many fish!"), ("open", 6.6, "kid", "Look! A big turtle!"),
    ("open", 9.4, "papa", "I'll show you everything!"),
    ("plan", 0.6, "papa", "We look, we touch..."), ("plan", 4.6, "kid", "...we learn, we have fun!"), ("plan", 8.6, "star", "Fishy fun day!"),
    ("meet", 0.8, "kid", "Look! Tula is here!"), ("meet", 3.4, "tula", "Bloop-bloop! Welcome!"), ("meet", 5.8, "tula", "Eight arms... EIGHT HUGS!"),
    ("meet", 8.8, "tula", "I know ALL the fish!"), ("meet", 11.4, "kid", "Yay, Tula!"),
    ("count", 0.6, "tula", "Let's count the fish!"), ("count", 9.0, "kid", "FIVE fish!"),
    ("try1", 0.6, "papa", "The touch pool! Easy!"), ("try1", 3.6, "kid", "Papa, a crab!"), ("try1", 8.6, "kid", "Where is Papa's face?"),
    ("try1", 10.8, "tula", "A STARFISH PAPA!"), ("try1", 14.6, "papa", "Hello, little star!"), ("try1", 17.6, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "The gift shop! A hat!"), ("try2", 3.8, "kid", "Papa, it's too small!"), ("try2", 7.8, "kid", "A SHARK!"),
    ("try2", 10.6, "tula", "It's a SHARK PAPA!"), ("try2", 14.2, "papa", "Chomp, chomp!"), ("try2", 17.4, "kid", "Funny shark!"),
    ("callresp", 0.6, "tula", "Explore with us!"), ("callresp", 4.6, "tula", "Now TOUCH... gently!"), ("callresp", 8.6, "kid", "And WOW!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "tula", "He's with the toys!"), ("froggy", 7.0, "tula", "Which one is Froggy?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! I'm not a turtle!"), ("froggy", 14.4, "kid", "Silly Froggy!"),
    ("try3", 0.4, "papa", "A big button! PRESS!"), ("try3", 3.4, "kid", "Papa, a GIANT bubble!"), ("try3", 6.2, "papa", "I'm floating!"),
    ("try3", 8.6, "kid", "Papa is a BUBBLE PAPA!"), ("try3", 11.0, "papa", "Help! Bloop!"), ("try3", 13.0, "tula", "Long arms... gentle!"),
    ("try3", 15.8, "papa", "Thank you, Tula!"), ("try3", 18.6, "kid", "Pop goes Papa!"),
    ("try4", 0.6, "papa", "I can do sea lion tricks!"), ("try4", 3.6, "kid", "Papa, the ball!"), ("try4", 9.0, "kid", "Bonk, bonk, bonk!"),
    ("try4", 11.6, "tula", "A SEAL PAPA!"), ("try4", 14.8, "papa", "Arf, arf!"),
    ("sad", 1.0, "papa", "I'm a silly guide..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "tula", "I know aquarium rules!"), ("lesson", 3.6, "tula", "Look... touch gently..."), ("lesson", 7.2, "tula", "...quiet voices!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "And stay together!"), ("lesson", 18.2, "tula", "Let's pop bubbles!"),
    ("twist", 0.6, "kid", "Look, balloons!"), ("twist", 2.6, "frog", "Ribbit! A fishy balloon!"), ("twist", 5.6, "kid", "Froggy is floating!"),
    ("twist", 8.6, "papa", "He's flying away!"), ("twist", 11.6, "tula", "My arms are long!"), ("twist", 13.8, "tula", "Follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "tula", "A bench! HOP!"), ("chase", 12.4, "kid", "The big whale!"),
    ("chase", 16.6, "tula", "DUCK!"), ("chase", 22.0, "kid", "Wet floor! Uh-oh!"), ("chase", 27.4, "papa", "Slippy!"),
    ("chase", 31.4, "tula", "The glass! Look out!"), ("chase", 36.6, "papa", "A jellyfish hat!"), ("chase", 39.4, "tula", "Long arms... GOT IT!"),
    ("chase", 44.0, "kid", "There he is!"),
    ("land", 0.8, "kid", "Go, Tula, go!"), ("land", 2.4, "tula", "Got the string!"), ("land", 5.8, "frog", "Ribbit! Soft whales!"),
    ("land", 10.8, "papa", "Hooray for Tula!"), ("land", 14.2, "kid", "Eight-arm hug!"),
    ("final", 0.6, "tula", "Watch this! Bloop-bloop!"), ("final", 4.0, "kid", "The fish are coming!"), ("final", 9.6, "papa", "A fishy HEART!"),
    ("final", 13.4, "kid", "Best field trip ever!"),
    ("dance", 1.8, "tula", "Fishy wiggle dance!"), ("dance", 5.0, "kid", "Wiggle like a fish!"), ("dance", 9.2, "papa", "Blub, blub!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- sea props ----------------
def fish(d, x, y, s=1.0, col=FISHC[0], right=True, t=0.0):
    sx = 1 if right else -1; w = 70 * s; h = 42 * s; wag = 10 * s * math.sin(t * 10)
    d.polygon([(x - sx * w * 0.8, y), (x - sx * (w * 1.35), y - h * 0.7 + wag), (x - sx * (w * 1.35), y + h * 0.7 + wag)], fill=tuple(int(v * 0.85) for v in col), outline=OUTL)
    d.ellipse([x - w, y - h, x + w, y + h], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    d.polygon([(x - sx * w * 0.1, y - h * 0.9), (x + sx * w * 0.3, y - h * 1.5), (x + sx * w * 0.5, y - h * 0.8)], fill=tuple(int(v * 0.85) for v in col), outline=OUTL)
    d.line([(x - sx * w * 0.2, y - h * 0.8), (x - sx * w * 0.2, y + h * 0.8)], fill=(255, 255, 255), width=max(2, int(8 * s)))
    ex = x + sx * w * 0.5; d.ellipse([ex - 12 * s, y - 16 * s, ex + 12 * s, y + 8 * s], fill=(255, 255, 255), outline=OUTL, width=2); d.ellipse([ex - 5 * s + sx * 3 * s, y - 10 * s, ex + 5 * s + sx * 3 * s, y + 2 * s], fill=OUTL)
    d.arc([ex - 4 * s, y + 4 * s, ex + 22 * s * sx if sx > 0 else ex + 4 * s, y + 20 * s], 20, 160, fill=OUTL, width=2) if sx > 0 else d.arc([ex - 22 * s, y + 4 * s, ex + 4 * s, y + 20 * s], 20, 160, fill=OUTL, width=2)
def turtle(d, x, y, s=1.0, t=0.0, right=True):
    sx = 1 if right else -1; fl = 14 * s * math.sin(t * 3)
    for fy in (-1, 1):
        d.ellipse([x + sx * 40 * s - 40 * s, y + fy * 60 * s - 18 * s + fl * fy, x + sx * 40 * s + 40 * s, y + fy * 60 * s + 18 * s + fl * fy], fill=(120, 200, 120), outline=OUTL, width=3)
    d.ellipse([x + sx * 120 * s - 34 * s, y - 28 * s, x + sx * 120 * s + 34 * s, y + 28 * s], fill=(130, 210, 130), outline=OUTL, width=3)
    d.ellipse([x + sx * 130 * s - 8 * s, y - 14 * s, x + sx * 130 * s + 8 * s, y + 2 * s], fill=OUTL)
    d.ellipse([x - 100 * s, y - 70 * s, x + 100 * s, y + 70 * s], fill=(90, 160, 90), outline=OUTL, width=4)
    for k in range(3): d.ellipse([x - 70 * s + 50 * k * s, y - 30 * s, x - 30 * s + 50 * k * s, y + 10 * s], outline=(60, 120, 60), width=4)
def jelly(d, x, y, s=1.0, t=0.0, col=(255, 160, 220)):
    p = 1 + 0.08 * math.sin(t * 3)
    d.chord([x - 70 * s * p, y - 60 * s, x + 70 * s * p, y + 50 * s], 180, 360, fill=col, outline=OUTL, width=3)
    for k in range(5):
        tx = x - 50 * s + 25 * k * s; pts = [(tx + 8 * s * math.sin(t * 4 + k + j), y - 5 * s + 30 * s * j) for j in range(5)]
        d.line(pts, fill=col, width=max(3, int(6 * s)), joint="curve")
    for sx in (-1, 1): d.ellipse([x + sx * 22 * s - 6 * s, y - 30 * s, x + sx * 22 * s + 6 * s, y - 18 * s], fill=OUTL)
def starfish(d, x, y, r, col=(255, 140, 90), rot=0.0, face=True):
    pts = []
    for k in range(10):
        a = rot - math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(3, int(r / 22)), joint="curve")
    for k in range(5):
        a = rot - math.pi / 2 + k * 2 * math.pi / 5
        for j in (0.45, 0.7): d.ellipse([x + r * j * math.cos(a) - r * 0.05, y + r * j * math.sin(a) - r * 0.05, x + r * j * math.cos(a) + r * 0.05, y + r * j * math.sin(a) + r * 0.05], fill=(255, 220, 180))
    if face:
        for sx in (-1, 1): d.ellipse([x + sx * r * 0.16 - r * 0.07, y - r * 0.12, x + sx * r * 0.16 + r * 0.07, y + r * 0.04], fill=OUTL)
        d.arc([x - r * 0.15, y - r * 0.02, x + r * 0.15, y + r * 0.18], 20, 160, fill=OUTL, width=max(2, int(r / 30)))
def crab(d, x, y, s=1.0, t=0.0, pinch=0.0):
    for sx in (-1, 1):
        for k in range(3): d.line([(x + sx * 40 * s, y + 10 * s * k), (x + sx * 90 * s, y + 30 * s + 10 * s * k)], fill=(220, 70, 60), width=max(3, int(7 * s)))
        cx = x + sx * 90 * s; cy = y - 50 * s; op = 0.5 + 0.5 * math.sin(t * 12) if pinch else 0.3
        d.line([(x + sx * 40 * s, y - 10 * s), (cx, cy + 20 * s)], fill=(220, 70, 60), width=max(4, int(10 * s)))
        d.pieslice([cx - 30 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s], -90 + 40 * op, 270 - 40 * op, fill=(240, 90, 70), outline=OUTL)
    d.ellipse([x - 60 * s, y - 40 * s, x + 60 * s, y + 30 * s], fill=(240, 90, 70), outline=OUTL, width=4)
    for sx in (-1, 1):
        d.line([(x + sx * 20 * s, y - 36 * s), (x + sx * 24 * s, y - 66 * s)], fill=OUTL, width=4)
        d.ellipse([x + sx * 24 * s - 12 * s, y - 80 * s, x + sx * 24 * s + 12 * s, y - 56 * s], fill=(255, 255, 255), outline=OUTL, width=2); d.ellipse([x + sx * 24 * s - 5 * s, y - 72 * s, x + sx * 24 * s + 5 * s, y - 62 * s], fill=OUTL)
    d.arc([x - 20 * s, y - 20 * s, x + 20 * s, y + 4 * s], 20, 160, fill=OUTL, width=3)
def seaweed(d, x, base, h, t, col=(60, 170, 90)):
    pts = [(x + 18 * math.sin(t * 1.5 + j * 0.8), base - h * j / 6) for j in range(7)]
    d.line(pts, fill=OUTL, width=22, joint="curve"); d.line(pts, fill=col, width=14, joint="curve")
def bubble_ball(d, x, y, r, t=0.0, fill=None):
    d.ellipse([x - r, y - r, x + r, y + r], outline=(150, 210, 255), width=max(3, int(r / 18)), fill=fill)
    d.arc([x - r * 0.75, y - r * 0.75, x + r * 0.75, y + r * 0.75], 200, 250, fill=(255, 255, 255), width=max(4, int(r / 12)))
    d.ellipse([x - r * 0.55, y - r * 0.65, x - r * 0.35, y - r * 0.45], fill=(255, 255, 255))
def up_bubbles(d, x, y, t, n=8, spread=200, seed=2, h=300):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * 0.6 + k / n) % 1; bx = x + rnd.uniform(-spread, spread) + 20 * math.sin(t * 2 + k); by = y - h * ph; r = 8 + 12 * rnd.random()
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(200, 235, 255), width=3)
def sea_lion(d, x, base, t=0.0, clap=0.0, ball=None):
    d.ellipse([x - 160, base - 120, x + 120, base], fill=(140, 100, 70), outline=OUTL, width=5)
    d.polygon([(x - 40, base - 90), (x + 40, base - 90), (x + 70, base - 330), (x - 10, base - 340)], fill=(150, 108, 76), outline=OUTL)
    hx, hy = x + 40, base - 360
    d.ellipse([hx - 70, hy - 60, hx + 70, hy + 60], fill=(155, 112, 80), outline=OUTL, width=5)
    d.ellipse([hx + 30, hy - 5, hx + 100, hy + 40], fill=(175, 130, 95), outline=OUTL, width=4); d.ellipse([hx + 82, hy + 2, hx + 102, hy + 18], fill=OUTL)
    for k in range(3): d.line([(hx + 60, hy + 22 + 6 * k), (hx + 120, hy + 14 + 12 * k)], fill=OUTL, width=2)
    d.ellipse([hx - 10, hy - 30, hx + 14, hy - 6], fill=OUTL); d.ellipse([hx - 4, hy - 26, hx + 4, hy - 18], fill=(255, 255, 255))
    for sx in (-1, 1):
        a = 0.4 + 0.5 * clap * abs(math.sin(t * 10)); fx = x + 20 + sx * 70 * math.cos(a); fy = base - 190 - 40 * math.sin(a)
        d.ellipse([fx - 50, fy - 22, fx + 50, fy + 22], fill=(120, 85, 60), outline=OUTL, width=4)
    if ball: beach_ball(d, hx + 60, hy - 100 - 20 * abs(math.sin(t * 4)), 50, t)
def beach_ball(d, x, y, r, t=0.0):
    for k in range(6): d.pieslice([x - r, y - r, x + r, y + r], k * 60 + t * 90, k * 60 + 60 + t * 90, fill=RC[k], outline=OUTL)
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=4); d.ellipse([x - r * 0.18, y - r * 0.18, x + r * 0.18, y + r * 0.18], fill=(255, 255, 255), outline=OUTL, width=2)
def plush(d, x, base, kind, s=1.0, col=None):
    if kind == "turtle":
        d.ellipse([x - 90 * s, base - 110 * s, x + 90 * s, base - 10 * s], fill=col or (90, 170, 90), outline=OUTL, width=5)
        d.ellipse([x + 70 * s, base - 90 * s, x + 130 * s, base - 30 * s], fill=(130, 210, 130), outline=OUTL, width=4)
        d.ellipse([x + 100 * s, base - 72 * s, x + 114 * s, base - 58 * s], fill=OUTL)
        for k in range(3): d.ellipse([x - 60 * s + 45 * k * s, base - 80 * s, x - 25 * s + 45 * k * s, base - 45 * s], outline=(60, 120, 60), width=4)
    elif kind == "whale":
        d.ellipse([x - 150 * s, base - 140 * s, x + 130 * s, base], fill=col or (110, 160, 230), outline=OUTL, width=5)
        d.polygon([(x - 140 * s, base - 70 * s), (x - 220 * s, base - 140 * s), (x - 210 * s, base - 20 * s)], fill=col or (110, 160, 230), outline=OUTL)
        d.chord([x - 100 * s, base - 80 * s, x + 120 * s, base], 0, 180, fill=(230, 240, 255))
        d.ellipse([x + 60 * s, base - 100 * s, x + 80 * s, base - 80 * s], fill=OUTL)
    elif kind == "shark":
        d.ellipse([x - 140 * s, base - 120 * s, x + 140 * s, base - 10 * s], fill=(150, 165, 185), outline=OUTL, width=5)
        d.polygon([(x - 20 * s, base - 110 * s), (x + 20 * s, base - 200 * s), (x + 50 * s, base - 110 * s)], fill=(150, 165, 185), outline=OUTL)
        d.chord([x - 60 * s, base - 70 * s, x + 140 * s, base - 10 * s], 0, 180, fill=(240, 245, 250))
        d.ellipse([x + 80 * s, base - 90 * s, x + 98 * s, base - 72 * s], fill=OUTL)
def shark_hat(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); cy = hy - 40
    d.chord([x - 260, cy - 200, x + 260, cy + 140], 180, 360, fill=(150, 165, 185), outline=OUTL, width=6)
    d.rectangle([x - 260, cy - 30, x + 260, cy - 30], fill=OUTL)
    d.polygon([(x - 40, cy - 190), (x + 30, cy - 330), (x + 80, cy - 185)], fill=(150, 165, 185), outline=OUTL)
    for k in range(9):
        tx = x - 220 + 55 * k; d.polygon([(tx, cy - 32), (tx + 27, cy + 18), (tx + 54, cy - 32)], fill=(255, 255, 255), outline=OUTL)
    for sx in (-1, 1): d.ellipse([x + sx * 150 - 22, cy - 120, x + sx * 150 + 22, cy - 76], fill=OUTL)
def star_face(d, a, t):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"])
    starfish(d, x, hy - 10, 190, (255, 140, 90), 0.15 * math.sin(t * 2), True)
def jelly_hat(d, a, t):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 190 * s
    d.chord([x - 140, top - 110, x + 140, top + 70], 180, 360, fill=(255, 170, 225), outline=OUTL, width=5)
    for k in range(6):
        tx = x - 110 + 44 * k; d.line([(tx + 8 * math.sin(t * 4 + k + j), top - 20 + 40 * j) for j in range(4)], fill=(255, 170, 225), width=12, joint="curve")
    for sx in (-1, 1): d.ellipse([x + sx * 40 - 10, top - 70, x + sx * 40 + 10, top - 50], fill=OUTL)
def fish_balloon(d, x, y, t, col=(255, 80, 120)):
    d.line([(x, y + 80), (x - 10 + 10 * math.sin(t * 3), y + 200)], fill=(255, 255, 255), width=5)
    d.ellipse([x - 150, y - 95, x + 150, y + 95], fill=(255, 255, 255))
    fish(d, x, y, 2.0, col, True, t * 0.3)
    d.ellipse([x - 70, y - 60, x - 30, y - 30], fill=(255, 220, 230)); d.polygon([(x - 10, y + 82), (x + 10, y + 82), (x, y + 100)], fill=col, outline=OUTL)

# ---------------- the aquarium hall ----------------
TK0, TK1, TKY0, TKY1 = 820, 1880, 90, 790
def make_hall():
    img = Image.new("RGB", (W, H), (40, 60, 120)); d = ImageDraw.Draw(img)
    g = B.gradient(W, 820, (35, 55, 120), (60, 90, 160)).convert("RGB"); img.paste(g, (0, 0)); d = ImageDraw.Draw(img)
    for k in range(9): d.ellipse([60 + 90 * k, 120 + 40 * (k % 3), 80 + 90 * k, 140 + 40 * (k % 3)], fill=(90, 130, 200))
    # sign
    d.rounded_rectangle([90, 90, 700, 230], radius=30, fill=(255, 255, 255), outline=OUTL, width=6)
    B.big_text(d, (395, 160), "AQUARIUM", 80, BLUE, 1.0)
    # small side tank
    d.rounded_rectangle([110, 330, 560, 640], radius=20, fill=(60, 160, 220), outline=OUTL, width=8)
    for k in range(4): seaweed(d, 150 + 100 * k, 630, 160, 0.5 * k, (70, 190, 110))
    # big tank frame + water + sand
    w = B.gradient(TK1 - TK0, TKY1 - TKY0, WATER1, WATER2).convert("RGB"); img.paste(w, (TK0, TKY0)); d = ImageDraw.Draw(img)
    for k in range(5): d.polygon([(TK0 + 120 + 220 * k, TKY0), (TK0 + 200 + 220 * k, TKY0), (TK0 + 90 + 220 * k, TKY1), (TK0 + 10 + 220 * k, TKY1)], fill=(80, 170, 230))
    d.chord([TK0 - 100, TKY1 - 110, TK1 + 100, TKY1 + 120], 180, 360, fill=(240, 215, 150))
    for (rx, r) in ((TK0 + 140, 70), (TK1 - 200, 100), (TK0 + 600, 55)): d.chord([rx - r, TKY1 - r * 1.4, rx + r, TKY1 + r * 0.6], 180, 360, fill=(140, 140, 160), outline=OUTL, width=4)
    for k, (cx, cc) in enumerate(((TK0 + 340, PINK), (TK1 - 420, ORANGE), (TK0 + 820, PURP))):
        for j in range(4): d.line([(cx, TKY1 - 40), (cx - 50 + 33 * j, TKY1 - 140 - 20 * (j % 2))], fill=cc, width=16)
    d.rectangle([TK0, TKY0, TK1, TKY1], outline=OUTL, width=12); d.rectangle([TK0 - 20, TKY1, TK1 + 20, 830], fill=(70, 80, 110), outline=OUTL, width=5)
    # floor
    d.rectangle([0, 830, W, H], fill=(70, 110, 170)); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    for k in range(6): d.line([(0, 870 + 40 * k), (W, 870 + 40 * k)], fill=(80, 122, 185), width=4)
    return img
HALL = make_hall()
TANK_FISH = [(k, FISHC[k % 6], 0.9 + 0.3 * (k % 3), 160 + 95 * k) for k in range(6)]
def tank_life(d, t, heart_k=0.0):
    """animated fish in the big tank; heart_k 0..1 morphs them into a heart shape."""
    for k, col, s, y in TANK_FISH:
        sp = 60 + 25 * k; L_ = TK1 - TK0 - 260; ph = (t * sp / L_ + k * 0.37) % 2; right = ph < 1
        x = TK0 + 130 + (L_ * ph if right else L_ * (2 - ph)); yy = y + 20 * math.sin(t * 1.3 + k)
        if heart_k > 0:
            for j in range(4):
                a = (k * 4 + j) / 24 * 2 * math.pi; hx_ = 16 * math.sin(a) ** 3; hy_ = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
                tx_, ty_ = (TK0 + TK1) / 2 + 17 * hx_, 420 + 17 * hy_
                fx = x + (tx_ - x) * heart_k; fy = yy + (ty_ - yy) * heart_k
                if j == 0 or heart_k > 0.5: fish(d, fx, fy, 0.6 if heart_k > 0.5 else s, FISHC[(k + j) % 6], math.cos(a) > 0 if heart_k > 0.5 else right, t + j)
            continue
        fish(d, x, yy, s, col, right, t + k)
    turtle(d, TK0 + 200 + ((t * 40) % (TK1 - TK0 - 400)), 300 + 30 * math.sin(t * 0.7), 0.9, t)
    up_bubbles(d, TK1 - 200, TKY1 - 80, t, 8, 40, 4, 600)
def make_shop():
    img = Image.new("RGB", (W, H), (255, 236, 200)); d = ImageDraw.Draw(img)
    for x in range(0, W, 90): d.rectangle([x, 0, x + 45, 830], fill=(255, 228, 185))
    d.rounded_rectangle([700, 60, 1300, 180], radius=30, fill=(255, 255, 255), outline=OUTL, width=6); B.big_text(d, (1000, 120), "GIFT SHOP", 70, PINK, 1.0)
    for row, y in enumerate((420, 640)):
        d.rectangle([1050, y, 1880, y + 22], fill=(170, 110, 60), outline=OUTL, width=4)
        for k in range(5):
            kind = ["whale", "shark", "turtle", "whale", "shark"][(k + row) % 5]
            plush(d, 1140 + 170 * k, y, kind, 0.55, [(110, 160, 230), None, (90, 170, 90), (255, 160, 200), None][(k + row) % 5])
    d.rectangle([60, 300, 560, 830], fill=(110, 170, 230), outline=OUTL, width=6)
    for k in range(4): d.ellipse([100 + 110 * k, 220, 190 + 110 * k, 310], fill=RC[k], outline=OUTL, width=4); d.line([(145 + 110 * k, 310), (145 + 110 * k, 380)], fill=OUTL, width=3)
    d.rectangle([0, 830, W, H], fill=(120, 170, 230)); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    for k in range(6): d.line([(0, 870 + 40 * k), (W, 870 + 40 * k)], fill=(130, 180, 238), width=4)
    return img
SHOP = make_shop()

# ---------------- halls strip (chase) ----------------
TILE_KIND = ["tunnel", "jelly", "penguin", "tunnel", "jelly", "penguin"]
def make_tile(kind, i):
    img = Image.new("RGB", (W, H), (35, 55, 120)); d = ImageDraw.Draw(img)
    g = B.gradient(W, 830, (35, 55, 120), (55, 85, 155)).convert("RGB"); img.paste(g, (0, 0)); d = ImageDraw.Draw(img)
    if kind == "tunnel":
        d.chord([-200, 40, W + 200, 1500], 180, 360, fill=WATER1, outline=OUTL, width=10)
        d.chord([60, 220, W - 60, 1500], 180, 360, fill=(35, 55, 120))
        for k in range(6): fish(d, 200 + 320 * k, 200 + 60 * (k % 2), 0.8, FISHC[k], k % 2 == 0, k)
        for k in range(5): d.line([(W / 2 + (k - 2) * 440, 90), (W / 2 + (k - 2) * 520, 830)], fill=(90, 120, 190), width=10)
    elif kind == "jelly":
        for k in range(4):
            x = 260 + 460 * k; d.rounded_rectangle([x - 130, 160, x + 130, 830], radius=60, fill=(40, 40, 110), outline=OUTL, width=8)
            jelly(d, x, 360 + 80 * (k % 2), 0.9, k, [(255, 160, 220), (170, 200, 255), (200, 160, 255), (255, 200, 140)][k])
            jelly(d, x + 40, 600, 0.6, k + 2, [(170, 200, 255), (255, 160, 220), (255, 200, 140), (200, 160, 255)][k])
    else:
        d.rounded_rectangle([200, 180, 1700, 760], radius=30, fill=(200, 235, 255), outline=OUTL, width=10)
        d.polygon([(200, 600), (800, 480), (1200, 620), (1700, 520), (1700, 760), (200, 760)], fill=(250, 252, 255), outline=OUTL)
        for k in range(5):
            px = 380 + 280 * k; py = 560 - 20 * (k % 2)
            d.ellipse([px - 45, py - 120, px + 45, py + 40], fill=(40, 45, 60), outline=OUTL, width=4); d.ellipse([px - 30, py - 80, px + 30, py + 30], fill=(255, 255, 255))
            d.ellipse([px - 30, py - 150, px + 30, py - 90], fill=(40, 45, 60), outline=OUTL, width=4); d.polygon([(px - 8, py - 118), (px + 8, py - 118), (px, py - 100)], fill=ORANGE)
            for sx in (-1, 1): d.ellipse([px + sx * 12 - 5, py - 130, px + sx * 12 + 5, py - 120], fill=(255, 255, 255))
    d.rectangle([0, 830, W, H], fill=(70, 110, 170)); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    for k in range(6): d.line([(0, 870 + 40 * k), (W, 870 + 40 * k)], fill=(80, 122, 185), width=4)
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
TUNNEL = make_tile("penguin", 2)

# ---------------- audio ----------------
def bloop(mix, st, amp=0.2, n=3): S.tula_bloop_sfx(mix, st, amp, n)
def blubs(mix, a, b, amp=0.05):
    t = a; k = 0
    while t < b: mix.tone(t, 500 + 120 * (k % 4), 0.06, amp, "pluck"); mix.pop(t, amp); t += 0.35; k += 1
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
    ST.bed(mix, T, T + 12, "happy", 0.32, 108); blubs(mix, T + 0.4, T + 3.4, 0.04)
    chimes(mix, T + 1.0, 0.12); mix.add(T + 4.6, B.word_yay(), 0.8, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 3.6, 5.6, 7.6)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.34, 112)
    for k in range(3): bloop(mix, T + 0.4 + 0.6 * k, 0.16, 2)
    mix.add(T + 2.6, S.whistle_slide(400, 1200, 0.4, 0.1)); mix.boing(T + 2.8, 0.3)
    for k in range(8): mix.pop(T + 6.2 + 0.12 * k, 0.12)
    mix.add(T + 12.0, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["tula"] * 2 + ["all"] * 4, chords=("C", "F", "G", "C"))
    for L in L1:
        if L["li"] in (0, 2): blubs(mix, L["t0"] + 2.2, L["t0"] + 3.4, 0.04)
        if L["li"] == 3: bloop(mix, L["t0"] + 2.4, 0.1, 3)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): mix.pop(T + st, 0.25); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
PINCH1, STAR1 = 3.0, 5.4
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + PINCH1, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.tone(T + 1.6 + 0.25 * k, 1200, 0.05, 0.08, "wood")
    mix.tone(T + PINCH1, 1800, 0.08, 0.3, "wood"); mix.add(T + PINCH1 + 0.1, whoa(), 0.9, mouth="papa"); mix.add(T + PINCH1 + 0.2, S.whistle_slide(400, 1500, 0.6, 0.12))
    ST.bed(mix, T + PINCH1 + 0.4, T + STAR1, "chase", 0.3); plop(mix, T + STAR1, 0.6); mix.boing(T + STAR1 + 0.1, 0.4)
    ST.bed(mix, T + STAR1 + 1.0, T + 21, "happy", 0.3, 112); mix.add(T + 9.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
PULL2, STUCK2, SCARE2 = 2.0, 5.0, 7.6
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + PULL2, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(int((STUCK2 - PULL2) / 0.4)): squeak(mix, T + PULL2 + 0.4 * k, 0.1)
    mix.add(T + STUCK2, S.whoosh(0.3, 0.3)); mix.thud(T + STUCK2 + 0.1, 0.4)
    ST.bed(mix, T + STUCK2, T + SCARE2, "sneaky", 0.32)
    for k in range(4): mix.tone(T + SCARE2 - 1.6 + 0.4 * k, [110, 117, 110, 117][k], 0.3, 0.15, "bass")
    S.hit(mix, T + SCARE2, 0.5); ST.bed(mix, T + SCARE2 + 1.2, T + 21, "happy", 0.3, 112); mix.add(T + 10.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(2): mix.tone(T + 14.2 + 0.5 * k, 300, 0.1, 0.2, "wood")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 19.0 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    blubs(mix, T + 1.4, T + 4.4, 0.04); squeak(mix, T + 6.0, 0.1); squeak(mix, T + 7.0, 0.1)
    chimes(mix, T + 9.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
FRX = [880, 1100, 1320]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    squeak(mix, T + 10.6, 0.14); mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + PRESS_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.tone(T + PRESS_U, 600, 0.1, 0.3, "wood"); mix.riser(T + GROW_U, LIFT_U - GROW_U, 0.14)
    for k in range(int((LIFT_U - GROW_U) / 0.15)): mix.tone(T + GROW_U + 0.15 * k, 300 + 30 * k, 0.1, 0.05, "pluck")
    mix.boing(T + LIFT_U, 0.6); mix.add(T + LIFT_U + 0.1, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + LIFT_U + 0.6, T + TUL3_U, "sneaky", 0.32, 96)
    for k in range(8): mix.tone(T + LIFT_U + 0.8 + k, 900 + 60 * (k % 3), 0.3, 0.04, "glock")
    mix.add(T + 9.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    bloop(mix, T + TUL3_U - 0.4, 0.2, 3); mix.pop(T + OFF_U, 0.7); S.hit(mix, T + OFF_U, 0.3); chimes(mix, T + OFF_U + 0.2, 0.12)
    ST.bed(mix, T + OFF_U + 0.4, T + 22, "happy", 0.3, 116)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
BALL4, BONK4 = 2.2, [4.6, 5.4, 6.2]
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + BALL4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(4): mix.clap(T + 0.6 + 0.3 * k, 0.2)
    ST.bed(mix, T + BALL4, T + 7.0, "chase", 0.32)
    for k in range(5): mix.tone(T + BALL4 + 0.45 * k, 700, 0.06, 0.08, "wood")
    for st in BONK4: bonk(mix, T + st, 0.45)
    ST.bed(mix, T + 7.4, T + 19, "happy", 0.3, 116); mix.add(T + 10.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(6): mix.clap(T + 15.2 + 0.25 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("LOOK with your eyes", 1.0, 3.0), ("GENTLE touch", 3.6, 5.0), ("QUIET voices", 5.4, 7.0), ("STAY TOGETHER!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); bloop(mix, T + 0.2, 0.12, 2)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    bloop(mix, T + 18.8, 0.12, 2)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["tula"] * 2 + ["all"] * 6, chords=("C", "G", "F", "C"))
    for k, ht in enumerate(GL_T): mix.pop(ht, 0.3); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
GRABB_U, LIFTB_U = 3.0, 4.4
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + LIFTB_U, "happy", 0.32, 112)
    mix.boing(T + GRABB_U, 0.5); mix.add(T + LIFTB_U, S.whistle_slide(300, 1200, 1.2, 0.1))
    ST.bed(mix, T + LIFTB_U + 0.4, T + 17, "chase", 0.34); bloop(mix, T + 11.4, 0.18, 3); bloop(mix, T + 14.6, 0.16, 2)
BENCH_U, WHALE_U, WET_U, GLASS_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = BENCH_U + PAPA_LAG; mix.boing(T + bu, 0.5)
    gu = WHALE_U + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = WET_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(500, 1300, 1.0, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = GLASS_U + PAPA_LAG; bonk(mix, T + su, 0.7); mix.tone(T + su + 0.05, 2400, 0.3, 0.1, "bell")
    bloop(mix, T + 39.4, 0.2, 3); mix.add(T + 39.8, S.whoosh(0.6, 0.3, True, seed=9)); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
PILEX = 1500
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    bloop(mix, T + JUMP_U - 0.4, 0.2, 2); mix.add(T + JUMP_U, S.whistle_slide(400, 1200, 1.0, 0.1)); mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    mix.boing(T + STOP_U + 0.3, 0.5); squeak(mix, T + STOP_U + 0.9, 0.2)
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
HEART_U = 9.0
@a
def A_final(mix, T):
    ST.bed(mix, T, T + HEART_U, "calm", 0.32, 100); bloop(mix, T + 1.0, 0.2, 3); bloop(mix, T + 2.4, 0.2, 3)
    mix.riser(T + 4.0, HEART_U - 4.0, 0.12)
    mix.gong(T + HEART_U, 0.15); chimes(mix, T + HEART_U + 0.2, 0.16)
    for k in range(6): mix.tone(T + HEART_U + 0.4 + 0.15 * k, 1800 + 150 * k, 0.08, 0.06, "glock")
    mix.add(T + HEART_U + 0.8, B.word_yay(), 1.0, mouth="kid"); ST.bed(mix, T + HEART_U + 1.0, T + 18, "happy", 0.34, 116)
    mix.add(T + 15.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 15, "party", 0.38, 124); blubs(mix, T, T + 15, 0.03)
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
    if tula is None: tula = sc.te >= TL["meet"] + 2.6
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 520 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if tula: tula_at(sc, TX, FL, z=3, arm=30 + 8 * br, wiggle=0.2)
def life(sc, heart_k=0.0):
    t = sc.t; sc.under.append(lambda img, d: tank_life(d, t, heart_k))
def touch_pool(d, x, base, t, crab_k=None, star=True):
    d.polygon([(x - 330, base), (x + 330, base), (x + 300, base - 150), (x - 300, base - 150)], fill=(130, 140, 170), outline=OUTL)
    d.line([(x - 330, base), (x + 330, base), (x + 300, base - 150), (x - 300, base - 150), (x - 330, base)], fill=OUTL, width=6)
    d.ellipse([x - 290, base - 175, x + 290, base - 115], fill=(110, 200, 240), outline=OUTL, width=6)
    for k in range(3): d.ellipse([x - 220 + 170 * k, base - 160, x - 170 + 170 * k, base - 140], fill=(150, 220, 250))
    if star: starfish(d, x - 140, base - 150, 34, (255, 140, 90), 0.3, True)
    if crab_k is not None: crab(d, x + 140, base - 160 - 20 * crab_k, 0.6, t, crab_k)
V = {}
def v(f): V[f.__name__[2:]] = f; return f

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); Kd = sc.A["kid"]; P = sc.A["papa"]; life(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -20))
    if u < 3.4: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if 6.6 < u < 9.0: Kd.update(arm=150, arm_l=-40, look=(40, -40))
    if u > 9.4: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 900, "Field Trip Day!", 110, pop(u - 0.4, 0.4) * (1 - clamp((u - 3.0) / 0.4))) if u < 3.4 else None)
    if 6.6 < u < 8.8: sc.word("WOW!", 1500, 200, 120, YEL, u - 6.6)

@v
def V_sub(sc): cast(sc, tula=False); life(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_card(d, x, y, w, h, step, u):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 4 for k in range(4)]; cy = y - 20
    for k, cx in enumerate(xs):
        on = k <= step; r = 64
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 240, 255) if on else (240, 240, 240), outline=OUTL, width=4)
        if k == 0:
            for sx in (-1, 1): d.ellipse([cx + sx * 24 - 20, cy - 18, cx + sx * 24 + 20, cy + 18], fill=(255, 255, 255), outline=OUTL, width=3); d.ellipse([cx + sx * 24 - 8, cy - 6, cx + sx * 24 + 8, cy + 10], fill=OUTL)
        elif k == 1: starfish(d, cx, cy, 44, (255, 140, 90), 0.0, False)
        elif k == 2: fish(d, cx, cy, 0.55, FISHC[0], True, 0.2)
        else: B.star(d, cx, cy, 44, YEL)
        if k == step: S.ring(d, cx, cy, 78 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 104), ["LOOK", "TOUCH", "LEARN", "FUN!"][k], 40, BLUE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); life(sc)
    step = -1 if u < 1.6 else (0 if u < 3.6 else (1 if u < 5.6 else (2 if u < 7.6 else 3)))
    sc.ui.append(lambda img, d: plan_card(d, 1350, 330, 960, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0: cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, tula=False); P = sc.A["papa"]; Kd = sc.A["kid"]; life(sc)
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, 0))
    if u < 2.6:
        sc.over.append(lambda img, d: up_bubbles(d, 1500, FL - 40, t, 10, 120, 6, 400))
        if 0.4 < u < 2.4: sc.word("BLOOP-BLOOP!", 1450, 420, 100, TEAL, u - 0.4)
        Kd.update(arm=150, arm_l=-40, look=(40, -10))
    else:
        q = u - 2.6; ty = FL - 400 * (1 - ease(clamp(q / 0.5))) if q < 0.5 else FL
        hugk = clamp((u - 5.8) / 0.3) * (1 - clamp((u - 8.2) / 0.4))
        tula_at(sc, 1450, min(FL, FL - 300 * math.sin(math.pi * clamp(q / 0.6))), hug=hugk, laugh=u > 3.0, arm=150 if u < 8.8 else 170, arm_l=-60 if u < 8.8 else -170, wiggle=0.6)
        if 5.8 < u < 8.2: sc.word("EIGHT HUGS!", 1150, 300, 100, PINK, u - 5.8); sc.over.append(lambda img, d: [heart(d, 1450 + 200 * math.cos(k * 0.8 + u), 520 + 80 * math.sin(k * 0.8 + u), 24) for k in range(8)])
        if 8.8 < u < 11.2: sc.word("TOUR GUIDE TULA!", 1300, 200, 90, TEAL, u - 8.8)
        if u > 11.4: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2); life(sc)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    Tu = sc.A["tula"]; Tu.update(x=1500, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, wiggle=0.8)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li == 3: Tu.update(hug=0.8)
    if li in (4, 5): sc.over.append(lambda img, d: (starfish(d, 1120, 760, 50, (255, 140, 90), t), jelly(d, 1700, 300, 0.8, t)))

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]
    sc.A["papa"].update(x=560, look=(40, -20)); sc.A["kid"].update(x=240, look=(40, -20)); Tu.update(x=1700, wiggle=0.5, look=(-30, -30))
    def five(img, d):
        for k, st in enumerate(COUNT_C):
            q = clamp((u - st) / 0.6)
            if q <= 0: continue
            x = TK0 - 100 + (280 + 170 * k - (-100)) * ease(q) + 30 * math.sin(t * 2 + k); y = 240 + 90 * (k % 2) + 20 * math.sin(t * 1.4 + k)
            x = TK0 + 150 + 170 * k + 30 * math.sin(t * 2 + k) if q >= 1 else TK1 - (TK1 - TK0 - 150 - 170 * k) * ease(q)
            fish(d, x, y, 1.2, FISHC[k], q >= 1, t + k)
    sc.under.append(lambda img, d: up_bubbles(d, TK1 - 200, TKY1 - 80, t, 8, 40, 4, 600)); sc.under.append(five)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.2: sc.word(str(k + 1), TK0 + 150 + 170 * k, 470, 100, FISHC[k], u - st); Tu.update(arm=150, arm_l=-40)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(220, 240, 255) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: fish(d, x, 100, 0.4, FISHC[k], True, 0)
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 fish!", 110, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        Tu.update(laugh=True, hug=0.7)

# ---------------- TRY 1: the touch pool -> STARFISH PAPA ----------------
POOLX = 1150
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; life(sc)
    badge_ui(sc, 1, "TOUCH POOL!", BLUE, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=400); Tu.update(x=1680)
    ck = 1.0 if 1.6 < u < PINCH1 + 0.6 else 0.0
    starfly = PINCH1 + 0.4 < u
    sc.mid.append(lambda img, d: touch_pool(d, POOLX, FL + 20, t, ck, not starfly))
    hy = B.head_y(PS, FL)
    if u < PINCH1:
        P.update(x=840, arm=95, arm_l=-60, look=(40, 30), laugh=u < 1.6)
        if u > 1.6: sc.word("SNIP, SNIP!", POOLX + 140, 560, 90, RED, u - 1.6)
    elif u < STAR1:
        q = u - PINCH1; P.update(x=840, feet=FL - 260 * math.sin(math.pi * clamp(q / 1.2)), arm=170, arm_l=-170, mouth=1.0, brows=1, noshadow=True)
        if q < 1.2: sc.word("PINCH!", 840, 200, 150, RED, q)
        sq = clamp((q - 0.2) / (STAR1 - PINCH1 - 0.2)); sx_, sy_ = POOLX - 140 + (840 - POOLX + 140) * sq, FL - 130 + (hy - 10 - FL + 130) * sq - 300 * math.sin(math.pi * sq)
        sc.over.append(lambda img, d: starfish(d, sx_, sy_, 34 + 150 * sq * sq, (255, 140, 90), sq * 8, True))
        Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    else:
        q = u - STAR1; sc.starface = u < 18.4
        P.update(x=840, arm=150 + 20 * math.sin(q * 4), arm_l=-150, tilt=5 * math.sin(q * 3), laugh=u > 14.6)
        if q < 1.0: sc.word("SPLAT!", 1150, 250, 140, ORANGE, q); sc.shake = 6 * (1 - q)
        if 5.4 < u < 8.4: sc.word("STARFISH PAPA!", 1200, 250, 110, ORANGE, u - 5.4 + 0.0)
        if q > 2.6: cheer(sc, "kid", u) if q < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > 10.6: Tu.update(laugh=True, hug=0.6)
        if u > 18.4:
            q2 = u - 18.4; sc.over.append(lambda img, d: starfish(d, 840 + (POOLX - 140 - 840) * clamp(q2 / 0.8), hy - 10 + (FL - 130 - hy + 10) * clamp(q2 / 0.8) - 200 * math.sin(math.pi * clamp(q2 / 0.8)), 150 - 116 * clamp(q2 / 0.8), (255, 140, 90), q2 * 4, True))

# ---------------- TRY 2: gift shop shark hat -> SHARK PAPA ----------------
@v
def V_try2(sc):
    u, t = sc.u, sc.t; sc.bg = "shop"; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]
    badge_ui(sc, 2, "GIFT SHOP!", PINK, None if u < 19.0 else False)
    Kd.update(x=230); sc.A["frog"].update(x=420); Tu.update(x=1560)
    hy = B.head_y(PS, FL)
    if u < STUCK2:
        P.update(x=760, arm=170, arm_l=-170 if u > PULL2 else -60, look=(0, -40), laugh=u < PULL2, brows=1 if u > 3.4 else 0)
        q = clamp((u - PULL2) / (STUCK2 - PULL2)); hy_hat = hy - 300 + 220 * q * q + 10 * math.sin(u * 12) * (u > PULL2)
        sc.over.append(lambda img, d: (plush(d, 760, hy_hat + 10, "shark", 0.7)))
        if u > PULL2: sc.word("PUSH! PULL!", 1150, 300, 100, PINK, u - PULL2)
        if u > 3.8: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    else:
        q = u - STUCK2; sc.sharkhat = True
        P.update(x=760 + (80 * math.sin(q * 3) if q > 2.6 else 0), arm=150 + 20 * math.sin(q * 6), arm_l=-150 - 20 * math.sin(q * 6), feet=FL - abs(math.sin(q * 4)) * 20 * (q > 2.6))
        if q < 1.0: sc.word("SCHLUMP!", 1150, 250, 120, PINK, q)
        if 2.6 < q < 4.4: Kd.update(arm=170, arm_l=-170, brows=1, mouth=1.0, x=230 - 40 * math.sin(q * 8)); sc.word("SHARK!", 300, 250, 130, RED, q - 2.6)
        if 5.0 < q < 8.0: sc.word("SHARK PAPA!", 1250, 250, 120, BLUE, q - 5.0)
        if q > 4.4: cheer(sc, "kid", u) if q < 8 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if q > 4.8: Tu.update(laugh=True, hug=0.6)
        if 14.2 < u < 15.6: sc.word("CHOMP!", 760, 180, 110, BLUE, u - 14.2)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]; Tu.update(x=1550); life(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "LOOK!", 160, BLUE, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "TOUCH!", 160, ORANGE, pop(u - 5.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 10))))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "WOW!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "EXPLORE WITH US!", u + 0.6, TEAL, y=300))
    for nm in ("kid", "papa", "tula"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=150, arm_l=-150, look=(40, -40) if nm != "tula" else (-30, -40))
        if 5.4 < u < 8.4: a_.update(arm=95, arm_l=-60, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 5, 30))

# ---------------- which green plush is Froggy? ----------------
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; sc.bg = "shop"; cast(sc); F = sc.A["frog"]; Tu = sc.A["tula"]
    sc.A["papa"].update(x=620, look=(40, 20)); Tu.update(x=1720, look=(-30, 20)); sc.A["kid"].update(look=(40, 20))
    sq = 10.4 < u < 11.0
    def bin_(img, d):
        d.rounded_rectangle([720, FL - 70, 1480, FL + 40], radius=20, fill=(255, 200, 90), outline=OUTL, width=6)
        for i, x in enumerate(FRX):
            if i == 1 and 2.0 < u < 11.6: continue
            plush(d, x, FL - 40 - (12 if (sq and i == 0) else 0), "turtle", 0.9)
    sc.mid.append(bin_)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (FRX[1], FL - 40), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6:
        F.update(x=FRX[1], feet=FL - 40, z=7, noshadow=True)
        sc.over.append(lambda img, d: d.ellipse([FRX[1] - 90, FL - 150, FRX[1] + 90, FL - 60], fill=(90, 170, 90), outline=OUTL, width=5))
        sc.over.append(lambda img, d: [d.ellipse([FRX[1] - 60 + 45 * k, FL - 130, FRX[1] - 25 + 45 * k, FL - 95], outline=(60, 120, 60), width=4) for k in range(3)])
    else:
        F.update(x=FRX[1], feet=FL - 40 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.5)), z=7, noshadow=True)
        sc.word("RIBBIT!", FRX[1], 470, 110, GREEN, u - 11.6)
    if 4.0 < u < 7.0: sc.word("SO MANY TURTLES!", 1100, 300, 90, GREEN, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Which one is Froggy?", 110, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, FRX[i], FL - 260, 90, [RED, BLUE, ORANGE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, 30))
    if sq: sc.word("SQUEAK!", FRX[0], 600, 100, PINK, u - 10.4)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the giant bubble -> BUBBLE PAPA floats (hook) ----------------
BTX = 1180
def bubble_machine(d, x, base, t, on=False, press=0.0):
    d.rounded_rectangle([x - 120, base - 380, x + 120, base], radius=30, fill=(120, 200, 240), outline=OUTL, width=6)
    d.ellipse([x - 90, base - 360, x + 90, base - 190], fill=(200, 240, 255), outline=OUTL, width=5)
    B.big_text(d, (x, base - 130), "BUBBLES", 40, BLUE, 1.0)
    by = base - 60 + 10 * press; d.ellipse([x - 44, by - 34, x + 44, by + 20], fill=RED, outline=OUTL, width=5)
    if on: up_bubbles(d, x, base - 380, t, 10, 80, 2, 300)
def papa_bub(u):
    """centre + radius of Papa's giant bubble and his float offset."""
    if u < LIFT_U: return 0.0, 0.0
    q = u - LIFT_U; up = min(170, 110 * q) if u < TUL3_U else 170 - 170 * ease(clamp((u - TUL3_U) / (OFF_U - TUL3_U)))
    return up, 30 * math.sin(q * 1.3)
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; life(sc)
    badge_ui(sc, 3, "BUBBLE BUTTON!", PURP, None if u < 20.0 else False)
    Kd.update(x=220); sc.A["frog"].update(x=400); Tu.update(x=1680)
    px = 900; hy = B.head_y(PS, FL)
    press = 1.0 if PRESS_U < u < PRESS_U + 0.4 else 0.0
    sc.mid.append(lambda img, d: bubble_machine(d, BTX + 220, FL + 10, t, u > PRESS_U, press))
    up, dx = papa_bub(u)
    if u < LIFT_U:
        P.update(x=px, arm=95 if u < PRESS_U + 0.4 else 60, arm_l=-60, look=(40, 10), laugh=u < PRESS_U)
        if u > GROW_U:
            r = 60 + 260 * ease(clamp((u - GROW_U) / (LIFT_U - GROW_U))); cx_, cy_ = BTX + 220 - (BTX + 220 - px) * clamp((u - GROW_U) / (LIFT_U - GROW_U)), hy + 60
            sc.over.append(lambda img, d: bubble_ball(d, cx_, cy_, r, t))
            Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
        if PRESS_U < u < PRESS_U + 1.2: sc.word("PRESS!", BTX + 220, 480, 110, RED, u - PRESS_U)
    elif u < OFF_U:
        q = u - LIFT_U
        P.update(x=px + dx, feet=FL - up, arm=150 + 20 * math.sin(q * 3), arm_l=-150 - 20 * math.sin(q * 3), mouth=0.8 if q < 2 else None, brows=1, tilt=8 * math.sin(q * 1.5), noshadow=True, z=6)
        if P.get("mouth") is None: P.pop("mouth", None)
        cy_ = hy + 60 - up
        if u < OFF_U - 0.2: sc.over.append(lambda img, d: bubble_ball(d, px + dx, cy_, 320, t))
        if q < 1.2: sc.word("FLOAT!", 1300, 330, 130, BLUE, q)
        if 4.0 < u < 7.4 and not sc.hook: sc.word("BUBBLE PAPA!", 1350, 230, 110, BLUE, u - 4.0) if u > 7.0 else None
        if 7.0 < u < 10.4 and not sc.hook: sc.word("BUBBLE PAPA!", 1400, 230, 110, BLUE, u - 7.0)
        if q > 1.0: cheer(sc, "kid", u) if u < 11.4 else Kd.update(arm=150, arm_l=-150, look=(40, -40))
        Kd.update(look=(40, -40))
        if u > TUL3_U - 1.0:
            Tu.update(x=1300, arm=170, arm_l=-170, laugh=True, hug=0.6, z=7)
            if u > TUL3_U: sc.word("GENTLE...", 1350, 330, 100, TEAL, u - TUL3_U)
        if OFF_U - 0.2 < u: sc.word("POP!", px, 250, 150, PINK, u - OFF_U + 0.2)
    else:
        q = u - OFF_U
        if q < 1.0: sc.word("POP!", px, 250, 150, PINK, q + 0.2); sc.over.append(lambda img, d: [d.ellipse([px + 300 * math.cos(k) * (0.5 + q) - 10, hy + 60 + 300 * math.sin(k) * (0.5 + q) - 10, px + 300 * math.cos(k) * (0.5 + q) + 10, hy + 60 + 300 * math.sin(k) * (0.5 + q) + 10], fill=(200, 235, 255)) for k in range(12)])
        P.update(x=px, arm=150, arm_l=-150, laugh=q > 1.2)
        tula_at(sc, 1300, FL, hug=0.8 if q < 1.6 else 0.0, arm=170, arm_l=-60, laugh=True)
        if q > 3.8: cheer(sc, "kid", u)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]; life(sc)
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 300))

# ---------------- TRY 4: sea lion tricks -> SEAL PAPA ----------------
SLX = 1350
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]; life(sc)
    badge_ui(sc, 4, "SEA LION TRICKS!", BROWN, None if u < 17.0 else False)
    Kd.update(x=220); sc.A["frog"].update(x=360); Tu.update(x=1720, look=(-30, 0))
    px = 760; P.update(x=px); hy = B.head_y(PS, FL)
    sc.mid.append(lambda img, d: (d.rounded_rectangle([SLX - 220, FL - 60, SLX + 200, FL + 30], radius=30, fill=(140, 140, 160), outline=OUTL, width=5), sea_lion(d, SLX, FL - 40, t, 1.0 if (u < BALL4 or u > 9.0) else 0.0, u < BALL4)))
    top = hy - 220
    if u < BALL4:
        P.update(arm=150, arm_l=-150, laugh=True)
        if u > 0.6: sc.word("ARF! ARF!", SLX + 80, 300, 100, BROWN, u - 0.6)
    else:
        if u < BONK4[0]:
            q = (u - BALL4) / (BONK4[0] - BALL4); bx, by = SLX + 100 + (px - SLX - 100) * q, 420 + (top - 420) * q - 200 * math.sin(math.pi * q)
            P.update(arm=95, arm_l=-60, look=(40, -30))
        elif u < 7.0:
            q = u - BONK4[0]; j = min(2, int(q / 0.8)); qq = (q - 0.8 * j) / 0.8
            bx, by = px + (60 * j - 60) + 40 * qq, top - 260 * math.sin(math.pi * qq)
            P.update(arm=170, arm_l=-170, look=(0, -50), brows=1, mouth=0.6, tilt=8 * math.sin(u * 8))
            if qq < 0.4: sc.word("BONK!", px + 220, 260 - 40 * j, 110, ORANGE, qq)
        else:
            q = u - 7.0; bx, by = px + 60 + 400 * clamp(q / 1.4), FL - 60 - 200 * abs(math.sin(q * 4)) * max(0, 1 - q / 2)
            P.update(arm=60, arm_l=-60, brows=1 if q < 2 else 0, tilt=10 * math.sin(q * 3) * max(0, 1 - q / 3))
            if q < 3.0: sc.over.append(lambda img, d: ST.dizzy(d, px, hy - 260, t, 100, 5))
        sc.over.append(lambda img, d: beach_ball(d, bx, by, 60, u * 2))
        if u > 3.6: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.9)
    if u > 9.0:
        cheer(sc, "kid", u) if u < 12 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if u > 11.0: Tu.update(laugh=True, hug=0.7)
        if 11.6 < u < 14.6: sc.word("SEAL PAPA!", 1250, 250, 120, BROWN, u - 11.6)
        if u > 14.8:
            P.update(laugh=True, arm=95 + 50 * abs(math.sin(u * 10)), arm_l=-95 - 50 * abs(math.sin(u * 10)))
            if u < 17.0: sc.word("ARF! ARF!", px + 200, 300, 100, BROWN, u - 14.8)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc); life(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["tula"].update(look=(-10, 20), brows=2, x=1600)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30); sc.A["frog"].update(x=230)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); Tu = sc.A["tula"]; P = sc.A["papa"]; Kd = sc.A["kid"]; life(sc)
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
    if 1.0 < u < 3.6: Tu.update(arm=170, arm_l=-60, look=(-40, -40))
    elif 3.6 <= u < 5.4:
        sc.mid.append(lambda img, d: touch_pool(d, 1250, FL + 20, t, None, True)); Tu.update(arm=95, laugh=True)
        sc.word("TWO FINGERS!", 1250, 600, 80, ORANGE, u - 3.6)
    elif 5.4 <= u < 7.4: Tu.update(arm=95, arm_l=-60); sc.word("Shhh...", 1300, 400, 90, TEAL, u - 5.4)
    elif 7.4 <= u < 10.6: Tu.update(hug=1.0, laugh=True)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: Tu.update(laugh=True, hug=0.6, feet=hop(u, 6, 30))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b; life(sc)
    L = K.line_at(L2, t); n = sum(1 for x in GL_T if t >= x)
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["tula"].update(x=1650, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, wiggle=0.8, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    def bub(img, d):
        for k in range(10):
            if k < n: continue
            bubble_ball(d, 900 + 95 * k, 520 + 60 * math.sin(t * 1.5 + k), 44, t, (190, 230, 255)); d.ellipse([900 + 95 * k - 46, 520 + 60 * math.sin(t * 1.5 + k) - 46, 900 + 95 * k + 46, 520 + 60 * math.sin(t * 1.5 + k) + 46], outline=(255, 255, 255), width=4)
    sc.over.append(bub)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9:
            x = 900 + 95 * k; sc.word(str(k + 1), x, 400, 90, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
            sc.word("POP!", x, 520, 60, PINK, t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 60, x + 34, 128], fill=(220, 240, 255) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: B.star(d, x, 94, 22, YEL)
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy floats away on a fish balloon ----------------
BALX = 1100
def bal_pos(u):
    if u < LIFTB_U: return BALX, FL - 420
    q = u - LIFTB_U; return BALX + 60 * q * q + 80 * q, FL - 420 - min(160, 60 * q)
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; Tu = sc.A["tula"]; life(sc)
    Tu.update(x=1550); bx, by = bal_pos(u)
    if bx < W + 300:
        sc.over.append(lambda img, d: fish_balloon(d, bx, by, t))
        if u < GRABB_U:
            sc.over.append(lambda img, d: d.line([(bx, by + 200), (bx, FL - 60)], fill=(255, 255, 255), width=5))
            if u > 2.0: fx, fy = arc((FX, FL + 5), (bx, by + 250), (u - 2.0) / 1.0, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
        else: F.update(x=bx - 10 + 10 * math.sin(t * 3), feet=by + 250 + 8 * math.sin(t * 4), z=7, noshadow=True, s=0.45)
    else: F.update(nodraw=True)
    if u < 2.0: cheer(sc, "kid", u)
    if LIFTB_U < u < LIFTB_U + 1.4: sc.word("UP, UP, UP!", 1300, 250, 120, ORANGE, u - LIFTB_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -40), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -40), laugh=False)
    if 11.6 < u < 14.0: Tu.update(hug=1.0, laugh=True)
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=520 + 1500 * ease(clamp((u - 15.4) / 2.0)))
        Tu.update(x=1550 + 600 * ease(clamp((u - 14.4) / 1.0)), wiggle=1.0, mirror=False)

# ---------------- chase through the halls ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_bal(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_balloon(sc, x, t):
    y = 300 + 30 * math.sin(t * 1.2)
    sc.over.append(lambda img, d: fish_balloon(d, x, y, t))
    return sc.actor("frog", "frog", x - 10 + 10 * math.sin(t * 3), y + 250 + 8 * math.sin(t * 4), 0.45, z=7, noshadow=True)
def bench(d, x):
    d.rounded_rectangle([x - 220, FL - 110, x + 220, FL - 70], radius=10, fill=(170, 110, 60), outline=OUTL, width=5)
    for sx in (-1, 1): d.rectangle([x + sx * 180 - 14, FL - 70, x + sx * 180 + 14, FL + 10], fill=(110, 110, 130), outline=OUTL, width=4)
def whale_model(d, x, t):
    for sx in (-1, 1): d.line([(x + sx * 200, 0), (x + sx * 200, 360)], fill=OUTL, width=4)
    plush(d, x, 600 + 10 * math.sin(t * 2), "whale", 2.2, (90, 130, 200))
def wet_floor(d, x):
    d.ellipse([x - 300, FL - 30, x + 300, FL + 40], fill=(160, 210, 250), outline=(100, 160, 230), width=5)
    d.polygon([(x + 220, FL - 20), (x + 300, FL - 20), (x + 270, FL - 200), (x + 250, FL - 200)], fill=YEL, outline=OUTL)
    d.polygon([(x + 200, FL - 20), (x + 260, FL - 200), (x + 240, FL - 200), (x + 180, FL - 20)], fill=(240, 190, 40), outline=OUTL)
    B.big_text(d, (x + 262, FL - 100), "!", 50, OUTL, 1.0)
def glass(d, x, t):
    d.rectangle([x - 200, 160, x + 200, FL], fill=(150, 210, 245), outline=OUTL, width=8)
    for k in range(3): d.line([(x - 150 + 60 * k, 200), (x - 60 + 60 * k, 320)], fill=(255, 255, 255), width=8)
    d.rounded_rectangle([x - 180, FL - 130, x + 180, FL - 20], radius=16, fill=(255, 200, 90), outline=OUTL, width=5)
    for k in range(3): jelly(d, x - 110 + 110 * k, FL - 150, 0.45, t + k, [(255, 170, 225), (170, 200, 255), (200, 160, 255)][k])
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_bal(u); frog_balloon(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(BENCH_U); bu = BENCH_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: bench(d, xb))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, TEAL, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(WHALE_U); gu = WHALE_U + PAPA_LAG
    if -800 < xg < W + 800: sc.mid.append(lambda img, d: whale_model(d, xg, t))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xw = at(WET_U); tu = WET_U + PAPA_LAG
    if -600 < xw < W + 600: sc.back.append(lambda img, d: wet_floor(d, xw))
    if tu - 0.2 < u < tu + 1.6:
        P.update(tilt=-20 * math.sin((u - tu) * 6), arm=170, arm_l=-170, mouth=0.9, feet=FL - 10)
        if u < tu + 1.4: sc.word("SLIDE!", PXC + 200, 240, 120, BLUE, u - tu + 0.2)
    xs = at(GLASS_U); su = GLASS_U + PAPA_LAG
    if -500 < xs < W + 500: sc.back.append(lambda img, d: glass(d, xs + 160, t))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.5: sc.jellyhat = True
    tx = PXC + 330 + 20 * math.sin(u * 2); tkw = dict(wiggle=1.0, mirror=False, z=3)
    if 39.4 < u:
        tkw["arm"] = 170; tkw["z"] = 7
        if u < 41.0: sc.word("LONG ARMS... GOT IT!", 1250, 250, 80, TEAL, u - 39.4)
    tula_at(sc, tx, FL - abs(math.sin(u * 9)) * 20, **tkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT BALLOON!", u + 0.3, RED, y=300))

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_bal(min(u + 2.0, 44.0)), WX + 300); frog_balloon(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.jellyhat = True
    tula_at(sc, PXC + 330, FL, wiggle=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0: d.rounded_rectangle([cx - 80 * s, cy - 50 * s, cx + 80 * s, cy + 60 * s], radius=int(12 * s), fill=WATER1, outline=OUTL, width=4); fish(d, cx, cy + 5 * s, 0.55 * s, FISHC[0], True, 0)
        elif i == 1:
            d.rectangle([cx - 12 * s, cy, cx + 12 * s, cy + 70 * s], fill=(150, 100, 60), outline=OUTL, width=3); d.ellipse([cx - 65 * s, cy - 70 * s, cx + 65 * s, cy + 30 * s], fill=(90, 180, 80), outline=OUTL, width=4)
        else:
            d.rounded_rectangle([cx - 70 * s, cy - 60 * s, cx + 70 * s, cy + 70 * s], radius=int(10 * s), fill=(230, 232, 240), outline=OUTL, width=4)
            d.rounded_rectangle([cx - 50 * s, cy - 20 * s, cx + 50 * s, cy + 50 * s], radius=int(8 * s), fill=(255, 160, 70), outline=OUTL, width=3)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Where do fish live?", 96, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "In water"), ("B", "In a tree"), ("C", "In an oven")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "In WATER!", 110, GREEN, pop((u - 8.0) % 1, 0.25)))

def plush_pile(d, x, base):
    for (dx, dy, kind, col) in ((-150, 0, "whale", (110, 160, 230)), (130, 0, "whale", (255, 160, 200)), (0, -90, "whale", (150, 220, 160)), (-60, -170, "turtle", None)):
        plush(d, x + dx, base + dy, kind, 0.9, col)
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "tunnel"
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U; by = 300
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (PILEX - 1100) * (1 - (1 - q) ** 2); by = 300
    else: bx = PILEX; by = 300
    sc.under.append(lambda img, d: plush_pile(d, PILEX, FL + 10))
    if u < STOP_U + 0.3:
        sc.over.append(lambda img, d: fish_balloon(d, bx, by, t))
        sc.actor("frog", "frog", bx - 10, by + 250, 0.45, z=7, noshadow=True)
    else:
        q = u - STOP_U - 0.3; fx, fy = arc((bx, by + 250), (PILEX, FL - 190), clamp(q / 0.6), 120)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 190 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45 if q < 0.6 else FS, z=6, noshadow=True)
        sc.over.append(lambda img, d: fish_balloon(d, PILEX - 380, 330 + 10 * math.sin(t), t))
        if 0.6 < q < 1.8: sc.word("SQUISH!", PILEX, 300, 120, GREEN, q - 0.6)
        if 1.8 < q < 3.8: sc.word("SOFT LANDING!", 960, 300, 100, ORANGE, q - 1.8)
    if u < GRAB_U: tula_at(sc, 200 + (bx - 420) * ease(u / GRAB_U), FL - 30 * abs(math.sin(u * 16)), mirror=False, wiggle=1.0, z=7, arm=170)
    else:
        tx = bx - 380 if u < STOP_U + 0.3 else PILEX - 380
        tula_at(sc, tx, FL, mirror=False, arm=170 if u < STOP_U + 0.3 else 150, arm_l=-95 if u < STOP_U else -150, laugh=u > STOP_U + 1.0, hug=0.8 if u > 14.0 else 0.0, z=5)
        if u < STOP_U + 0.3: sc.over.append(lambda img, d: d.line([(tx + 60, FL - 380), (bx, by + 200)], fill=(255, 255, 255), width=5))
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1100, 520, 100, TEAL, u - GRAB_U)
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.jellyhat = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 160 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1000 + 90 * k, 600 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, TULA, GO!", u + 0.6, TEAL, y=300))

@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; Tu = sc.A["tula"]
    P.update(x=560, look=(40, -30)); Kd.update(x=260, look=(40, -30)); Tu.update(x=1640, look=(-30, -30)); sc.A["frog"].update(x=420)
    hk = ease(clamp((u - 3.0) / (HEART_U - 3.0))); life(sc, hk)
    if u < HEART_U:
        if u < 3.4: Tu.update(arm=170, arm_l=-60, wiggle=1.0); sc.over.append(lambda img, d: up_bubbles(d, 1640, FL - 300, t, 8, 60, 3, 300))
        if 1.0 < u < 3.0: sc.word("BLOOP-BLOOP!", 1500, 470, 90, TEAL, u - 1.0)
        if u > 4.0: Kd.update(arm=150, arm_l=-40, brows=1)
    else:
        q = u - HEART_U
        if q < 1.2: sc.word("A FISHY HEART!", 1350, 760, 100, PINK, q)
        for nm in ("kid", "papa"): cheer(sc, nm, u)
        Tu.update(hug=1.0, laugh=True, feet=hop(u, 5, 30))
        if q > 3.8: sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 900, "TA-DA!", 160, pop(q - 3.8, 0.3)))
        sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, q * 0.6, 40, seed=3))

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc); life(sc)
    for i, (nm, x) in enumerate((("kid", 300), ("papa", 700), ("tula", 1650))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st], feet=FL - (14 if st % 2 else 0))
    sc.A["tula"].update(wiggle=1.0, hug=0.5 + 0.5 * math.sin(u * 4))
    sc.A["frog"].update(x=880, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.over.append(lambda img, d: up_bubbles(d, 960, 900, t, 16, 900, 8, 700))
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "FISHY WIGGLE!", u + 0.4, TEAL, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word("WIGGLE!", 1300, 230, 110, PINK, u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc); life(sc, 1.0 if u < 3 else 0.0)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        sc.A[nm].update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["tula"].update(x=1650 + 60 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, hug=0.5 + 0.5 * sw, laugh=True, wiggle=1.0)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.over.append(lambda img, d: up_bubbles(d, 960, 900, t, 12, 900, 9, 700))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BUBBLE PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc); life(sc)
    sc.A["papa"].update(x=660); sc.A["kid"].update(x=300); sc.A["frog"].update(x=880)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["tula"].update(x=1650, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True, wiggle=0.5)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Tula will be back! EIGHT HUGS!", 70, TEAL, pop(u - 9.0, 0.3)))
    if 9.0 < u < 11.0: sc.A["tula"].update(hug=1.0)

# ---------------- render ----------------
def render(t, beat=None, u=None, hook=False):
    if beat is None: beat, u = TL.at(t)
    sc = ST.Scene(t, beat, u, TL.dur[beat], W, H); sc.hook = hook; sc.te = TL[beat] + u
    sc.bg = "hall"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.starface = False; sc.sharkhat = False; sc.jellyhat = False
    V[beat](sc)
    if sc.bg == "hall": img = HALL.copy()
    elif sc.bg == "shop": img = SHOP.copy()
    elif sc.bg == "tunnel": img = TUNNEL.copy()
    else: img = strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and a["feet"] <= FL + 20 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (50, 85, 140))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.starface: star_face(d, a, t)
            if sc.sharkhat: shark_hat(d, a, t)
            if sc.jellyhat: jelly_hat(d, a, t)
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
                if who == "papa" and (sc.sharkhat or sc.jellyhat): hy -= 140
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 900, 420
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "BUBBLE PAPA!", BLUE, rw_txt="Earlier that morning...")
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(t), vignette=0.08)

# ---------------- covers ----------------
_stick = TY._stick
def _hall_bg(cx, cy, blur=3, src=None):
    img = (src or HALL).copy(); tank_life(ImageDraw.Draw(img), 1.3); img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (220, 240, 255), (150, 200, 255), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=110)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """BUBBLE PAPA?! - Papa floating inside a giant bubble, Tula reaching up with long arms, Barsy amazed."""
    img = _hall_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.78, mouth=1.0, brows=1, arm=170, arm_l=-170, mirror=True), 1000, 900, 14, rot=-8); d = ImageDraw.Draw(img)
    bubble_ball(d, 1000, 520, 400, 0.3)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.tula_sticker(img, 0.5, 1660, 1080, 14, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BUBBLE", "PAPA?!"], 330, 30, [170, 190], [(255, 255, 255), BLUE])
    B.bubble(d, 1660, 90, "FLOAT!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """SHARK PAPA - Papa in a shark hat, Barsy screaming, Tula laughing."""
    img = _hall_bg(900, 540, src=SHOP); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, arm=170, arm_l=-170, mirror=True), 900, 1180, 14); d = ImageDraw.Draw(img)
    shark_hat(d, dict(x=900, feet=1180, s=0.95), 0.2)
    _stick(img, B.char_layer("kid", 0.62, mouth=1.0, brows=1, arm=170, arm_l=-170), 260, 1120, 12, rot=-6); d = ImageDraw.Draw(img)
    S.tula_sticker(img, 0.5, 1660, 1080, 14, t=0.3, laugh=True, hug=0.8); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SHARK", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), BLUE])
    B.bubble(d, 1660, 90, "CHOMP!", RED, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """STARFISH PAPA - a big smiling starfish stuck on Papa's face."""
    img = _hall_bg(900, 540); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, arm=170, arm_l=-170, mirror=True), 900, 1180, 14); d = ImageDraw.Draw(img)
    star_face(d, dict(x=900, feet=1180, s=0.95), 0.0)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 260, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.tula_sticker(img, 0.5, 1660, 1080, 14, t=0.3, laugh=True, hug=0.8); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["STARFISH", "PAPA?!"], 360, 30, [130, 190], [(255, 255, 255), ORANGE])
    B.bubble(d, 1660, 90, "SPLAT!", ORANGE, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_b(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_aquarium_mix_up", (W, H))
