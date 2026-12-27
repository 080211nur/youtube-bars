"""Papa's Library Mix-Up! - 16:9 story cartoon, ~8:03 (2026-12-19, third long video of the day; Rory the Raccoon's 3rd
story).  Setting: a SPECIAL PLACE - the big town library (tall wooden bookshelves with a rolling ladder, arched windows,
a reading corner with beanbags, a squeaky book cart) and a scrolling chase down the library aisles.
Story: Library day! Barsy wants the DINO book -> PLAN: quiet voice, find, read, put back = FUN -> "sniff, sniff" behind the
book cart: Rory pops out with Barsy's lost library card: "FOUND IT!" -> SONG 1 "Library Day" -> Rory sniffs out 5 dino
books -> TRY 1 the rolling ladder: Papa climbs up, the ladder ROLLS down the shelf... BONK, books rain down = BOOK PAPA
(a tower of books on his head) -> TRY 2 the squeaky cart: SQUEAK! SQUEAK! "SHHH!", the cart runs away with Papa on it...
into the beanbags = BEANBAG PAPA -> call & response (SHHH! WHISPER! READ!) -> Froggy hides in a big book -> TRY 3 the giant
POP-UP book: a paper dinosaur springs up and lifts Papa high on its nose = DINO PAPA (hook) -> sub BONK -> TRY 4 the dusty
old book: Papa blows the dust... ACHOO! pages fly everywhere and stick all over him = PAPER PAPA -> sad -> Rory: QUIET
voices / GENTLE hands / ASK for help / PUT books back -> SONG 2 "Ten Good Books" -> TWIST: Froggy sits on the book cart
and it rolls away down the aisle -> CHASE down the aisles (book stack HOP, rolling globe DUCK, reading table SLIDE, shelf
BONK + book hat; everyone runs on tiptoes whispering; Rory sniffs the trail) -> QUIZ "Where do books live?" -> Rory grabs
the cart, Froggy flops onto a beanbag -> Rory's backpack: the DINO book! story time -> freeze dance -> reprise party -> outro.
Hook (first 5 s): DINO PAPA! -> "How did THIS happen?!" -> "Earlier that day..."."""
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
RX, RS = 1500, 0.4             # Rory
RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); TEAL = (20, 150, 145); PINK = (240, 100, 160); BROWN = (150, 95, 55); GOLD = (255, 200, 40)
ROR = (230, 110, 20); WOOD = (175, 115, 65); WOOD2 = (135, 85, 45); WOOD3 = (205, 150, 100); PAPER = (255, 252, 240)
DINO = (110, 200, 90); DINO2 = (80, 160, 70)
SPINES = [(232, 72, 72), (60, 130, 230), (255, 200, 60), (80, 185, 95), (160, 90, 210), (255, 150, 60), (240, 110, 170), (40, 170, 160)]

