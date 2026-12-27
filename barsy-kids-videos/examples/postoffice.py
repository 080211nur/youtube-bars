"""Papa's Post Office Mix-Up! - 16:9 story cartoon, ~8 min (2026-12-27, third long video of the day: PENNY THE PIGLET
sniffs out the right package; SUNNY THE DUCKLING comes back for her birthday gift).
Setting: TOWN, the little POST OFFICE (counter, wall of mail boxes, a package SLOT + CHUTE into a big mail bin, a blue
mailbox), a scrolling TOWN STREET with shops for the chase, and the post office again for the birthday party.
Story: it's Sunny's birthday -> PLAN write / stamp / pack / send = A GIFT FOR SUNNY! -> Penny sniffs: cookies inside! ->
SONG 1 "Letters Fly" -> count 5 letters into the mailbox -> TRY 1 the big rubber stamp boings around and stamps Papa all
over = STAMP PAPA -> TRY 2 Papa runs round and round with the tape and tapes himself to the box = TAPE PAPA ->
call & response STAMP! SEAL! SEND! -> which box is Froggy in? -> TRY 3 the box jams in the package slot, Papa pushes,
falls in, slides down the chute into the mail bin, letters everywhere = MAIL PAPA (hook) -> sub BONK -> TRY 4 Papa
pops the bubble wrap, slips and rolls up in it like a big ball = POP-POP PAPA -> sad -> Penny's steps: WRITE the
address / ADD a stamp / SEAL it / MAIL it -> SONG 2 "Count the Letters" -> TWIST Froggy rides the gift on the mail cart
out the door -> CHASE down the street (mailbox HOP, shop awning DUCK, skateboard SLIDE, newspaper stack = NEWS PAPA)
-> QUIZ "What goes on a letter?" -> Penny sniffs the box with the cookies, Froggy pops out, Sunny waddles in -> Sunny
opens her gift, HAPPY BIRTHDAY! -> stamp stomp dance -> reprise party -> outro.
Hook (first 5 s): MAIL PAPA! -> "How did THIS happen?!" -> "Earlier that morning..."."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
import long_kit as LK
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
NOTE = K.NOTE
heart, arc, hop, badge_ui, cheer = TY.heart, TY.arc, TY.hop, TY.badge_ui, TY.cheer
whoa, chimes, bonk = TY.whoa, TY.chimes, TY.bonk
swish, sniff, oink, sniffs, quack = LK.swish, LK.sniff, LK.oink, LK.sniffs, LK.quack
RED, BLUE, ORANGE, GREEN, PURP, YEL, PINK, TEAL, MAG, GOLD = LK.RED, LK.BLUE, LK.ORANGE, LK.GREEN, LK.PURP, LK.YEL, LK.PINK, LK.TEAL, LK.MAG, LK.GOLD
RC = LK.RC
PNC = (220, 40, 80); SUC = (225, 130, 0)
KRAFT = (215, 170, 115); KRAFT_D = (180, 135, 85)
TAPE = (250, 225, 140)
MAILB = (50, 95, 190)

W, H = 1920, 1080
FL = 950
PX, PS = 1000, 0.74
BX, KS = 620, 0.62
FX, FS = 760, 0.5
NX, NS = 1250, 0.42
US = 0.42                      # Sunny
WALL_Y = 770
BINX = 270; BIN = (100, FL - 250, 440, FL + 10)
SLOT = (560, 380, 700, 470)
CHUTE_TOP = (630, 470); CHUTE_BOT = (330, FL - 250)
CNT = (1400, 730, 1920)
SHADOW = (150, 160, 185)

mel = S.mel
SONG1 = [
    mel("Let ~ters fly a ~cross the town,", "A5 G5 E5 G5 A5 C6 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Up the hill and roll ~ing down!", "G5 E5 D5 C5 D5 E5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Stamp it, seal it, send it out,", "E5 E5 G5 G5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("That's what mail is all a ~bout!", "F5 F5 E5 D5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Pen ~ny sniffs the box ~es, too,", "C6 A5 G5 E5 G5 A5 G5", ".5 .5 .5 .5 1 1 4"),
    mel("Find ~ing just the one for you!", "F5 G5 A5 G5 F5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Knock, knock, mail is at the door,", "E5 E5 G5 A5 C6 B5 A5", ".5 .5 .5 .5 1 1 4"),
    mel("Hap ~py mail day, let's send more!", "G5 A5 G5 E5 D5 D5 C5", "1 .5 1 .5 .5 .5 4"),
]
SONG2 = [
    mel("One, two, stamps go on the top,", "G4 B4 D5 D5 E5 D5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Three, four, let ~ters, hip and hop!", "A4 C5 E5 E5 D5 C5 A4", ".5 .5 .5 .5 1 1 4"),
    mel("Five, six, box ~es in a row,", "B4 D5 G5 G5 F#5 E5 D5", ".5 .5 .5 .5 1 1 4"),
    mel("Pen ~ny sniffs which way to go!", "C5 C5 B4 A4 B4 A4 G4", ".5 .5 .5 .5 1 1 4"),
    mel("Sev ~en, eight, the bag is full,", "D5 D5 G5 B5 A5 G5 E5", ".5 .5 .5 .5 1 1 4"),
    mel("Nine and ten, give it a pull!", "E5 F#5 G5 E5 D5 C5 B4", ".5 .5 .5 .5 1 1 4"),
    mel("Count the let ~ters, one to ten,", "C5 E5 G5 G5 E5 D5 C5", ".5 .5 .5 .5 1 1 4"),
    mel("Let's go mail them all a ~gain!", "D5 E5 F#5 A5 G5 F#5 G5", "1 .5 1 .5 .5 .5 4"),
]
SONG3 = SONG1[:7] + [mel("Hap ~py mail day, here's some more!", "G5 A5 C6 A5 G5 D5 C5", "1 .5 1 .5 .5 .5 4")]
BPM1, BPM2, BPM3 = 112, 108, 120
def slen(lines, bpm, lead=4): return (lead + sum(sum(d) for _, _, d in lines)) * 60 / bpm

HOOK = 5.0
BEATS = [("hook", HOOK), ("open", 12.0), ("sub", S.SUB_LEN), ("plan", 12.0), ("meet", 17.0), ("song1", slen(SONG1, BPM1) + 2.0),
         ("count", 13.0), ("try1", 21.0), ("try2", 21.0), ("callresp", 14.0), ("froggy", 17.0), ("try3", 22.0), ("bonk", 3.4),
         ("try4", 19.0), ("sad", 9.0), ("lesson", 22.0), ("song2", slen(SONG2, BPM2) + 2.5), ("twist", 17.0), ("chase", 47.0),
         ("quiz", 15.0), ("land", 18.0), ("final", 19.0), ("dance", 14.0), ("party", slen(SONG3, BPM3) + 10.0), ("outro", 20.0)]
TL = ST.Timeline(BEATS); TOTAL = TL.total
L1, _ = ST.song(SONG1, TL["song1"] + 0.5, BPM1)
L2, _ = ST.song(SONG2, TL["song2"] + 0.5, BPM2)
L3, _ = ST.song(SONG3, TL["party"] + 2.0, BPM3)
LIFT3, JAM3, PUSH3, DIVE3, BINL3 = 0.6, 1.4, 2.0, 3.2, 4.6       # try3 (package chute)
HOOK_BEAT, HOOK_U = "try3", 2.6
HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW = "MAIL PAPA!", BLUE, 700, 520, "Earlier that morning..."
SPEED = 450.0

DLG = [
    ("open", 0.8, "kid", "It's Sunny's birthday!"), ("open", 3.8, "papa", "Let's mail her a gift!"), ("open", 7.0, "kid", "To the post office!"),
    ("plan", 0.6, "papa", "Write a card, add a stamp..."), ("plan", 4.4, "kid", "...pack the box!"), ("plan", 8.4, "star", "And send it!"),
    ("meet", 0.6, "penny", "Sniff-sniff... COOKIES!"), ("meet", 3.6, "kid", "Penny! Hi!"), ("meet", 6.0, "penny", "Cookies for Sunny? Oink!"),
    ("meet", 9.0, "penny", "I can smell every box!"), ("meet", 12.0, "papa", "Let's mail it!"), ("meet", 14.6, "kid", "Hooray!"),
    ("count", 0.6, "penny", "Let's count the letters!"), ("count", 9.0, "kid", "FIVE letters!"),
    ("try1", 0.2, "papa", "Stamp time!"), ("try1", 4.2, "papa", "Whoa! Boing!"), ("try1", 8.4, "kid", "Papa is all stamped!"),
    ("try1", 10.6, "penny", "A STAMP PAPA!"), ("try1", 13.0, "frog", "Ribbit! Froggy stamp!"), ("try1", 16.6, "papa", "Ha ha! Inky!"),
    ("try2", 0.2, "papa", "Now, tape the box!"), ("try2", 3.0, "kid", "Round and round!"), ("try2", 5.6, "papa", "Uh-oh! I'm stuck!"),
    ("try2", 8.4, "kid", "Papa is taped!"), ("try2", 10.4, "penny", "Sniff... the tape end!"), ("try2", 14.0, "penny", "RRRIP! Free!"),
    ("try2", 17.2, "papa", "Thank you, Penny!"),
    ("callresp", 0.6, "penny", "Say it with us!"), ("callresp", 4.6, "penny", "Now SEAL!"), ("callresp", 8.6, "kid", "And... SEND!"),
    ("froggy", 0.8, "kid", "Where is Froggy?"), ("froggy", 3.6, "penny", "In a box!"), ("froggy", 7.0, "penny", "Which box is Froggy in?"),
    ("froggy", 10.0, "kid", "That one!"), ("froggy", 12.0, "frog", "Ribbit! Special delivery!"), ("froggy", 14.4, "penny", "Sniff-sniff! Ha ha!"),
    ("try3", 0.2, "papa", "Into the slot!"), ("try3", 7.4, "kid", "Papa is MAIL!"),
    ("try3", 9.6, "penny", "Oink! Letters everywhere!"), ("try3", 12.0, "frog", "Ribbit! A letter hat!"), ("try3", 14.6, "penny", "Sniff-sniff... the box!"),
    ("try3", 18.4, "papa", "Found it! Phew!"),
    ("try4", 0.4, "papa", "Bubble wrap!"), ("try4", 2.0, "kid", "Pop! Pop! Pop!"), ("try4", 6.4, "kid", "Papa is a ball!"),
    ("try4", 9.0, "frog", "Ribbit! Bouncy!"), ("try4", 12.4, "penny", "A POP-POP PAPA!"), ("try4", 15.6, "papa", "That was fun!"),
    ("sad", 1.0, "papa", "Mailing is too hard..."), ("sad", 4.8, "kid", "It's okay, Papa."),
    ("lesson", 0.6, "penny", "Four easy steps!"), ("lesson", 3.6, "penny", "Write and stamp..."), ("lesson", 7.2, "penny", "...seal and mail!"),
    ("lesson", 11.4, "kid", "We can do it!"), ("lesson", 14.8, "papa", "Together!"), ("lesson", 18.2, "penny", "Let's count letters!"),
    ("twist", 0.6, "kid", "The gift is ready!"), ("twist", 2.6, "frog", "Ribbit! All aboard!"), ("twist", 5.6, "kid", "Froggy's on the cart!"),
    ("twist", 8.6, "papa", "Out the door!"), ("twist", 11.6, "penny", "Follow that cart!"), ("twist", 13.8, "penny", "Oink-oink... GO!"),
    ("chase", 2.4, "papa", "Come back, Froggy!"), ("chase", 7.0, "penny", "A mailbox! HOP!"), ("chase", 12.4, "kid", "An awning!"),
    ("chase", 16.6, "penny", "DUCK!"), ("chase", 22.0, "kid", "A skateboard!"), ("chase", 27.4, "papa", "Wheee!"),
    ("chase", 31.4, "penny", "Newspapers! Look out!"), ("chase", 36.6, "papa", "I'm the news!"), ("chase", 40.4, "penny", "Sniff-sniff... this way!"),
    ("land", 0.8, "kid", "The cart stopped!"), ("land", 3.0, "penny", "Sniff-sniff..."), ("land", 7.6, "sunny", "Quack! Is that for me?"),
    ("land", 10.8, "papa", "Happy birthday, Sunny!"), ("land", 14.2, "kid", "Special delivery!"),
    ("final", 0.6, "sunny", "Quack! A gift!"), ("final", 4.0, "kid", "Open it!"), ("final", 7.6, "sunny", "COOKIES! Thank you!"),
    ("final", 11.6, "penny", "I knew it! Sniff-sniff!"), ("final", 15.4, "sunny", "Party time!"),
    ("dance", 1.8, "penny", "Stamp stomp dance!"), ("dance", 5.0, "kid", "Stomp! Stomp!"), ("dance", 9.2, "sunny", "Quack-quack!"),
]
DLGT = TY._clip(ST.dialogue_times(TL, DLG))

# ---------------- props ----------------
def envelope(d, x, y, s=1.0, rot=0.0, col=(255, 255, 255), stamp=True):
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [P(-60, -40), P(60, -40), P(60, 40), P(-60, 40)]
    d.polygon(body, fill=col, outline=OUTL); d.line(body + body[:1], fill=OUTL, width=max(2, int(4 * s)))
    d.line([P(-60, -40), P(0, 6), P(60, -40)], fill=OUTL, width=max(2, int(3 * s)))
    if stamp:
        sp = [P(30, -30), P(52, -30), P(52, -8), P(30, -8)]; d.polygon(sp, fill=RED, outline=OUTL)
def stamp_tool(d, x, y, s=1.0, rot=0.0, col=RED):
    """big rubber stamp; (x, y) = the bottom of the rubber."""
    ca, sa = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    for pts, c in (([P(-70, 0), P(70, 0), P(70, -22), P(-70, -22)], col), ([P(-62, -22), P(62, -22), P(62, -60), P(-62, -60)], (190, 140, 90)),
                   ([P(-14, -60), P(14, -60), P(14, -140), P(-14, -140)], (170, 120, 75))):
        d.polygon(pts, fill=c, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(5 * s)))
    cx, cy = P(0, -170); r = 38 * s; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=OUTL, width=max(3, int(5 * s)))
    hx, hy = P(-12, -184); d.ellipse([hx - 10 * s, hy - 8 * s, hx + 6 * s, hy + 4 * s], fill=(255, 150, 150))
def ink_pad(d, x, y, col=PURP):
    d.rounded_rectangle([x - 80, y - 30, x + 80, y], radius=8, fill=(70, 70, 80), outline=OUTL, width=4)
    d.rectangle([x - 64, y - 26, x + 64, y - 10], fill=col)
def star_print(d, x, y, r, col):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col)
STAMPS = [(-95, 40, 0, RED), (10, 250, 1, PURP), (0, -150, 0, BLUE), (170, 200, 1, GREEN), (-150, 300, 0, ORANGE), (110, 330, 1, PINK)]
def stamps_on(d, a, n):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74; m = -1 if a.get("mirror") else 1
    for (dx, dy, kind, col) in STAMPS[:n]:
        cx, cy = x + dx * sc_ * m, hy + dy * sc_
        if kind == 0: star_print(d, cx, cy, 44 * sc_, col)
        else: heart(d, cx, cy, 34 * sc_, col)
def gift_box(d, x, base, s=1.0, col=KRAFT, bow=True, tape=0.0, cookie=False, lid=0.0):
    w, h = 170 * s, 190 * s
    d.rectangle([x - w, base - h, x + w, base], fill=col, outline=OUTL, width=max(3, int(6 * s)))
    if lid < 0.02: d.rectangle([x - w - 10 * s, base - h - 30 * s, x + w + 10 * s, base - h + 6 * s], fill=KRAFT_D if col == KRAFT else tuple(int(v * 0.82) for v in col), outline=OUTL, width=max(3, int(5 * s)))
    else:
        ly = base - h - 30 * s - 200 * s * lid
        d.rectangle([x - w - 10 * s + 140 * s * lid, ly, x + w + 10 * s + 140 * s * lid, ly + 36 * s], fill=KRAFT_D, outline=OUTL, width=max(3, int(5 * s)))
    if tape > 0.02: d.rectangle([x - 26 * s, base - h - 30 * s, x + 26 * s, base - h + (h + 30 * s) * tape], fill=TAPE, outline=OUTL, width=2)
    if bow and lid < 0.02:
        for sx in (-1, 1): d.ellipse([x + sx * 70 * s - 46 * s, base - h - 90 * s, x + sx * 70 * s + 46 * s, base - h - 20 * s], fill=RED, outline=OUTL, width=max(3, int(5 * s)))
        d.ellipse([x - 24 * s, base - h - 70 * s, x + 24 * s, base - h - 26 * s], fill=(255, 90, 90), outline=OUTL, width=max(3, int(4 * s)))
    if cookie:
        for j in range(3):
            cx, cy = x - 70 * s + 70 * j * s, base - h - 20 * s - 60 * s * (j % 2)
            d.ellipse([cx - 34 * s, cy - 34 * s, cx + 34 * s, cy + 34 * s], fill=(225, 170, 100), outline=OUTL, width=4)
            for q in range(4): d.ellipse([cx - 16 * s + 12 * q * s - 6, cy - 10 * s + 8 * (q % 2) * s - 6, cx - 16 * s + 12 * q * s + 6, cy - 10 * s + 8 * (q % 2) * s + 6], fill=(110, 70, 40))
def mailbox(d, x, base, s=1.0, flag=0.0):
    w = 110 * s
    d.rectangle([x - 18 * s, base - 120 * s, x + 18 * s, base], fill=(70, 70, 80), outline=OUTL, width=4)
    d.rounded_rectangle([x - w, base - 360 * s, x + w, base - 110 * s], radius=int(30 * s), fill=MAILB, outline=OUTL, width=6)
    d.chord([x - w, base - 420 * s, x + w, base - 300 * s], 180, 360, fill=MAILB, outline=OUTL, width=6)
    d.rectangle([x - 70 * s, base - 320 * s, x + 70 * s, base - 296 * s], fill=(30, 50, 120), outline=OUTL, width=3)
    B.big_text(d, (x, base - 220 * s), "MAIL", int(56 * s), (255, 255, 255), 1.0)
    fy = base - 300 * s - 60 * s * flag
    d.rectangle([x + w, fy - 10 * s, x + w + 16 * s, fy + 70 * s], fill=(70, 70, 80), outline=OUTL, width=3)
    d.rectangle([x + w + 16 * s, fy - 10 * s, x + w + 66 * s, fy + 20 * s], fill=RED, outline=OUTL, width=3)
def mail_bin(d, front=True, wob=0.0):
    x0, y0, x1, y1 = BIN
    if front:
        d.rounded_rectangle([x0 + wob, y0, x1 + wob, y1], radius=20, fill=(120, 140, 175), outline=OUTL, width=6)
        d.rectangle([x0 + wob, y0, x1 + wob, y0 + 30], fill=(95, 115, 150), outline=OUTL, width=4)
        B.big_text(d, ((x0 + x1) / 2 + wob, (y0 + y1) / 2 + 20), "MAIL", 70, (255, 255, 255), 1.0)
        for sx in (x0 + 40, x1 - 40): d.ellipse([sx - 22 + wob, y1 - 20, sx + 22 + wob, y1 + 24], fill=OUTL)
    else:
        d.rectangle([x0 + 14, y0 - 10, x1 - 14, y0 + 30], fill=(80, 95, 125))
        for j in range(6): envelope(d, x0 + 50 + 50 * j, y0 + 6 - 14 * (j % 2), 0.55, 0.3 * math.sin(j * 2), [(255, 255, 255), (255, 240, 200), (220, 240, 255)][j % 3], j % 2 == 0)
def chute(d):
    (tx, ty), (bx, by) = CHUTE_TOP, CHUTE_BOT
    w = 80
    pts = [(tx - w, ty), (tx + w, ty), (bx + w, by), (bx - w, by)]
    d.polygon(pts, fill=(200, 205, 215), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=5)
    d.line([(tx, ty + 6), (bx, by - 6)], fill=(235, 238, 245), width=14)
    for k in range(4):
        q = (k + 0.5) / 4; d.line([(tx + (bx - tx) * q, ty + (by - ty) * q), (tx + (bx - tx) * q + 14, ty + (by - ty) * q + 70)], fill=(120, 120, 130), width=8)
def counter(d):
    x0, top, x1 = CNT
    d.rectangle([x0, top, x1, FL + 40], fill=(190, 140, 90), outline=OUTL, width=6)
    d.rectangle([x0 - 20, top - 26, x1, top], fill=(160, 110, 70), outline=OUTL, width=5)
    for k in range(4): d.rectangle([x0 + 30 + 130 * k, top + 40, x0 + 130 + 130 * k, FL], outline=(160, 110, 70), width=5)
def tape_strips(d, a, k=1.0):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (y0, y1) in enumerate(((120, 220), (220, 120), (260, 340), (340, 260))):
        if j / 4 >= k: break
        p0, p1 = (x - 260 * sc_, hy + y0 * sc_), (x + 260 * sc_, hy + y1 * sc_)
        d.line([p0, p1], fill=OUTL, width=int(44 * sc_)); d.line([p0, p1], fill=TAPE, width=int(34 * sc_))
def letters_on(d, a, t=0.0, n=6):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (dx, dy, r) in enumerate(((-60, -230, -0.3), (70, -250, 0.4), (0, -300, 0.1), (-190, -40, -0.8), (190, -20, 0.9), (-140, -170, -0.5))[:n]):
        envelope(d, x + dx * sc_, hy + dy * sc_ + 4 * math.sin(t * 3 + j), 0.9 * sc_, r, [(255, 255, 255), (255, 240, 200), (220, 240, 255)][j % 3])
def news_on(d, a, t=0.0):
    x, s, f = a["x"], a["s"], a["feet"]; hy = B.head_y(s, f); sc_ = s / 0.74
    for j, (dx, dy, r) in enumerate(((0, -250, 0.1), (-180, 260, -0.4), (170, 320, 0.5))):
        ca, sa = math.cos(r), math.sin(r); cx, cy = x + dx * sc_, hy + dy * sc_
        def P(px, py): return (cx + px * ca - py * sa, cy + px * sa + py * ca)
        pts = [P(-130, -70), P(130, -70), P(130, 70), P(-130, 70)]
        d.polygon(pts, fill=(245, 245, 240), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=4)
        d.line([P(-110, -46), P(110, -46)], fill=OUTL, width=10)
        for q in range(4): d.line([P(-110, -14 + 18 * q), P(-10, -14 + 18 * q)], fill=(150, 150, 150), width=5)
        d.rectangle([min(P(10, -20)[0], P(110, 50)[0]), min(P(10, -20)[1], P(110, 50)[1]), max(P(10, -20)[0], P(110, 50)[0]), max(P(10, -20)[1], P(110, 50)[1])], fill=(180, 200, 230))
def wrap_ball(d, x, y, r, t=0.0, rot=0.0):
    d.ellipse([x - r, y - r, x + r, y + r], outline=(150, 200, 235), width=10)
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=3)
    for k in range(26):
        a = rot + k * 2.399; rr = r * math.sqrt((k + 0.5) / 26)
        bx, by = x + rr * math.cos(a), y + rr * math.sin(a)
        d.ellipse([bx - 16, by - 16, bx + 16, by + 16], outline=(170, 215, 245), width=4)
        d.arc([bx - 10, by - 12, bx + 4, by + 2], 180, 270, fill=(255, 255, 255), width=3)
def wrap_sheet(d, x, base, w=360, popped=0):
    d.polygon([(x - w, base - 10), (x + w, base - 10), (x + w - 40, base + 40), (x - w - 40, base + 40)], fill=(215, 235, 250), outline=(120, 160, 200))
    for k in range(int(2 * w / 50)):
        for q in range(2):
            bx, by = x - w + 20 + 50 * k - 20 * q, base + 2 + 22 * q
            if (k * 2 + q) < popped: d.line([(bx - 10, by), (bx + 10, by)], fill=(150, 190, 230), width=3)
            else: d.ellipse([bx - 12, by - 9, bx + 12, by + 9], outline=(150, 190, 230), width=3)
def mail_cart(d, x, base, s=1.0, t=0.0, roll=False):
    j = 2 * math.sin(t * 20) if roll else 0
    d.rectangle([x - 220 * s, base - 150 * s + j, x + 220 * s, base - 60 * s + j], fill=(110, 130, 170), outline=OUTL, width=5)
    d.line([(x + 220 * s, base - 150 * s + j), (x + 300 * s, base - 260 * s + j)], fill=OUTL, width=10)
    for wx in (-160, 160):
        cx, cy = x + wx * s, base - 32 * s; r = 32 * s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(60, 60, 70), outline=OUTL, width=4)
        a = t * 8 if roll else 0; d.line([(cx, cy), (cx + r * 0.7 * math.cos(a), cy + r * 0.7 * math.sin(a))], fill=(200, 200, 200), width=4)
def frame_pic(d, x, y, kind=0, w=150, h=120):
    d.rectangle([x - w / 2 - 12, y - h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12], fill=(200, 150, 90), outline=OUTL, width=4)
    d.rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=(255, 250, 235))
    envelope(d, x, y, 0.9, 0.1 * (kind - 1), [(255, 255, 255), (255, 240, 200), (220, 240, 255)][kind % 3])
def floor_(d, y=WALL_Y, col=(185, 195, 215)):
    d.rectangle([0, y - 22, W, y + 4], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, y + 4, W, H], fill=col); d.line([(0, y + 4), (W, y + 4)], fill=OUTL, width=4)
    for k in range(-4, 22): d.line([(k * 120 + 60, y + 4), (k * 120 - 140, H)], fill=tuple(int(v * 0.9) for v in col), width=3)
    for yy in (y + 70, y + 170, y + 280): d.line([(0, yy), (W, yy)], fill=tuple(int(v * 0.9) for v in col), width=3)
def make_room():
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for k in range(0, W, 80): d.rectangle([k, 0, k + 40, WALL_Y], fill=(225, 238, 255)); d.rectangle([k + 40, 0, k + 80, WALL_Y], fill=(212, 228, 250))
    d.rectangle([0, 0, W, 34], fill=RED); d.rectangle([0, 34, W, 56], fill=(255, 255, 255)); d.line([(0, 56), (W, 56)], fill=OUTL, width=3)
    d.rounded_rectangle([700, 80, 1220, 170], radius=24, fill=MAILB, outline=OUTL, width=6)
    B.big_text(d, (990, 126), "POST OFFICE", 60, (255, 255, 255), 1.0); envelope(d, 760, 125, 0.6)
    # window to the street
    x0, y0, x1, y1 = 760, 230, 1160, 520
    d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=(255, 255, 255), outline=OUTL, width=5)
    sky = B.gradient(x1 - x0, y1 - y0, (120, 195, 255), (210, 240, 255)).convert("RGB"); img.paste(sky, (x0, y0)); d = ImageDraw.Draw(img)
    for k, (bx, bh, c) in enumerate(((790, 160, (240, 150, 120)), (900, 220, (150, 200, 150)), (1010, 180, (250, 210, 120)), (1110, 240, (170, 170, 230)))):
        d.rectangle([bx - 50, y1 - bh, bx + 50, y1], fill=c, outline=OUTL, width=3)
        for q in range(2): d.rectangle([bx - 30 + 40 * q, y1 - bh + 30, bx - 10 + 40 * q, y1 - bh + 60], fill=(255, 250, 200))
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(255, 255, 255), width=12)
    d.rectangle([x0, y0, x1, y1], outline=OUTL, width=4)
    # wall of mail boxes behind the counter
    d.rectangle([1420, 200, 1890, 690], fill=(200, 170, 110), outline=OUTL, width=6)
    for r in range(5):
        for c in range(5):
            bx, by = 1440 + 90 * c, 220 + 92 * r
            d.rectangle([bx, by, bx + 76, by + 78], fill=(230, 205, 140), outline=OUTL, width=3)
            d.ellipse([bx + 54, by + 34, bx + 66, by + 46], fill=GOLD, outline=OUTL, width=2)
            B.big_text(d, (bx + 30, by + 22), str(1 + r * 5 + c), 22, OUTL, 1.0)
    frame_pic(d, 300, 200, 0); frame_pic(d, 1300, 220, 2, 120, 100)
    # the package slot + chute
    sx0, sy0, sx1, sy1 = SLOT
    d.rectangle([sx0 - 20, sy0 - 50, sx1 + 20, sy1 + 16], fill=(190, 140, 90), outline=OUTL, width=5)
    d.rectangle([sx0, sy0, sx1, sy1], fill=(50, 45, 55))
    B.big_text(d, ((sx0 + sx1) / 2, sy0 - 26), "PACKAGES", 30, (255, 255, 255), 1.0)
    floor_(d)
    chute(d)
    counter(d)
    return img
ROOM = make_room()

# the street strip
SHOPS = [("BAKERY", (250, 200, 160), RED), ("TOYS", (190, 220, 250), BLUE), ("BOOKS", (220, 240, 200), GREEN), ("FLOWERS", (255, 215, 235), PINK),
         ("CAFE", (245, 225, 180), ORANGE), ("SHOES", (225, 210, 245), PURP)]
def make_tile(i):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    LK.sky(d, W, 600); LK.cloud(d, 400 + 700 * (i % 2), 110, 0.8)
    for k in range(3):
        name, wall, aw = SHOPS[(3 * i + k) % len(SHOPS)]; x0 = 40 + 640 * k; x1 = x0 + 560; top = 220 + 50 * ((i + k) % 2)
        d.rectangle([x0, top, x1, WALL_Y], fill=wall, outline=OUTL, width=6)
        d.rounded_rectangle([x0 + 60, top + 30, x1 - 60, top + 110], radius=18, fill=(255, 255, 255), outline=OUTL, width=4)
        B.big_text(d, ((x0 + x1) / 2, top + 70), name, 54, aw, 1.0)
        for q in range(6):
            c = aw if q % 2 == 0 else (255, 255, 255)
            d.polygon([(x0 + 20 + 87 * q, top + 140), (x0 + 107 + 87 * q, top + 140), (x0 + 107 + 87 * q, top + 210), (x0 + 20 + 87 * q, top + 210)], fill=c, outline=OUTL)
        d.rectangle([x0 + 60, top + 260, x0 + 300, WALL_Y - 60], fill=(200, 235, 255), outline=OUTL, width=5)
        d.rectangle([x0 + 360, top + 250, x0 + 500, WALL_Y], fill=(150, 100, 70), outline=OUTL, width=5)
    d.rectangle([0, WALL_Y, W, H], fill=(200, 200, 205)); d.line([(0, WALL_Y), (W, WALL_Y)], fill=OUTL, width=5)
    for k in range(0, W, 160): d.line([(k, WALL_Y), (k - 80, H)], fill=(175, 175, 182), width=4)
    return img
_TILES = {}
def strip_bg(scroll):
    i0 = int(scroll // W); off = scroll - i0 * W
    for i in (i0 % 4, (i0 + 1) % 4):
        if i not in _TILES: _TILES[i] = make_tile(i)
    img = Image.new("RGB", (W, H)); img.paste(_TILES[i0 % 4], (int(-off), 0)); img.paste(_TILES[(i0 + 1) % 4], (int(W - off), 0))
    return img

# ---------------- audio ----------------
def build_audio(path): return LK.build_audio(sys.modules[__name__], path)
def thunk(mix, st, amp=0.2): mix.thud(st, amp); mix.tone(st, 240, 0.06, amp * 0.5, "wood")
def rip(mix, st, amp=0.15): mix.add(st, S.whoosh(0.35, amp, True, seed=21)); mix.add(st, S.whistle_slide(2400, 900, 0.3, amp * 0.3))
def bpop(mix, st, amp=0.15): mix.pop(st, amp); mix.tone(st, 1500, 0.03, amp * 0.4, "pluck")
A = {}
def a(f): A[f.__name__[2:]] = f; return f

@a
def A_open(mix, T):
    ST.bed(mix, T, T + 12, "happy", 0.32, 112); chimes(mix, T + 0.3); mix.chime(T + 1.0, (1318.5, 1568.0, 2093.0), 0.08)
    mix.add(T + 9.6, B.word_yay(), 0.6, mouth="kid")
@a
def A_sub(mix, T): ST.bed(mix, T, T + S.SUB_LEN, "happy", 0.3); S.sub_sfx(mix, T)
@a
def A_plan(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.34, 104)
    for k, st in enumerate((1.6, 4.4, 6.0, 8.4)): mix.tone(T + st, NOTE[["C5", "E5", "G5", "C6"][k]], 0.25, 0.12, "glock"); mix.pop(T + st, 0.25)
    chimes(mix, T + 10.0, 0.12)
@a
def A_meet(mix, T):
    ST.bed(mix, T, T + 17, "happy", 0.34, 112); sniffs(mix, T + 0.3, 0.14, 3); mix.pop(T + 1.6, 0.4); chimes(mix, T + 2.0, 0.12)
    oink(mix, T + 7.0, 0.12); sniffs(mix, T + 9.4, 0.1, 2); mix.add(T + 14.8, B.word_yay(), 0.9, mouth="kid")
@a
def A_song1(mix, T):
    ST.song_audio(mix, L1, BPM1, voice=["kid"] * 2 + ["all"] * 2 + ["penny"] * 2 + ["all"] * 2, chords=("C", "G", "Am", "F"))
    for L in L1:
        if L["li"] == 2: [thunk(mix, L["t0"] + 0.27 * k, 0.1) for k in range(3)]
        if L["li"] == 4: sniffs(mix, L["t0"] + 4.0 * 60 / BPM1, 0.08, 2)
        if L["li"] == 6: [mix.tone(L["t0"] + 0.27 * k, 180, 0.08, 0.12, "wood") for k in range(2)]
COUNT_C = [1.6, 3.0, 4.4, 5.8, 7.2]
MBX = 1180
@a
def A_count(mix, T):
    ST.bed(mix, T, T + 12, "calm", 0.32, 104)
    for k, st in enumerate(COUNT_C): LK.ding(mix, T + st, k, ("C5", "D5", "E5", "G5", "C6")); mix.add(T + st + 0.3, S.whoosh(0.2, 0.06, False, seed=k + 3))
    chimes(mix, T + 8.8, 0.12); mix.add(T + 9.6, B.word_yay(), 0.9, mouth="kid")
INK1, HIT1, BOING1, LANDST1, FROG1 = 1.6, 2.6, 4.0, 7.6, 12.2
STAMP_T = [4.6, 5.2, 5.8, 6.4, 7.0, 7.4]
@a
def A_try1(mix, T):
    ST.bed(mix, T, T + BOING1, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    mix.add(T + INK1, S.whoosh(0.2, 0.06, False, seed=3)); thunk(mix, T + HIT1, 0.3); thunk(mix, T + HIT1 + 0.7, 0.3)
    mix.boing(T + BOING1, 0.6); mix.add(T + BOING1 + 0.1, whoa(3), 0.7, mouth="papa")
    ST.bed(mix, T + BOING1, T + 9.0, "chase", 0.3)
    for st in STAMP_T: thunk(mix, T + st, 0.25); mix.boing(T + st + 0.05, 0.15)
    ST.bed(mix, T + 8.0, T + 21, "happy", 0.3, 112); mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.boing(T + FROG1 + 0.4 * k, 0.12); thunk(mix, T + FROG1 + 0.4 * k + 0.1, 0.1)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
BOX2X = 1150
RUN2, STUCK2, SNIFF2, RIP2 = 1.6, 5.4, 10.4, 12.2
@a
def A_try2(mix, T):
    ST.bed(mix, T, T + RUN2, "calm", 0.3, 104); S.banner_sfx(mix, T + 0.1, 0.5)
    ST.bed(mix, T + RUN2, T + STUCK2, "chase", 0.3)
    for k in range(int((STUCK2 - RUN2) / 0.3)): mix.add(T + RUN2 + 0.3 * k, S.whistle_slide(1200, 1500, 0.2, 0.04))
    mix.pop(T + STUCK2, 0.4); ST.bed(mix, T + STUCK2, T + RIP2, "sneaky", 0.3, 104)
    for k in range(6): mix.boing(T + 6.2 + 0.5 * k, 0.15)
    mix.add(T + 8.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); sniffs(mix, T + SNIFF2, 0.12, 3)
    rip(mix, T + RIP2, 0.25); mix.add(T + RIP2 + 0.2, whoa(4), 0.7, mouth="papa")
    for k in range(5): swish(mix, T + RIP2 + 0.25 * k, 0.08)
    ST.bed(mix, T + RIP2 + 0.4, T + 21, "happy", 0.3, 112); chimes(mix, T + 15.0, 0.12)
    for k, n in enumerate(["G6", "E6", "C6"]): mix.tone(T + 19.6 + k * 0.4, NOTE[n], 0.3, 0.08, "toy")
@a
def A_callresp(mix, T):
    ST.bed(mix, T, T + 14, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.4)
    for k in range(4): thunk(mix, T + 1.6 + 0.6 * k, 0.2)
    for k in range(3): mix.clap(T + 5.6 + 0.8 * k, 0.2)
    for k in range(3): mix.add(T + 9.6 + 0.9 * k, S.whoosh(0.35, 0.1, True, seed=k + 5))
    chimes(mix, T + 12.6, 0.14); mix.add(T + 12.8, B.word_yay(), 0.8, mouth="kid")
BOXF = [950, 1300, 1650]
@a
def A_froggy(mix, T):
    ST.bed(mix, T, T + 17, "sneaky", 0.34, 104); mix.boing(T + 1.2, 0.4); mix.thud(T + 2.0, 0.3)
    for k in range(6): swish(mix, T + 4.0 + 0.5 * k, 0.12)
    for k in range(3): mix.tone(T + 7.6 + k * 0.6, 880, 0.2, 0.1, "toy")
    mix.pop(T + 11.8, 0.5); chimes(mix, T + 12.0, 0.12); sniffs(mix, T + 14.0, 0.1, 2)
    mix.add(T + 14.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_try3(mix, T):
    ST.bed(mix, T, T + JAM3, "happy", 0.32, 112); S.banner_sfx(mix, T + 0.1, 0.5); mix.add(T + LIFT3, S.whoosh(0.3, 0.08, True, seed=2))
    thunk(mix, T + JAM3, 0.3); ST.bed(mix, T + JAM3, T + DIVE3, "sneaky", 0.3, 104)
    for k in range(4): thunk(mix, T + PUSH3 + 0.3 * k, 0.18)
    mix.pop(T + DIVE3, 0.5); mix.add(T + DIVE3 + 0.2, whoa(6), 0.8, mouth="papa"); mix.add(T + DIVE3 + 0.2, S.whistle_slide(1500, 400, BINL3 - DIVE3, 0.12))
    ST.bed(mix, T + DIVE3, T + BINL3, "chase", 0.32)
    thunk(mix, T + BINL3, 0.4); mix.add(T + BINL3, S.whoosh(0.6, 0.25, False, seed=31))
    for k in range(10): mix.add(T + BINL3 + 0.15 * k, S.whoosh(0.12, 0.04, False, seed=40 + k))
    ST.bed(mix, T + BINL3 + 0.6, T + 22, "happy", 0.3, 112); mix.add(T + 7.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    oink(mix, T + 9.6, 0.12); mix.boing(T + 11.0, 0.4); sniffs(mix, T + 14.6, 0.12, 3); mix.pop(T + 16.4, 0.5); chimes(mix, T + 16.6, 0.12)
    for k in range(4): mix.clap(T + 19.6 + 0.3 * k, 0.2)
@a
def A_bonk(mix, T): ST.bed(mix, T, T + 3.4, "happy", 0.3); S.sub_bonk_sfx(mix, T + 0.1)
STEP4, SLIP4, ROLL4, BOUNCE4, BURST4 = 1.4, 3.2, 3.6, 6.4, 10.4
@a
def A_try4(mix, T):
    ST.bed(mix, T, T + SLIP4, "happy", 0.3, 112); S.banner_sfx(mix, T + 0.1, 0.5)
    for k in range(10): bpop(mix, T + STEP4 + 0.17 * k, 0.15)
    mix.add(T + SLIP4, whoa(5), 0.8, mouth="papa"); mix.add(T + SLIP4, S.whistle_slide(800, 1500, 0.4, 0.1))
    ST.bed(mix, T + ROLL4, T + BURST4, "chase", 0.3)
    for k in range(int((BOUNCE4 - ROLL4) / 0.3)): swish(mix, T + ROLL4 + 0.3 * k, 0.06)
    for k in range(int((BURST4 - BOUNCE4) / 0.5)): mix.boing(T + BOUNCE4 + 0.5 * k, 0.2); bpop(mix, T + BOUNCE4 + 0.5 * k + 0.1, 0.15)
    for k in range(12): bpop(mix, T + BURST4 + 0.06 * k, 0.2)
    ST.bed(mix, T + BURST4 + 0.6, T + 19, "happy", 0.3, 112); mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for k in range(4): mix.clap(T + 17.0 + 0.3 * k, 0.2)
@a
def A_sad(mix, T):
    ST.bed(mix, T, T + 9, "sad", 0.32, 80)
    for k, n in enumerate(["E5", "D5", "C5", "B4"]): mix.tone(T + 0.6 + k * 0.6, NOTE[n], 0.5, 0.08, "flute")
STEPS = [("WRITE the address", 1.0, 3.0), ("ADD a stamp", 3.6, 5.0), ("SEAL it up", 5.4, 7.0), ("MAIL it!", 7.4, 9.6)]
@a
def A_lesson(mix, T):
    LK.steps_audio(mix, T, STEPS); sniffs(mix, T + 1.2, 0.08, 2); oink(mix, T + 18.6, 0.1)
CL_T = []
for _L in L2:
    _b = 60 / BPM2
    if _L["li"] in (0, 1, 2, 4, 5): CL_T += [_L["t0"], _L["t0"] + (0.5 if _L["li"] < 3 else 1.0) * _b]
ROW10 = [(520 + 110 * k, 130) for k in range(10)]
@a
def A_song2(mix, T):
    ST.song_audio(mix, L2, BPM2, voice=["penny"] * 2 + ["all"] * 6, chords=("G", "Em", "C", "D"))
    for k, ht in enumerate(CL_T): mix.pop(ht, 0.2); mix.tone(ht, NOTE[["G5", "A5", "B5", "C6", "D6", "E6", "F#6", "G6", "A5", "B5"][k]], 0.15, 0.07, "glock")
    chimes(mix, L2[7]["t0"] + 0.2, 0.14)
HOPIN_U, ROLLC_U, AWAY_U = 2.0, 3.6, 7.4
@a
def A_twist(mix, T):
    ST.bed(mix, T, T + ROLLC_U, "happy", 0.32, 112); mix.boing(T + HOPIN_U, 0.5)
    for k in range(int((AWAY_U - ROLLC_U) / 0.3)): mix.tone(T + ROLLC_U + 0.3 * k, 240 + 30 * (k % 2), 0.06, 0.05, "wood")
    ST.bed(mix, T + AWAY_U, T + 17, "chase", 0.34); oink(mix, T + 14.0, 0.12)
EV = [("hop", 8.0), ("duck", 17.0), ("slide", 26.0), ("bump", 32.0)]
HX = 1500; PXC, KXC = 880, 440
PAPA_LAG = (HX - PXC) / SPEED
@a
def A_chase(mix, T):
    ST.bed(mix, T, T + 47, "chase", 0.36)
    for k in range(int(47 / 0.3)): mix.tone(T + k * 0.3, 260 + 40 * (k % 2), 0.04, 0.02, "wood")
    bu = EV[0][1] + PAPA_LAG; mix.boing(T + bu, 0.5); mix.add(T + bu + 0.9, S.whoosh(0.3, 0.12))
    gu = EV[1][1] + PAPA_LAG; mix.add(T + gu - 0.2, S.whoosh(0.4, 0.25))
    tu = EV[2][1] + PAPA_LAG; mix.add(T + tu - 0.3, S.whistle_slide(600, 1400, 0.8, 0.1)); mix.add(T + tu + 0.2, whoa(5), 0.6, mouth="papa")
    su = EV[3][1] + PAPA_LAG; mix.thud(T + su, 0.3); mix.add(T + su + 0.1, S.whoosh(0.5, 0.15, False, seed=17))
    sniff(mix, T + 40.0, 0.18); mix.riser(T + 43.0, 3.6, 0.14)
@a
def A_quiz(mix, T): LK.quiz_audio(mix, T)
STOP_U, SNIFFL_U, FOUND_U, HOPF_U, SUN_U = 2.0, 3.0, 5.4, 6.8, 7.0
@a
def A_land(mix, T):
    ST.bed(mix, T, T + STOP_U, "chase", 0.3); mix.add(T + STOP_U, S.whistle_slide(900, 400, 0.4, 0.08))
    ST.bed(mix, T + STOP_U, T + FOUND_U, "sneaky", 0.3, 104); sniffs(mix, T + SNIFFL_U, 0.14, 4)
    mix.pop(T + FOUND_U, 0.7); mix.boing(T + FOUND_U + 0.1, 0.5); ST.bed(mix, T + FOUND_U, T + 18, "happy", 0.3, 116)
    mix.boing(T + HOPF_U, 0.5); quack(mix, T + SUN_U + 0.4, 0.12); chimes(mix, T + 10.6, 0.14)
    mix.add(T + 11.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(T + 15.0, (1318.5, 1568.0, 2093.0), 0.1)
OPEN_U, CARD_U = 4.6, 6.4
@a
def A_final(mix, T):
    ST.bed(mix, T, T + 19, "happy", 0.34, 108); quack(mix, T + 0.6, 0.12)
    mix.riser(T + OPEN_U - 0.6, 0.6, 0.1); mix.pop(T + OPEN_U, 0.6); mix.chime(T + OPEN_U + 0.1, (1318.5, 1568.0, 2093.0, 2637.0), 0.12)
    mix.add(T + CARD_U + 0.4, B.word_yay(), 1.0, mouth="kid"); [mix.clap(T + CARD_U + 1.0 + 0.3 * k, 0.2) for k in range(6)]
    sniffs(mix, T + 11.8, 0.1, 2); quack(mix, T + 14.0, 0.12, 3); mix.add(T + 15.8, B.word_yay(), 1.0, mouth="kid")
@a
def A_dance(mix, T):
    ST.bed(mix, T, T + 14, "party", 0.38, 124)
    for k in range(14): thunk(mix, T + 0.5 + k, 0.12)
    mix.add(T + 11.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
@a
def A_party(mix, T): LK.party_audio(mix, T, L3, BPM3, TL.dur["party"])
@a
def A_outro(mix, T): LK.outro_audio(mix, T)

MOUTH = {}

# ---------------- scene helpers ----------------
def pn_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", NS)
    return sc.actor("penny", "penny", x, feet, s, **k)
def su_at(sc, x, feet, **kw):
    k = dict(z=4, arm=30, arm_l=-30, look=(-12, 4), mirror=False); k.update(kw); s = k.pop("s", US)
    return sc.actor("sunny", "sunny", x, feet, s, **k)
def cast(sc, papa=True, kid=True, frog=True, star=True, penny=True, sunny=False):
    t = sc.t; br = math.sin(t * 2.2)
    if papa: sc.actor("papa", "papa", PX, FL, PS, z=1, arm=30 + 8 * br, arm_l=-30, look=(10, 4), mirror=True)
    if kid: sc.actor("kid", "kid", BX, FL, KS, z=2, mirror=True, arm=40 + 10 * br, arm_l=-30, look=(12, 4))
    if frog: sc.actor("frog", "frog", FX, FL + 5 - abs(math.sin(t * 1.3)) ** 8 * 40, FS, z=3)
    if star: sc.actor("star", "star", 960 + 30 * math.sin(t * 0.9), 220 + 20 * math.sin(t * 1.7), 55, z=4, rot=0.2 * math.sin(t * 2))
    if penny: pn_at(sc, NX, FL, z=3, arm=30 + 8 * br)
    if sunny: su_at(sc, 1560, FL, z=3, arm=30 + 8 * br)
V = {}
def v(f): V[f.__name__[2:]] = f; return f
def setup(sc):
    sc.stamps = 0; sc.taped = 0.0; sc.mail = 0; sc.news = False; sc.binfront = False; sc.binwob = 0.0
def background(sc):
    if sc.bg == "strip": return strip_bg(sc.scroll)
    img = ROOM.copy(); d = ImageDraw.Draw(img); mail_bin(d, False)
    if not sc.binfront: mail_bin(d, True)
    return img
def post_actor(img, d, a, t, sc):
    if a["kind"] != "papa" or abs(a.get("tilt", 0.0)) > 60: return img
    if sc.stamps > 0: stamps_on(d, a, sc.stamps)
    if sc.taped > 0: tape_strips(d, a, sc.taped)
    if sc.mail > 0: letters_on(d, a, t, sc.mail)
    if sc.news: news_on(d, a, t)
    return img
def post_fx(img, sc):
    if sc.bg != "strip" and sc.binfront:
        d = ImageDraw.Draw(img); mail_bin(d, True, sc.binwob)
    return img
def bubble_adjust(who, a, hx, hy, sc):
    if who == "papa" and (sc.mail > 0 or sc.news): hy -= 120
    return hx, max(150, hy)

# ---------------- beats ----------------
@v
def V_open(sc):
    u, t = sc.u, sc.t; cast(sc, penny=False); Kd = sc.A["kid"]; P = sc.A["papa"]
    gx_ = 1250
    sc.over.append(lambda img, d: gift_box(d, gx_, FL + 10, 0.8, KRAFT, True))
    if u < 3.4: Kd.update(arm=170, arm_l=-60, laugh=u > 0.8, feet=hop(u, 6, 30), look=(30, -30))
    if 0.8 < u < 3.4: sc.word("HAPPY BIRTHDAY, SUNNY!", 960, 250, 80, SUC, u - 0.8)
    if 3.8 < u < 6.4: P.update(arm=150, arm_l=-40, laugh=True)
    if u > 7.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 30)); P.update(arm=150, arm_l=-150, laugh=True)
    sc.ui.append(lambda img, d: B.rainbow_text(d, W / 2, 620, "Mail Day!", 120, pop(u - 0.2, 0.4) * (1 - clamp((u - 2.2) / 0.4))) if u < 2.6 else None)

@v
def V_sub(sc): cast(sc); sc.ui.append(lambda img, d: S.sub_moment(img, sc.u))

def plan_icon(d, k, cx, cy):
    if k == 0: envelope(d, cx, cy + 10, 0.7, 0.0, (255, 255, 255), False); d.line([(cx - 30, cy + 20), (cx + 20, cy + 20)], fill=BLUE, width=4)
    elif k == 1: stamp_tool(d, cx, cy + 50, 0.42)
    elif k == 2: gift_box(d, cx, cy + 50, 0.3, KRAFT, True)
    elif k == 3: mailbox(d, cx, cy + 60, 0.3)
    else: gift_box(d, cx - 20, cy + 50, 0.26, KRAFT, True); heart(d, cx + 40, cy - 30, 18)
@v
def V_plan(sc):
    u, t = sc.u, sc.t; cast(sc, penny=False)
    step = -1 if u < 1.6 else (0 if u < 4.4 else (1 if u < 6.0 else (2 if u < 8.4 else (3 if u < 10.0 else 4))))
    sc.ui.append(lambda img, d: LK.plan_card(d, 1240, 330, 1000, 330, step, u, ["WRITE", "STAMP", "PACK", "SEND", "A GIFT FOR SUNNY!"], plan_icon))
    for nm in ("kid", "papa"): sc.A[nm].update(look=(20, -40))
    sc.A["papa"].update(x=560, arm=150, arm_l=-40); sc.A["kid"].update(x=260); sc.A["frog"].update(x=420)
    if u > 10.0: sc.ui.append(lambda img, d: B.big_text(d, (1240, 600), "= A GIFT FOR SUNNY!", 76, ORANGE, pop(u - 10.0, 0.3))); cheer(sc, "kid", u)

@v
def V_meet(sc):
    u, t = sc.u, sc.t; cast(sc, penny=False); P = sc.A["papa"]; Kd = sc.A["kid"]
    Kd.update(x=420, look=(40, 0)); P.update(x=760, look=(40, 0)); sc.A["frog"].update(x=560)
    gx_ = 1150; sc.over.append(lambda img, d: gift_box(d, gx_, FL + 10, 0.8, KRAFT, True))
    sx = 2150 - (2150 - 1500) * ease(clamp(u / 1.2))
    pn_at(sc, sx, FL - (abs(math.sin(u * 8)) * 30 if u < 1.2 else 0), z=5, run=1.0 if u < 1.2 else 0.0, sniff=1.0 if u < 3.0 else 0.0,
          arm=170 if 1.6 < u < 4 else 95, arm_l=-170 if 1.6 < u < 4 else -40, laugh=3.0 < u)
    C = sc.A["penny"]
    if u < 3.0:
        nx_, ny_ = S.penny_nose(sx, FL, NS)
        sc.over.append(lambda img, d: LK.scent_trail(d, gx_ + 120, FL - 200, nx_ - 60, ny_, clamp(u / 1.6), t))
    if 1.4 < u < 3.4: sc.word("COOKIES!", 1150, 300, 120, PNC, u - 1.4); sc.over.append(lambda img, d: LK.found_burst(d, gx_, FL - 260, clamp((u - 1.4) / 0.8)))
    if 3.6 < u < 8.0: Kd.update(arm=170, arm_l=-170, laugh=True, feet=hop(u, 6, 26))
    if 9.0 < u < 11.6: C.update(sniff=0.9, laugh=False, mouth=0.7); sc.word("SUPER SNIFFER!", 1250, 280, 100, PNC, u - 9.0)
    if 12.0 < u < 14.4: P.update(arm=150, arm_l=-150, laugh=True, feet=hop(u, 5, 20))
    if u > 14.4: Kd.update(laugh=True, arm=150, arm_l=-150); sc.A["frog"].update(feet=FL + 5 - abs(math.sin(u * 5)) * 60); C.update(laugh=True, arm=170, arm_l=-170)

@v
def V_song1(sc):
    t = sc.t; cast(sc); b = 60 / BPM1; ph = (t - L1[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    L = K.line_at(L1, t); li = L["li"] if L is not None else -1
    for nm, x in (("kid", 560), ("papa", 960)):
        sc.A[nm].update(x=x + 30 * math.sin(ph * math.pi / 4), arm=130 + 30 * sw, arm_l=-130 + 30 * sw, feet=FL - abs(math.sin(ph * math.pi)) * 20, laugh=True)
    C = sc.A["penny"]; C.update(x=1260 + 40 * math.sin(ph * math.pi / 4), laugh=True, arm=140 + 20 * sw, arm_l=-140 - 20 * sw, feet=FL - abs(math.sin(ph * math.pi + 1)) * 30)
    sc.A["frog"].update(x=740, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 60)
    if L is not None: sc.karaoke = L
    if li in (4, 5): C.update(sniff=0.8, laugh=False, mouth=0.6)
    if li in (0, 1):
        def fly(img, d):
            for j in range(5):
                q = ((t * 0.4 + j / 5) % 1.0); envelope(d, -100 + 2100 * q, 380 - 120 * math.sin(math.pi * q) + 30 * math.sin(t * 3 + j), 0.8, 0.2 * math.sin(t * 2 + j))
        sc.over.append(fly)
    if li in (2, 3):
        px_ = sc.A["papa"]["x"]; up = (ph % 1) < 0.5
        sc.over.append(lambda img, d: stamp_tool(d, px_ + 170, 720 - (60 if up else 0), 0.7))
        if not up: sc.over.append(lambda img, d: star_print(d, px_ + 170, 735, 40, RC[int(ph) % 6]))

@v
def V_count(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["penny"]
    sc.A["kid"].update(look=(30, -10), x=300); sc.A["papa"].update(look=(30, -10), x=620); sc.A["frog"].update(x=440)
    C.update(x=1500, mirror=False, look=(-30, -10))
    sc.mid.append(lambda img, d: mailbox(d, MBX, FL, 1.0, 1.0 if u > 7.6 else 0.0))
    n = sum(1 for st in COUNT_C if u >= st + 0.3)
    for k, st in enumerate(COUNT_C):
        if st - 0.4 < u < st + 0.3:
            q = clamp((u - st + 0.4) / 0.7); ex, ey = arc((620 + 120, 760), (MBX, FL - 330), q, 260)
            sc.over.append(lambda img, d, ex=ex, ey=ey, q=q, k=k: envelope(d, ex, ey, 0.8, q * 3, [(255, 255, 255), (255, 240, 200), (220, 240, 255)][k % 3]))
        if st < u < st + 1.4: sc.word(str(k + 1), MBX, 420, 110, RC[k], u - st)
        if st - 0.4 < u < st + 0.2: sc.A["papa"].update(arm=150, arm_l=-30)
    sc.ui.append(LK.dots_ui(n, 5, draw=lambda d, x, cy: envelope(d, x, cy, 0.4)))
    if u > 8.6: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 470), "5 letters!", 100, BLUE, pop(u - 8.6, 0.3)))
    if u > 8.8:
        for nm in ("kid", "papa"): sc.A[nm].update(arm=160, arm_l=-160, laugh=True)
        C.update(laugh=True, arm=170, arm_l=-170)

# ---------------- TRY 1: the boingy rubber stamp -> STAMP PAPA ----------------
P1X = 1180; LET1 = (1560, CNT[1] - 26); PAD1 = (1780, CNT[1] - 26)
def stamp1(u):
    """(x, y, rot) of the stamp's rubber bottom."""
    lx, ly = LET1; px_, py_ = PAD1
    if u < INK1: return lx - 120, ly - 160, 0.0
    if u < HIT1:
        q = (u - INK1) / (HIT1 - INK1)
        if q < 0.5: x, y = arc((lx - 120, ly - 160), (px_, py_ - 4), q / 0.5, 100); return x, y, 0.0
        x, y = arc((px_, py_ - 4), (lx, ly), (q - 0.5) / 0.5, 100); return x, y, 0.0
    if u < BOING1:
        q = (u - HIT1) % 0.7; return lx, ly - 120 * math.sin(math.pi * q / 0.7), 0.0
    hy = B.head_y(PS, FL); sc_ = 1.0
    pts = [(lx, ly)] + [(P1X - dx, hy + dy) for (dx, dy, _, _) in STAMPS] + [(1500, 300)]
    ts = [BOING1] + STAMP_T + [LANDST1]
    for i in range(len(ts) - 1):
        if u < ts[i + 1]:
            q = (u - ts[i]) / (ts[i + 1] - ts[i]); x, y = arc(pts[i], pts[i + 1], q, 160); return x, y, 4 * q + i
    return None
