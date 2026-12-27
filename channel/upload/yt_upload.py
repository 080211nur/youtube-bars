"""Upload queued videos to YouTube in order (auth header is added by the network proxy).
Logs to upload_log.txt; skips files already in uploaded.json; stops on quota / auth errors."""
import json, os, re, subprocess, sys, time
ROOT = "/home/user/kids_en"; DONE = os.path.join(ROOT, "upload", "uploaded.json"); LOG = os.path.join(ROOT, "upload", "upload_log.txt")
START = sys.argv[1] if len(sys.argv) > 1 else "2026-12-20/papas_toy_clean_up_mix_up.mp4"
SKIP = {"2026-12-20/shorts_bucket_game.mp4", "2026-12-20/shorts_who_ziggy_game.mp4", "2026-12-20/shorts_tornado_game.mp4"}  # already delivered
def log(m):
    line = time.strftime("%H:%M:%S ") + m; print(line, flush=True); open(LOG, "a").write(line + "\n")
def blocks():
    txt = open(os.path.join(ROOT, "youtube_texts.txt"), encoding="utf-8").read()
    for b in re.split(r"\n=+ (?:LONG|SHORT)[^\n]*=+\n", txt)[1:]:
        m = re.search(r"FILE: (\S+)", b)
        if not m or "TITLE:\n" not in b or "TAGS:\n" not in b: continue
        thumb = re.search(r"(?:THUMBNAIL|COVER): (\S+)", b)
        title = re.search(r"TITLE:\n(.+)\n", b).group(1).strip()
        desc = re.search(r"DESCRIPTION:\n(.*?)\n\nTAGS:", b, re.S).group(1).strip()
        tags = re.search(r"TAGS:\n(.+)", b).group(1).strip()
        yield dict(file=m.group(1), thumb=thumb.group(1) if thumb else None, title=title, desc=desc, tags=[t.strip() for t in tags.split(",") if t.strip()])
def curl(args):
    r = subprocess.run(["curl", "-sS", "--retry", "3"] + args, capture_output=True, text=True); return r.stdout
def fit_tags(tags):
    out, n = [], 0
    for t in tags:
        c = len(t) + (2 if " " in t else 0) + 1
        if n + c > 480: break
        out.append(t); n += c
    return out
def upload(v):
    path = os.path.join(ROOT, v["file"]); size = os.path.getsize(path)
    meta = {"snippet": {"title": (v["title"] if len(v["title"]) <= 100 else v["title"].replace(" | Barsy & Friends", ""))[:100], "description": v["desc"].replace("<", "").replace(">", "")[:4900], "tags": fit_tags(v["tags"]),
                        "categoryId": "1", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": True, "embeddable": True}}
    hdr = curl(["-D", "-", "-o", "/dev/null", "-X", "POST",
                "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                "-H", "Content-Type: application/json; charset=UTF-8", "-H", "X-Upload-Content-Type: video/mp4",
                "-H", f"X-Upload-Content-Length: {size}", "--data-binary", json.dumps(meta)])
    loc = re.search(r"(?im)^location: (\S+)", hdr)
    if not loc:
        body = curl(["-X", "POST", "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                     "-H", "Content-Type: application/json; charset=UTF-8", "--data-binary", json.dumps(meta)])
        return None, (hdr.splitlines()[0] if hdr else "") + " " + body[:300]
    out = curl(["-X", "PUT", loc.group(1), "-H", "Content-Type: video/mp4", "--data-binary", "@" + path])
    try: d = json.loads(out)
    except Exception: return None, out[:300]
    if "id" not in d: return None, json.dumps(d)[:300]
    return d["id"], ""
TH = os.path.join(ROOT, "upload", "thumbs_done.json")
def set_thumb(vid, tp):
    r = curl(["-X", "POST", f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
              "-H", "Content-Type: image/jpeg", "--data-binary", "@" + tp])
    return '"items"' in r, r[:200]
def thumbs_pass(done):
    th = json.load(open(TH)) if os.path.exists(TH) else []
    for f, vid in done.items():
        if "/shorts_" in f or f in th or vid == "manual": continue
        d, n = f.split("/"); tp = os.path.join(ROOT, d, "thumbnail_" + n[:-4] + ".jpg")
        ok, r = set_thumb(vid, tp); log(("THUMB ok " if ok else "THUMB failed ") + f + ("" if ok else " :: " + r))
        if ok: th.append(f); json.dump(th, open(TH, "w"))
        else: break
def main():
    done = json.load(open(DONE)) if os.path.exists(DONE) else {}
    thumbs_pass(done)
    vids = list(blocks()); i0 = next(i for i, v in enumerate(vids) if v["file"] == START)
    for v in vids[i0:]:
        if v["file"] in done or v["file"] in SKIP: continue
        if not os.path.exists(os.path.join(ROOT, v["file"])): log("MISSING " + v["file"]); continue
        log("UPLOADING " + v["file"])
        vid, err = upload(v)
        if not vid:
            log("FAILED " + v["file"] + " :: " + err)
            if any(k in err for k in ("quota", "uploadLimitExceeded", "401", "authError", "Invalid Credentials", "rateLimit")): log("STOP"); break
            continue
        done[v["file"]] = vid; json.dump(done, open(DONE, "w"), indent=1)
        log(f"OK {v['file']} -> https://youtu.be/{vid}")
        if "/shorts_" not in v["file"]: thumbs_pass(done)
    log("END")
main()
