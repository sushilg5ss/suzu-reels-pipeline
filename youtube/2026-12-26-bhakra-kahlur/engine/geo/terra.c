/* Heightfield flyover renderer. usage: terra SCENE W H  < frames  > raw bgr24 (W*H*3) then per-label visibility floats
 SCENE text file: hfile hw hh  tfile tw th  wm hm  (metres) ; exag ; sun az el(deg) r g b ; ambient r g b ; fog r g b dens ; sky top rgb, horizon rgb ; snowline(m) snowamt ; cloud alt(m) density ; detail strength ; night 0/1; npoly (route files) ; nlabels x y z
 frame line: ex ey ez tx ty tz fov time progress snow water cloudk  (x east m, y south m, z up m; already exaggerated heights) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef float f; typedef struct{f x,y,z;}V;
static f *Hm,*Sh; static int hw,hh,tw,th,W,Hh; static f wm,hm,ex; static uint8_t *T[9]; static int mw[9],mhh[9],nm;
static inline V v(f a,f b,f c){V r={a,b,c};return r;} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);} static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V mul(V a,f k){return v(a.x*k,a.y*k,a.z*k);} static inline f dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} static inline V nrm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-20f));}
static inline f cl(f x,f a,f b){return x<a?a:x>b?b:x;} static inline f ss(f a,f b,f x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);} static inline f mixf(f a,f b,f t){return a+(b-a)*t;}
static f N[256][256];
static inline f noise(f x,f y){f fx=floorf(x),fy=floorf(y);int a=(int)fx,b=(int)fy;x-=fx;y-=fy;x=x*x*(3-2*x);y=y*y*(3-2*y);return mixf(mixf(N[b&255][a&255],N[b&255][(a+1)&255],x),mixf(N[(b+1)&255][a&255],N[(b+1)&255][(a+1)&255],x),y);}
static inline f fbm(f x,f y,int o){f s=0,a=.5;while(o--){s+=a*noise(x,y);f t=x*1.6f-y*1.2f;y=x*1.2f+y*1.6f;x=t+17.3f;a*=.5f;}return s;}
static f hat(f x,f y){/* metres -> height, bilinear */ f u=cl(x/wm*(hw-1),0,hw-1.001f),w=cl(y/hm*(hh-1),0,hh-1.001f);int a=u,b=w;u-=a;w-=b;f*p=Hm+b*(size_t)hw+a;return mixf(mixf(p[0],p[1],u),mixf(p[hw],p[hw+1],u),w);}
static void tex(f u,f w,f lod,f*o){lod=cl(lod,0,nm-1.001f);int l=lod;f k=lod-l;f r[2][3];for(int q=0;q<2;q++){int L=l+q>=nm?nm-1:l+q;f x=cl(u*mw[L]-.5f,0,mw[L]-1.001f),y=cl(w*mhh[L]-.5f,0,mhh[L]-1.001f);int a=x,b=y;x-=a;y-=b;uint8_t*p=T[L]+3*((size_t)b*mw[L]+a),*s=p+3*mw[L];for(int c=0;c<3;c++)r[q][c]=mixf(mixf(p[c],p[c+3],x),mixf(s[c],s[c+3],x),y);if(k<.02f){r[1][0]=r[0][0];r[1][1]=r[0][1];r[1][2]=r[0][2];break;}}for(int c=0;c<3;c++)o[c]=mixf(r[0][c],r[1][c],k);}
typedef struct{f x,y,z,u,w;}P; /* camera space + tex */
static f*Z,*U,*Wt; static V E,Fw,R,Up; static f foc;
static void tri(P a,P b,P c){
  f ia=1/a.z,ib=1/b.z,ic=1/c.z; f ax=W*.5f+a.x*ia*foc,ay=Hh*.5f-a.y*ia*foc,bx=W*.5f+b.x*ib*foc,by=Hh*.5f-b.y*ib*foc,cx=W*.5f+c.x*ic*foc,cy=Hh*.5f-c.y*ic*foc;
  f A=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax); if(fabsf(A)<1e-9f)return;
  int x0=ceilf(fminf(ax,fminf(bx,cx))-.5f),x1=floorf(fmaxf(ax,fmaxf(bx,cx))-.5f),y0=ceilf(fminf(ay,fminf(by,cy))-.5f),y1=floorf(fmaxf(ay,fmaxf(by,cy))-.5f); if(x0<0)x0=0;if(y0<0)y0=0;if(x1>W-1)x1=W-1;if(y1>Hh-1)y1=Hh-1; if(x0>x1||y0>y1)return; f iA=1/A;
  f e1x=(by-cy)*iA,e1y=(cx-bx)*iA,e2x=(cy-ay)*iA,e2y=(ax-cx)*iA;
  for(int y=y0;y<=y1;y++){f py=y+.5f;f l0=(x0+.5f-cx)*e1x+(py-cy)*e1y,l1=(x0+.5f-cx)*e2x+(py-cy)*e2y;size_t i=(size_t)y*W+x0;for(int x=x0;x<=x1;x++,i++,l0+=e1x,l1+=e2x){f l2=1-l0-l1;if(l0<-1e-4f||l1<-1e-4f||l2<-1e-4f)continue;f iz=l0*ia+l1*ib+l2*ic;if(iz>Z[i]){Z[i]=iz;f k=1/iz;U[i]=(l0*ia*a.u+l1*ib*b.u+l2*ic*c.u)*k;Wt[i]=(l0*ia*a.w+l1*ib*b.w+l2*ic*c.w)*k;}}}}
