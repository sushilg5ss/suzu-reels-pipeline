"""the goddess as 51 stars: star n sits on the body part of peeth n (canvas 600 x 1000, her right = viewer's left)"""
import cairocffi as cairo, numpy as np, cv2, math
ST={34:(300,26),1:(300,96),41:(300,134),11:(196,330),37:(300,184),24:(330,200),6:(232,190),49:(368,190),12:(222,250),48:(300,226),9:(254,246),26:(346,246),17:(300,254),39:(300,280),29:(281,264),15:(319,270),3:(300,267),23:(300,305),25:(284,334),2:(314,340),40:(300,392),30:(196,392),10:(404,392),14:(256,446),4:(344,446),33:(322,418),28:(228,482),27:(372,486),20:(300,500),32:(300,540),45:(300,604),18:(226,602),19:(374,602),50:(150,455),16:(112,512),7:(98,436),13:(92,368),35:(446,460),21:(492,598),51:(506,652),46:(352,690),8:(300,752),38:(258,822),5:(250,890),42:(352,890),31:(376,914),47:(262,926),43:(340,928),36:(232,958),44:(268,966),22:(362,962)}
assert sorted(ST)==list(range(1,52))
# order in which the stars are joined (chains of a constellation drawing)
LINK=[(34,1),(1,41),(41,37),(37,48),(48,17),(17,3),(3,39),(39,23),(29,3),(3,15),(34,6),(34,49),(6,9),(9,23),(49,26),(26,23),(37,24),(6,12),(12,11),(11,30),(23,25),(23,2),(25,30),(2,10),(25,40),(2,40),(30,50),(50,16),(16,7),(7,13),(10,35),(35,21),(21,51),(30,14),(10,4),(14,40),(40,33),(33,4),(14,28),(4,27),(28,20),(27,20),(20,32),(28,18),(27,19),(32,45),(18,45),(45,19),(18,38),(19,46),(45,8),(46,8),(8,38),(8,42),(38,5),(46,42),(5,47),(42,43),(43,31),(5,36),(47,44),(43,22)]
assert set(sum(LINK,()))==set(range(1,52))
def paths(c):
    """smooth line art; yields after every stroke path so callers can reveal them one by one"""
    def mir(f): 
        yield from f(lambda x:x); yield from f(lambda x:600-x)
    # crown
    def crown(m):
        c.move_to(m(300),22);c.curve_to(m(286),44,m(276),62,m(262),74);c.curve_to(m(262),92,m(250),104,m(236),112);c.curve_to(m(232),130,m(230),142,m(229),156);yield
        c.move_to(m(300),58);c.curve_to(m(288),76,m(284),92,m(300),112);yield
        c.move_to(m(262),104);c.curve_to(m(256),118,m(262),130,m(270),134);c.curve_to(m(280),128,m(280),114,m(262),104);yield
        c.move_to(m(300),140);c.curve_to(m(272),142,m(248),148,m(229),156);yield
        c.move_to(m(300),152);c.curve_to(m(272),153,m(250),158,m(231),168);yield
    yield from mir(crown)
    def face(m):
        c.move_to(m(231),166);c.curve_to(m(226),214,m(238),262,m(268),290);c.curve_to(m(280),302,m(290),307,m(300),308);yield
        c.move_to(m(246),196);c.curve_to(m(256),186,m(272),186,m(284),193);yield          # brow
        c.move_to(m(248),213);c.curve_to(m(258),203,m(274),204,m(284),214);c.curve_to(m(272),220,m(258),220,m(248),213);yield   # eye
        c.new_sub_path();c.arc(m(266),211.5,4.6,0,6.283);yield
        c.move_to(m(292),240);c.curve_to(m(290),246,m(294),249,m(300),249);yield          # nose
        c.move_to(m(279),266);c.curve_to(m(288),260,m(296),260,m(300),263);yield
        c.move_to(m(279),266);c.curve_to(m(288),279,m(296),280,m(300),280);yield
        c.move_to(m(226),226);c.curve_to(m(214),232,m(214),250,m(224),256);c.curve_to(m(232),250,m(232),236,m(226),226);yield # ear ring
        c.move_to(m(224),256);c.curve_to(m(212),264,m(214),278,m(224),282);c.curve_to(m(234),278,m(236),264,m(224),256);yield
        c.move_to(m(230),170);c.curve_to(m(204),212,m(196),268,m(190),318);c.curve_to(m(186),350,m(180),372,m(168),392);yield   # hair
        c.move_to(m(272),296);c.curve_to(m(273),322,m(270),342,m(254),354);c.curve_to(m(232),364,m(206),368,m(190),380);yield  # neck to shoulder
    yield from mir(face)
    c.new_sub_path();c.arc(300,180,4.2,0,6.283);yield
    def torso(m):
        c.move_to(m(262),352);c.curve_to(m(268),380,m(284),392,m(300),394);yield           # necklace 1
        c.move_to(m(246),360);c.curve_to(m(252),404,m(280),424,m(300),428);yield          # necklace 2
        c.move_to(m(212),404);c.curve_to(m(208),440,m(220),476,m(234),508);c.curve_to(m(236),526,m(228),548,m(216),568);yield   # waist
        c.move_to(m(216),562);c.curve_to(m(240),580,m(272),588,m(300),589);yield
        c.move_to(m(214),576);c.curve_to(m(240),595,m(272),603,m(300),604);yield
        c.move_to(m(214),574);c.curve_to(m(196),640,m(180),760,m(158),884);c.curve_to(m(156),898,m(160),904,m(170),906);yield   # skirt side
        c.move_to(m(170),906);c.curve_to(m(210),922,m(250),930,m(300),931);yield
        c.move_to(m(166),884);c.curve_to(m(208),900,m(250),908,m(300),909);yield
        for a,b in((244,200),(272,240)): c.move_to(m(a),600);c.curve_to(m(a-6),700,m(b+6),800,m(b),898);yield
        c.move_to(m(236),928);c.curve_to(m(226),944,m(218),956,m(226),964);c.curve_to(m(246),970,m(270),968,m(284),960);c.curve_to(m(286),950,m(282),940,m(278),932);yield # foot
    yield from mir(torso)
    # sari end over the left shoulder
    for i in range(7):
        q=i/6;x0=213+(10 if 1<i<6 else 4)*(1 if i else 0)+[0,0,6,14,12,2,2][i];y0=432+q*132;x1=370+q*38;y1=398-q*8
        c.move_to(x0,y0);c.curve_to(x0+70,y0+18-q*14,x1-60+q*22,y1+72+q*70,x1,y1);yield
    # her right arm: blessing
    c.move_to(190,380);c.curve_to(166,396,150,430,134,462);c.curve_to(122,486,106,508,96,512);c.curve_to(84,510,82,492,84,470);c.curve_to(84,456,84,446,84,436);yield
    c.move_to(212,428);c.curve_to(196,448,176,482,156,512);c.curve_to(140,534,112,548,92,540);c.curve_to(66,528,62,492,66,436);yield
    c.move_to(64,436);c.curve_to(56,414,58,392,62,376);c.line_to(63,344);c.curve_to(64,336,72,336,73,344);c.line_to(74,368);c.line_to(76,334);c.curve_to(77,326,85,326,86,334);c.line_to(87,368);c.line_to(90,336);c.curve_to(92,328,99,329,99,337);c.line_to(98,370);c.line_to(102,346);c.curve_to(104,339,111,341,110,348);c.line_to(106,384);c.curve_to(112,378,120,376,122,382);c.curve_to(118,398,104,416,86,436);yield
    c.move_to(62,440);c.curve_to(70,446,80,446,88,440);yield
    c.move_to(62,452);c.curve_to(70,458,80,458,88,452);yield
    # her left arm: giving
    c.move_to(410,380);c.curve_to(436,398,450,436,462,474);c.curve_to(474,512,490,556,498,600);yield
    c.move_to(388,428);c.curve_to(408,456,430,500,446,540);c.curve_to(458,566,468,588,474,606);yield
    c.move_to(470,606);c.curve_to(462,622,462,634,470,640);c.curve_to(476,640,478,634,480,628);c.line_to(484,676);c.curve_to(486,684,493,683,493,675);c.line_to(494,650);c.line_to(499,684);c.curve_to(502,691,508,689,508,681);c.line_to(505,648);c.line_to(513,674);c.curve_to(517,680,522,677,521,670);c.curve_to(518,644,512,620,500,602);yield
    c.move_to(470,596);c.curve_to(480,602,492,600,499,592);yield
    c.move_to(466,584);c.curve_to(476,590,488,588,495,580);yield
    # scarf
    c.move_to(150,452);c.curve_to(120,560,60,620,64,720);c.curve_to(66,780,100,812,92,862);yield
    c.move_to(450,452);c.curve_to(520,540,556,620,548,716);c.curve_to(540,780,500,812,510,862);yield
