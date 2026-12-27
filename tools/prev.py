"""usage: prev.py module out.jpg t1,t2,... [cols] [tw] — frames without audio"""
import sys, importlib
sys.path.insert(0, "/home/user/barsy-kids-videos/examples"); sys.argv, args = [sys.argv[0]], sys.argv[1:]
import batch_kit as K
m = importlib.import_module(args[0]); ts = [float(x) for x in args[2].split(",")]
cols = int(args[3]) if len(args) > 3 else 4; tw = int(args[4]) if len(args) > 4 else 480
print(K.grid(m.frame, ts, args[1], tw, cols))