static P lerpP(P a,P b,f t){P r={mixf(a.x,b.x,t),mixf(a.y,b.y,t),mixf(a.z,b.z,t),mixf(a.u,b.u,t),mixf(a.w,b.w,t)};return r;}
#define NR 25.f
static void ctri(P a,P b,P c){int n=(a.z>NR)+(b.z>NR)+(c.z>NR);if(!n)return;if(n==3){tri(a,b,c);return;}P q[3]={a,b,c},o[4];int m=0;for(int i=0;i<3;i++){P s=q[i],e=q[(i+1)%3];int si=s.z>NR,ei=e.z>NR;if(si)o[m++]=s;if(si!=ei)o[m++]=lerpP(s,e,(NR-s.z)/(e.z-s.z));}for(int i=1;i+1<m;i++)tri(o[0],o[i],o[i+1]);}
static f WC[4]={0,0,0,0},WM=1,WB=0,WS=.9f,WF=3.f;
static P *PV;
static void cam(V p,f*x,f*y,f*z){V d=sub(p,E);*x=dot(d,R);*y=dot(d,Up);*z=dot(d,Fw);}
static void quadgrid(int bs,f zs){ /* block culling + distance LOD; bs = 32 cells */
  for(int by=0;by<hh-1;by+=bs)for(int bx=0;bx<hw-1;bx+=bs){int ex_=bx+bs<hw-1?bx+bs:hw-1,ey=by+bs<hh-1?by+bs:hh-1;f cx=(bx+ex_)*.5f/(hw-1)*wm,cy=(by+ey)*.5f/(hh-1)*hm,cz=hat(cx,cy);f r=wm/(hw-1)*bs*.75f+2500*ex;f x,y,z;cam(v(cx,cy,cz),&x,&y,&z);if(z<-r)continue;f mx=(W*.5f/foc)*z+r*1.35f,my=(Hh*.5f/foc)*z+r*1.35f;if(fabsf(x)>mx||fabsf(y)>my)continue;
    f px=foc*(wm/(hw-1))/fmaxf(z-r*.3f,50);int st=px>1.2f?1:px>.6f?1:px>.3f?2:px>.15f?4:8;if(st>bs)st=bs;
    for(int j=by;j<ey;j+=st)for(int i=bx;i<ex_;i+=st){int i2=i+st<ex_?i+st:ex_,j2=j+st<ey?j+st:ey;P q[4];int id[4][2]={{i,j},{i2,j},{i,j2},{i2,j2}};for(int k=0;k<4;k++){int a=id[k][0],b=id[k][1];V p=v((f)a/(hw-1)*wm,(f)b/(hh-1)*hm,Hm[(size_t)b*hw+a]*zs);cam(p,&q[k].x,&q[k].y,&q[k].z);q[k].u=(f)a/(hw-1);q[k].w=(f)b/(hh-1);}ctri(q[0],q[1],q[2]);ctri(q[1],q[3],q[2]);}
    if(st>1){/* skirts hide cracks */ for(int s=0;s<4;s++){int n=s<2?ex_-bx:ey-by;for(int a=0;a<n;a+=st){int a2=a+st<n?a+st:n;int p0x=s<2?bx+a:(s==2?bx:ex_),p0y=s<2?(s==0?by:ey):by+a,p1x=s<2?bx+a2:p0x,p1y=s<2?p0y:by+a2;P q[4];int id[2][2]={{p0x,p0y},{p1x,p1y}};for(int k=0;k<4;k++){int a_=id[k&1][0],b_=id[k&1][1];V p=v((f)a_/(hw-1)*wm,(f)b_/(hh-1)*hm,Hm[(size_t)b_*hw+a_]*zs-(k>1?z*.004f+60:0));cam(p,&q[k].x,&q[k].y,&q[k].z);q[k].u=(f)a_/(hw-1);q[k].w=(f)b_/(hh-1);}ctri(q[0],q[1],q[2]);ctri(q[1],q[3],q[2]);}}}}}
