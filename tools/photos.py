"""Real, credited landscape photos from the Suzu Travels website media library.

usage:
  python3 tools/photos.py find EP_DIR "solang" "atal tunnel" ...   # download candidates + contact sheet EP_DIR/sheet_N.jpg
  python3 tools/photos.py keep EP_DIR name1 name2 ...              # delete every candidate not listed

Only photos with a credit line in their caption (Wikimedia / Unsplash / Suzu's own) are used. The credit goes to
EP_DIR/credits.json and the renderer prints it on screen whenever the photo is shown.
"""
import sys, os, re, json, html, io, urllib.request, urllib.parse
from PIL import Image, ImageDraw, ImageFont
EP = sys.argv[2]; IMG = f"{EP}/img"; CR = f"{EP}/credits.json"
os.makedirs(IMG, exist_ok=True)
cred = json.load(open(CR)) if os.path.isfile(CR) else {}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "SuzuTravelsReels/1.0"}), timeout=60).read()
def credit(cap):
    cap = html.unescape(re.sub("<[^>]+>", "", cap)).strip()
    if "Original photo by Suzu" in cap: return "Photo: Suzu Travels"
    m = re.search(r"Photo:\s*(.+)$", cap, re.S)
    if not m: return None
    c = re.sub(r"\s+", " ", m.group(1)).strip().rstrip(".")
    c = re.sub(r"\s*\((Wikimedia Commons|via Wikimedia Commons)\)", " / Wikimedia Commons", c)
    c = re.sub(r"Original: (.+?);? derivative.*?(?=, CC|$)", r"\1", c)
    lic = re.search(r"(CC0|CC BY(?:-SA)? \d\.\d)", cap)
    a = re.match(r"This Photo was taken by ([^.]*\.?[^.]*?)\. ", c)      # long "please mention me" author notes -> name + licence
    if a: c = f"{a.group(1)}{', ' + lic.group(1) if lic else ''} / Wikimedia Commons"
    return "Photo: " + c[:110]
if sys.argv[1] == "keep":
    keep = set(sys.argv[3:])
    for f in os.listdir(IMG):
        if f[:-4] not in keep: os.remove(f"{IMG}/{f}")
    miss = [k for k in keep if not os.path.isfile(f"{IMG}/{k}.jpg")]
    json.dump({k: v for k, v in cred.items() if k in keep}, open(CR, "w"), ensure_ascii=False, indent=1)
    print("kept", len(keep) - len(miss), "missing", miss); sys.exit()
new = []
for q in sys.argv[3:]:
    d = json.loads(get("https://suzutravels.com/wp-json/wp/v2/media?per_page=100&media_type=image&search=" + urllib.parse.quote(q)))
    n = 0
    for m in d:
        md = m.get("media_details") or {}
        if isinstance(md, list) or (md.get("width") or 0) < 1280: continue
        c = credit(m.get("caption", {}).get("rendered", ""))
        name = re.sub(r"[^a-z0-9]+", "-", m["source_url"].split("/")[-1].rsplit(".", 1)[0].lower().replace("suzu-", ""))[:48].strip("-")
        if not c or name in cred or re.search("poster|explainer|chart|map", name): continue
        if any(x in c for x in ("-NC", "-ND", "NonCommercial")) or "before commercial use" in m["caption"]["rendered"]: continue   # respect authors who ask first
        try: im = Image.open(io.BytesIO(get(m["source_url"]))).convert("RGB")
        except Exception as e: print("skip", name, e); continue
        im.save(f"{IMG}/{name}.jpg", quality=92); cred[name] = c; new.append((name, im.size, html.unescape(m["alt_text"])[:60])); n += 1
        if n >= 40: break
json.dump(cred, open(CR, "w"), ensure_ascii=False, indent=1)
k0 = len([x for x in os.listdir(EP) if x.startswith("sheet_")])
f = ImageFont.truetype(os.path.join(os.path.dirname(__file__), "../assets/fonts/Inter-SemiBold.otf"), 15)
for s in range(0, len(new), 24):
    t = new[s:s + 24]; sh = Image.new("RGB", (4 * 400, ((len(t) + 3) // 4) * 262), (20, 20, 20)); d = ImageDraw.Draw(sh)
    for i, (n, sz, alt) in enumerate(t):
        im = Image.open(f"{IMG}/{n}.jpg"); im.thumbnail((396, 235)); x, y = (i % 4) * 400, (i // 4) * 262
        sh.paste(im, (x + (396 - im.width) // 2, y)); d.text((x + 4, y + 240), n, font=f, fill=(255, 220, 90))
    sh.save(f"{EP}/sheet_{k0 + s // 24}.jpg", quality=85)
for n, sz, alt in new: print(n, sz, "|", alt, "|", cred[n])
