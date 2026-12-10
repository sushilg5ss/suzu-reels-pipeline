"""Render an episode folder into a finished reel + cover.

usage:
  python3 engine/render.py EP_DIR preview OUT.jpg t1 t2 ...   # contact sheet of frames (output seconds)
  python3 engine/render.py EP_DIR cover                        # EP_DIR/cover.jpg
  python3 engine/render.py EP_DIR all                          # backgrounds + graphics + mix -> EP_DIR/reel.mp4 (+ cover)

EP_DIR must hold episode.json, vo.mp3 and words.json (ElevenLabs transcript word list).
"""
import os, sys, json, math, subprocess
from multiprocessing import Pool
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
from scenes import KINDS

PRE, TAIL = 0.4, 3.8
EP = os.path.abspath(sys.argv[1])
ep = json.load(open(f"{EP}/episode.json"))
words = json.load(open(f"{EP}/words.json"))
if isinstance(words, dict): words = words["words"]
VO_LEN = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{EP}/vo.mp3"]))
TOTAL = round(PRE + VO_LEN + TAIL, 3)
SC = ep["scenes"]
if SC[-1]["kind"] != "end":
    SC.append({"t": round(VO_LEN + 0.05, 2), "kind": "end", "bg": SC[0]["bg"], "bg_opts": {"dim": .55, "blur": 3}, "params": {}})
L = Layers(ep, words, PRE)

def windows():
    out = []
    for i, s in enumerate(SC):
        a = 0.0 if i == 0 else PRE + s["t"]
        b = TOTAL if i + 1 == len(SC) else PRE + SC[i + 1]["t"]
        out.append((round(a * FPS) / FPS, round(b * FPS) / FPS))
    return out
WIN = windows()

def resolve(ref):
    kind, name = ref.split(":", 1)
    for base in (f"{EP}/img", f"{A}/img") if kind == "img" else (f"{EP}/vid", f"{A}/vid"):
        for ext in ("", ".jpg", ".png", ".mp4"):
            p = f"{base}/{name}{ext}"
            if os.path.isfile(p): return kind, p
    raise FileNotFoundError(ref)

# ---------------------------------------------------------------- backgrounds
def ease(p): return 0.5 - 0.5 * math.cos(math.pi * p)

def bg_frames(i):
    s = SC[i]; kind, path = resolve(s["bg"]); a, b = WIN[i]; n = int(round((b - a) * FPS))
    o = dict(s.get("bg_opts", {}))
    zin = i % 2 == 0
    z0, z1 = o.get("z0", 1.05 if zin else 1.20), o.get("z1", 1.20 if zin else 1.05)
    f0, f1 = o.get("f0", (.5, .55)), o.get("f1", (.5, .45))
    dim, blur = o.get("dim", .45), o.get("blur", 0)
    if kind == "img":
        im = Image.open(path).convert("RGB"); im = im.resize((int(im.width * 1.6), int(im.height * 1.6)), Image.LANCZOS)
        src = (im for _ in iter(int, 1))
    else:
        w, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", path]).decode().split(","))
        rate = o.get("rate", 1.0)
        vf = f"trim=start={o.get('off', 0)},setpts=(PTS-STARTPTS)/{rate},fps={FPS}" + (f",minterpolate=fps={FPS}:mi_mode=blend" if rate < .8 else "")
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        def gen():
            last = None
            while True:
                buf = pr.stdout.read(w * h * 3)
                if len(buf) == w * h * 3: last = Image.frombytes("RGB", (w, h), buf)
                yield last
        src = gen()
    for k in range(n):
        im = next(src); iw, ih = im.size; p = ease(k / max(1, n - 1))
        z = z0 + (z1 - z0) * p; fx = f0[0] + (f1[0] - f0[0]) * p; fy = f0[1] + (f1[1] - f0[1]) * p
        cw = iw / z; ch = cw * H / W; lim = ih * (0.9 if kind == "img" else 1.0)
        if ch > lim: ch = lim; cw = ch * W / H
        x = min(max(fx * iw - cw / 2, 0), iw - cw); y = min(max(fy * ih - ch / 2, 0), lim - ch)
        fr = im.transform((W, H), Image.AFFINE, (cw / W, 0, x, 0, ch / H, y), resample=Image.BICUBIC)
        if blur: fr = fr.filter(ImageFilter.GaussianBlur(blur))
        if dim: fr = ImageEnhance.Brightness(fr).enhance(1 - dim)
        yield fr

def compose(bg, i, t):
    s = SC[i]; fr = bg.convert("RGBA")
    L.vignette(fr)
    if s.get("snow"): L.snow(fr, t)
    KINDS[s["kind"]](fr, t - PRE, s.get("params", {}), s["t"])
    L.header(fr)
    if ep.get("ai_note", True): put(fr, T("सांकेतिक दृश्य (एआई)", 24, "Medium", (220, 230, 240)), W - 40, 230, anchor="rm")
    L.captions(fr, t)
    if s["kind"] != "end": L.ticker(fr, t)
    a, b = WIN[i]
    if i > 0 and t - a < 0.12:
        fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(90 * (1 - (t - a) / 0.12)))))
    return fr.convert("RGB")

def render_seg(i):
    a, b = WIN[i]; n = int(round((b - a) * FPS))
    out = f"{EP}/seg/s_{i:02d}.mp4"; tmp = out[:-4] + ".tmp.mp4"
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for k, bg in enumerate(bg_frames(i)):
        wr.stdin.write(compose(bg, i, a + k / FPS).tobytes())
    wr.stdin.close()
    if wr.wait() == 0: os.replace(tmp, out)
    return i, n