@v
def V_try1(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=420); F.update(x=560); C.update(x=780, mirror=True)
    badge_ui(sc, 1, "THE STAMP!", RED, None if u < 19.0 else False)
    P.update(x=PX + (P1X - PX) * ease(clamp(u / 0.8)), mirror=True, run=0.4 if u < 0.8 else 0)
    lx, ly = LET1
    sc.over.append(lambda img, d: (envelope(d, lx, ly + 10, 1.2, 0.0, (255, 255, 255), False), ink_pad(d, PAD1[0], PAD1[1] + 26)))
    if u > HIT1: sc.over.append(lambda img, d: star_print(d, lx - 10, ly + 14, 36, RED))
    st = stamp1(u)
    if st is not None:
        sx, sy, rot = st; sc.over.append(lambda img, d: stamp_tool(d, sx, sy, 0.8, rot))
        if u < BOING1: P.update(arm=120, arm_l=-30, laugh=True)
    sc.stamps = sum(1 for x in STAMP_T if u > x)
    for j, x in enumerate(STAMP_T):
        if x < u < x + 0.5: sc.word("STAMP!", 960 + 200 * (j % 2), 300 - 40 * (j % 3), 100, STAMPS[j][3], u - x)
    if HIT1 < u < BOING1: sc.word("STAMP!", lx, 500, 100, RED, (u - HIT1) % 0.7)
    if BOING1 < u < LANDST1:
        P.update(arm=170, arm_l=-170, mouth=0.8, brows=1, blink=any(x < u < x + 0.2 for x in STAMP_T), feet=FL - 20 * abs(math.sin(u * 8)))
        if u < BOING1 + 0.8: sc.word("BOING!", 1150, 300, 130, GREEN, u - BOING1)
    if u > LANDST1:
        r = u - LANDST1
        sc.over.append(lambda img, d: stamp_tool(d, 1500, ly, 0.8, 0.0))
        P.update(laugh=r > 1.0, arm=95 if r < 1 else 150, arm_l=-95 if r < 1 else -150, look=(-20, 0))
        if 0.6 < r < 4.0 and not sc.hook: sc.word("STAMP PAPA!", 700, 300, 120, RED, r - 0.6)
        if r > 0.6: cheer(sc, "kid", u) if r < 5 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 1.0: C.update(laugh=True, arm=170, arm_l=-170)
    # Froggy hops onto the ink pad and stamps the letter with green footprints
    if FROG1 - 0.8 < u:
        q = u - (FROG1 - 0.8)
        if q < 0.8: fx, fy = arc((560, FL + 5), (PAD1[0], PAD1[1] + 4), q / 0.8, 300); F.update(x=fx, feet=fy, z=9, noshadow=True)
        elif q < 2.4:
            r2 = clamp((q - 0.8) / 1.6); fx = PAD1[0] + (lx - PAD1[0]) * r2
            F.update(x=fx, feet=ly + 4 - 60 * abs(math.sin(math.pi * r2 * 3)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        else: F.update(x=lx + 60, feet=ly + 4, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        nfp = int(clamp((q - 0.8) / 1.6) * 4)
        if nfp: sc.over.append(lambda img, d: [d.ellipse([PAD1[0] - 70 - 60 * j - 14, ly - 4, PAD1[0] - 70 - 60 * j + 14, ly + 12], fill=GREEN) for j in range(nfp)])
        if 1.0 < q < 3.0: sc.word("FROGGY STAMP!", 1300, 330, 90, GREEN, q - 1.0)

# ---------------- TRY 2: round and round with the tape -> TAPE PAPA ----------------
def papa2(u):
    if u < RUN2: return PX + (BOX2X - 300 - PX) * ease(clamp(u / 1.0)), 0, True
    if u < STUCK2:
        a_ = (u - RUN2) * 3.3; return BOX2X - 300 * math.cos(a_), math.sin(a_), math.sin(a_) > 0
    return BOX2X - 60, 0, True
@v
def V_try2(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=300); F.update(x=440); C.update(x=1650, mirror=False)
    badge_ui(sc, 2, "THE TAPE!", YEL, None if u < 19.0 else False)
    x, depth, mir = papa2(u)
    stuck = STUCK2 <= u < RIP2
    behind = RUN2 < u < STUCK2 and math.sin((u - RUN2) * 3.3) < 0
    P.update(x=x, mirror=mir, run=0.8 if RUN2 < u < STUCK2 else 0.0, z=0 if behind else 2, laugh=u < STUCK2)
    bx, bb = BOX2X, FL + 10
    tape_k = clamp((u - RUN2) / (STUCK2 - RUN2)) if u > RUN2 else 0.0
    def boxd(img, d):
        gift_box(d, bx + (P["x"] - (BOX2X - 60) if stuck else 0), P["feet"] + 10 if stuck else bb, 0.8, KRAFT, False, min(1.0, tape_k * 2))
        if RUN2 < u < STUCK2:
            for j in range(int(tape_k * 6)): d.line([(bx - 136, bb - 40 - 22 * j), (bx + 136, bb - 60 - 22 * j)], fill=TAPE, width=10)
    if behind or stuck or u < RUN2: sc.over.append(boxd)
    else: sc.under.append(boxd)
    if RUN2 < u < STUCK2:
        hx_, hy_ = P["x"], 780
        sc.over.append(lambda img, d: d.line([(bx, bb - 120), (hx_, hy_)], fill=TAPE, width=8))
        sc.word("ROUND AND ROUND!", 960, 300, 100, ORANGE, u - RUN2) if u < RUN2 + 2.0 else None
    if stuck:
        r = u - STUCK2
        sc.taped = clamp(r / 0.6)
        hopping = 0.8 < r < SNIFF2 - STUCK2
        P.update(x=BOX2X - 60 + (120 * math.sin(r * 1.2) if hopping else 0), feet=FL - (abs(math.sin(r * 6)) * 50 if hopping else 0),
                 arm=40, arm_l=-40, mouth=0.8 if r < 1.2 else None, laugh=r > 1.2, brows=1)
        if P.get("mouth") is None: P.pop("mouth", None)
        if r < 1.4: sc.word("STUCK!", 640, 300, 120, RED, r)
        if 2.8 < r < 6.0 and not sc.hook: sc.word("TAPE PAPA!", 700, 300, 120, GOLD, r - 2.8)
        if hopping: sc.word("HOP! HOP!", 1500, 420, 90, ORANGE, r % 2.0) if r > 1.4 and r < 2.8 else None
        if r > 2.0: cheer(sc, "kid", u) if r < 6 else Kd.update(laugh=True, arm=170, arm_l=-170)
    if SNIFF2 - 0.6 < u < RIP2:
        q = u - (SNIFF2 - 0.6); cx_ = 1650 - (1650 - 1420) * ease(clamp(q / 0.6))
        C.update(x=cx_, sniff=1.0, run=0.4 if q < 0.6 else 0.0)
        nx_, ny_ = S.penny_nose(cx_, FL, NS)
        sc.over.append(lambda img, d: LK.scent_trail(d, BOX2X + 160, 760, nx_ - 40, ny_, clamp(q / 1.0), t))
    if u >= RIP2:
        r = u - RIP2
        sc.taped = max(0.0, 1 - r / 0.4)
        P.update(x=BOX2X - 60 - 300 * ease(clamp(r / 1.2)), tilt=20 * math.sin(r * 14) * max(0.0, 1 - r / 1.4), arm=170, arm_l=-170, laugh=r > 1.4, mouth=0.9 if r < 1.4 else None)
        if P.get("mouth") is None: P.pop("mouth", None)
        C.update(x=1420, laugh=r > 0.6, arm=170, arm_l=-60)
        if r < 1.4: sc.word("RRRIP!", 1250, 280, 130, ORANGE, r); sc.over.append(lambda img, d: ST.whoosh_lines(d, BOX2X - 360, 600, -1, 3, 120))
        if r > 2.4: sc.over.append(lambda img, d: gift_box(d, BOX2X, FL + 10, 0.8, KRAFT, True, 1.0))
        if 2.4 < r < 4.4: sc.word("ALL TAPED!", 1150, 330, 100, GREEN, r - 2.4)

@v
def V_callresp(sc):
    u, t = sc.u, sc.t; cast(sc)
    def f(img, d):
        if 1.4 < u < 4.4: B.big_text(d, (W / 2, 160), "STAMP!", 170, RED, pop(u - 1.4, 0.3) * (1 + 0.06 * abs(math.sin(u * 6.3))))
        if 5.4 < u < 8.4: B.big_text(d, (W / 2, 160), "SEAL!", 170, BLUE, pop(u - 5.4, 0.3))
        if 9.4 < u < 13.4: B.rainbow_text(d, W / 2, 160, "SEND!", 180, pop(u - 9.4, 0.3))
    sc.ui.append(f)
    if u < 1.0: sc.ui.append(lambda img, d: S.banner(d, W, "SAY IT WITH US!", u + 0.6, PNC, y=300))
    for nm in ("kid", "papa", "penny"):
        a_ = sc.A[nm]
        if 1.4 < u < 4.4: a_.update(arm=95, arm_l=-95, feet=FL - 30 * abs(math.sin(u * 5)), mouth=0.8)
        if 5.4 < u < 8.4: op = (u * 1.25) % 1 < 0.5; a_.update(arm=95 if op else 40, arm_l=-95 if op else -40, laugh=True)
        if 9.4 < u < 13.4: a_.update(arm=170, arm_l=-170, feet=hop(u, 6, 40), laugh=True)
    if 9.4 < u < 13.4:
        def fl(img, d):
            for j in range(4): q = ((u - 9.4) * 0.6 + j / 4) % 1.0; envelope(d, 200 + 1600 * q, 600 - 300 * q, 0.8, -0.3)
        sc.over.append(fl)

@v
def V_froggy(sc):
    u, t = sc.u, sc.t; cast(sc); F = sc.A["frog"]; C = sc.A["penny"]
    sc.A["papa"].update(x=560, look=(40, -20)); C.update(x=760, look=(30, 10), mirror=True); sc.A["kid"].update(x=200, look=(40, -20))
    wig = 10.4 < u < 11.0; lift = clamp((u - 11.6) / 0.3) if u > 11.6 else 0.0; sh = 4.0 < u < 7.0
    def boxes(img, d):
        for i, x in enumerate(BOXF):
            xx = x + (90 * math.sin(u * 5 + i * 2.1) if sh else 0) + (10 * math.sin(t * 25) if (wig and i == 0) else 0)
            gift_box(d, xx, FL + 10, 0.7, [KRAFT, (250, 190, 200), (190, 220, 250)][i], True, 0.0, False, lift if i == 1 else 0.0)
    sc.over.append(boxes)
    if u < 1.2: F.update(x=FX)
    elif u < 2.0: fx, fy = arc((FX, FL + 5), (BOXF[1], FL - 100), (u - 1.2) / 0.8, 300); F.update(x=fx, feet=fy, z=6, noshadow=True)
    elif u < 11.6: F.update(nodraw=True)
    else:
        F.update(x=BOXF[1], feet=FL - 100 - 120 * math.sin(math.pi * clamp((u - 11.6) / 0.6)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
        sc.word("SURPRISE!", BOXF[1], 340, 110, GREEN, u - 11.6)
        if u < 12.8: sc.over.append(lambda img, d: K.confetti(d, BOXF[1], 600, u - 11.6, 26, seed=4))
    if sh: sc.word("SHUFFLE, SHUFFLE!", 1250, 330, 100, RED, u - 4.0)
    if 7.0 < u < 11.6:
        sc.ui.append(lambda img, d: B.big_text(d, (820, 140), "Which box is Froggy in?", 90, GREEN, pop(u - 7.0, 0.3)))
        for i, lab in enumerate("ABC"):
            if u > 7.6 + 0.3 * i: sc.word(lab, BOXF[i], 600, 90, [ORANGE, RED, BLUE][i], u - 7.6 - 0.3 * i)
    if 10.0 < u < 11.6: sc.A["kid"].update(arm=150, arm_l=-40, look=(40, -10))
    if wig: sc.word("WIGGLE?", BOXF[0], 560, 90, PINK, u - 10.4)
    if u > 13.6: C.update(sniff=0.8 if u < 15.0 else 0.0, laugh=u > 15.0)
    if u > 14.0: cheer(sc, "kid", u)

# ---------------- TRY 3: the package slot + chute -> MAIL PAPA (hook) ----------------
P3X = 800
@v
def V_try3(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=1150); F.update(x=1280); C.update(x=1480, mirror=False)
    badge_ui(sc, 3, "THE CHUTE!", BLUE, None if u < 20.0 else False); sc.binfront = True
    sx0, sy0, sx1, sy1 = SLOT; scx = (sx0 + sx1) / 2
    hy = B.head_y(PS, FL)
    if u < DIVE3:
        P.update(x=PX + (P3X - PX) * ease(clamp(u / 0.6)), mirror=False, arm=170 if u > LIFT3 else 30, arm_l=-170 if u > LIFT3 else -30, look=(-30, -30))
        if u < JAM3:
            q = clamp((u - LIFT3) / (JAM3 - LIFT3)); bx_, by_ = arc((P3X, FL + 10), (scx + 30, sy1 + 40), q, 200)
            sc.over.append(lambda img, d: gift_box(d, bx_, by_, 0.42, KRAFT, True))
        else:
            sc.over.append(lambda img, d: gift_box(d, scx + 60, sy1 + 30, 0.42, KRAFT, True))
            sc.word("STUCK!", 960, 300, 110, RED, u - JAM3) if u < PUSH3 + 0.4 else None
        if PUSH3 < u < DIVE3:
            P.update(x=P3X - 40 * abs(math.sin((u - PUSH3) * 6)), tilt=12, mouth=0.9, brows=1, arm=150, arm_l=-150)
            sc.word("PUSH! PUSH!", 1100, 300, 100, ORANGE, (u - PUSH3) % 1.0)
    elif u < BINL3:
        q = (u - DIVE3) / (BINL3 - DIVE3)
        if q < 0.2:
            x_, y_ = arc((P3X, FL), (scx, sy1 + 300), q / 0.2, 200); P.update(x=x_, feet=y_, tilt=-40, noshadow=True, arm=170, arm_l=-170, mouth=0.9)
        else:
            qq = (q - 0.2) / 0.8; (tx, ty), (bx_, by_) = CHUTE_TOP, CHUTE_BOT
            P.update(x=tx + (bx_ - tx) * qq ** 1.3, feet=ty + 260 + (by_ - ty) * qq ** 1.3, tilt=-35, noshadow=True, arm=170, arm_l=-170, mouth=0.9, z=6)
            sc.over.append(lambda img, d: ST.whoosh_lines(d, P["x"] + 240, P["feet"] - 300, 1, 3, 120))
            if not sc.hook: sc.word("WHEEE!", 900, 300, 120, GREEN, u - DIVE3)
    else:
        r = u - BINL3
        P.update(x=BINX, feet=FL, tilt=0, noshadow=True, z=0, mirror=True)
        sc.binwob = 10 * math.sin(r * 20) * max(0.0, 1 - r / 0.8)
        sc.mail = min(6, 1 + int(r / 0.25))
        if r < 1.6:
            def burst(img, d, r=r):
                rnd = random.Random(8)
                for j in range(14):
                    a_ = math.pi * (0.25 + 0.5 * rnd.random()) + math.pi; v = 600 + 400 * rnd.random()
                    ex = BINX + v * math.cos(a_) * r * 0.6; ey = BIN[1] - (v * -math.sin(a_) * r - 900 * r * r)
                    envelope(d, ex, ey, 0.7, r * 6 + j, [(255, 255, 255), (255, 240, 200), (220, 240, 255)][j % 3])
            sc.over.append(burst)
            sc.word("FLUMP!", 620, 380, 130, BLUE, r); sc.shake = 6 * max(0.0, 1 - r)
        P.update(blink=r < 0.5, mouth=0.8 if 0.5 < r < 2.2 else None, laugh=r > 2.2, arm=150 if r > 2.2 else 95, arm_l=-150 if r > 2.2 else -95)
        if P.get("mouth") is None: P.pop("mouth", None)
        if 1.0 < r < 4.6 and not sc.hook: sc.word("MAIL PAPA!", 960, 300, 120, BLUE, r - 1.0)
        if r > 1.4: cheer(sc, "kid", u) if r < 7 else Kd.update(laugh=True, arm=170, arm_l=-170)
        if r > 3.0: C.update(laugh=True, arm=150, arm_l=-60)
        if 11.0 - 0.7 < u:
            q = u - 10.3
            if q < 0.7: fx, fy = arc((1280, FL + 5), (BINX + 90, BIN[1] + 20), q / 0.7, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
            else:
                F.update(x=BINX + 90, feet=BIN[1] + 30 - 40 * abs(math.sin(q * 4)), z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
                fy_ = F["feet"]; sc.over.append(lambda img, d: envelope(d, BINX + 90, fy_ - 140, 0.7, 0.2))
        if 14.6 < u < 16.4:
            q = u - 14.6; cx_ = 1480 - 600 * ease(clamp(q / 0.8))
            C.update(x=cx_, sniff=1.0, run=0.4 if q < 0.8 else 0.0)
            nx_, ny_ = S.penny_nose(cx_, FL, NS)
            sc.over.append(lambda img, d: LK.scent_trail(d, BINX + 120, BIN[1] - 20, nx_ - 40, ny_, clamp(q / 1.0), t))
        if u >= 16.4:
            q = u - 16.4; C.update(x=880, laugh=True, arm=170, arm_l=-170)
            bx_, by_ = arc((BINX, BIN[1]), (650, FL + 10), clamp(q / 0.7), 300)
            sc.over.append(lambda img, d: gift_box(d, bx_, by_, 0.6, KRAFT, True))
            if q < 1.6: sc.word("FOUND IT!", 900, 300, 120, PNC, q); sc.over.append(lambda img, d: LK.found_burst(d, 650, FL - 200, clamp(q / 0.8)))
        if u > 18.4: P.update(laugh=True, arm=170, arm_l=-170)

@v
def V_bonk(sc):
    cast(sc); P = sc.A["papa"]
    sc.ui.append(lambda img, d: S.sub_bonk(img, sc.u - 0.1, P["x"] + 10, B.head_y(PS, FL) - 180))

# ---------------- TRY 4: bubble wrap -> rolls up into a ball -> POP-POP PAPA ----------------
WR4 = 900
def ball4(u):
    """(x, y, rot) of the bubble-wrap ball centre."""
    if u < BOUNCE4:
        q = ease(clamp((u - ROLL4) / (BOUNCE4 - ROLL4))); x = WR4 + 500 * q
        return x, FL - 260, (x - WR4) / 260
    x = WR4 + 500 - 120 * math.sin((u - BOUNCE4) * 1.6)
    return x, FL - 260 - 40 * abs(math.sin((u - BOUNCE4) * 6)), (x - WR4) / 260
@v
def V_try4(sc):
    u, t = sc.u, sc.t; cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]
    Kd.update(x=300); F.update(x=440); C.update(x=1720, mirror=False)
    badge_ui(sc, 4, "THE WRAP!", TEAL, None if u < 17.0 else False)
    popped = int(clamp((u - STEP4) / (SLIP4 - STEP4)) * 28)
    if u < ROLL4: sc.under.append(lambda img, d: wrap_sheet(d, WR4, FL, 380, popped))
    if u < SLIP4:
        P.update(x=PX + (WR4 - PX) * ease(clamp(u / 1.0)), laugh=True, arm=95 + 60 * math.sin(u * 8) * (u > STEP4), arm_l=-95, feet=FL - (abs(math.sin(u * 10)) * 30 if u > STEP4 else 0))
        if u > STEP4: sc.word("POP! POP! POP!", 960, 300, 100, TEAL, (u - STEP4) % 0.9)
    elif u < ROLL4:
        P.update(x=WR4, tilt=-50 * (u - SLIP4) / 0.4, arm=170, arm_l=-170, mouth=0.9)
    elif u < BURST4:
        bx_, by_, rot = ball4(u)
        P.update(x=bx_, feet=by_ + 230, tilt=math.degrees(rot) % 360 if u < BOUNCE4 else 10 * math.sin(u * 5), s=0.55, noshadow=True, arm=170, arm_l=-170, laugh=u > BOUNCE4, mouth=0.8 if u < BOUNCE4 else None, z=1)
        if P.get("mouth") is None: P.pop("mouth", None)
        if abs(P["tilt"]) > 60 and abs(P["tilt"]) < 300: P.update(tilt=0)
        sc.over.append(lambda img, d: wrap_ball(d, bx_, by_, 260, t, rot))
        if u < BOUNCE4: sc.word("ROLL!", 1300, 300, 110, TEAL, u - ROLL4); sc.over.append(lambda img, d: ST.whoosh_lines(d, bx_ - 300, by_, -1, 3, 120))
        if u > BOUNCE4:
            q = u - BOUNCE4; top = by_ - 260
            if q < 0.6: fx, fy = arc((440, FL + 5), (bx_ - 60, top + 10), q / 0.6, 300); F.update(x=fx, feet=fy, z=9, noshadow=True)
            else: F.update(x=bx_ - 60, feet=top + 10 - abs(math.sin(q * 6)) * 60, z=9, noshadow=True, laugh=True, arm=150, arm_l=-150)
            if q > 1.0:
                kx = 300 + (bx_ - 420 - 300) * ease(clamp((q - 1.0) / 0.8))
                Kd.update(x=kx, feet=FL - abs(math.sin(q * 6)) * 60, laugh=True, arm=170, arm_l=-170)
            sc.word("BOING! POP!", 700, 300, 100, GREEN, q % 1.0) if q > 0.6 else None
    else:
        r = u - BURST4; bx_, by_, rot = ball4(BURST4 - 0.01)
        P.update(x=bx_, feet=FL, tilt=0, arm=170, arm_l=-170, laugh=r > 0.8, blink=r < 0.4)
        sc.under.append(lambda img, d: wrap_sheet(d, bx_, FL, 300, 99))
        if r < 1.2:
            sc.word("POP-POP-POP!", 960, 260, 130, TEAL, r)
            sc.over.append(lambda img, d: [d.ellipse([bx_ + 300 * math.cos(j) * (0.5 + r) - 20, by_ + 300 * math.sin(j) * (0.5 + r) - 20, bx_ + 300 * math.cos(j) * (0.5 + r) + 20, by_ + 300 * math.sin(j) * (0.5 + r) + 20], outline=(150, 200, 235), width=5) for j in range(10)])
        if 1.4 < r < 5.0 and not sc.hook: sc.word("POP-POP PAPA!", 700, 320, 110, TEAL, r - 1.4)
        Kd.update(x=bx_ - 380, laugh=True, arm=170, arm_l=-170)
        F.update(x=bx_ + 320, feet=FL + 5 - abs(math.sin(r * 5)) * 60, laugh=True)
        C.update(laugh=r > 1.0, arm=170, arm_l=-170)

@v
def V_sad(sc):
    u, t = sc.u, sc.t; cast(sc)
    sc.A["papa"].update(brows=2, look=(0, 20), arm=10, arm_l=-10, x=1000, feet=FL)
    sc.A["penny"].update(x=1300, look=(-10, 20), brows=2, mirror=False)
    sc.A["kid"].update(brows=2, look=(20, 10), x=680, arm=120, arm_l=-30); sc.A["frog"].update(x=800)

@v
def V_lesson(sc):
    u, t = sc.u, sc.t; cast(sc); C = sc.A["penny"]; P = sc.A["papa"]; Kd = sc.A["kid"]
    C.update(x=1300, arm=150, arm_l=-40, look=(-10, 10)); P.update(look=(30, 10), x=1000); Kd.update(x=650); sc.A["frog"].update(x=780)
    sc.ui.append(LK.steps_ui(u, STEPS))
    ix = 1100
    if 1.0 < u < 3.6: sc.word("WRITE!", ix, 330, 90, BLUE, u - 1.0); sc.over.append(lambda img, d: envelope(d, ix, 470, 1.2, 0.0, (255, 255, 255), False))
    elif 3.6 <= u < 5.4: sc.word("STAMP!", ix, 330, 90, RED, u - 3.6); sc.over.append(lambda img, d: envelope(d, ix, 470, 1.2))
    elif 5.4 <= u < 7.4: sc.word("SEAL!", ix, 330, 90, GREEN, u - 5.4); sc.over.append(lambda img, d: gift_box(d, ix, 560, 0.5, KRAFT, True, 1.0))
    elif 7.4 <= u < 10.6: C.update(laugh=True, arm=170, arm_l=-170); sc.word("MAIL IT!", ix, 330, 90, ORANGE, u - 7.4)
    if u > 11.0:
        cheer(sc, "kid", u) if u < 14.0 else Kd.update(arm=170, arm_l=-170, laugh=True)
        P.update(arm=150, arm_l=-150, laugh=u > 14.8)
    if u > 18.2: C.update(laugh=True, feet=FL - 40 * abs(math.sin(u * 5)))

@v
def V_song2(sc):
    t = sc.t; u = sc.u; cast(sc); b = 60 / BPM2; ph = (t - L2[0]["t0"]) / b
    L = K.line_at(L2, t); n = sum(1 for x in CL_T if t >= x)
    def row(img, d):
        d.rounded_rectangle([440, 40, 1560, 200], radius=40, fill=(255, 255, 255), outline=OUTL, width=6)
        for k in range(10):
            x, y = ROW10[k]
            if k < n: q = pop(t - CL_T[k], 0.3); envelope(d, x, y, 0.65 * (0.6 + 0.4 * q), 0.0, [(255, 255, 255), (255, 240, 200), (220, 240, 255)][k % 3])
            else: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(215, 225, 240))
    sc.ui.append(row)
    jump = any(ht < t < ht + 0.45 for ht in CL_T)
    for nm, x in (("kid", 600), ("papa", 960)): sc.A[nm].update(x=x, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi)) * (50 if jump else 16))
    sc.A["penny"].update(x=1260, laugh=True, arm=95 + 40 * math.sin(ph * math.pi / 2), arm_l=-95, feet=FL - abs(math.sin(ph * math.pi + 1)) * (50 if jump else 20))
    sc.A["frog"].update(x=760, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 80)
    for k, ht in enumerate(CL_T):
        if ht < t < ht + 0.9: sc.word(str(k + 1), ROW10[k][0], 280, 90, RC[k % 6], t - ht)
    if L is not None: sc.karaoke = L

# ---------------- TWIST: Froggy rides the gift on the mail cart out the door ----------------
CX0 = 1150
def cart_x(u):
    if u < ROLLC_U: return CX0
    return CX0 + 60 * (u - ROLLC_U) + 40 * (u - ROLLC_U) ** 2
@v
def V_twist(sc):
    u, t = sc.u, sc.t; cxx = cart_x(u)
    cast(sc); P = sc.A["papa"]; Kd = sc.A["kid"]; F = sc.A["frog"]; C = sc.A["penny"]
    P.update(x=820); Kd.update(x=520); C.update(x=1560, mirror=False); F.update(x=660)
    def cart(img, d):
        mail_cart(d, cxx, FL + 20, 1.0, t, u > ROLLC_U); gift_box(d, cxx - 40, FL - 130, 0.55, KRAFT, True)
    if cxx < W + 400: sc.over.append(cart)
    top = FL - 130 - 0.55 * 220
    if u < HOPIN_U: cheer(sc, "kid", u)
    elif u < HOPIN_U + 0.8: fx, fy = arc((660, FL + 5), (CX0 - 40, top), (u - HOPIN_U) / 0.8, 320); F.update(x=fx, feet=fy, z=9, noshadow=True)
    elif cxx < W + 300: F.update(x=cxx - 40, feet=top + 3 * math.sin(t * 18), z=9, noshadow=True, arm=150, arm_l=-150, laugh=True, s=0.42)
    else: F.update(nodraw=True)
    if ROLLC_U < u < AWAY_U: sc.word("ROLL, ROLL!", 1200, 330, 110, BLUE, u - ROLLC_U)
    if u > ROLLC_U: P.update(arm=170, arm_l=-60, look=(40, 0), brows=1); Kd.update(arm=150, arm_l=-40, brows=1, look=(40, 0), laugh=False)
    if 11.6 < u < 14.0: C.update(laugh=True, sniff=0.6)
    if u > 14.0:
        P.update(x=820 + 1400 * ease(clamp((u - 15.0) / 2.0)), run=1.0, tilt=8)
        Kd.update(x=500 + 1700 * ease(clamp((u - 15.2) / 2.0)), run=1.0, tilt=8)
        sc.A["star"].update(x=960 + 1000 * ease(clamp((u - 15.4) / 2.0)))
        C.update(x=1560 + 700 * ease(clamp((u - 14.6) / 1.4)), run=1.0, mirror=True)

# ---------------- chase down the town street ----------------
def gx(ev): return SPEED * (ev + PAPA_LAG) + PXC
def chase_hx(u):
    x = HX + 40 * math.sin(u * 0.7)
    if u > 45.0: x += 900 * ease(clamp((u - 45.0) / 2.0))
    return x
def cart_ahead(sc, x, u, t):
    sc.over.append(lambda img, d: (mail_cart(d, x, FL + 20, 1.0, t, True), gift_box(d, x - 40, FL - 130, 0.55, KRAFT, True)))
    sc.actor("frog", "frog", x - 40, FL - 130 - 121 + 3 * math.sin(t * 18), 0.42, z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
def mailbox_obs(d, x): mailbox(d, x, FL, 0.8)
def awning(d, x):
    d.rectangle([x + 260, 200, x + 300, FL - 70], fill=(120, 120, 130), outline=OUTL, width=4)
    for q in range(7):
        c = RED if q % 2 == 0 else (255, 255, 255)
        d.polygon([(x - 340 + 90 * q, FL - 600), (x - 250 + 90 * q, FL - 600), (x - 250 + 90 * q, FL - 470), (x - 340 + 90 * q, FL - 470)], fill=c, outline=OUTL)
    for q in range(7): d.chord([x - 340 + 90 * q, FL - 500, x - 250 + 90 * q, FL - 440], 0, 180, fill=RED if q % 2 == 0 else (255, 255, 255), outline=OUTL)
def skateboard(d, x):
    d.rounded_rectangle([x - 160, FL - 40, x + 160, FL - 14], radius=12, fill=ORANGE, outline=OUTL, width=5)
    for wx in (-100, 100): d.ellipse([x + wx - 20, FL - 20, x + wx + 20, FL + 20], fill=(80, 80, 90), outline=OUTL, width=3)
def news_stack(d, x):
    for j in range(6):
        d.rectangle([x - 150 + 6 * (j % 2), FL - 40 - 40 * j, x + 150 + 6 * (j % 2), FL - 40 * j], fill=(245, 245, 240), outline=OUTL, width=4)
        d.line([(x - 120, FL - 20 - 40 * j), (x + 60, FL - 20 - 40 * j)], fill=(150, 150, 150), width=6)
    d.rectangle([x - 150, FL - 300, x + 150, FL - 236], fill=(70, 70, 80), outline=OUTL, width=4)
    B.big_text(d, (x, FL - 268), "NEWS", 44, (255, 255, 255), 1.0)
@v
def V_chase(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = u * SPEED
    cart_ahead(sc, chase_hx(u), u, t)
    P = LK.runner(sc, "papa", PXC, FL, PS, u); Kd = LK.runner(sc, "kid", KXC, FL, KS, u, 1.0)
    def at(ev): return gx(ev) - sc.scroll
    evs = [("hop", EV[0][1], mailbox_obs, "back", "HOP!", PURP), ("duck", EV[1][1], awning, "over", "DUCK!", RED),
           ("slide", EV[2][1], skateboard, "under", "SLIDE!", ORANGE), ("bump", EV[3][1], news_stack, "mid", "FLUMP!", BLUE)]
    if LK.chase_events(sc, P, Kd, u, PAPA_LAG, PXC, FL, evs, at): sc.news = True
    su = EV[3][1] + PAPA_LAG
    if su < u < su + 1.6: sc.word("NEWS PAPA!", 1450, 430, 110, BLUE, u - su - 0.3)
    pn_at(sc, PXC + 330 + 20 * math.sin(u * 2), FL - abs(math.sin(u * 5 + 2)) * 18, z=3, mirror=True, run=1.0, arm=95, arm_l=-95, tilt=8,
          sniff=0.9 if 39.6 < u < 42.0 else 0.0)
    sc.actor("star", "star", 620 + 30 * math.sin(u * 2), 170 + 20 * math.sin(u * 3), 50, z=4, rot=u * 2)
    sc.over.append(lambda img, d: ST.whoosh_lines(d, 200, 620, 1, 3, 120))
    if u < 2.3: sc.ui.append(lambda img, d: S.banner(d, W, "FOLLOW THAT CART!", u + 0.3, BLUE, y=300))

def quiz_icon(d, i, cx, cy, s):
    if i == 0:
        d.rectangle([cx - 50 * s, cy - 60 * s, cx + 50 * s, cy + 60 * s], fill=(255, 255, 255), outline=OUTL, width=4)
        d.rectangle([cx - 36 * s, cy - 46 * s, cx + 36 * s, cy + 46 * s], fill=RED); heart(d, cx, cy, 24 * s, (255, 255, 255))
    elif i == 1: TY.sock(d, cx, cy + 10 * s, 1.2 * s, PINK, 0.3)
    else:
        d.arc([cx - 70 * s, cy - 70 * s, cx + 70 * s, cy + 50 * s], 20, 160, fill=OUTL, width=int(40 * s))
        d.arc([cx - 70 * s, cy - 70 * s, cx + 70 * s, cy + 50 * s], 20, 160, fill=YEL, width=int(30 * s))
@v
def V_quiz(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = (TL.dur["chase"] + u) * SPEED
    cart_ahead(sc, min(chase_hx(min(u + 2.0, 44.0)), HX + 300), u, t)
    LK.runner(sc, "papa", PXC, FL, PS, u); LK.runner(sc, "kid", KXC, FL, KS, u, 1.0); sc.news = True
    pn_at(sc, PXC + 330, FL, z=3, mirror=True, run=1.0)
    sc.veil = 0.55; sc.bubbles = False
    def q(img, d):
        B.big_text(d, (W / 2, 120), "What goes on a letter?", 90, BLUE, pop(u - 0.2, 0.3))
        ST.quiz_cards(img, d, W, 470, [("A", "A stamp"), ("B", "A sock"), ("C", "A banana")], u - 1.0, 0 if u > 11.0 else None, quiz_icon, cw=420)
    sc.ui.append(q)
    if u > 8.0: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 900), str(3 - min(2, int(u - 8.0))) if u < 11.0 else "A STAMP! Stamp, stamp!", 100, GREEN, pop((u - 8.0) % 1, 0.25)))

@v
def V_land(sc):
    u, t = sc.u, sc.t; sc.bg = "strip"; sc.scroll = 2 * W + 300.0
    cxx = -300 + (1250 + 300) * ease(clamp(u / STOP_U))
    lid = 0.0 if u < FOUND_U else 1.0
    sc.over.append(lambda img, d: (mail_cart(d, cxx, FL + 20, 1.0, t, u < STOP_U), gift_box(d, cxx - 40, FL - 130, 0.55, KRAFT, u < FOUND_U, 0.0, u > FOUND_U, lid)))
    top = FL - 130 - 121
    if u < STOP_U: sc.actor("frog", "frog", cxx - 40, top + 3 * math.sin(t * 18), 0.42, z=9, noshadow=True, arm=150, arm_l=-150, laugh=True)
    elif u < FOUND_U: pass
    elif u < HOPF_U:
        q = u - FOUND_U; sc.actor("frog", "frog", cxx - 40, top - 160 * math.sin(math.pi * clamp(q / 0.6)) - 20, 0.45, z=9, noshadow=True, laugh=True, arm=170, arm_l=-170)
        if q < 1.4: sc.word("SURPRISE!", 1250, 300, 110, GREEN, q)
    else:
        q = u - HOPF_U; hy = B.head_y(PS, FL); fx, fy = arc((cxx - 40, top - 20), (460, hy - 240), clamp(q / 0.7), 320)
        sc.actor("frog", "frog", fx, fy if q < 0.7 else hy - 240 - 20 * abs(math.sin(q * 5)) * max(0, 1 - q / 3), 0.5, z=8, noshadow=True, laugh=True)
    pcx = 820
    pn_at(sc, pcx, FL, z=5, mirror=True, sniff=1.0 if SNIFFL_U < u < FOUND_U else 0.0, laugh=u > FOUND_U + 0.4, arm=170 if u > FOUND_U else 95, arm_l=-170 if u > FOUND_U else -60)
    if SNIFFL_U < u < FOUND_U:
        nx_, ny_ = S.penny_nose(pcx, FL, NS, True)
        sc.over.append(lambda img, d: LK.scent_trail(d, cxx - 160, FL - 200, nx_ + 40, ny_, clamp((u - SNIFFL_U) / 1.0), t))
        sc.word("SNIFF! SNIFF!", 1150, 300, 100, PNC, u - SNIFFL_U)
    if FOUND_U < u < FOUND_U + 1.4: sc.over.append(lambda img, d: LK.found_burst(d, cxx - 40, FL - 300, clamp((u - FOUND_U) / 0.8)))
    if u > SUN_U:
        q = u - SUN_U; sx = 2100 - (2100 - 1700) * ease(clamp(q / 1.4))
        su_at(sc, sx, FL - abs(math.sin(q * 8)) * 20 * (q < 1.4), z=5, run=0.8 if q < 1.4 else 0.0, laugh=q > 1.4, arm=150 if q > 1.4 else 40, arm_l=-150 if q > 1.4 else -30)
        if 0.4 < q < 2.4: sc.word("QUACK!", 1700, 360, 110, SUC, q - 0.4)
    sc.actor("papa", "papa", 460, hop(u, 6, 30) if 10.6 < u < 13 else FL, PS, z=4, mirror=True, arm=170 if u > HOPF_U else 30, arm_l=-170 if u > HOPF_U else -30, laugh=u > 10.4, look=(30, -20), brows=1 if u < FOUND_U else 0)
    sc.actor("kid", "kid", 150, hop(u, 7, 40) if 10.6 < u < 14 else FL, KS, z=5, mirror=True, arm=150 if u > HOPF_U + 0.5 else 40, arm_l=-150 if u > HOPF_U + 0.5 else -30, laugh=u > 10.4, look=(30, -20))
    sc.news = u < 11.0
    sc.actor("star", "star", 900 + 40 * math.sin(t), 240 + 20 * math.sin(t * 1.7), 55, z=5, rot=0.2 * math.sin(t * 2))
    if 10.6 < u < 13.0: sc.word("HAPPY BIRTHDAY!", 1100, 220, 100, SUC, u - 10.6)
    if u > 14.0: sc.over.append(lambda img, d: [heart(d, 800 + 90 * k, 520 - 30 * ((u * 1.5 + k) % 2), 26 + 4 * math.sin(u * 5 + k)) for k in range(3)])

# ---------------- FINAL: Sunny opens her gift at the post office ----------------
def bday_card(d, x, y, q):
    w, h = 340 * q, 220 * q
    if q < 0.05: return
    d.rounded_rectangle([x - w, y - h, x + w, y + h], radius=int(24 * q), fill=(255, 250, 230), outline=OUTL, width=6)
    B.big_text(d, (x, y - 60 * q), "HAPPY BIRTHDAY,", int(52 * q), RED, 1.0)
    B.big_text(d, (x, y + 20 * q), "SUNNY!", int(80 * q), SUC, 1.0)
    for k in range(3): heart(d, x - 120 * q + 120 * k * q, y + 120 * q, 22 * q, [PINK, RED, PURP][k])
@v
def V_final(sc):
    u, t = sc.u, sc.t; cast(sc, sunny=True); P = sc.A["papa"]; Kd = sc.A["kid"]; C = sc.A["penny"]; F = sc.A["frog"]; E = sc.A["sunny"]
    Kd.update(x=460); P.update(x=780); F.update(x=600); C.update(x=1560, mirror=False); E.update(x=1300, look=(-20, 10))
    gx_ = 1060
    sc.over.append(lambda img, d: gift_box(d, gx_, FL + 10, 0.6, KRAFT, u < OPEN_U, 1.0, u > OPEN_U, clamp((u - OPEN_U) / 0.5) if u > OPEN_U else 0.0))
    if u < OPEN_U: E.update(arm=150, arm_l=-150, laugh=u > 0.6, feet=hop(u, 5, 20) if u < 2.0 else FL)
    if 4.0 < u < OPEN_U: sc.word("OPEN IT!", 1060, 340, 100, ORANGE, u - 4.0)
    if u > OPEN_U:
        r = u - OPEN_U
        if r < 2.0: sc.over.append(lambda img, d: K.confetti(d, gx_, 500, r, 30, seed=11))
        if CARD_U < u < 15.2: sc.ui.append(lambda img, d: bday_card(d, 960, 210, 0.65 * pop(u - CARD_U, 0.4) * (1 - clamp((u - 14.8) / 0.4))))
        E.update(laugh=True, arm=170, arm_l=-170, feet=hop(u, 6, 30) if r < 4 else FL)
        if r > 1.0: cheer(sc, "kid", u); P.update(arm=150, arm_l=-150, laugh=True)
    if 11.6 < u < 13.4: C.update(sniff=0.9, laugh=False, mouth=0.6)
    if u > 13.4: C.update(laugh=True, arm=170, arm_l=-170)
    if u > 15.4: sc.word("PARTY TIME!", 960, 260, 120, SUC, u - 15.4)

@v
def V_dance(sc):
    u, t = sc.u, sc.t; cast(sc, sunny=True)
    for i, (nm, x) in enumerate((("kid", 460), ("papa", 800), ("penny", 1150), ("sunny", 1450))):
        st = int(u * 2 + i) % 4
        sc.A[nm].update(x=x, arm=[170, 95, 30, 95][st], arm_l=[-30, -95, -170, -95][st], laugh=True, tilt=[-12, 0, 12, 0][st])
        sc.A[nm].update(feet=FL - (40 if st % 2 else 0))
        if st % 2 == 0: sc.over.append(lambda img, d, x=x, k=(i + int(u * 2)) % 6: star_print(d, x + 60, FL + 20, 34, RC[k]))
    sc.A["frog"].update(x=620, feet=FL + 5 - abs(math.sin(u * 5)) * 120)
    sc.A["star"].update(x=960, feet=600)
    if u < 1.6: sc.ui.append(lambda img, d: S.banner(d, W, "STAMP STOMP DANCE!", u + 0.4, RED, y=300))
    for j, st in enumerate((3.0, 6.0, 11.0)):
        if st < u < st + 1.4: sc.word(["STOMP!", "STAMP!", "QUACK!"][j], 960, 200, 120, [ORANGE, RED, SUC][j], u - st)

@v
def V_party(sc):
    t, u = sc.t, sc.u; cast(sc, sunny=True)
    L = K.line_at(L3, t); b = 60 / BPM3; ph = (t - L3[0]["t0"]) / b; sw = math.sin(ph * math.pi / 2)
    for nm, x in (("kid", 460), ("papa", 800)):
        sc.A[nm].update(x=x + 50 * math.sin(ph * math.pi / 4), arm=150 + 25 * sw, arm_l=-150 + 25 * sw, feet=FL - abs(math.sin(ph * math.pi + (nm == "papa"))) * 30, laugh=True, tilt=8 * sw)
    sc.A["penny"].update(x=1150 + 40 * math.sin(ph * math.pi / 8), feet=FL - abs(math.sin(ph * math.pi / 2)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True)
    sc.A["sunny"].update(x=1450, feet=FL - abs(math.sin(ph * math.pi / 2 + 1)) * 30, arm=150 + 25 * sw, arm_l=-150, laugh=True)
    sc.A["frog"].update(x=620, feet=FL + 5 - abs(math.sin(ph * math.pi)) * 140, rot=20 * math.sin(ph * math.pi))
    sc.A["star"].update(rot=ph, x=W / 2 + 300 * math.sin(t * 0.8), feet=600)
    sc.over.append(lambda img, d: K.confetti(d, W / 2, 200, (t * 0.5) % 2.5, 40, seed=int(t / 5)))
    if L is not None: sc.karaoke = L
    if u < 2.4: sc.ui.append(lambda img, d: S.banner(d, W, "BIRTHDAY MAIL PARTY!", u + 0.4, SUC, y=300))

@v
def V_outro(sc):
    u, t = sc.u, sc.t; cast(sc, sunny=True)
    sc.A["papa"].update(x=800); sc.A["kid"].update(x=460); sc.A["frog"].update(x=620)
    for nm in ("papa", "kid"): sc.A[nm].update(arm=150 + 25 * math.sin(t * 6), laugh=True)
    sc.A["penny"].update(x=1150, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["sunny"].update(x=1450, arm=150 + 25 * math.sin(t * 6), arm_l=-150, laugh=True)
    sc.A["frog"].update(feet=FL + 5 - abs(math.sin(t * 5)) * 80)
    sc.A["star"].update(x=960, feet=600)
    sc.bubbles = False
    sc.ui.append(lambda img, d: ST.outro_ui(img, d, W, H, u))
    if 9.0 < u < 15: sc.ui.append(lambda img, d: B.big_text(d, (W / 2, 960), "Stamp, seal, send... see you soon!", 64, PNC, pop(u - 9.0, 0.3)))

def frame(t): return LK.frame(sys.modules[__name__], t)

# ---------------- covers ----------------
_stick = TY._stick
def _po_bg(cx, cy, blur=3):
    img = ROOM.copy(); d = ImageDraw.Draw(img); mail_bin(d, False); mail_bin(d, True)
    img = img.filter(ImageFilter.GaussianBlur(blur))
    rays = B.rays(W, H, (255, 250, 225), (255, 220, 140), 24, cx, cy).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 900, cy - 700, cx + 900, cy + 700], fill=130)
    img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(170)))
    return img
def thumb_a(path):
    """MAIL PAPA?! - Papa pops out of a big mail bin, letters exploding all around him."""
    img = _po_bg(1000, 480); d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for j in range(16):
        a_ = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(330, 560)
        envelope(d, 1000 + r * math.cos(a_), 520 + r * 0.7 * math.sin(a_), 1.0, rnd.uniform(-1, 1), [(255, 255, 255), (255, 240, 200), (220, 240, 255)][j % 3])
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=0.9, arm=170, arm_l=-170, brows=1), 1000, 1250, 12); d = ImageDraw.Draw(img)
    letters_on(d, dict(x=1000, s=0.8, feet=1250), 0.3, 6)
    d.rounded_rectangle([700, 900, 1300, 1150], radius=24, fill=(120, 140, 175), outline=OUTL, width=8)
    d.rectangle([700, 900, 1300, 940], fill=(95, 115, 150), outline=OUTL, width=5)
    B.big_text(d, (1000, 1010), "MAIL", 90, (255, 255, 255), 1.0)
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, mouth=0.9, arm=170, arm_l=-60), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["MAIL", "PAPA?!"], 360, 30, [180, 180], [BLUE, ORANGE])
    B.bubble(d, 1650, 90, "FLUMP!", BLUE, 1.0)
    return S.thumb_save(img, path)
