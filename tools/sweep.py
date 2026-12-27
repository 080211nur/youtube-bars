"""sweep.py module: build the audio (catches audio crashes) + call frame(t) every 0.25 s."""
import sys, importlib, os, time, traceback
sys.path.insert(0, "/home/user/barsy-kids-videos/examples"); name = sys.argv[1]; sys.argv = [sys.argv[0]]
m = importlib.import_module(name); import batch_kit as K
wav = f"/tmp/claude-0/-home-user/573ee4ed-8874-5d4d-ada3-44effbd58985/scratchpad/b7/{name}_sweep.wav"
t0 = time.time(); m.build_audio(wav); m.MOUTH.update(K.B.load_mouth(wav)); print("audio ok", round(time.time() - t0, 1), "s", flush=True)
bad = []; t = 0.0
while t < m.TOTAL:
    try: m.frame(t)
    except Exception as e: bad.append((round(t, 2), repr(e)[:160])); traceback.print_exc() if len(bad) < 3 else None
    t += 0.25
print("frames checked", int(m.TOTAL / 0.25), "bad", len(bad)); print(bad[:30])