mel = S.mel
SONG1 = [
    mel("Shh, shh, ti ~ptoe in a row,", "A5 A5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Lots of books where we can go!", "F5 F5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Read a dra ~gon, read a bee,", "E5 E5 G5 G5 C6 B5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Sniff, sniff, Ro ~ry, read with me!", "D5 E5 F5 G5 A5 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Turn the page and what's in there?", "A5 A5 C6 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Ro ~bots, pi ~rates, and a bear!", "F5 F5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Qui ~et voi ~ces, soft and low,", "C6 C6 B5 A5 G5 F5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Li ~brar ~y day, here we go!", "D5 E5 F5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, books up on the shelf,", "G5 G5 E5 E5 F5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Three and four, I read my ~self!", "A5 A5 F5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, ti ~ptoe nice and slow,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Sniff like Ro ~ry, here we go!", "F5 E5 D5 E5 F5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, now turn the page,", "G5 G5 E5 E5 F5 G5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, read ev ~ery page!", "A5 A5 F5 F5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Qui ~et voi ~ces, one, two, three,", "C6 B5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("TEN good books for you and me!", "E5 F5 G5 A5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Read ~ing day with Ro ~ry, oh!", "D5 E5 F5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 108, 112, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 15.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("story", 18.0), ("freeze", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
OPEN_U, SPRING_U, TOP_U = 2.4, 4.0, 5.6                     # try3
HOOK_BEAT, HOOK_U = "try3", TOP_U + 1.4
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "Library day! Yay!"), ("open", 3.6, "papa", "Shh! Quiet voices!"), ("open", 6.4, "kid", "I want the DINO book!"),
    ("open", 9.4, "papa", "Let's find it!"),
    ("plan", 0.6, "papa", "First, quiet voices..."), ("plan", 4.4, "kid", "...then we find a book!"), ("plan", 8.4, "star", "And put it back!"),
    ("meet", 0.6, "kid", "The cart is sniffing!"), ("meet", 2.8, "kid", "Who's there?"), ("meet", 4.6, "rory", "Sniff, sniff... FOUND IT!"),
    ("meet", 7.6, "rory", "Your library card was under the cart!"), ("meet", 11.4, "kid", "Thank you, Rory!"),
    ("count", 0.6, "rory", "Sniff! Dino books!"), ("count", 9.0, "kid", "FIVE dino books!"),
    ("try1", 0.6, "papa", "I'll climb the ladder!"), ("try1", 4.6, "papa", "Whoa! It's rolling!"), ("try1", 10.8, "kid", "Papa, are you okay?"),
    ("try1", 13.0, "rory", "A BOOK PAPA!"), ("try1", 15.4, "papa", "I meant to do that!"), ("try1", 18.2, "kid", "Silly Papa!"),
    ("try2", 0.6, "papa", "I'll use the book cart!"), ("try2", 3.6, "kid", "Shh! It's squeaky!"), ("try2", 7.6, "papa", "Whoa! Stop, cart!"),
    ("try2", 12.0, "kid", "Papa is in the beanbag!"), ("try2", 14.8, "rory", "Sniff... a BEANBAG Papa!"), ("try2", 17.8, "papa", "So squishy..."),
    ("callresp", 0.6, "rory", "Say it quietly!"), ("callresp", 4.6, "rory", "Now WHISPER..."), ("callresp", 8.6, "kid", "And READ!"),
    ("froggy", 1.2, "kid", "Where is Froggy?"), ("froggy", 4.4, "papa", "Froggy? Froggy!"), ("froggy", 7.4, "rory", "Sniff, sniff... the big book!"),
    ("froggy", 11.4, "frog", "Ribbit! I'm a book frog!"), ("froggy", 14.0, "kid", "Froggy was in the book!"),
    ("try3", 0.4, "papa", "The BIG pop-up book!"), ("try3", 2.0, "kid", "Open it, Papa!"), ("try3", 7.6, "kid", "Papa is on the dino!"),
    ("try3", 10.4, "papa", "Help! It's so high!"), ("try3", 13.0, "rory", "I'll close the book!"), ("try3", 17.4, "papa", "Phew! Thank you!"), ("try3", 19.6, "kid", "Dino Papa!"),
    ("try4", 0.6, "papa", "An old, dusty book!"), ("try4", 3.0, "kid", "Don't blow, Papa!"), ("try4", 9.6, "kid", "Papa is all paper!"),
    ("try4", 12.4, "rory", "Sniff... a PAPER Papa!"), ("try4", 15.4, "papa", "I'm a story book!"),
    ("sad", 1.0, "papa", "The library is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "rory", "I found the library rules!"), ("lesson", 3.6, "rory", "Quiet voices, gentle hands..."), ("lesson", 7.2, "rory", "...ask for help, put it back!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Gentle hands!"), ("lesson", 18.2, "rory", "Let's count books! Sniff!"),
    ("twist", 0.6, "kid", "Yay! We did it!"), ("twist", 2.6, "frog", "Ribbit! Cart ride!"), ("twist", 5.6, "kid", "Froggy! The cart!"),
    ("twist", 8.6, "papa", "It's rolling away!"), ("twist", 11.6, "rory", "I'll sniff the trail!"), ("twist", 13.8, "rory", "Shh... follow me!"),
    ("chase", 2.4, "papa", "Come back, Froggy! Shh!"), ("chase", 7.0, "rory", "Books! HOP!"), ("chase", 12.4, "kid", "A rolling globe!"),
    ("chase", 16.6, "rory", "DUCK!"), ("chase", 22.0, "kid", "A table! Slide!"), ("chase", 27.4, "papa", "Whee... shh!"),
    ("chase", 31.4, "rory", "The shelf! Look out!"), ("chase", 36.6, "papa", "A book hat!"), ("chase", 39.4, "rory", "Sniff... a shortcut!"),
    ("chase", 44.0, "kid", "There it is!"),
    ("land", 0.8, "kid", "Go, Rory, go!"), ("land", 2.4, "rory", "Got the cart!"), ("land", 5.8, "frog", "Ribbit! Beanbag jump!"),
    ("land", 10.8, "papa", "Hooray for Rory!"), ("land", 14.2, "kid", "Thank you, Rory!"),
    ("story", 0.6, "rory", "Sniff, sniff... FOUND IT!"), ("story", 3.4, "kid", "The DINO book!"), ("story", 7.0, "rory", "Once upon a time... ROAR!"),
    ("story", 11.4, "papa", "The best story ever!"),
    ("freeze", 0.6, "papa", "Freeze dance! Shh!"), ("freeze", 4.8, "kid", "Freeze!"), ("freeze", 9.2, "rory", "I'm a statue!"),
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

def book(d, x, y, s=1.0, col=RED, rot=0.0, opened=False):
    if opened:
        d.polygon([(x - 90 * s, y - 50 * s), (x, y - 36 * s), (x, y + 44 * s), (x - 90 * s, y + 30 * s)], fill=PAPER, outline=OUTL)
        d.polygon([(x + 90 * s, y - 50 * s), (x, y - 36 * s), (x, y + 44 * s), (x + 90 * s, y + 30 * s)], fill=PAPER, outline=OUTL)
        for k in range(3):
            d.line([(x - 76 * s, y - 26 * s + 18 * k * s), (x - 14 * s, y - 16 * s + 18 * k * s)], fill=(190, 190, 200), width=max(2, int(4 * s)))
            d.line([(x + 76 * s, y - 26 * s + 18 * k * s), (x + 14 * s, y - 16 * s + 18 * k * s)], fill=(190, 190, 200), width=max(2, int(4 * s)))
        return
    ca, sa = math.cos(rot), math.sin(rot)
    pts = [(-70, -50), (70, -50), (70, 50), (-70, 50)]
    d.polygon([(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts], fill=col, outline=OUTL)
    p2 = [(-58, -40), (58, -40), (58, 40), (-58, 40)]
    d.polygon([(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in p2], fill=None, outline=(255, 255, 255))

def book_stack(d, x, base, n=5, s=1.0, wob=0.0, t=0.0):
    for k in range(n):
        bx = x + (12 * math.sin(k * 2.1) + wob * 10 * math.sin(t * 8 + k)) * s; by = base - 30 * s - 44 * k * s
        d.rounded_rectangle([bx - 80 * s, by - 22 * s, bx + 80 * s, by + 22 * s], radius=int(6 * s), fill=SPINES[(k * 3) % 8], outline=OUTL, width=max(2, int(4 * s)))
        d.rectangle([bx + 50 * s, by - 22 * s, bx + 62 * s, by + 22 * s], fill=(255, 240, 200))

def books_on_head(d, a, n=5, t=0.0):
    x, s = a["x"], a["s"]; top = B.head_y(s, a["feet"]) - 230 * s
    book_stack(d, x, top + 30, n, 1.0, 1.0, t)

def ladder(d, x, base, top=160, lean=0.0):
    for sx in (-1, 1): d.line([(x + sx * 70, base), (x + sx * 50 + lean, top)], fill=WOOD, width=18); d.line([(x + sx * 70, base), (x + sx * 50 + lean, top)], fill=OUTL, width=3)
    for k in range(1, 12):
        q = k / 12; y = base + (top - base) * q; xl = x - 70 + (20 + lean) * q; xr = x + 70 + (-20 + lean) * q
        d.line([(xl, y), (xr, y)], fill=WOOD2, width=10)
    for sx in (-1, 1): d.ellipse([x + sx * 70 - 18, base - 18, x + sx * 70 + 18, base + 18], fill=(80, 80, 90), outline=OUTL, width=3)

def cart(d, x, base, s=1.0, books=True, squeak=0.0):
    w = 300 * s
    if books:
        for k in range(8):
            bx = x - w / 2 + 30 * s + 32 * k * s; h = (80 + 20 * (k % 3)) * s
            d.rectangle([bx, base - 240 * s - h, bx + 28 * s, base - 240 * s], fill=SPINES[k % 8], outline=OUTL, width=max(3, int(5 * s)))
    d.rectangle([x - w / 2, base - 250 * s, x + w / 2, base - 225 * s], fill=WOOD, outline=OUTL, width=4)
    d.rectangle([x - w / 2, base - 130 * s, x + w / 2, base - 105 * s], fill=WOOD, outline=OUTL, width=4)
    for sx in (-1, 1): d.rectangle([x + sx * (w / 2 - 12 * s) - 8 * s, base - 260 * s, x + sx * (w / 2 - 12 * s) + 8 * s, base - 40 * s], fill=WOOD2, outline=OUTL, width=2)
    d.line([(x - w / 2 - 10 * s, base - 260 * s), (x - w / 2 - 60 * s, base - 330 * s)], fill=(90, 90, 100), width=max(4, int(12 * s)))
    for sx in (-1, 1): d.ellipse([x + sx * (w / 2 - 30 * s) - 30 * s, base - 60 * s, x + sx * (w / 2 - 30 * s) + 30 * s, base], fill=(70, 70, 80), outline=OUTL, width=3)
    if squeak > 0:
        for k in range(3): d.arc([x + w / 2 - 20 - 30 * k, base - 90 - 30 * k, x + w / 2 + 40 + 30 * k, base - 30 + 30 * k], 300, 360, fill=OUTL, width=4)

def beanbag(d, x, base, col=(240, 120, 150), squish=0.0, w=260):
    h = 170 * (1 - 0.35 * squish); ww = w * (1 + 0.25 * squish)
    d.ellipse([x - ww / 2, base - h, x + ww / 2, base + 20], fill=col, outline=OUTL, width=5)
    d.arc([x - ww / 3, base - h + 20, x + ww / 3, base - h / 2], 200, 340, fill=tuple(int(c * 0.8) for c in col), width=5)

def globe(d, x, y, r=90, rot=0.0):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(110, 180, 245), outline=OUTL, width=5)
    for k in range(3):
        a = rot + k * 2.1; cx, cy = x + r * 0.5 * math.cos(a), y + r * 0.4 * math.sin(a * 1.3)
        if abs(cx - x) < r * 0.7: d.ellipse([cx - r * 0.3, cy - r * 0.22, cx + r * 0.3, cy + r * 0.22], fill=(110, 200, 110), outline=OUTL, width=2)
    d.arc([x - r - 12, y - r - 12, x + r + 12, y + r + 12], 100, 260, fill=GOLD, width=8)

def table(d, x, base, w=520):
    d.rectangle([x - w / 2, base - 270, x + w / 2, base - 240], fill=WOOD, outline=OUTL, width=5)
    for sx in (-1, 1): d.rectangle([x + sx * (w / 2 - 30) - 12, base - 240, x + sx * (w / 2 - 30) + 12, base], fill=WOOD2, outline=OUTL, width=3)
    book(d, x - 120, base - 290, 0.6, BLUE, 0.0, True); d.ellipse([x + 100, base - 330, x + 180, base - 270], fill=(255, 230, 120), outline=OUTL, width=3)

def popup_dino(d, x, base, k, t=0.0):
    """a paper pop-up dinosaur rising out of a giant open book (k: 0 flat .. 1 fully up).  Returns its nose point."""
    d.polygon([(x - 360, base - 60), (x, base - 30), (x, base + 10), (x - 360, base - 20)], fill=PAPER, outline=OUTL)
    d.polygon([(x + 360, base - 60), (x, base - 30), (x, base + 10), (x + 360, base - 20)], fill=PAPER, outline=OUTL)
    d.line([(x, base - 30), (x, base + 10)], fill=OUTL, width=4)
    if k <= 0.02: return (x + 60, base - 40)
    hgt = 520 * k
    body = [(x - 230, base - 40), (x - 150, base - 40 - hgt * 0.45), (x - 40, base - 40 - hgt * 0.62), (x + 40, base - 40 - hgt * 0.9),
            (x + 220, base - 40 - hgt * 0.95), (x + 240, base - 40 - hgt * 0.78), (x + 110, base - 40 - hgt * 0.72), (x + 90, base - 40 - hgt * 0.45),
            (x + 140, base - 40), (x + 60, base - 40), (x + 30, base - 40 - hgt * 0.25), (x - 60, base - 40 - hgt * 0.25), (x - 90, base - 40)]
    d.polygon(body, fill=DINO, outline=OUTL); d.line(body + [body[0]], fill=OUTL, width=5)
    for j in range(5):
        sx = x - 150 + 45 * j; sy = base - 40 - hgt * (0.47 + 0.09 * j)
        d.polygon([(sx - 18, sy + 6), (sx, sy - 40 * k), (sx + 18, sy + 6)], fill=ORANGE, outline=OUTL)
    ex, ey = x + 150, base - 40 - hgt * 0.86
    d.ellipse([ex - 18, ey - 18, ex + 18, ey + 18], fill=(255, 255, 255), outline=OUTL, width=3); d.ellipse([ex - 6, ey - 8, ex + 8, ey + 6], fill=OUTL)
    for j in range(3): d.polygon([(x + 140 + 30 * j, base - 40 - hgt * 0.76), (x + 152 + 30 * j, base - 40 - hgt * 0.7), (x + 164 + 30 * j, base - 40 - hgt * 0.76)], fill=(255, 255, 255))
    d.line([(x - 40, base - 40 - hgt * 0.55), (x + 30, base - 40 - hgt * 0.3)], fill=DINO2, width=4)
    return (x + 170, base - 40 - hgt * 0.95)

def dino_jaw(d, X, my, f=1.0, ox=0.0, oy=0.0):
    """the dino's upper jaw + eye drawn OVER Papa, so it looks like the dino holds him by the shirt."""
    P_ = lambda x, y: (ox + (X + x) * f, oy + (my + y) * f)
    pts = [P_(100, -60), P_(250, -46), P_(262, 4), P_(100, 14)]
    d.polygon(pts, fill=DINO, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=max(4, int(5 * f)))
    for j in range(4): d.polygon([P_(130 + 30 * j, 8), P_(142 + 30 * j, 30), P_(154 + 30 * j, 8)], fill=(255, 255, 255), outline=OUTL)
    ex_, ey_ = P_(150, -36); r = 16 * f
    d.ellipse([ex_ - r, ey_ - r, ex_ + r, ey_ + r], fill=(255, 255, 255), outline=OUTL, width=3); d.ellipse([ex_ - r / 4, ey_ - r / 2, ex_ + r / 2, ey_ + r / 4], fill=OUTL)

def paper_sheets(d, a, t, k=1.0, seed=7):
    x, s = a["x"], a["s"]; hy = B.head_y(s, a["feet"]); rnd = random.Random(seed)
    for j in range(int(12 * k)):
        px, py = x + rnd.uniform(-230, 230) * s, hy + rnd.uniform(-160, 520) * s
        if abs(px - x) < 180 * s and abs(py - hy) < 190 * s: continue
        rot = rnd.uniform(-0.6, 0.6); w, h = 120 * s, 90 * s; ca, sa = math.cos(rot), math.sin(rot)
        pts = [(px + (u_ * ca - v_ * sa), py + (u_ * sa + v_ * ca)) for u_, v_ in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
        d.polygon(pts, fill=PAPER, outline=OUTL)
        for l in range(3): d.line([(px - 40 * s, py - 20 * s + 18 * l * s), (px + 40 * s, py - 20 * s + 18 * l * s)], fill=(190, 190, 200), width=3)

def flying_pages(d, x, y, q, n=14, seed=3):
    rnd = random.Random(seed)
    for j in range(n):
        a = rnd.uniform(-math.pi, 0); r = 100 + 700 * q * rnd.uniform(0.6, 1.0); px, py = x + r * math.cos(a), y + r * math.sin(a) * 0.7 + 200 * q * q
        rot = q * 8 + j; w, h = 90, 66; ca, sa = math.cos(rot), math.sin(rot)
        pts = [(px + (u_ * ca - v_ * sa * 0.5), py + (u_ * sa + v_ * ca)) for u_, v_ in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
        d.polygon(pts, fill=PAPER, outline=OUTL)

def dust(d, x, y, q, n=10, col=(210, 195, 170)):
    for k in range(n):
        a = k * 2 * math.pi / n; rr = 60 + 260 * q; px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.6; r = 50 * (1 - 0.6 * q) + 12
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=(180, 165, 140), width=3)

def puffs(d, x, y, q, n=9, R=200, col=(255, 255, 255)):
    for k in range(n):
        a = k * 2 * math.pi / n + 0.3; rr = R * (0.3 + q); px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.6; r = 50 * (1 - 0.5 * q) + 16
        d.ellipse([px - r, py - r, px + r, py + r], fill=col, outline=(215, 220, 235), width=3)

def card(d, x, y, s=1.0):
    d.rounded_rectangle([x - 70 * s, y - 45 * s, x + 70 * s, y + 45 * s], radius=int(12 * s), fill=(255, 245, 200), outline=OUTL, width=4)
    d.rectangle([x - 70 * s, y - 45 * s, x + 70 * s, y - 20 * s], fill=BLUE, outline=OUTL, width=3)
    d.ellipse([x - 56 * s, y - 10 * s, x - 16 * s, y + 30 * s], fill=(230, 235, 245), outline=OUTL, width=2)
    for k in range(2): d.line([(x, y - 2 * s + 20 * k * s), (x + 56 * s, y - 2 * s + 20 * k * s)], fill=(150, 150, 160), width=4)

# ---------------- the library ----------------
def shelf_unit(d, x0, x1, y0, y1, seed=1):
    d.rectangle([x0, y0, x1, y1], fill=WOOD2, outline=OUTL, width=6)
    rnd = random.Random(seed); n = int((y1 - y0) / 150)
    for r in range(n):
        sy = y0 + 20 + r * 150; x = x0 + 16
        d.rectangle([x0 + 10, sy, x1 - 10, sy + 130], fill=(110, 68, 36))
        while x < x1 - 40:
            bw = rnd.uniform(20, 40); bh = rnd.uniform(90, 125); c = SPINES[rnd.randrange(8)]
            d.rectangle([x, sy + 130 - bh, x + bw, sy + 130], fill=c, outline=OUTL, width=2)
            if rnd.random() < 0.4: d.line([(x + 4, sy + 130 - bh + 16), (x + bw - 4, sy + 130 - bh + 16)], fill=(255, 240, 200), width=3)
            x += bw + 2
        d.rectangle([x0 + 6, sy + 128, x1 - 6, sy + 142], fill=WOOD, outline=OUTL, width=2)
def make_lib():
    img = Image.new("RGB", (W, H), (245, 232, 205)); d = ImageDraw.Draw(img)
    for k in range(0, W, 90): d.rectangle([k, 0, k + 45, 830], fill=(240, 225, 195))
    for x in (120, 1800):
        d.rectangle([x - 80, 120, x + 80, 470], fill=(170, 215, 250), outline=OUTL, width=6); d.pieslice([x - 80, 40, x + 80, 200], 180, 360, fill=(170, 215, 250), outline=OUTL, width=6)
        d.line([(x, 60), (x, 470)], fill=(255, 255, 255), width=8); d.line([(x - 80, 290), (x + 80, 290)], fill=(255, 255, 255), width=8)
    shelf_unit(d, 260, 1660, 140, 830, 3)
    d.line([(240, 150), (1680, 150)], fill=(150, 150, 160), width=10)            # ladder rail
    d.rounded_rectangle([700, 30, 1220, 110], radius=24, fill=(255, 250, 235), outline=OUTL, width=5)
    B.big_text(d, (960, 70), "LIBRARY", 64, WOOD2, 1.0)
    d.rectangle([0, 830, W, H], fill=(200, 140, 90)); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    for k in range(6): d.line([(0, 870 + 45 * k), (W, 870 + 45 * k)], fill=(185, 125, 80), width=3)
    d.ellipse([460, 960, 1460, 1080], fill=(120, 170, 230), outline=OUTL, width=4); d.ellipse([560, 980, 1360, 1060], outline=(255, 230, 120), width=4)
    return img
LIB = make_lib()

def make_tile(i):
    img = Image.new("RGB", (W, H), (245, 232, 205)); d = ImageDraw.Draw(img)
    for k in range(0, W, 90): d.rectangle([k, 0, k + 45, 830], fill=(240, 225, 195))
    shelf_unit(d, 40, 900, 140, 830, 10 + i); shelf_unit(d, 1020, 1880, 140, 830, 20 + i)
    lab = ["ANIMALS", "SPACE", "DINOS"][i % 3]
    d.rounded_rectangle([760, 40, 1160, 110], radius=20, fill=(255, 250, 235), outline=OUTL, width=4); B.big_text(d, (960, 75), lab, 52, [GREEN, BLUE, ORANGE][i % 3], 1.0)
    d.rectangle([0, 830, W, H], fill=(200, 140, 90)); d.line([(0, 830), (W, 830)], fill=OUTL, width=5)
    for k in range(6): d.line([(0, 870 + 45 * k), (W, 870 + 45 * k)], fill=(185, 125, 80), width=3)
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

# ---------------- audio ----------------
def whoa(seed=3): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, seed)
def achoo(): return K.word([(0, "a"), (0.6, "a"), (0.75, "u"), (1, "u")], [(0, 300), (0.6, 420), (0.75, 520), (1, 300)], 0.7, 0.8, 11)
def shh(mix, st, amp=0.2, dur=0.8): mix.add(st, S.whoosh(dur, amp, False, seed=int(st * 7) % 50 + 3))
def sniff(mix, st, amp=0.18, n=3, found=True): S.rory_sniff_sfx(mix, st, amp, n, found)
def chimes(mix, st, amp=0.12): mix.chime(st, (1046.5, 1318.5, 1568.0, 2093.0), amp)
def swish(mix, st, amp=0.12, up=True): mix.add(st, S.whoosh(0.35, amp, False, seed=int(st * 13) % 97)); mix.add(st, S.whistle_slide(900 if up else 1300, 1300 if up else 900, 0.3, amp * 0.3))
def bonk(mix, st, amp=0.7): S.hit(mix, st, amp); mix.thud(st, amp * 0.7); mix.boing(st + 0.05, amp * 0.5)
def plop(mix, st, amp=0.3): mix.pop(st, amp); mix.tone(st, 420, 0.08, amp * 0.3, "pluck")
def squeak(mix, st, amp=0.1): mix.add(st, S.whistle_slide(1500, 2100, 0.14, amp))
def flip(mix, st, amp=0.08): mix.add(st, S.whoosh(0.15, amp, False, seed=int(st * 11) % 60 + 1)); mix.tone(st, 2400, 0.03, amp * 0.3, "wood")
def books_fall(mix, st, n=6, amp=0.3):
    for k in range(n): mix.thud(st + k * 0.13, amp * (1 - k * 0.08)); mix.tone(st + k * 0.13, 200 + 40 * k, 0.06, amp * 0.3, "wood")
def roar(mix, st, amp=0.3): mix.add(st, S.whistle_slide(220, 160, 0.7, amp * 0.4)); mix.add(st, S.whoosh(0.7, amp, False, seed=41)); mix.thud(st, amp * 0.3)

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
    ST.bed(mix, T, T + 12, "calm", 0.32, 108); shh(mix, T + 3.4, 0.18); mix.add(T + 1.4, B.word_yay(), 0.8, mouth="kid")
    for k in range(4): flip(mix, T + 6.0 + k * 0.3, 0.06)
    chimes(mix, T + 10.0, 0.1)
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 100)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 4.0, "sneaky", 0.36); sniff(mix, T + 0.4, 0.12, 3, False); sniff(mix, T + 2.4, 0.14, 3, False)
    mix.boing(T + 4.0, 0.5); mix.pop(T + 4.1, 0.4); sniff(mix, T + 4.4, 0.2, 2, True)
    ST.bed(mix, T + 4.2, T + 15, "happy", 0.34, 112); mix.add(T + 12.2, B.word_yay(), 0.9, mouth="kid"); chimes(mix, T + 12.8, 0.12)
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["rory"] * 2 + ["all"] * 4, chords=("F", "G", "C", "Am"))
    for L in L1:
        if L["li"] == 0: shh(mix, L["t0"] + 3.0, 0.08, 0.6)
        if L["li"] in (2, 4): [flip(mix, L["t0"] + 2.6 + k * 0.25, 0.05) for k in range(3)]
        if L["li"] == 3: sniff(mix, L["t0"] + 3.0, 0.1, 2, False)
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
CNT_X = [880, 1040, 1200, 1360, 1520]
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112)
    for k, st in enumerate(COUNT_C): sniff(mix, T + st - 0.6, 0.1, 2, False); plop(mix, T + st, 0.25); mix.tone(T + st, NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.25, 0.12, "glock")
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
CLIMB_U, ROLL_U, BONK1_U, RAIN_U = 1.4, 4.4, 7.6, 8.2
LADX0, LADX1 = 500, 1560
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + ROLL_U, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(6): mix.tone(T + CLIMB_U + k * 0.45, 400 + 50 * k, 0.07, 0.07, "wood")
    mix.add(T + ROLL_U, S.whistle_slide(500, 1100, BONK1_U - ROLL_U, 0.08)); ST.bed(mix, T + ROLL_U, T + BONK1_U, "chase", 0.3)
    for k in range(int((BONK1_U - ROLL_U) / 0.2)): mix.tone(T + ROLL_U + k * 0.2, 300, 0.05, 0.05, "wood")
    mix.add(T + ROLL_U + 0.3, whoa(), 0.8, mouth="papa")
    bonk(mix, T + BONK1_U, 0.7); books_fall(mix, T + RAIN_U, 8, 0.35)
    ST.bed(mix, T + RAIN_U + 1.2, T + 21, "happy", 0.3, 112); mix.add(T + 13.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 18.8 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
PUSH_U, RUN_U, BAG_U = 1.6, 5.4, 10.2
BAGX = 1560
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + RUN_U, "sneaky", 0.3, 100); S.banner_sfx(mix, T + 0.2, 0.5)
    for k in range(8): squeak(mix, T + PUSH_U + k * 0.42, 0.1)
    shh(mix, T + 3.6, 0.2)
    ST.bed(mix, T + RUN_U, T + BAG_U, "chase", 0.34)
    for k in range(int((BAG_U - RUN_U) / 0.2)): squeak(mix, T + RUN_U + k * 0.2, 0.06)
    mix.add(T + 7.6, whoa(), 0.8, mouth="papa"); mix.thud(T + BAG_U, 0.5); mix.add(T + BAG_U, S.whistle_slide(900, 300, 0.5, 0.1)); mix.boing(T + BAG_U + 0.1, 0.4)
    ST.bed(mix, T + BAG_U + 0.6, T + 21, "happy", 0.3, 112); mix.add(T + 12.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); sniff(mix, T + 14.4, 0.1, 2, False)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 18.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "calm", 0.3, 100); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(3): shh(mix, T + 1.6 + k * 0.9, 0.16, 0.6)
    for k in range(3): shh(mix, T + 5.6 + k * 0.9, 0.08, 0.4)
    for k in range(6): flip(mix, T + 9.6 + k * 0.4, 0.08)
    mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 0.6, 0.4); plop(mix, T + 1.4, 0.3); flip(mix, T + 1.6, 0.12)
    sniff(mix, T + 7.0, 0.18, 4, False)
    for k in range(4): flip(mix, T + 9.4 + k * 0.3, 0.1)
    mix.pop(T + 10.8, 0.6); chimes(mix, T + 11.0, 0.12); mix.add(T + 14.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
CLOSE_U, DOWN_U = 13.4, 15.0
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + SPRING_U, "happy", 0.34, 116); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(5): flip(mix, T + OPEN_U + k * 0.15, 0.12)
    mix.boing(T + SPRING_U, 0.8); mix.add(T + SPRING_U, S.whistle_slide(400, 1500, TOP_U - SPRING_U, 0.14)); roar(mix, T + SPRING_U + 0.4, 0.35)
    mix.add(T + SPRING_U + 0.3, whoa(), 0.8, mouth="papa")
    ST.bed(mix, T + TOP_U, T + CLOSE_U, "sneaky", 0.32, 100); mix.add(T + 8.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    sniff(mix, T + 12.2, 0.14, 2, False); mix.add(T + CLOSE_U, S.whistle_slide(1300, 400, DOWN_U - CLOSE_U, 0.1)); mix.thud(T + DOWN_U, 0.5); flip(mix, T + DOWN_U, 0.2)
    ST.bed(mix, T + DOWN_U + 0.4, T + 22, "happy", 0.3, 116); chimes(mix, T + 17.0, 0.1)
    for k, n in enumerate(["G5", "F5", "E5"]): mix.tone(T + 20.2 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
BLOW_U, SNEEZE_U, STICK_U = 1.8, 5.6, 6.6
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + SNEEZE_U, "sneaky", 0.3, 100); S.banner_sfx(mix, T + 0.2, 0.5)
    mix.add(T + BLOW_U, S.whoosh(0.8, 0.3, False, seed=5))
    for k in range(3): mix.add(T + 3.6 + k * 0.6, S.whistle_slide(500 + 100 * k, 700 + 150 * k, 0.4, 0.06))
    mix.add(T + SNEEZE_U, achoo(), 1.0, mouth="papa"); mix.add(T + SNEEZE_U + 0.4, S.whoosh(1.0, 0.6, False, seed=17)); S.hit(mix, T + SNEEZE_U + 0.4, 0.5)
    for k in range(10): flip(mix, T + SNEEZE_U + 0.5 + k * 0.1, 0.1)
    ST.bed(mix, T + STICK_U + 0.4, T + 19, "happy", 0.3, 116); mix.add(T + 10.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); sniff(mix, T + 12.0, 0.1, 2, False)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("QUIET voices", 1.0, 3.0), ("GENTLE hands", 3.6, 5.0), ("ASK for help", 5.4, 7.0), ("PUT books back", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    ST.bed(mix, T, T + 22, "calm", 0.34, 100); sniff(mix, T + 0.2, 0.12, 2, True)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)
    for k in range(3): flip(mix, T + 15.6 + k * 0.5, 0.1)
    sniff(mix, T + 19.2, 0.12, 2, False)
GL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): GL_T += [_L["t0"], _L["t0"] + 1.0 * _b]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["rory"] * 2 + ["all"] * 6, chords=("C", "G", "Am", "F"))
    for k, ht in enumerate(GL_T): plop(mix, ht, 0.12); mix.tone(ht, NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.15, 0.08, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPC_U, ROLLC_U = 3.0, 4.2
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112)
    mix.boing(T + HOPC_U, 0.5); plop(mix, T + HOPC_U + 0.7, 0.3)
    for k in range(int(4.0 / 0.22)): squeak(mix, T + ROLLC_U + k * 0.22, 0.06)
    ST.bed(mix, T + ROLLC_U + 0.4, T + 17, "chase", 0.34); sniff(mix, T + 11.6, 0.18, 3, False); shh(mix, T + 13.8, 0.1)
