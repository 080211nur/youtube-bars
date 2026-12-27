"""Template: a complete vertical Short with Barsy & Papa (≈10 s).
Copy this file, change the SCENES / timeline, run:
    python example_short.py OUT_DIR preview   # contact sheet only (fast) -> look at it!
    python example_short.py OUT_DIR full      # final mp4
"""
import math, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import barsy_lib as B

W, H = 1080, 1920
HOOK, MAIN, END = 2.0, 5.0, 3.0
TOTAL = HOOK + MAIN + END
BEAT = 0.5
BG = B.rays(W, H, (255, 214, 90), (255, 230, 140), cy=950)
WAV = None; MOUTH = {}

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for b in range(int(TOTAL / BEAT)):                      # bouncy backing
        st = b * BEAT
        (mix.kick if b % 2 == 0 else mix.snare)(st, 0.5 if b % 2 == 0 else 0.2)
        mix.hat(st + BEAT / 2)
        mix.tone(st, [130.81, 174.61, 196.0, 130.81][(b // 4) % 4] / 2, BEAT * 0.9, 0.3, "bass")
    mix.chime(0.05)
    mix.add(0.3, B.load_clip("barsy_barsy"), mouth="papa")  # real recorded voices
    mix.add(1.3, B.load_clip("yes_papa"), mouth="kid")
    mix.add(HOOK + 1.0, B.word_yay(), mouth="kid")          # synthesized kid "Yay!"
    mix.clap(HOOK + 2.0); mix.clap(HOOK + 2.5)
    mix.boing(HOOK + 3.2)
    mix.add(HOOK + MAIN + 0.2, B.load_clip("ha_ha_ha"), mouth="kid")
    return mix.save(path)

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    kid_m = B.mouth_at(MOUTH.get("kid"), t); papa_m = B.mouth_at(MOUTH.get("papa"), t)
    bounce = abs(math.sin(math.pi * t / BEAT)) * 10
    if t < HOOK:                                            # 2-second hook: big face + big text from frame 0
        B.put(img, "papa", 1.6, 540, 2000, mouth=papa_m, brows=1)
        d = ImageDraw.Draw(img)
        B.big_text(d, (W / 2, 320), "Barsy, Barsy!", 110, (45, 110, 230), max(0.85, B.pop(t, 0.3)))
    elif t < HOOK + MAIN:
        tl = t - HOOK
        clap = 2.0 <= tl < 3.0 and (tl % 0.5) < 0.15
        B.put(img, "papa", 1.05, 760, 1780 - bounce * 0.6, arm=150, mouth=papa_m)
        B.put(img, "kid", 0.95, 330, 1760 - bounce - (120 * math.sin(math.pi * (tl - 3.2) / 0.5) if 3.2 <= tl < 3.7 else 0),
              mirror=True, mouth=kid_m, left_front=True, arm=-62 if clap else 35, arm_l=62 if clap else -35)
        d = ImageDraw.Draw(img)
        B.bubble(d, W / 2, 330, "CLAP!" if tl < 3.2 else "JUMP!", B.RAINBOW[int(tl * 2) % 6], B.pop(tl % 1.6, 0.3))
    else:
        te = t - HOOK - MAIN
        B.put(img, "papa", 1.05, 760, 1780, laugh=True, arm=150, arm_l=-150)
        B.put(img, "kid", 0.95, 330, 1760 - abs(math.sin(te * 7)) * 40, mirror=True, laugh=True, arm=150, arm_l=-150)
        d = ImageDraw.Draw(img)
        B.rainbow_text(d, W / 2, 300, "Ha ha ha!", 130, B.pop(te, 0.4))
        B.subscribe_button(d, W / 2, 470, B.pop(te - 0.8, 0.4))
    return img

def _load(path):
    global WAV, MOUTH
    WAV = path; MOUTH = B.load_mouth(path)

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    wav = build_audio(os.path.join(out, "example_audio.wav")); _load(wav)
    if mode == "preview":
        print(B.contact_sheet(frame, [0.5, 1.6, 2.5, 4.3, 5.4, 8.0], os.path.join(out, "example_preview.jpg")))
    else:
        print(B.render_video(frame, TOTAL, wav, os.path.join(out, "example_short.mp4"), size=(W, H)))
