import sys
only=[int(x) for x in sys.argv[1].split(",")] if len(sys.argv)>1 else None
sys.argv=["film.py","ep","none"];src=open("/home/claude/bhakra/film.py").read().split('if __name__ == "__main__":')[0];exec(compile(src,"film.py","exec"))
def seg2(k):
    out=f"{EP}/seg2/{k:03d}.mp4"
    if os.path.isfile(out) and not only: return k,0
    wr=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","21","-threads","1","-pix_fmt","yuv420p","-g","50",f"{EP}/seg2/tmp{k:03d}.mp4"],stdin=subprocess.PIPE);n=0
    for fr in render_frames(k): wr.stdin.write(fr.tobytes());n+=1
    wr.stdin.close()
    if wr.wait(): raise RuntimeError(k)
    want=round(SHOTS[k]["end"]*FPS)-round(SHOTS[k]["t"]*FPS)
    if n!=want: raise RuntimeError(f"{k}: {n} frames, want {want}")
    os.replace(f"{EP}/seg2/tmp{k:03d}.mp4",out);return k,n
def safe(k):
    try: return seg2(k)
    except Exception as e:
        import traceback;print("FAIL",k,repr(e)[:200],flush=True);traceback.print_exc();return k,-1
if __name__=="__main__":
    import time;os.makedirs(f"{EP}/seg2",exist_ok=True);t=time.time();ks=only or list(range(len(SHOTS)))
    json.dump([[round(s["t"]*FPS)/FPS,round(s["end"]*FPS)/FPS,s.get("kind","photo"),s["ch"],bool(s.get("day"))] for s in SHOTS]+[[TOTAL]],open(f"{EP}/shots.json","w"))
    with Pool(2) as p:
        for k,n in p.imap_unordered(safe,ks,chunksize=1): print(round(time.time()-t),"seg",k,n,flush=True)
    print("ALL DONE",flush=True)
