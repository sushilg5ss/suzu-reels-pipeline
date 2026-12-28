import sys
kinds=sys.argv[1].split(",");sys.argv=["film.py","ep","none"];g={"__name__":"f"};exec(compile(open("film.py").read().split('if __name__ == "__main__":')[0],"film.py","exec"),g)
import os
print(",".join(str(k) for k,s in enumerate(g["SHOTS"]) if s.get("kind","photo") in kinds and not os.path.isfile(f"ep/seg2/{k:03d}.mp4")))
