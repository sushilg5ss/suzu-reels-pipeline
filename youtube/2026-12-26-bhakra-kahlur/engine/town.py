import sys;sys.argv=["film.py","ep","none"];src=open("film.py").read().split('if __name__ == "__main__":')[0];exec(compile(src,"film.py","exec"))
TPj=json.load(open("geo/town_pts.json"));sc=TR.Scene("town","gold",ex=1.0,snl=9000,fd=1.2e-5,det=.25);p=sc.proc(1920,1080)
c=[*sc.orbit(*TPj["temple"],210,62,55,20),44] if len(sc.orbit(*TPj["temple"],210,62,55,20))==6 else None
fr,_=TR.frame(p,[*c,0,1,0,-1e4,0],1920,1080,0);cv2.imwrite("th/town.jpg",fr)
