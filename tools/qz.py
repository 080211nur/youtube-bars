import sys, importlib, numpy as np
m = importlib.import_module(sys.argv[1]); T0 = m.TL["quiz"]; bad = 0
for k in range(int(3.0 * 30)):
    t = T0 + k / 30
    try: m.frame(t)
    except Exception as e: bad += 1; print("BAD", round(t, 3), repr(e))
print(sys.argv[1], "quiz frames bad", bad)