BOOK_U, GLOBE_U, TABLE_U, SHELF_U = 8.0, 17.0, 26.0, 32.0
WX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (WX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.6)): mix.tone(T + k * 0.6, 200 + 30 * (k % 2), 0.05, 0.035, "wood")
    for k in range(int(47 / 2.0)): squeak(mix, T + 1.0 + k * 2.0, 0.03)
    for k in range(4): shh(mix, T + 4.0 + k * 10.0, 0.08, 0.5)
    bu = BOOK_U + PAPA_LAG; mix.boing(T + bu, 0.5)
    gu = GLOBE_U + PAPA_LAG; mix.add(T + gu - 1.4, S.whistle_slide(300, 500, 1.4, 0.05)); mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25)); mix.tone(T + gu + 0.1, 700, 0.1, 0.1, "wood")
    tu = TABLE_U + PAPA_LAG; mix.add(T + tu, S.whistle_slide(700, 1300, 1.4, 0.1)); mix.add(T + tu, S.whoosh(1.4, 0.2, False, seed=3))
    su = SHELF_U + PAPA_LAG; bonk(mix, T + su, 0.7); books_fall(mix, T + su + 0.2, 3, 0.25)
    sniff(mix, T + 39.4, 0.2, 3, True); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); mix.riser(T + 12.0, 2.5, 0.12)