def frame_at(t):
    i = max(k for k, (a, b) in enumerate(WIN) if a <= t); a, b = WIN[i]; k = int((t - a) * FPS)
    for j, bg in enumerate(bg_frames(i)):
        if j == k: return compose(bg, i, t)
    return compose(bg, i, t)

def preview(path, times):
    tiles = [frame_at(t).resize((360, 640)) for t in times]
    cols = 5; c = Image.new("RGB", (360 * min(cols, len(tiles)), 640 * ((len(tiles) + cols - 1) // cols)))
    for j, im in enumerate(tiles): c.paste(im, ((j % cols) * 360, (j // cols) * 640))
    c.save(path, quality=88)

# ---------------------------------------------------------------- cover / thumbnail
def cover():
    cv = ep.get("cover", {})
    kind, path = resolve(cv.get("bg") or next(s["bg"] for s in SC if s["bg"].startswith("img:")))
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.08)
    fr = im.convert("RGBA")
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for y in range(H):   # darken the middle band where the headline sits, keep the photo readable top and bottom
        k = max(0.0, 1 - abs(y - 900) / 700); d.line((0, y, W, y), fill=(0, 0, 0, int(40 + 150 * k)))
    fr.alpha_composite(g)
    L.header(fr)
    y = 520   # everything important stays inside the 3:4 grid crop (y 240..1680)
    if cv.get("kicker"): put(fr, pill(cv["kicker"], 54, RED, r=12, padx=34), W / 2, y); y += 130
    for k, ln in enumerate(cv.get("title", [])):
        put(fr, T(ln, 120, fill=ICE if k % 2 else WHITE, stroke=0), W / 2, y + 70); y += 155
    if cv.get("highlight"):
        put(fr, pill(cv["highlight"], 72, YELLOW, (20, 10, 0), r=18, padx=44, pady=20), W / 2, y + 70); y += 170
    br = txt("SUZU TRAVELS", ("cinzel", 64, None), GOLD)
    put(fr, rrect(br.width + 40, br.height - 8, 40, (0, 0, 0), 170, outline=GOLD, ow=2), W / 2, 1560)
    put(fr, br, W / 2, 1560)
    fr.convert("RGB").save(f"{EP}/cover.jpg", quality=92)

# ---------------------------------------------------------------- mix
def mix():
    with open(f"{EP}/seg/list.txt", "w") as f:
        for i in range(len(SC)): f.write(f"file '{EP}/seg/s_{i:02d}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{EP}/seg/list.txt", "-c", "copy", f"{EP}/video_only.mp4"], check=True)
    starts = [a for a, b in WIN][1:]
    SFX = [("swoosh", s - 0.15, 0.55) for s in starts] + [("impact", PRE + t, 0.5) for t in ep.get("impacts", [])]
    music = f"{A}/music/{ep.get('music', 'news1.mp3')}"
    inp = ["-i", f"{EP}/video_only.mp4", "-i", f"{EP}/vo.mp3", "-stream_loop", "-1", "-i", music, "-stream_loop", "-1", "-i", f"{A}/sfx/wind.mp3"]
    names = sorted(set(x[0] for x in SFX)); idx = {}
    for nme in names: inp += ["-i", f"{A}/sfx/{nme}.mp3"]; idx[nme] = 4 + len(idx)
    af = [f"[1:a]aresample=48000,volume=1.6,adelay={int(PRE*1000)}|{int(PRE*1000)},apad,atrim=0:{TOTAL:.3f},asplit=2[vo1][vo2]",
          f"[2:a]aresample=48000,atrim=0:{TOTAL:.3f},volume=0.42,afade=out:st={TOTAL-2.5:.3f}:d=2.5[m0]",
          "[m0][vo2]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=350:makeup=1[mduck]"]
    snowy = [(WIN[i][0], WIN[i][1]) for i, s in enumerate(SC) if s.get("snow")] or [(0, 0)]
    wv = "+".join(f"between(t,{a:.2f},{b:.2f})" for a, b in snowy)
    af.append(f"[3:a]aresample=48000,atrim=0:{TOTAL:.3f},volume='if({wv},0.14,0)':eval=frame[wind]")
    cnt = {nme: sum(1 for x in SFX if x[0] == nme) for nme in names}; c = {nme: 0 for nme in names}; labs = []
    for nme in names: af.append(f"[{idx[nme]}:a]aresample=48000,asplit={cnt[nme]}" + "".join(f"[{nme}{k}]" for k in range(cnt[nme])))
    for j, (nme, t0, vol) in enumerate(SFX):
        k = c[nme]; c[nme] += 1; dl = max(0, int(t0 * 1000))
        af.append(f"[{nme}{k}]volume={vol},adelay={dl}|{dl}[x{j}]"); labs.append(f"[x{j}]")
    af.append("".join(labs) + f"amix=inputs={len(labs)}:normalize=0:duration=longest,atrim=0:{TOTAL:.3f}[sfx]")
    af.append("[vo1][mduck][wind][sfx]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(af), "-map", "0:v", "-map", "[aout]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{TOTAL:.3f}", f"{EP}/reel.mp4"], check=True)

if __name__ == "__main__":
    cmd = sys.argv[2]
    if cmd == "preview": preview(sys.argv[3], [float(x) for x in sys.argv[4:]])
    elif cmd == "cover": cover()
    elif cmd == "windows":
        for s, (a, b) in zip(SC, WIN): print(f"{s['kind']:11s} {a:6.2f}-{b:6.2f}")
    elif cmd == "all":
        os.makedirs(f"{EP}/seg", exist_ok=True)
        with Pool(min(6, os.cpu_count() or 2)) as pool:
            for i, n in pool.imap_unordered(render_seg, range(len(SC))): print("seg", i, n, flush=True)
        mix(); cover(); print("done", f"{EP}/reel.mp4", TOTAL)
