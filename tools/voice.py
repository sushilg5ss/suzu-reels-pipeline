"""Save the finished ElevenLabs voice parts of a long video.
usage: python3 tools/voice.py EP_DIR STATUS.json [STATUS2.json ...]
STATUS files = creative_get_flow_run_status results saved with _save_result_to_file (speech runs, and transcript runs if any).
Matches audio and transcripts to parts/N.txt by their text, downloads parts/N.mp3, writes word timings to parts/N.json.
Parts up to about 650 characters come back with word timings already; longer ones need creative_transcribe_audio (165 credits each)."""
import sys, json, glob, re, subprocess
ep = sys.argv[1]; n = lambda s: re.sub(r"[^\w]+", "", s)[:45]
parts = {n(open(f).read()): f[:-4] for f in glob.glob(f"{ep}/parts/*.txt")}; audio, words = {}, {}
for st in sys.argv[2:]:
    d = json.load(open(st))
    for m in d.get("media", []):
        p = parts.get(n(m["prompt"]))
        if not p: print("no part for:", m["prompt"][:50]); continue
        subprocess.run(["curl", "-sfL", m["url"], "-o", p + ".mp3"], check=True); audio[p] = m["duration_secs"]
        if m.get("words"): words[p] = m["words"]
    for t in d.get("transcripts", []):
        p = parts.get(n(t["text"]))
        if p and t.get("words"): words.setdefault(p, t["words"])
for p, w in words.items(): json.dump({"words": w}, open(p + ".json", "w"), ensure_ascii=False)
for p in sorted(parts.values()): print(p.split("/")[-1], "audio", audio.get(p), "words", len(words.get(p, [])))
bad = [p for p in parts.values() if p not in audio or p not in words]; print("ALL DONE, seconds:", round(sum(audio.values()))) if not bad else print("INCOMPLETE:", bad)