JUMP_U, GRAB_U, STOP_U = 1.0, 2.2, 5.0
LBAGX = 1500
@a
def A_land(mix, T):
    ST.bed(mix, T, T + GRAB_U, "chase", 0.4)
    mix.boing(T + JUMP_U, 0.5); mix.add(T + JUMP_U, S.whistle_slide(400, 1400, 1.0, 0.12)); mix.pop(T + GRAB_U, 0.5); chimes(mix, T + GRAB_U + 0.2, 0.12)
    for k in range(int((STOP_U - GRAB_U) / 0.3)): squeak(mix, T + GRAB_U + 0.3 + k * 0.3, 0.05)
    mix.boing(T + STOP_U + 0.3, 0.5); mix.thud(T + STOP_U + 0.9, 0.3); mix.add(T + STOP_U + 0.9, S.whistle_slide(900, 300, 0.5, 0.1))
    ST.bed(mix, T + STOP_U + 1.4, T + 18, "happy", 0.3, 116); mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
@a
def A_story(mix, T):
    ST.bed(mix, T, T + 16, "calm", 0.32, 100); sniff(mix, T + 0.2, 0.16, 3, True); mix.add(T + 3.8, B.word_yay(), 0.9, mouth="kid")
    for k in range(4): flip(mix, T + 5.4 + k * 0.4, 0.1)
    roar(mix, T + 9.2, 0.3); mix.add(T + 10.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); chimes(mix, T + 13.0, 0.12)
FRZ = [(1.6, 3.4), (5.2, 7.0), (8.8, 10.6)]
@a
def A_freeze(mix, T):
    for a0, a1 in FRZ: ST.bed(mix, T + a0 - 1.6 if a0 > 1.6 else T, T + a0, "party", 0.38, 124); mix.tone(T + a0, 1200, 0.1, 0.1, "wood"); shh(mix, T + a0 + 0.1, 0.1, 0.5)
    ST.bed(mix, T + 10.6, T + 14, "party", 0.38, 124); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, BPM3, voice=["all"] * 8, chords=("F", "G", "C", "Am"))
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
    if rory is None: rory = sc.te >= TL["meet"] + 4.2
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 1150 + 30 * math.sin(t * 0.9), 300 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if rory: sc.actor("rory", "rory", RX, FL, RS, z=3, arm=30 + 8 * br, arm_l=-30, look=(-12, 4), mirror=True)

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

def rory_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=True); k.update(kw)
    return sc.actor("rory", "rory", x, feet, RS, **k)

def cheer(sc, nm, u):
    sc.A[nm].update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30))

def shh_ui(sc, x, y, tt, col=PURP):
    if 0 < tt < 1.6: sc.word("SHHH!", x, y, 100, col, tt)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    if u < 3.4: cheer(sc, "kid", u)
    if 3.6 < u < 6.0: P.update(arm=110, arm_l=-30, look=(-20, 0)); shh_ui(sc, 1250, 330, u - 3.6)
    if 6.4 < u < 9.0: Kd.update(arm=150, arm_l=-40, look=(20, -40)); sc.over.append(lambda img, d: book(d, 1300, 360, 2.0, ORANGE)) ; sc.over.append(lambda img, d: B.big_text(d, (1300, 360), "DINO", 70, (255, 255, 255), 1.0))
    if u > 9.4: P.update(arm=150, arm_l=-150, laugh=True); Kd.update(arm=170, laugh=True)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 210, "Library Day!", 130, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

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
        if k == 0: B.big_text(d, (cx, cy), "shh", 40, PURP, 1.0)
        elif k == 1: d.ellipse([cx - 26, cy - 26, cx + 14, cy + 14], outline=OUTL, width=8); d.line([(cx + 8, cy + 8), (cx + 30, cy + 30)], fill=OUTL, width=10)
        elif k == 2: book(d, cx, cy, 0.4, BLUE, 0, True)
        elif k == 3: book_stack(d, cx, cy + 46, 3, 0.4)
        else: heart(d, cx, cy + 6, 34, PINK)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        lab = ["QUIET", "FIND", "READ", "PUT BACK", "FUN!"][k]
        B.big_text(d, (cx, cy + 100), lab, 40, BLUE if k < 4 else ORANGE, 1.0)

@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: plan_card(d, 1360, 380, 1000, 330, step, u))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=230)
    if u > 10.0:
        sc.ui.append(lambda img, d: B.big_text(d, (1360, 650), "= FUN!", 100, ORANGE, pop(u - 10.0, 0.3)))
        cheer(sc, "kid", u)

