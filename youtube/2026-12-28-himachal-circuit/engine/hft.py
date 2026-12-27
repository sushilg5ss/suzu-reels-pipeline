import sys,json
sys.argv=["film.py","ep","none"]
exec(compile(open("film.py").read().split('if __name__ == "__main__":')[0],"film.py","exec"))
o={}
for k,s in enumerate(SHOTS):
    if s.get("kind")=="hf":
        n=round(s["end"]*FPS)-round(s["t"]*FPS); o[s["id"]]={"k":k,"d":n/FPS,"t":s["t"],"items":{i["k"]:round(i["at"]-s["t"],2) for i in s["items"]}}
        print("\n##",s["id"],"k",k,"dur",n/FPS,o[s["id"]]["items"])
        for a,b,x in CH:
            if b>s["t"] and a<s["end"]: print("  %.1f %s"%(a-s["t"],x))
json.dump(o,open("ep/hf.json","w"),ensure_ascii=False)