def thumb_b(path):
    """STAMP PAPA?! - Papa's face covered in colourful stamps, the big stamp boinging at him."""
    img = _po_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.85, mirror=True, mouth=0.9, arm=170, arm_l=-170, brows=1), 1000, 1220, 12); d = ImageDraw.Draw(img)
    stamps_on(d, dict(x=1000, s=0.85, feet=1220, mirror=True), 6)
    stamp_tool(d, 1420, 380, 1.2, -0.5)
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["STAMP", "PAPA?!"], 360, 30, [170, 180], [RED, BLUE])
    B.bubble(d, 1640, 90, "BOING!", GREEN, 1.0)
    return S.thumb_save(img, path)
def thumb_c(path):
    """TAPE PAPA?! - Papa taped to the gift box."""
    img = _po_bg(1000, 420); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("papa", 0.8, mirror=True, mouth=0.9, arm=40, arm_l=-40, brows=1), 1000, 1150, 12, rot=-6); d = ImageDraw.Draw(img)
    gift_box(d, 1010, 1110, 0.9, KRAFT, True, 1.0)
    tape_strips(d, dict(x=1000, s=0.8, feet=1150), 1.0)
    S.penny_sticker(img, 0.5, 1740, 1070, 12, t=0.3, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    _stick(img, B.char_layer("kid", 0.62, mirror=True, laugh=True, arm=170, arm_l=-170), 240, 1110, 12, rot=6); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["TAPE", "PAPA?!"], 360, 30, [180, 180], [GOLD, BLUE])
    B.bubble(d, 1640, 90, "STUCK!", RED, 1.0)
    return S.thumb_save(img, path)
def thumbnail(path): return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "papas_post_office_mix_up", (W, H))