CARTX = 1300
@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, rory=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    for nm in ("kid", "papa"): sc.A[nm].update(look=(40, -10), brows=1 if u < 4.2 else 0)
    wob = 1.0 if (0.4 < u < 1.4 or 2.4 < u < 3.4) else 0.0
    sc.under.append(lambda img, d: cart(d, CARTX + 6 * wob * math.sin(t * 30), FL + 10, 1.0))
    for st in (0.4, 2.4):
        if st < u < st + 1.2: sc.word("SNIFF? SNIFF?", CARTX, 520, 80, ROR, u - st)
    if u > 0.6: Kd.update(arm=150, arm_l=-40)
    if u > 4.0:
        q = u - 4.0
        if q < 1.0: x, f = arc((CARTX + 10, FL - 60), (CARTX + 260, FL), q, 300); R_ = rory_at(sc, x, f, arm=160, arm_l=-160, shock=True, z=5); sc.word("BOING!", CARTX + 330, 380, 100, ROR, q)
        else:
            kw = dict(laugh=4.6 < u < 5.0 or 6.2 < u < 7.6 or u > 11.4, arm=160 if 4.6 < u < 11.0 else 30, arm_l=-60, sniff=1.0 if q < 0.6 else 0.0, tailup=1.0 if u > 11.4 else 0.0)
            R_ = rory_at(sc, CARTX + 260, FL, **kw)
            if 4.6 < u < 11.6: sc.over.append(lambda img, d: card(d, CARTX + 110, FL - 250, 0.9))
            if 4.6 < u < 6.0: sc.word("FOUND IT!", CARTX + 280, 300, 100, ROR, u - 4.6)
        if 5.0 < u < 8.4: sc.ui.append(lambda img, d: ST.name_card(d, 1380, 250, "RORY", "the Raccoon!", u - 5.0, ROR))
        if 11.4 < u: cheer(sc, "kid", u); P.update(laugh=True, arm=150, arm_l=-150)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 320), ("papa", 700)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    R_ = sc.A["rory"]; R_.update(x=1250, laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30, tailup=1.0)
    sc.A["frog"].update(x=1000, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if li == 3: R_.update(sniff=1.0, laugh=False)
    if L is not None: sc.karaoke = L
    if li in (0, 6):
        for nm in ("kid", "papa"): sc.A[nm].update(feet=FL - abs(math.sin(ph * math.pi * 2)) * 10, arm=110, arm_l=-40)
    def deco(img, d):
        for k in range(7):
            x = 260 + 230 * k + 20 * math.sin(t * 2 + k); y = 260 + 40 * math.sin(t * 1.7 + k)
            book(d, x, y, 0.5, SPINES[k % 8], 0.2 * math.sin(t * 3 + k), opened=(k + int(ph)) % 2 == 0)
        if li == 2:
            sc_ = 0.5 + 0.1 * math.sin(t * 6); popup_dino(d, 1650, FL - 20, sc_, t)
        if li == 7:
            for k in range(5): heart(d, 500 + 230 * k, 300 - 30 * math.sin(t * 3 + k), 28)
    sc.under.append(deco)

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]
    sc.A["papa"].update(x=560, look=(30, 10)); sc.A["kid"].update(x=240, look=(30, 10))
    ts = [0.0, 1.0]; xs = [RX, CNT_X[0] - 120]
    for k, st in enumerate(COUNT_C): ts += [st - 0.7, st - 0.1]; xs += [CNT_X[k] - 120, CNT_X[k] - 120]
    ts += [8.0, 9.0]; xs += [RX, RX]
    rx = float(np.interp(u, ts, xs))
    R_.update(x=rx, run=1.0 if u < 9.0 and any(st - 0.7 < u < st - 0.1 for st in [1.0] + COUNT_C) else 0.0, sniff=1.0 if any(st - 0.6 < u < st for st in COUNT_C) else 0.0, mirror=False if u < 8.0 else True)
    def bks(img, d):
        for k, st in enumerate(COUNT_C):
            if u >= st:
                y = 460 - 60 * pop(u - st, 0.3) if u < st + 0.3 else 400
                book(d, CNT_X[k], y, 0.75, SPINES[k * 2 % 8]); B.big_text(d, (CNT_X[k], y), "DINO", 26, (255, 255, 255), 1.0)
    sc.over.append(bks)
    for k, st in enumerate(COUNT_C):
        if st < u < st + 1.4: sc.word(str(k + 1), CNT_X[k] + 30, 290, 90, ROR, u - st)
        if st < u < st + 0.5: sc.A["kid"].update(arm=150, arm_l=-40, feet=hop(u - st, 6, 30))
    def ui(img, d):
        n = sum(1 for st in COUNT_C if u >= st)
        for k in range(5):
            x = 100 + k * 110
            d.ellipse([x - 40, 60, x + 40, 140], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: book(d, x, 100, 0.35, SPINES[k * 2 % 8])
        if u > 8.6: B.big_text(d, (W / 2, 240), "5 dino books!", 100, ORANGE, pop(u - 8.6, 0.3))
    sc.ui.append(ui)
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)

# ---------------- TRY 1: the rolling ladder -> BONK -> BOOK PAPA ----------------
def lad_x(u):
    if u < ROLL_U: return LADX0
    q = clamp((u - ROLL_U) / (BONK1_U - ROLL_U)); return LADX0 + (LADX1 - LADX0) * q * q
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]
    badge_ui(sc, 1, "THE LADDER!", ORANGE, None if u < 19.0 else False)
    Kd.update(x=200); sc.A["frog"].update(x=380); R_.update(x=1780)
    lx = lad_x(u)
    if u < BONK1_U + 0.2:
        sc.under.append(lambda img, d: ladder(d, lx, FL - 10, 160))
        climb = clamp((u - CLIMB_U) / (ROLL_U - CLIMB_U - 0.4))
        feet = FL - 10 - 210 * climb
        if u < CLIMB_U: P.update(x=LADX0 + 200 - 200 * clamp(u / CLIMB_U), mirror=False, look=(-20, -40))
        else:
            P.update(x=lx, feet=feet, noshadow=True, arm=150, arm_l=-150 if u < ROLL_U else -100, mirror=False, look=(30, -20), z=2)
            if u > ROLL_U: P.update(mouth=0.9, brows=1, tilt=-8)
            if ROLL_U < u: sc.over.append(lambda img, d: ST.whoosh_lines(d, lx - 220, feet - 300, 1, 3, 130))
            if ROLL_U < u < ROLL_U + 1.8: sc.word("ROLLING!", 960, 220, 110, ORANGE, u - ROLL_U)
        if u > ROLL_U: Kd.update(arm=170, arm_l=-170, brows=1, mouth=0.9)
    else:
        q = u - BONK1_U
        sc.under.append(lambda img, d: ladder(d, LADX1 + 40, FL - 10, 160, 30))
        if u < RAIN_U + 0.6:
            qq = clamp((u - BONK1_U) / 0.8); P.update(x=LADX1 - 120 * qq, feet=FL - 220 * (1 - qq ** 2), noshadow=True, arm=170, arm_l=-170, mouth=0.9, brows=1)
        else: P.update(x=LADX1 - 120, feet=FL, arm=150, arm_l=-150, brows=1 if q < 4.0 else 0, laugh=q > 6.0, look=(0, -20))
        if q < 1.0: sc.word("BONK!", LADX1 - 420, 260, 140, RED, q); sc.shake = 8 * (1 - q)
        if u > RAIN_U:
            rq = u - RAIN_U; n = min(5, int(rq / 0.18) + 1)
            sc.bookpapa = n
            if rq < 1.2:
                sc.over.append(lambda img, d: [book(d, LADX1 - 120 + 60 * math.sin(k * 2), 200 + 600 * ((rq * 1.5 + k * 0.17) % 1.0), 0.6, SPINES[k % 8], rq * 6 + k) for k in range(6)])
            if 1.4 < rq < 4.6: sc.word("BOOK PAPA!", 700, 220, 120, BLUE, rq - 1.4)
            if rq > 1.6: cheer(sc, "kid", u) if rq < 3.6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if rq > 4.6: R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)

# ---------------- TRY 2: the squeaky cart -> runaway -> BEANBAG PAPA ----------------
def cart_x(u):
    if u < PUSH_U: return 760
    if u < RUN_U: return 760 + 40 * (u - PUSH_U)
    q = clamp((u - RUN_U) / (BAG_U - RUN_U)); return 912 + (BAGX - 240 - 912) * q ** 1.6
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]
    badge_ui(sc, 2, "THE BOOK CART!", TEAL, None if u < 19.0 else False)
    Kd.update(x=150); sc.A["frog"].update(x=320); R_.update(x=1250, z=0)
    sq = 1.0 if u > PUSH_U and int(u * 2.4) % 2 == 0 else 0.0
    cx = cart_x(u)
    if u < BAG_U:
        sc.under.append(lambda img, d: beanbag(d, BAGX, FL + 10, (240, 120, 150)))
        sc.under.append(lambda img, d: beanbag(d, BAGX + 220, FL + 20, (120, 170, 240), 0, 200))
        sc.mid.append(lambda img, d: cart(d, cx, FL + 10, 1.0, True, sq))
        if u < RUN_U:
            P.update(x=cx - 280, mirror=False, arm=95, arm_l=-80, feet=FL - abs(math.sin(u * 4)) * 8, look=(20, 10), brows=1 if u > 3.6 else 0, mouth=0.0 if u > 3.6 else None)
            if P.get("mouth") is None: P.pop("mouth", None)
            if PUSH_U < u < 3.4 and sq: sc.word("SQUEAK!", cx + 160, 540, 80, TEAL, (u * 2.4) % 1)
            if 3.6 < u < 5.2: Kd.update(arm=110, arm_l=-30); shh_ui(sc, 1000, 200, u - 3.6)
        else:
            q = u - RUN_U
            P.update(x=cx - 20, feet=FL - 230, noshadow=True, arm=170, arm_l=-170, mouth=0.9, brows=1, mirror=False, tilt=-6 * math.sin(u * 10), z=0)
            sc.over.append(lambda img, d: ST.whoosh_lines(d, cx - 280, FL - 300, 1, 3, 130))
            if q < 1.6: sc.word("WHEEE!", cx, 280, 110, TEAL, q)
            Kd.update(arm=170, arm_l=-170, brows=1, mouth=0.9)
            if u > 6.4: R_.update(shock=True, arm=170, arm_l=-170)
            if u > 7.0:
                rx_, rf_ = arc((1250, FL), (1780, FL - 100), (u - 7.0) / 1.0, 260); R_.update(x=rx_, feet=rf_, noshadow=True, z=7)
                if u < 8.4: sc.word("HOP!", 1600, 380, 100, ROR, u - 7.0)
    else:
        q = u - BAG_U
        sc.under.append(lambda img, d: beanbag(d, BAGX + 220, FL + 20, (120, 170, 240), 0, 200))
        sc.under.append(lambda img, d: cart(d, BAGX - 280, FL + 10, 1.0, False))
        sq_ = clamp(q / 0.3) * (1 - 0.5 * clamp((q - 0.3) / 0.5))
        sc.under.append(lambda img, d: beanbag(d, BAGX, FL + 10, (240, 120, 150), sq_, 360))
        P.update(x=BAGX, feet=FL + 40 * sq_ + 20, arm=150, arm_l=-150, brows=1 if q < 3.0 else 0, laugh=q > 4.0, z=1)
        sc.beanfront = sq_ + 0.4
        if q < 1.0: sc.word("SQUISH!", BAGX - 380, 330, 130, PINK, q); sc.shake = 6 * (1 - q)
        if 1.2 < q < 4.4: sc.word("BEANBAG PAPA!", 760, 220, 110, PINK, q - 1.2)
        R_.update(x=1780, feet=FL - 100, noshadow=True, z=7, shock=False, laugh=q > 3.0, arm=160 if q > 3.0 else 30, arm_l=-160 if q > 3.0 else -30)
        if q > 1.4: cheer(sc, "kid", u) if q < 3.6 else Kd.update(laugh=True, arm=170, arm_l=-170)

# ---------------- call & response ----------------
@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]; R_.update(x=1300)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "SHHH!", 160, PURP, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "whisper...", 110, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "READ!", 170, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PURP, y=300))
    if 1.4 < u < 8.4:
        for nm in ("kid", "papa", "rory"): sc.A[nm].update(arm=110, arm_l=-30, mouth=0.3, look=(0, 0), feet=FL - abs(math.sin(u * 3)) * 6)
    if 9.4 < u < 13.4:
        for nm in ("kid", "papa", "rory"): sc.A[nm].update(arm=95, arm_l=-95, laugh=True, look=(0, 20))
        sc.over.append(lambda img, d: [book(d, sc.A[nm]["x"], FL - {"kid": 170, "papa": 220, "rory": 100}[nm], 0.7 if nm != "rory" else 0.5, SPINES[i * 2], 0, True) for i, nm in enumerate(("kid", "papa", "rory"))])