def draw_figure(size,frac=1.0,lw=2.2,pad=.06,halo=True):
    """grey line-art mask, float 0..1, height=size"""
    h=size;w=int(size*.6*(1+2*pad));s=cairo.ImageSurface(cairo.FORMAT_A8,w,h);c=cairo.Context(s);k=h/1000*.96;c.translate(w/2-300*k,h*.02);c.scale(k,k);c.set_line_width(lw);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(1,1,1,1)
    n=0
    for _ in paths(c):
        p=c.copy_path_flat() ;L=0;pts=[]
        for q,a in p:
            pts.append((q,a))
        c.new_path();tot=0;last=None
        for q,a in pts:
            if q==0:last=a
            elif q==1:tot+=math.hypot(a[0]-last[0],a[1]-last[1]);last=a
        c.set_dash([tot*frac+.01,tot*2+10]) if frac<1 else c.set_dash([])
        for q,a in pts: c.move_to(*a) if q==0 else c.line_to(*a) if q==1 else c.close_path()
        c.stroke();n+=1
    if halo:
        c.set_line_width(lw*.8);c.set_dash([])
        for r,al in((150,.55),(164,.3)):
            c.set_source_rgba(1,1,1,al);c.arc(300,196,r,math.pi*.82,math.pi*(.82+1.36*frac));c.stroke()
        c.set_source_rgba(1,1,1,.4)
        for i in range(45):
            a=math.pi*(.84+1.32*i/44)
            if i/44<=frac: c.move_to(300+172*math.cos(a),196+172*math.sin(a));c.line_to(300+(184+8*(i%2))*math.cos(a),196+(184+8*(i%2))*math.sin(a));c.stroke()
    s.flush();a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(h,s.get_stride())[:,:w].astype(np.float32)/255
    return a
def star_xy(n,size,pad=.06): h=size;w=int(size*.6*(1+2*pad));k=h/1000*.96;x,y=ST[n];return w/2+(x-300)*k,h*.02+y*k
if __name__=="__main__":
    a=draw_figure(1000);im=np.zeros((*a.shape,3),np.float32);im+=a[...,None]*np.array([80,190,255.]);im=im+cv2.GaussianBlur(im,(0,0),8)*1.2
    b=np.zeros_like(im)
    for n in ST: x,y=star_xy(n,1000);cv2.circle(b,(int(x),int(y)),4,(255,255,255),-1,cv2.LINE_AA);cv2.putText(b,str(n),(int(x)+4,int(y)-4),0,.36,(120,255,120),1,cv2.LINE_AA)
    e=np.zeros_like(im)
    for p,q in LINK: P=star_xy(p,1000);Q=star_xy(q,1000);cv2.line(e,(int(P[0]),int(P[1])),(int(Q[0]),int(Q[1])),(255,190,120),1,cv2.LINE_AA)
    cv2.imwrite("/tmp/devi.jpg",np.clip(np.hstack([im,im*.4+b,e+b]),0,255))
