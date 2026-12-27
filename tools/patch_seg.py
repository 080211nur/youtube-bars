"""re-draw frames [t0, t1) of a rendered long video with the current module code and splice them in (video re-encode, audio copy)."""
import sys, os, subprocess, importlib
from multiprocessing import Pool
sys.path.insert(0, "/home/user/barsy-kids-videos/examples")
mod_name, t0, t1, video = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
FPS = 30
M = importlib.import_module(mod_name)
def draw(n): return M.frame(n / FPS).convert("RGB").tobytes()
if __name__ == "__main__":
    n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    seg = video.replace(".mp4", "_seg.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", seg], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for b in pool.imap(draw, range(n0, n1), chunksize=8): p.stdin.write(b)
    p.stdin.close(); p.wait()
    out = video.replace(".mp4", "_patched.mp4")
    fc = f"[1:v]setpts=PTS-STARTPTS+{n0}/{FPS}/TB[s];[0:v][s]overlay=0:0:eof_action=pass:enable='between(n,{n0},{n1 - 1})'[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", seg, "-filter_complex", fc, "-map", "[v]", "-map", "0:a",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
    os.replace(out, video); os.remove(seg); print("patched", n0, n1)