# ---------------- Froggy hides in a big book ----------------
BIGBX = 1150
@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; R_ = sc.A["rory"]
    sc.A["papa"].update(x=640); R_.update(x=1640)
    closed = 1.0 if 1.4 < u < 10.8 else 0.0
    def bigbook(img, d):
        if closed:
            d.rounded_rectangle([BIGBX - 200, FL - 150, BIGBX + 200, FL + 10], radius=16, fill=(60, 130, 230), outline=OUTL, width=6)
            d.rectangle([BIGBX - 190, FL - 30, BIGBX + 190, FL - 8], fill=PAPER); B.big_text(d, (BIGBX, FL - 90), "FROGS", 54, (255, 255, 255), 1.0)
            if 3.0 < u and int(u * 1.5) % 3: d.ellipse([BIGBX + 190, FL - 70, BIGBX + 230, FL - 30], fill=GREEN, outline=OUTL, width=3)
        else: book(d, BIGBX, FL - 40, 2.2, BLUE, 0, True)
    sc.under.append(bigbook)
    if u < 0.6: F.update(x=FX)
    elif u < 1.4: fx, fy = arc((FX, FL + 5), (BIGBX, FL - 40), (u - 0.6) / 0.8, 420); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 10.8: F.update(nodraw=True)
    if 1.4 < u < 2.0: sc.word("FLAP!", BIGBX, 560, 90, BLUE, u - 1.4)
    if 3.6 < u < 7.4:
        sc.A["papa"].update(look=(-30 if (u * 0.8) % 2 < 1 else 30, 10), x=640 + 80 * math.sin((u - 3.6) * 1.2), brows=1)
        sc.A["kid"].update(look=(30, 10) if (u * 0.6) % 2 < 1 else (-30, 10))
        if u > 4.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 140), "Where is Froggy?", 110, GREEN, pop(u - 4.0, 0.3)))
    R_.update(x=1640 - 200 * ease(clamp((u - 7.0) / 1.0)), sniff=1.0 if 7.0 < u < 10.8 else 0.0, run=1.0 if 7.0 < u < 8.0 else 0.0, laugh=u > 11.4, arm=150 if u > 11.4 else 30, arm_l=-150 if u > 11.4 else -30, tailup=1.0 if u > 11.4 else 0.0)
    if 8.0 < u < 10.8: sc.over.append(lambda img, d: S.ring(d, BIGBX, FL - 70, 230 + 8 * math.sin(u * 8), YEL, 10))
    if u > 10.8:
        q = u - 10.8; F.update(nodraw=False, x=BIGBX, feet=FL - 60 - 80 * math.sin(math.pi * clamp(q / 0.5)), z=6, noshadow=True)
        if q < 1.2: sc.word("PEEK-A-BOO!", 700, 230, 100, GREEN, q)
        if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the pop-up book -> DINO PAPA (hook) ----------------
DBX = 1060
def dino_k(u):
    if u < SPRING_U: return 0.0
    if u < CLOSE_U: return min(1.0, ease(clamp((u - SPRING_U) / 0.5)) * 1.08) if u < SPRING_U + 0.6 else 1.0
    return 1.0 - clamp((u - CLOSE_U) / (DOWN_U - CLOSE_U))
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]
    badge_ui(sc, 3, "THE POP-UP BOOK!", GREEN, None if u < 20.0 else False)
    Kd.update(x=220, look=(30, -20)); sc.A["frog"].update(x=400); R_.update(x=1720)
    k = dino_k(u)
    nose = [None]
    def dn(img, d): nose[0] = popup_dino(d, DBX, FL + 10, k, t)
    sc.under.append(dn)
    hgt = 520 * k; my = FL + 10 - 40 - hgt * 0.76; nx = DBX + 300; ny = FL + (my + 290 - FL) * min(1.0, k)
    if 0.05 < k:
        sc.mid.append(lambda img, d: dino_jaw(d, DBX, my))
    if u < SPRING_U:
        P.update(x=DBX + 300, mirror=True, look=(-20, 30), arm=95 if u > OPEN_U else 30, arm_l=-60, laugh=u < 1.6)
        if OPEN_U < u < SPRING_U: sc.word("OPEN!", DBX, 560, 100, GREEN, u - OPEN_U)
        if u > 2.0: Kd.update(arm=170, arm_l=-60, laugh=True)
    elif u < DOWN_U:
        q = u - SPRING_U
        P.update(x=nx, feet=ny, noshadow=True, arm=60 + 30 * math.sin(t * 9), arm_l=-60 - 30 * math.sin(t * 9 + 1), tilt=6 * math.sin(t * 3), mouth=0.9 if q < 4.5 or 6.4 < q < 9.0 else None, brows=1 if q < 4.5 or q > 6.4 else 0, laugh=4.5 < q < 6.4, mirror=True, z=1)
        if P.get("mouth") is None: P.pop("mouth", None)
        if q < 1.0: sc.word("BOING!", DBX - 300, 330, 140, GREEN, q); sc.shake = 6 * (1 - q)
        if 0.4 < q < 1.8: sc.word("ROAR!", DBX - 420, 560, 110, ORANGE, q - 0.4)
        if 1.6 < q < 5.0 and not sc.hook: sc.word("DINO PAPA!", 640, 200, 120, GREEN, q - 1.6)
        if q > 1.4 and u < 10.0: cheer(sc, "kid", u)
        if 12.0 < u < CLOSE_U: R_.update(x=1720 + 0 * u, run=0.0, sniff=1.0)
        if u >= CLOSE_U: R_.update(x=1720, arm=95, arm_l=-95, laugh=True)
        if u >= CLOSE_U: sc.word("CLOSE!", 1620, 300, 100, ROR, u - CLOSE_U) if u < CLOSE_U + 1.2 else None
    else:
        q = u - DOWN_U
        P.update(x=nx, feet=FL, arm=150, arm_l=-150, laugh=q > 1.4, brows=0, mirror=True)
        R_.update(x=1720, laugh=True, arm=160, arm_l=-160, tailup=1.0)
        if q > 3.6: cheer(sc, "kid", u)
    if sc.hook and u >= SPRING_U:
        Kd.update(x=300)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 200))

# ---------------- TRY 4: the dusty book -> ACHOO -> PAPER PAPA ----------------
P4X = 900
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; R_ = sc.A["rory"]
    badge_ui(sc, 4, "THE DUSTY BOOK!", BROWN, None if u < 17.0 else False)
    Kd.update(x=260); sc.A["frog"].update(x=440); R_.update(x=1560)
    P.update(x=P4X, mirror=False, look=(30, 10))
    if u < SNEEZE_U:
        sc.over.append(lambda img, d: book(d, P4X + 250, FL - 380, 1.3, (150, 120, 90)))
        P.update(arm=95, arm_l=-60, mouth=0.4 if BLOW_U < u < BLOW_U + 0.8 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        if BLOW_U < u < BLOW_U + 1.6: q = (u - BLOW_U) / 1.6; sc.over.append(lambda img, d: dust(d, P4X + 300, FL - 400, q, 10)); sc.word("PUFF!", P4X + 300, 230, 100, BROWN, u - BLOW_U)
        if 3.4 < u < SNEEZE_U:
            k = (u - 3.4) / (SNEEZE_U - 3.4); P.update(tilt=-10 * k, brows=1, mouth=0.3 + 0.5 * k, look=(0, -30), blink=False)
            for j in range(3):
                if 3.6 + 0.6 * j < u: sc.word(["AH...", "AAH...", "AAAH..."][j], P4X + 330 + 130 * j, 330 - 60 * j, 70 + 14 * j, BROWN, u - 3.6 - 0.6 * j)
        if u > 3.0: Kd.update(arm=170, arm_l=-60, brows=1, mouth=0.8)
    else:
        q = u - SNEEZE_U
        if q < 1.2:
            P.update(tilt=16 * (1 - q), mouth=1.0, brows=1, arm=170, arm_l=-170)
            sc.over.append(lambda img, d: flying_pages(d, P4X + 200, FL - 400, q / 1.2, 16)); sc.word("ACHOO!", 960, 260, 160, RED, q); sc.shake = 10 * (1 - q)
        else:
            P.update(arm=150, arm_l=-150, brows=1 if q < 3.0 else 0, laugh=q > 5.0)
            sc.paperpapa = 1.0
            if 1.2 < q < 4.4: sc.word("PAPER PAPA!", 700, 220, 120, BROWN, q - 1.2)
            if q > 1.6: cheer(sc, "kid", u) if q < 3.6 else Kd.update(laugh=True, arm=170, arm_l=-170)
            if q > 5.6: R_.update(laugh=True, arm=160, arm_l=-160, tailup=1.0)
        if 1.0 < q: sc.under.append(lambda img, d: [d.polygon([(px - 40, FL + 10), (px + 40, FL), (px + 46, FL + 40), (px - 34, FL + 46)], fill=PAPER, outline=OUTL) for px in (1150, 1300, 640, 1700)])

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=760, feet=FL)
    sc.A["rory"].update(look=(-10, 20), brows=2, x=1250)
    sc.A["kid"].update(brows=2, look=(20, 10), x=440, arm=120, arm_l=-30)
    sc.A["frog"].update(x=230)
    sc.under.append(lambda img, d: book_stack(d, 1600, FL + 10, 6, 1.0))

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); R_ = sc.A["rory"]; P = sc.A["papa"]; Kd = sc.A["kid"]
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
    if 1.0 < u < 3.6: R_.update(arm=110, arm_l=-30, mouth=0.3)
    elif 3.6 <= u < 5.4: R_.update(arm=95, arm_l=-95, laugh=True)
    elif 5.4 <= u < 7.4: R_.update(arm=170, arm_l=-30)
    elif 7.4 <= u < 10.6: R_.update(arm=95, arm_l=-60, laugh=True); sc.over.append(lambda img, d: book(d, 1250 - 110, FL - 250, 0.6, SPINES[2]))
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: R_.update(laugh=True, arm=160, arm_l=-160, feet=hop(u, 6, 30), tailup=1.0)

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t)
    n = sum(1 for x in GL_T if t >= x)
    for nm, x in (("kid", 300), ("papa", 640)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * 16)
    sc.A["rory"].update(x=1700, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, tailup=1.0, feet=FL - abs(math.sin(ph * math.pi + 1)) * 20)
    sc.A["frog"].update(x=470, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    XS = [900 + 80 * k for k in range(10)]
    def bks(img, d):
        for k, ht in enumerate(GL_T):
            if t < ht: continue
            q = clamp((t - ht) / 0.4); y = 300 + 400 * (1 - q) if q < 1 else 700
            d.rectangle([XS[k] - 32, y - 110, XS[k] + 32, y + 120], fill=SPINES[k % 8], outline=OUTL, width=4)
            d.line([(XS[k] - 20, y - 70), (XS[k] + 20, y - 70)], fill=(255, 240, 200), width=6)
        d.rectangle([840, 820, 1700, 840], fill=WOOD, outline=OUTL, width=4)
    sc.under.append(bks)
    for k, ht in enumerate(GL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), XS[k], 440 if k % 2 == 0 else 330, 90, [RED, BLUE, YEL, GREEN, PURP][k % 5], t - ht)
    def ui(img, d):
        for k in range(10):
            x = W / 2 - 405 + k * 90
            d.ellipse([x - 34, 146, x + 34, 214], fill=(255, 230, 190) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n: book(d, x, 180, 0.3, SPINES[k % 8])
    sc.ui.append(ui)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the book cart away ----------------
TCX = 1100
def roll_x(u): return TCX + (0 if u < ROLLC_U else 50 * (u - ROLLC_U) ** 2 + 70 * (u - ROLLC_U))
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; R_ = sc.A["rory"]
    R_.update(x=1700)
    x = roll_x(u); top = (x, FL + 10 - 250)
    if u < HOPC_U: cheer(sc, "kid", u) if u < 2.0 else None
    elif u < HOPC_U + 0.9:
        fx, fy = arc((FX, FL + 5), top, (u - HOPC_U) / 0.9, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    if x < W + 400:
        sc.mid.append(lambda img, d: cart(d, x, FL + 10, 1.0, True, 1.0 if u > ROLLC_U and int(u * 4) % 2 else 0.0))
        if u > HOPC_U + 0.9: F.update(x=top[0] - 40, feet=top[1] - 60, z=6, noshadow=True, s=0.45)
        if u > ROLLC_U: sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 260, FL - 140, 1, 2, 100))
    else: F.update(nodraw=True)
    if ROLLC_U < u < ROLLC_U + 1.6: sc.word("SQUEAK! WHEEE!", x - 60, 440, 90, GREEN, u - ROLLC_U)
    if u > 5.4: P.update(arm=170, arm_l=-60, look=(40, -10), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, -10), laugh=False)
    if 11.6 < u < 14.0: R_.update(sniff=1.0, look=(30, 0))
    if u > 14.0:
        P.update(x=PX + 1500 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=BX + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=560 + 1700 * ease(clamp((u - 15.4) / 2.0)))
        R_.update(x=1700 + 500 * ease(clamp((u - 14.6) / 1.6)), run=1.0, mirror=False)