static f *FB; static f sr[3],am[3],fg[3],fd,s0[3],s1[3],snl,sna,cla,cld,det; static f*SM[9];static int sw_[9],shh[9],sn;
static void shl(f u,f w,f lod,f*o){lod=cl(lod,0,sn-1.001f);int l=lod;f k=lod-l;f r[2][2];for(int q=0;q<2;q++){int L=l+q;f x=cl(u*(sw_[L]-1),0,sw_[L]-1.001f),y=cl(w*(shh[L]-1),0,shh[L]-1.001f);int a=x,b=y;x-=a;y-=b;f*p=SM[L]+2*((size_t)b*sw_[L]+a),*s=p+2*sw_[L];for(int c=0;c<2;c++)r[q][c]=mixf(mixf(p[c],p[c+2],x),mixf(s[c],s[c+2],x),y);}o[0]=mixf(r[0][0],r[1][0],k);o[1]=mixf(r[0][1],r[1][1],k);}
static int night; static V S; static f wlev;static uint8_t*Mk=0;static f lkz;
static void sky(V d,f t,f*o){f h=cl(d.z,0,1);f k=powf(1-h,5);for(int c=0;c<3;c++)o[c]=mixf(s0[c],s1[c],cl(k*1.05f,0,1));f sd=fmaxf(0,dot(d,S));if(!night){f g=powf(sd,900)*3+powf(sd,60)*.35f+powf(sd,8)*.22f;for(int c=0;c<3;c++)o[c]+=sr[c]*g*.55f;}
  else{f a=atan2f(d.y,d.x)*57.3f*6,b=asinf(cl(d.z,-1,1))*57.3f*6;for(int L=0;L<2;L++){f sc=L?1.9f:1;f x=a*cosf(b/344)*sc,y=b*sc;f fx=floorf(x),fy=floorf(y);uint32_t q=((uint32_t)(int)(fx+9000)*374761393u)^((uint32_t)(int)(fy+9000)*668265263u);q=(q^(q>>13))*1274126177u;q^=q>>16;if((q&255)<(L?20+(int)(60*expf(-powf(dot(d,nrm(v(.45f,.62f,.42f)))*5,2))):9)){f ox=((q>>8)&255)/255.f*.6f+.2f,oy=((q>>16)&255)/255.f*.6f+.2f;f r=(x-fx-ox)*(x-fx-ox)+(y-fy-oy)*(y-fy-oy);f b0=((q>>24)&255)/255.f;f tw=.75f+.25f*sinf(t*3+q%100);f I=expf(-r*(L?90:55))*(.25f+b0*b0*1.6f)*tw*ss(0,.12f,d.z);o[0]+=I*1.05f;o[1]+=I*.98f;o[2]+=I*.92f;}}
    /* milky way band */ V ax=nrm(v(.45f,.62f,.42f));f q=dot(d,ax);V e1=nrm(cross(ax,v(0,0,1))),e2=cross(ax,e1);f la=atan2f(dot(d,e1),dot(d,e2));f w=expf(-q*q*26);f n=fbm(la*5+20,q*9+7,5),n2=fbm(la*11+3,q*24+9,5);f I=w*(.05f+1.0f*n*n)*ss(.02f,.3f,d.z)*.62f;f dust=ss(.42f,.68f,n2)*expf(-q*q*160);I*=1-.8f*dust;o[0]+=I*.36f;o[1]+=I*.27f;o[2]+=I*.27f;f md=dot(d,S);(void)md;}
}
static void rshade(f x,f y,f snow,f*c){f u=x/wm,w=y/hm;tex(u,w,2,c);for(int k=0;k<3;k++){c[k]/=255;c[k]=c[k]*c[k]+c[k]*.12f;}int a=cl(u*(hw-1),0,hw-1),b=cl(w*(hh-1),0,hh-1);f*q=Sh+2*((size_t)b*hw+a);if(night==1){f l=(c[0]+c[1]+c[2])/3;for(int k=0;k<3;k++)c[k]=l+(c[k]-l)*.3f;}f alt=hat(x,y)/ex;f am_=fmaxf(snow,sna);f lv=mixf(snl+2600,snl,am_);f sk=ss(lv-160,lv+240,alt)*cl(am_*3,0,1);for(int k=0;k<3;k++){c[k]=mixf(c[k],.8f,sk*.9f);c[k]*=am[k]*q[1]+sr[k]*q[0];}}
int main(int ac,char**av){
  FILE*sf=fopen(av[1],"r");W=atoi(av[2]);Hh=atoi(av[3]);char hf[512],tf[512];f az,el;int npl,nl;
  if(fscanf(sf,"%511s %d %d %511s %d %d %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %d %f",hf,&hw,&hh,tf,&tw,&th,&wm,&hm,&ex,&az,&el,sr,sr+1,sr+2,am,am+1,am+2,fg,fg+1,fg+2,&fd,s0,s0+1,s0+2,s1,s1+1,s1+2,&snl,&sna,&cla,&cld,&det,&night,&wlev)!=34){fprintf(stderr,"bad scene\n");return 1;}
  {char*e=getenv("WCLIP");if(e)sscanf(e,"%f,%f,%f,%f",WC,WC+1,WC+2,WC+3);e=getenv("WMURK");if(e)sscanf(e,"%f,%f",&WM,&WB);e=getenv("WFOAM");if(e)WF=atof(e);e=getenv("WSPEC");if(e)WS=atof(e);}fscanf(sf,"%d",&npl);char(*pf)[512]=calloc(npl+1,512);f*pc=calloc(npl*5+5,sizeof(f));for(int i=0;i<npl;i++)fscanf(sf,"%511s %f %f %f %f %f",pf[i],pc+i*5,pc+i*5+1,pc+i*5+2,pc+i*5+3,pc+i*5+4);
  fscanf(sf,"%d",&nl);V*L=calloc(nl+1,sizeof(V));for(int i=0;i<nl;i++)fscanf(sf,"%f %f %f",&L[i].x,&L[i].y,&L[i].z);char mf[512]="";if(fscanf(sf,"%511s %f",mf,&lkz)==2){Mk=malloc((size_t)tw*th);FILE*q=fopen(mf,"rb");fread(Mk,1,(size_t)tw*th,q);fclose(q);lkz*=ex;}fclose(sf);
  Hm=malloc((size_t)hw*hh*4);FILE*g=fopen(hf,"rb");fread(Hm,4,(size_t)hw*hh,g);fclose(g);for(size_t i=0;i<(size_t)hw*hh;i++)Hm[i]*=ex;
  T[0]=malloc((size_t)tw*th*3);g=fopen(tf,"rb");fread(T[0],1,(size_t)tw*th*3,g);fclose(g);mw[0]=tw;mhh[0]=th;nm=1;while(nm<9&&mw[nm-1]>32){int a=mw[nm-1],b=mhh[nm-1],c=a/2,d=b/2;T[nm]=malloc((size_t)c*d*3);for(int y=0;y<d;y++)for(int x=0;x<c;x++)for(int k=0;k<3;k++){uint8_t*p=T[nm-1]+3*((size_t)(2*y)*a+2*x)+k;T[nm][3*((size_t)y*c+x)+k]=(p[0]+p[3]+p[3*a]+p[3*a+3]+2)>>2;}mw[nm]=c;mhh[nm]=d;nm++;}
  uint32_t s=7;for(int i=0;i<256;i++)for(int j=0;j<256;j++){s=s*1664525u+1013904223u;N[i][j]=(s>>8)/(f)(1<<24);}
  f A=az*M_PI/180,B=el*M_PI/180;S=v(sinf(A)*cosf(B),-cosf(A)*cosf(B),sinf(B));
  /* baked light: rgb-independent lambert + cast shadow + ambient occlusion-ish, on height grid */
  Sh=malloc((size_t)hw*hh*8);f cell=wm/(hw-1);f sx=S.x,sy=S.y;f sl=sqrtf(sx*sx+sy*sy)+1e-6f;f stx=sx/sl,sty=sy/sl,tz=S.z/sl;
  for(int y=0;y<hh;y++)for(int x=0;x<hw;x++){size_t i=(size_t)y*hw+x;int a=x?x-1:x,b=x<hw-1?x+1:x,c=y?y-1:y,d=y<hh-1?y+1:y;f gx=(Hm[(size_t)y*hw+b]-Hm[(size_t)y*hw+a])/((b-a)*cell),gy=(Hm[(size_t)d*hw+x]-Hm[(size_t)c*hw+x])/((d-c)*cell);V n=nrm(v(-gx,-gy,1));f l=fmaxf(0,dot(n,S));
    f h0=Hm[i]+2,sh=1,dd=cell*1.5f;f X=x*cell,Y=y*cell;for(int k=0;k<70&&l>0;k++){f px=X+stx*dd,py=Y+sty*dd;if(px<0||py<0||px>wm||py>hm)break;f ry=h0+tz*dd;f o=hat(px,py)-ry;f w=dd*.02f+cell*.3f;f q=1-cl((o+w)/(2*w),0,1);if(q<sh)sh=q;if(sh<.01f||ry>7200*ex)break;dd+=cell*(1.f+dd/cell*.055f);}
    f m=(Hm[(size_t)y*hw+(x>7?x-8:0)]+Hm[(size_t)y*hw+(x<hw-8?x+8:hw-1)]+Hm[(size_t)(y>7?y-8:0)*hw+x]+Hm[(size_t)(y<hh-8?y+8:hh-1)*hw+x])*.25f;f ao=cl(1-(m-Hm[i])/(cell*9),.45f,1.25f);Sh[2*i]=l*sh;Sh[2*i+1]=ao*(.55f+.45f*n.z);}
  SM[0]=Sh;sw_[0]=hw;shh[0]=hh;sn=1;while(sn<9&&sw_[sn-1]>24){int a=sw_[sn-1],c=a/2,d=shh[sn-1]/2;SM[sn]=malloc((size_t)c*d*8);for(int y=0;y<d;y++)for(int x=0;x<c;x++)for(int k=0;k<2;k++){f*p=SM[sn-1]+2*((size_t)(2*y)*a+2*x)+k;SM[sn][2*((size_t)y*c+x)+k]=(p[0]+p[2]+p[2*a]+p[2*a+2])*.25f;}sw_[sn]=c;shh[sn]=d;sn++;}
  size_t NP=(size_t)W*Hh;Z=malloc(NP*4);U=malloc(NP*4);Wt=malloc(NP*4);FB=malloc(NP*12);uint8_t*out=malloc(NP*3),*o2=malloc(NP*3);
  /* routes: file of float32 x y (metres) + cumulative t */ f**RP=calloc(npl+1,sizeof(f*));int*rn=calloc(npl+1,4);for(int i=0;i<npl;i++){g=fopen(pf[i],"rb");fseek(g,0,2);rn[i]=ftell(g)/12;rewind(g);RP[i]=malloc(rn[i]*12);fread(RP[i],12,rn[i],g);fclose(g);}
  f*glow=malloc(NP*12);f fr[12];
  while(fscanf(stdin,"%f %f %f %f %f %f %f %f %f %f %f %f",fr,fr+1,fr+2,fr+3,fr+4,fr+5,fr+6,fr+7,fr+8,fr+9,fr+10,fr+11)==12){
    E=v(fr[0],fr[1],fr[2]);Fw=nrm(sub(v(fr[3],fr[4],fr[5]),E));R=nrm(v(-Fw.y,Fw.x,0));R=nrm(cross(Fw,v(0,0,1)));/* x east,y south,z up is left handed */ R=mul(R,-1);Up=cross(Fw,R);if(Up.z<0)Up=mul(Up,-1);foc=Hh*.5f/tanf(fr[6]*M_PI/360);f t=fr[7],prog=fr[8],snow=fr[9],wat=fr[10],ck=fr[11];
    memset(Z,0,NP*4);quadgrid(32,1);
    f pxang=1/foc;f tm=(f)tw/wm;
    #define RAY(X,Y) nrm(add(Fw,add(mul(R,((X)+.5f-W*.5f)/foc),mul(Up,-((Y)+.5f-Hh*.5f)/foc))))
    for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;V d=RAY(x,y);f c[3];f D=1e9f;V p;int hit=Z[i]>0;
      if(hit){f u=U[i],w=Wt[i];f dep=1/Z[i];p=v(u*wm,w*hm,0);D=dep/fmaxf(dot(d,Fw),.05f);p.z=E.z+d.z*D;
        f so[2];shl(u,w,log2f(fmaxf(D*pxang/(wm/(hw-1))*1.15f,1)),so);f li=so[0],ao=so[1];
        f lod=log2f(fmaxf(D*pxang*tm*1.45f,1));tex(u,w,lod,c);for(int k=0;k<3;k++){c[k]=c[k]/255;c[k]=c[k]*c[k]*.80f+c[k]*.17f;}
        f wm_=0;if(Mk){f mx_=cl(u*tw-.5f,0,tw-1.01f),my_=cl(w*th-.5f,0,th-1.01f);int ma=mx_,mb=my_;mx_-=ma;my_-=mb;uint8_t*m_=Mk+(size_t)mb*tw+ma;wm_=mixf(mixf(m_[0],m_[1],mx_),mixf(m_[tw],m_[tw+1],mx_),my_)/255;wm_=ss(.35f,.6f,wm_);}
        f lum=(c[0]+c[1]+c[2])/3;if(0){f b_=1-lum/.022f;c[0]+=.10f*b_;c[1]+=.055f*b_;c[2]+=.018f*b_;}if(lum>.42f){f b_=.42f+(lum-.42f)*.45f;for(int k=0;k<3;k++)c[k]*=b_/lum;lum=b_;}for(int k=0;k<3;k++)c[k]=lum+(c[k]-lum)*(night==1?.35f:1.10f);
        f near_=1-ss(2500,12000,D);if(det>0&&near_>.01f){f n=fbm(p.x*.019f,p.y*.019f,4)-.47f,n2=fbm(p.x*.0045f+9,p.y*.0045f,3)-.44f;f m=1+det*near_*(n*1.1f+n2*.7f);
          f nr=1-ss(700,3200,D);f bx=sinf(0),dl=0;{f e=26;dl=(fbm(p.x*.012f,p.y*.012f,4)-fbm((p.x+S.x*e)*.012f,(p.y+S.y*e)*.012f,4))*7.5f*near_;if(nr>.01f){f e2=6;dl+=(fbm(p.x*.06f+3,p.y*.06f,4)-fbm((p.x+S.x*e2)*.06f+3,(p.y+S.y*e2)*.06f,4))*6.f*nr;m*=1+det*nr*(fbm(p.x*.11f,p.y*.11f,3)-.44f)*1.5f;}}
          for(int k=0;k<3;k++)c[k]*=m;li*=cl(1+det*dl,.25f,1.9f);ao*=cl(1+det*dl*.35f,.6f,1.4f);}
        f alt=p.z/ex;f sk=0;if(snow>0||sna>0){f am_=fmaxf(snow,sna);f lv=mixf(snl+2600,snl,am_)+900*(fbm(p.x*.0009f,p.y*.0009f,4)-.47f);sk=ss(lv-160,lv+240,alt)*cl(.35f+ao*.75f,0,1)*cl(am_*3,0,1);for(int k=0;k<3;k++)c[k]=mixf(c[k],.66f+(k==0?.05f:k==2?-.02f:0),sk*.93f);}
        f cs=1;if(cld>0)cs=1-.42f*ck*ss(.5f,.72f,fbm(p.x*.00012f+t*.012f,p.y*.00012f+3,3));
        for(int k=0;k<3;k++)c[k]*=am[k]*ao+sr[k]*li*cs;
        if(wm_>.01f){f sc=.035f;f n1=noise(p.x*sc+t*.8f,p.y*sc*1.7f)-.5f,n2=noise(p.x*sc*3.1f-t*.9f,p.y*sc*4.f+5)-.5f;f rk=.012f*cl(2500/D,.2f,1);V nn=nrm(v((n1+n2*.6f)*rk,(n2-n1*.5f)*rk,1));V rf=sub(d,mul(nn,2*dot(d,nn)));if(rf.z<.01f)rf.z=.01f;rf=nrm(rf);f rc[3];sky(rf,t,rc);f st=60;for(int q=0;q<46;q++){f X=p.x+rf.x*st,Y=p.y+rf.y*st;if(X<0||Y<0||X>wm||Y>hm)break;f zz=lkz+rf.z*st;if(hat(X,Y)>zz){rshade(X,Y,snow,rc);f fo=1-expf(-st*fd*1.2f);for(int k=0;k<3;k++)rc[k]=mixf(rc[k],fg[k],fo);break;}if(zz>7000*ex)break;st*=1.13f;}
          f F0=.06f+.94f*powf(1-fabsf(dot(d,nn)),4);F0=cl(F0*1.15f,0,1);f shr=1-ss(.6f,1.f,wm_);f dp[3]={.27f+.12f*shr,.165f+.13f*shr,.018f+.05f*shr};f wv=fbm(p.x*.0035f+t*.05f,p.y*.0035f,3);for(int k=0;k<3;k++)dp[k]*=.72f+.62f*wv;f sp=powf(fmaxf(0,dot(rf,S)),500)*3;for(int k=0;k<3;k++){f body=dp[k]*(am[k]*1.1f+sr[k]*.75f);f wc=mixf(body,rc[k],F0)+sr[k]*sp;c[k]=mixf(c[k],wc,wm_);}}
      } else sky(d,t,c);
      /* water plane */
      if(wat>-9e3f){f Zw=wat*ex;if((d.z<0)==(E.z>Zw)&&fabsf(d.z)>1e-5f){f dw=(Zw-E.z)/d.z;if(dw>0&&dw<D){V q=v(E.x+d.x*dw,E.y+d.y*dw,Zw);if(q.x>0&&q.y>0&&q.x<wm&&q.y<hm&&(q.x-WC[0])*WC[2]+(q.y-WC[1])*WC[3]>=0){f sc=dw<20000?.004f:.0012f;f n1=noise(q.x*sc+t*.5f,q.y*sc)-.5f,n2=noise(q.x*sc*2.7f-t*.4f,q.y*sc*2.7f+5)-.5f;f a1=expf(-dw/2600),a2=expf(-dw/650);if(a1>.02f){n1=mixf(n1,.45f*n1+.8f*(noise(q.x*.05f+t*1.3f,q.y*.08f)-.5f),a1);n2=mixf(n2,.45f*n2+.8f*(noise(q.x*.11f-t*1.6f,q.y*.13f+5)-.5f),a1);}if(a2>.03f){n1+=a2*.7f*(noise(q.x*.45f+t*2.6f,q.y*.6f)-.5f);n2+=a2*.7f*(noise(q.x*.7f-t*2.2f,q.y*.5f+9)-.5f);}V nn=nrm(v((n1+n2*.5f)*.10f,(n2-n1*.4f)*.10f,1));V rf=sub(d,mul(nn,2*dot(d,nn)));if(rf.z<.02f)rf.z=.02f;rf=nrm(rf);f s_[3];sky(rf,t,s_);f fr_=.05f+.95f*powf(1-fabsf(dot(d,nn)),5);f thick=1-expf(-(D-dw)*.0035f*WM);f deep[3]={mixf(.34f,.13f,WB),mixf(.19f,.20f,WB),mixf(.03f,.24f,WB)};f sp=powf(fmaxf(0,dot(rf,S)),220)*WS;for(int k=0;k<3;k++){f body=mixf(c[k],deep[k]*(am[k]+sr[k]*.5f),thick);c[k]=mixf(body,s_[k],fr_)+sr[k]*sp;}f foam=(1-ss(0,WF*ex,(D-dw)*fabsf(d.z)))*.30f*(.5f+noise(q.x*.03f+t,q.y*.03f));if(hit)for(int k=0;k<3;k++)c[k]=mixf(c[k],.9f,foam);D=dw;hit=1;p=q;}}}}
      /* cloud sheet */
      if(cld>0&&ck>0){f Zc=cla*ex;f dc=(Zc-E.z)/d.z;if(dc>0&&dc<1500000){for(int q=0;q<3;q++){f zz=Zc+(q-1)*120*ex;f dq=(zz-E.z)/d.z;if(dq<=0||dq>=D)continue;f X=E.x+d.x*dq,Y=E.y+d.y*dq;f n=fbm(X*.00016f+t*.014f,Y*.00016f-t*.005f+q*.05f,4);f al=ss(.60f-cld*.28f,.86f-cld*.2f,n)*.58f*ck*ss(0,700,D-dq)*ss(300,3500,dq)*(1-ss(60000,150000,dq));f lg=.62f+.38f*(q/2.f);for(int k=0;k<3;k++)c[k]=mixf(c[k],(am[k]*.9f+sr[k]*.75f)*lg+.02f,al);}}}
      if(hit&&D<1e8f){f zh=fmaxf(0,(E.z+d.z*D)/ex);f fo=1-expf(-D*fd*(.55f+.9f*expf(-zh/2600)));fo*=.93f;f sd=powf(fmaxf(0,dot(d,S)),6);f ed=1;if(Z[i]>0&&wat<-9e3f){f eu=fminf(U[i],1-U[i]),ew=fminf(Wt[i],1-Wt[i]);ed=ss(.0f,.07f,fminf(eu,ew));}for(int k=0;k<3;k++){f fc=fg[k]+sr[k]*sd*.25f;c[k]=mixf(mixf(c[k],s1[k]*.96f,1-ed),fc,fo);}}
      FB[3*i]=c[0];FB[3*i+1]=c[1];FB[3*i+2]=c[2];}
    /* routes: gaussian splats along the draped path, depth tested, additive glow + core */
    memset(glow,0,NP*12);
    for(int r=0;r<npl;r++){f*q=RP[r],*co=pc+5*r;f p0=co[3];/* 0: always drawn, 1: by progress */f wd=co[4];for(int i=0;i+1<rn[r];i++){f*a=q+3*i,*b=a+3;if(p0>0&&a[2]>prog)break;f ta=1;if(p0>0&&b[2]>prog)ta=(prog-a[2])/(b[2]-a[2]+1e-6f);V A0=v(a[0],a[1],hat(a[0],a[1])),B0=v(b[0],b[1],hat(b[0],b[1]));f x0,y0,z0,x1,y1,z1;cam(A0,&x0,&y0,&z0);cam(B0,&x1,&y1,&z1);if(z0<NR||z1<NR)continue;f sx0=x0/z0*foc,sy0=y0/z0*foc,sx1=x1/z1*foc,sy1=y1/z1*foc;if((fabsf(sx0)>W*.7f&&fabsf(sx1)>W*.7f)||(fabsf(sy0)>Hh*.8f&&fabsf(sy1)>Hh*.8f))continue;f ln=hypotf(sx1-sx0,sy1-sy0);int n=ln*ta/1.1f+1;if(n>4000)n=4000;
        for(int k=0;k<n;k++){f u=(k+.5f)/n*ta;f z=1/mixf(1/z0,1/z1,u);f X=W*.5f+mixf(sx0,sx1,u),Y=Hh*.5f-mixf(sy0,sy1,u);f lift=z*.004f+wm/(hw-1)*.9f;int ix=X,iy=Y;if(ix<1||iy<1||ix>=W-1||iy>=Hh-1)continue;f zb=Z[(size_t)iy*W+ix];f vis=(zb<=0)?1:(1/zb+lift*2.2f+z*.012f>z?1:0);/* hidden parts keep a faint trace */f I=vis?1:.17f;f rad=wd*Hh/1080;f per=ln*ta/n;int m=ceilf(rad*2.6f);f fall=1/(1+z*fd*.25f);for(int dy=-m;dy<=m;dy++)for(int dx=-m;dx<=m;dx++){int xx=ix+dx,yy=iy+dy;if(xx<0||yy<0||xx>=W||yy>=Hh)continue;f ddx=xx+.5f-X,ddy=yy+.5f-Y;f e=expf(-(ddx*ddx+ddy*ddy)/(rad*rad*.55f))*I*fall*per/rad*2.3f;f*o=glow+3*((size_t)yy*W+xx);o[0]+=co[0]*e;o[1]+=co[1]*e;o[2]+=co[2]*e;}}}}
    for(size_t i=0;i<NP;i++){f*c=FB+3*i,*gg=glow+3*i;f a=1-expf(-(gg[0]+gg[1]+gg[2])*.9f);f m=fmaxf(gg[0],fmaxf(gg[1],gg[2]))+1e-6f;for(int k=0;k<3;k++){f x=mixf(c[k],gg[k]/m*1.25f+.12f*a,a);x=x*(2.51f*x+.03f)/(x*(2.43f*x+.59f)+.14f);x=powf(cl(x,0,1),1/2.1f);out[3*i+k]=(uint8_t)cl(cl(x,0,1)*255+N[(i/W*7+i%W/64)&255][(i%W*5+i/W)&255],0,255);}}
    memcpy(o2,out,NP*3);for(int y=1;y<Hh-1;y++)for(int x=1;x<W-1;x++){size_t i=(size_t)y*W+x;f z=Z[i],a=Z[i-1],b=Z[i+1],c=Z[i-W],d=Z[i+W];f mn=fminf(z,fminf(fminf(a,b),fminf(c,d))),mx=fmaxf(z,fmaxf(fmaxf(a,b),fmaxf(c,d)));if(mx>mn*1.06f+1e-9f)for(int k=0;k<3;k++){int q=3*i+k;o2[q]=(out[q]*4+out[q-3]+out[q+3]+out[q-3*W]+out[q+3*W]+4)>>3;}}
    fwrite(o2,3,NP,stdout);
    for(int i=0;i<nl;i++){f x,y,z;V p=L[i];cam(p,&x,&y,&z);f o[3]={-1e6f,-1e6f,0};if(z>NR){o[0]=W*.5f+x/z*foc;o[1]=Hh*.5f-y/z*foc;int ix=o[0],iy=o[1];o[2]=1;if(ix>=0&&iy>=0&&ix<W&&iy<Hh){f zb=Z[(size_t)iy*W+ix];if(zb>0&&1/zb+z*.02f+120<z)o[2]=.0f;}}fwrite(o,4,3,stdout);}
    fflush(stdout);}
  return 0;}