# ---------------- chase down the aisles ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_cart(u):
    x = WX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def papa_runner(sc, u, **kw):
    p = dict(z=1, mirror=True, arm=95 + 10 * math.sin(u * 4), arm_l=-95 - 10 * math.sin(u * 4), brows=1, look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0); p.update(kw)
    return sc.actor("papa", "papa", PXC + 30 * math.sin(u * 1.3), FL - abs(math.sin(u * 5)) * 14, PS, **p)
def kid_runner(sc, u, **kw):
    k = dict(z=2, mirror=True, arm=95 + 10 * math.sin(u * 4 + 1), arm_l=-95 - 10 * math.sin(u * 4 + 1), look=(30, -20), tilt=10, run=1.0); k.update(kw)
    return sc.actor("kid", "kid", KXC + 30 * math.sin(u * 1.3 + 1), FL - abs(math.sin(u * 5 + 1)) * 14, KS, **k)
def frog_cart(sc, x, t):
    sc.mid.append(lambda img, d: cart(d, x, FL + 10, 1.0, True, 1.0 if int(t * 4) % 2 else 0.0))
    sc.over.append(lambda img, d: ST.whoosh_lines(d, x - 260, FL - 140, 1, 2, 100))
    return sc.actor("frog", "frog", x - 40, FL + 10 - 310 + 4 * math.sin(t * 10), 0.45, z=6, noshadow=True)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    sx = chase_cart(u); frog_cart(sc, sx, t)
    P = papa_runner(sc, u); Kd = kid_runner(sc, u)
    def at(ev): return gx(ev) - sc.scroll
    xb = at(BOOK_U); bu = BOOK_U + PAPA_LAG
    if -600 < xb < W + 600: sc.back.append(lambda img, d: book_stack(d, xb, FL + 10, 5, 1.0))
    if bu - 0.3 < u < bu + 0.9:
        q = (u - bu + 0.3) / 1.2; P.update(feet=FL - 300 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word("HOP!", PXC, 200, 120, TEAL, u - bu + 0.3)
    kq = u - bu - 0.95
    if 0 < kq < 1.2: Kd.update(feet=FL - 280 * math.sin(math.pi * kq / 1.2), noshadow=True)
    xg = at(GLOBE_U); gu = GLOBE_U + PAPA_LAG
    if -600 < xg < W + 600: sc.mid.append(lambda img, d: globe(d, xg, FL - 520, 100, u * 3))
    if gu - 0.5 < u < gu + 0.6:
        P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word("DUCK!", PXC, 230, 120, RED, u - gu + 0.5)
    kd = u - gu - 0.95
    if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
    xt = at(TABLE_U); tu = TABLE_U + PAPA_LAG
    if -600 < xt < W + 600: sc.mid.append(lambda img, d: table(d, xt, FL + 10, 600))
    if tu - 0.4 < u < tu + 1.0:
        P.update(run=0.0, rot=70, cy=FL - 140, noshadow=True, arm=170, arm_l=-170, mouth=0.9); sc.word("SLIDE!", PXC, 300, 120, PINK, u - tu + 0.4)
    kt = u - tu - 0.95
    if -0.4 < kt < 1.0: Kd.update(run=0.0, rot=70, cy=FL - 110, noshadow=True)
    xs = at(SHELF_U); su = SHELF_U + PAPA_LAG
    if -500 < xs < W + 500: sc.back.append(lambda img, d: d.rectangle([xs + 120, 300, xs + 200, FL + 10], fill=WOOD2, outline=OUTL, width=5))
    if su < u < su + 1.2:
        P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word("BONK!", PXC + 100, 260, 120, ORANGE, u - su)
        if u - su < 0.6: sc.over.append(lambda img, d: ST.dizzy(d, PXC, B.head_y(PS, FL) - 200, t, 90, 4))
    if u > su + 0.5: sc.bookhat = True
    rx = PXC + 330 + 20 * math.sin(u * 2); rkw = dict(run=1.0, mirror=False, look=(20, 0), z=3)
    if 39.4 < u < 43.4:
        rkw.update(sniff=1.0 if u < 40.6 else 0.0); rx = PXC + 330 + 500 * ease(clamp((u - 40.6) / 1.6))
        if u < 41.0: sc.word("SNIFF, SNIFF!", 1450, 250, 90, ROR, u - 39.4)
    rory_at(sc, rx, FL, **rkw)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "CATCH THAT CART! (shh!)", u + 0.3, RED, y=300))
    if 12 < u < 14 or 30 < u < 31.5: sc.word("shh...", KXC, 420, 70, PURP, (u * 1.5) % 1)

@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    sx = min(chase_cart(min(u + 2.0, 44.0)), WX + 300); frog_cart(sc, sx, t)
    papa_runner(sc, u); kid_runner(sc, u); sc.bookhat = True
    rory_at(sc, PXC + 330, FL, run=1.0, mirror=False, z=3)
    sc.veil = 0.55; sc.bubbles = False
    def icon(d, i, cx, cy, s):
        if i == 0:
            d.rounded_rectangle([cx - 55 * s, cy - 80 * s, cx + 55 * s, cy + 70 * s], radius=int(14 * s), fill=(235, 240, 250), outline=OUTL, width=4)
            d.line([(cx - 55 * s, cy - 20 * s), (cx + 55 * s, cy - 20 * s)], fill=OUTL, width=4); d.line([(cx + 35 * s, cy - 60 * s), (cx + 35 * s, cy - 36 * s)], fill=OUTL, width=6)
        elif i == 1:
            d.rectangle([cx - 80 * s, cy - 80 * s, cx + 80 * s, cy + 70 * s], fill=WOOD2, outline=OUTL, width=4)
            for r in range(2):
                for j in range(6): d.rectangle([cx - 70 * s + 23 * j * s, cy - 70 * s + 75 * r * s, cx - 52 * s + 23 * j * s, cy - 14 * s + 75 * r * s], fill=SPINES[(j + r * 3) % 8], outline=OUTL, width=2)
        else:
            d.chord([cx - 90 * s, cy - 70 * s, cx + 90 * s, cy + 70 * s], 0, 180, fill=(245, 248, 255), outline=OUTL, width=4)
            for j in range(4): d.ellipse([cx - 60 * s + 34 * j * s, cy - 20 * s, cx - 30 * s + 34 * j * s, cy + 10 * s], fill=(255, 255, 255), outline=(190, 210, 235), width=2)
    def q(img, d):
        B.big_text(d, (W / 2, 120), "Where do books live?", 100, RED, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "Fridge"), ("B", "Bookshelf"), ("C", "Bathtub")], u - 1.0, None, icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "On the BOOKSHELF!", 120, GREEN, pop((u - 8.0) % 1, 0.25)))

# ---------------- land: Rory grabs the cart -> beanbag ----------------
@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "lib"
    if u < GRAB_U: bx = 600 + 500 * u / GRAB_U
    elif u < STOP_U: q = (u - GRAB_U) / (STOP_U - GRAB_U); bx = 1100 + (LBAGX - 420 - 1100) * (1 - (1 - q) ** 2)
    else: bx = LBAGX - 420
    sc.under.append(lambda img, d: beanbag(d, LBAGX, FL + 10, (240, 120, 150), 0.6 if STOP_U + 0.9 < u < STOP_U + 1.6 else 0.0))
    sc.mid.append(lambda img, d: cart(d, bx, FL + 10, 1.0, True, 1.0 if u < STOP_U and int(u * 4) % 2 else 0.0))
    top = (bx - 40, FL + 10 - 310)
    if u < STOP_U + 0.3: sc.actor("frog", "frog", top[0], top[1], 0.45, z=6, noshadow=True)
    else:
        q = u - STOP_U - 0.3; fx, fy = arc(top, (LBAGX, FL - 130), clamp(q / 0.6), 260)
        sc.actor("frog", "frog", fx, fy if q < 0.6 else FL - 130 - 30 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.45 if q < 0.6 else FS, z=6, noshadow=True)
        if 0.6 < q < 1.8: sc.word("FLOP!", 1100, 300, 110, PINK, q - 0.6)
        if 1.8 < q < 3.8: sc.word("SOFT LANDING!", 960, 300, 100, GREEN, q - 1.8)
    if u < JUMP_U: rx, rf = 300 + 300 * u, FL
    elif u < GRAB_U: rx, rf = arc((600, FL), (bx - 200, FL), (u - JUMP_U) / (GRAB_U - JUMP_U), 200)
    else: rx, rf = bx - 200, FL
    rory_at(sc, rx, rf, mirror=False, arm=95 if GRAB_U <= u < STOP_U else 150, arm_l=-95 if GRAB_U <= u < STOP_U else -150, run=1.0 if u < GRAB_U else 0.0, laugh=u > STOP_U + 1.0,
            tilt=15 if GRAB_U <= u < STOP_U else 0, z=7, tailup=1.0 if u > STOP_U else 0.0)
    if GRAB_U < u < GRAB_U + 1.2: sc.word("GOT IT!", 1100, 380, 100, ROR, u - GRAB_U)
    px = -300 + 860 * clamp((u - 7.0) / 2.0); kx = -500 + 760 * clamp((u - 7.4) / 2.0)
    sc.actor("papa", "papa", px, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -10), run=1.0 if u < 9.0 else 0.0)
    sc.actor("kid", "kid", kx, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=3, mirror=True, arm=170, arm_l=-170, laugh=u > 10.4, look=(30, -20), run=1.0 if u < 9.4 else 0.0)
    sc.bookhat = u < 11.0
    sc.actor("star", "star", 1200 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 1400 + 90 * k, 600 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "GO, RORY, GO!", u + 0.6, ROR, y=300))

# ---------------- story time: the DINO book ----------------
@v
def V_story(sc):
    u, t = sc.u, sc.t; cast(sc)
    R_ = sc.A["rory"]; R_.update(x=1200, sniff=1.0 if u < 1.8 else 0.0, arm=95 if u > 2.0 else 30, arm_l=-95 if u > 2.0 else -30, laugh=2.0 < u, tailup=1.0 if u > 9.0 else 0.0)
    sc.A["papa"].update(x=760, look=(30, 10)); sc.A["kid"].update(x=420, look=(30, 10)); sc.A["frog"].update(x=600)
    sc.under.append(lambda img, d: [beanbag(d, x_, FL + 30, c_, 0, 240) for x_, c_ in ((420, (240, 120, 150)), (760, (120, 170, 240)), (1200, (255, 200, 80)))])
    if u > 2.0:
        sc.over.append(lambda img, d: book(d, 1200 - 160, FL - 260, 1.2, ORANGE, 0, u > 5.0))
        if u < 5.0: sc.over.append(lambda img, d: B.big_text(d, (1200 - 160, FL - 260), "DINO", 40, (255, 255, 255), 1.0))
    if 2.0 < u < 3.4: sc.word("FOUND IT!", 1200, 380, 100, ROR, u - 2.0)
    if 3.4 < u < 6.0: sc.A["kid"].update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30))
    if 8.6 < u < 11.0:
        sc.under.append(lambda img, d: popup_dino(d, 1500, FL + 10, 0.55, t))
        sc.word("ROAR!", 1500, 300, 120, ORANGE, u - 8.6)
        for nm in ("kid", "papa"): sc.A[nm].update(arm=170, arm_l=-170, mouth=0.9 if u < 9.6 else None, laugh=u > 9.6)
        for nm in ("kid", "papa"):
            if sc.A[nm].get("mouth") is None: sc.A[nm].pop("mouth", None)
    if u > 11.4:
        sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 200, "STORY TIME!", 130, pop(u - 11.4, 0.3)))
        for nm in ("kid", "papa"): sc.A[nm].update(laugh=True, arm=170, arm_l=-170)

@v
def V_freeze(sc):
    u, t = sc.u, sc.t; cast(sc)
    frozen = any(a0 < u < a1 for a0, a1 in FRZ)
    for nm, x, ph in (("kid", 300, 0.0), ("papa", 700, 1.0), ("rory", 1150, 2.0)):
        a_ = sc.A[nm]
        if frozen:
            k = [i for i, (a0, a1) in enumerate(FRZ) if a0 < u < a1][0]
            pose = [(170, -60, 15), (60, -170, -15), (170, -170, 0)][(k + int(ph)) % 3]
            a_.update(x=x, arm=pose[0], arm_l=pose[1], tilt=pose[2], mouth=0.0, blink=False, look=(0, 0))
        else:
            sw = math.sin(u * 7 + ph); a_.update(x=x + 30 * math.sin(u * 3 + ph), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, feet=FL - abs(math.sin(u * 7 + ph)) * 30, tilt=8 * sw)
    sc.A["rory"].update(tailup=1.0)
    sc.A["frog"].update(x=880, feet=FL + 5 - (0 if frozen else abs(math.sin(u * 5)) * 120))
    if frozen: sc.ui.append(lambda img, d: B.big_text(d, (1400, 180), "FREEZE!", 150, BLUE, 1.0))
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "FREEZE DANCE!", u + 0.4, PINK, y=300))

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 300), ("papa", 700)):
        a_ = sc.A[nm]; a_.update(x=x + 60 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["rory"].update(x=1150 + 80 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 50, arm=150 + 25 * sw, arm_l=-150 + 25 * sw, laugh=True, tailup=1.0)
    sc.A["frog"].update(x=900, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=260)
    sc.under.append(lambda img, d: popup_dino(d, 1600, FL + 10, 0.6 + 0.05 * math.sin(t * 4), t))
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "READING PARTY!", u + 0.4, PINK, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc)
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
    sc.bg = "lib"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0
    sc.bookpapa = 0; sc.beanfront = 0.0; sc.paperpapa = 0.0; sc.bookhat = False
    V[beat](sc)
    img = LIB.copy() if sc.bg == "lib" else strip_bg(sc.scroll)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    for a in acts:
        if a["feet"] > FL - 300 and not a.get("nodraw") and not a.get("noshadow"):
            ST.shadow(d, a, FL + 4, (165, 110, 70))
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, MOUTH); d = ImageDraw.Draw(img)
        if a["kind"] == "papa" and abs(a.get("rot", 0.0)) < 0.5:
            if sc.paperpapa > 0: paper_sheets(d, a, t, sc.paperpapa)
            if sc.bookpapa: books_on_head(d, a, sc.bookpapa, t)
            if sc.bookhat: book(d, a["x"], B.head_y(a["s"], a["feet"]) - 250 * a["s"], 0.8, RED, 0.15)
            if sc.beanfront > 0: d.chord([BAGX - 230, FL - 150, BAGX + 230, FL + 40], 0, 180, fill=(240, 120, 150), outline=OUTL, width=5)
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
                if a_.get("nodraw") and who == "frog": hx, hy = BIGBX, FL - 320
                elif who == "papa" and abs(a_.get("rot", 0.0)) > 30: hx, hy = a_["x"], a_.get("cy", FL - 300) - 200
                else: hx, hy = ST.head_top(a_)
                hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if who == "papa" and (sc.bookpapa or sc.bookhat or sc.paperpapa): hy -= 70 + 40 * sc.bookpapa
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

HOOK_CX, HOOK_CY = 1230, 500
def frame(t):
    if t < HOOK:
        u = HOOK_U + t
        img = render(t, HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, HOOK_CX, HOOK_CY, 1.4, 1.4, 0.8, (0.3,), 34)
        img = ST.hook_ui(img, t, "DINO PAPA!", GREEN, rw_txt="Earlier that day...")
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
def _lib_bg(cx, cy):
    img = LIB.copy().filter(ImageFilter.GaussianBlur(3))
    rays = B.rays(W, H, (255, 248, 225), (255, 215, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=150)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img

def thumb_a(path):
    """DINO PAPA?! - a giant paper pop-up dinosaur bursting out of a book, holding Papa up high by his shirt."""
    img = _lib_bg(1000, 560); d = ImageDraw.Draw(img)
    f = 1.15; ox, oy = 250, 1110 - 900 * f
    big = Image.new("RGBA", (1100, 900), (0, 0, 0, 0)); popup_dino(ImageDraw.Draw(big), 450, 860, 1.0, 0.3)
    big = big.resize((int(1100 * f), int(900 * f)), Image.LANCZOS); img.paste(big, (int(ox), int(oy)), big); d = ImageDraw.Draw(img)
    my = 860 - 40 - 520 * 0.76
    for k in range(7): book(d, 1400 + 160 * (k % 3), 260 + 170 * (k // 3) + 30 * math.sin(k), 0.55, SPINES[k % 8], 0.5 * math.sin(k * 1.7), k % 2 == 0)
    _stick(img, B.char_layer("papa", 0.85, mouth=1.0, brows=1, arm=95, arm_l=-60, mirror=True), ox + 750 * f, oy + my * f + 290 * 0.85 / 0.74, 14, rot=6); d = ImageDraw.Draw(img)
    dino_jaw(d, 450, my, f, ox, oy)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(30, -30)), 200, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 0.5, 1770, 1080, 14, t=0.2, laugh=True, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["DINO", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), GREEN])
    B.bubble(d, 1700, 90, "ROAR!", ORANGE, 1.25)
    return S.thumb_save(img, path)

def thumb_b(path):
    """PAPER PAPA - Papa covered in book pages after a giant ACHOO, pages flying."""
    img = _lib_bg(960, 560); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.95, mouth=1.0, brows=1, arm=175, arm_l=-175), 960, 1180, 14); d = ImageDraw.Draw(img)
    paper_sheets(d, dict(x=960, feet=1180, s=0.95), 0.3, 1.0, 7)
    flying_pages(d, 960, 600, 0.55, 18, 5)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 0.52, 1680, 1080, 14, t=0.2, laugh=True, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PAPER", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), BROWN])
    B.bubble(d, 1700, 90, "ACHOO!", RED, 1.2)
    return S.thumb_save(img, path)

def thumb_c(path):
    """BOOK PAPA - a wobbly tower of books on Papa's head, books raining down."""
    img = _lib_bg(960, 560); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.85, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(0, -30)), 960, 1180, 14); d = ImageDraw.Draw(img)
    a = dict(x=960, feet=1180, s=0.85); top = B.head_y(0.85, 1180) - 230 * 0.85
    book_stack(d, 960, top + 40, 6, 1.4, 1.0, 0.4)
    for k in range(7): book(d, 300 + 230 * k, 180 + 80 * math.sin(k * 2.3), 0.8, SPINES[k % 8], k * 0.7)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 250, 1120, 12, rot=6); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 0.52, 1680, 1080, 14, t=0.2, mouth=1.0, shock=True, arm=165, arm_l=-60); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BOOK", "PAPA?!"], 330, 30, [190, 190], [(255, 255, 255), BLUE])
    B.bubble(d, 1700, 90, "BONK!", RED, 1.25)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_a(path)


if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_library_mix_up", (W, H))
