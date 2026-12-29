// gcc -O3 -march=native -ffast-math -shared -fPIC rp.c -o rp.so -lm
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef float f;
/* cam: px py pz | R(3) | U(3) | F(3) | foc (in units of half height) */
static inline f mn(f a,f b){return a<b?a:b;} static inline f mx(f a,f b){return a>b?a:b;}
/* forward mesh warp of (rgb,z) seen by A into camera T; accumulates w*rgb, w ; zt keeps nearest depth of this layer */
void warp(const f*rgb,const f*z,const f*msk,int w,int h,const f*A,const f*T,int W,int H,f wt,f*acc,f*ws,f*zo,f*tmp){
  size_t N=(size_t)W*H; f*Z=tmp,*C=tmp+N; /* C: rgb + v */
  for(size_t i=0;i<N;i++){Z[i]=1e20f;} memset(C,0,N*16);
  f fa=A[12]*h*.5f,ft=T[12]*H*.5f; f*X=malloc((size_t)w*2*12*1),*pr,*cu;
  pr=X;cu=X+3*(size_t)w;
  for(int y=0;y<h;y++){
    for(int x=0;x<w;x++){f d=mn(z[(size_t)y*w+x],4000.f);f a=(x+.5f-w*.5f)/fa*d,b=-(y+.5f-h*.5f)/fa*d;f P[3];for(int k=0;k<3;k++)P[k]=A[k]+a*A[3+k]+b*A[6+k]+d*A[9+k]-T[k];
      f cx=P[0]*T[3]+P[1]*T[4]+P[2]*T[5],cy=P[0]*T[6]+P[1]*T[7]+P[2]*T[8],cz=P[0]*T[9]+P[1]*T[10]+P[2]*T[11];if(cz<.02f){cu[3*x+2]=-1;continue;}cu[3*x]=W*.5f+cx/cz*ft+T[13];cu[3*x+1]=H*.5f-cy/cz*ft+T[14];cu[3*x+2]=cz;}
    if(y)for(int x=0;x+1<w;x++){
      const f*p[4]={pr+3*x,pr+3*x+3,cu+3*x,cu+3*x+3};if(p[0][2]<0||p[1][2]<0||p[2][2]<0||p[3][2]<0)continue;
      size_t i0=(size_t)(y-1)*w+x;const f*c[4]={rgb+3*i0,rgb+3*i0+3,rgb+3*(i0+w),rgb+3*(i0+w)+3};
      f z0=mn(mn(p[0][2],p[1][2]),mn(p[2][2],p[3][2])),z1=mx(mx(p[0][2],p[1][2]),mx(p[2][2],p[3][2]));if(z1>z0*1.05f+.02f)continue;f v=mn(mn(msk[i0],msk[i0+1]),mn(msk[i0+w],msk[i0+w+1]));
      for(int t=0;t<2;t++){int a=t?1:0,b=t?3:1,e=2;const f*pa=p[a],*pb=p[b],*pe=p[e];f ar=(pb[0]-pa[0])*(pe[1]-pa[1])-(pb[1]-pa[1])*(pe[0]-pa[0]);if(fabsf(ar)<1e-7f)continue;f ia=1/ar;
        int xa=(int)ceilf(mn(pa[0],mn(pb[0],pe[0]))-.5f),xb=(int)floorf(mx(pa[0],mx(pb[0],pe[0]))-.5f),ya=(int)ceilf(mn(pa[1],mn(pb[1],pe[1]))-.5f),yb=(int)floorf(mx(pa[1],mx(pb[1],pe[1]))-.5f);if(xa<0)xa=0;if(ya<0)ya=0;if(xb>=W)xb=W-1;if(yb>=H)yb=H-1;
        for(int q=ya;q<=yb;q++)for(int s=xa;s<=xb;s++){f X_=s+.5f,Y_=q+.5f;f l1=((X_-pa[0])*(pe[1]-pa[1])-(Y_-pa[1])*(pe[0]-pa[0]))*ia,l2=((pb[0]-pa[0])*(Y_-pa[1])-(pb[1]-pa[1])*(X_-pa[0]))*ia,l0=1-l1-l2;if(l0<-1e-3f||l1<-1e-3f||l2<-1e-3f)continue;
          f zz=l0*pa[2]+l1*pb[2]+l2*pe[2];size_t o=(size_t)q*W+s;f zk=zz;if(zk<Z[o]){Z[o]=zk;f*cc=C+4*o;for(int k=0;k<3;k++)cc[k]=l0*c[a][k]+l1*c[b][k]+l2*c[e][k];cc[3]=v;}}}
    }
    f*tt=pr;pr=cu;cu=tt;}
  free(X);
  for(size_t i=0;i<N;i++){f v=C[4*i+3]*wt;if(v>0){for(int k=0;k<3;k++)acc[3*i+k]+=v*C[4*i+k];ws[i]+=v;zo[i]+=v*mn(Z[i],4000.f);}}
}
static f Nz[256][256];static int ini=0;
static void init(){uint32_t s=7;for(int i=0;i<256;i++)for(int j=0;j<256;j++){s=s*1664525u+1013904223u;Nz[i][j]=(s>>8)/(f)(1<<24);}ini=1;}
static inline f no(f x,f y){f a=floorf(x),b=floorf(y);int i=(int)a,j=(int)b;x-=a;y-=b;x=x*x*(3-2*x);y=y*y*(3-2*y);f p=Nz[j&255][i&255],q=Nz[j&255][(i+1)&255],r=Nz[(j+1)&255][i&255],s=Nz[(j+1)&255][(i+1)&255];return (p*(1-x)+q*x)*(1-y)+(r*(1-x)+s*x)*y;}
/* sea height */
static f LV,AM,SC,TT,SWX,SWA,SWW,SDX,SDY;
static inline f sea(f x,f y,int oc){f h=0,a=1,s=SC;f t=TT;for(int i=0;i<oc;i++){f n=no(x*s+t*(.6f+.25f*i),y*s*1.35f-t*(.35f+.2f*i));n=1-fabsf(2*n-1);h+=a*(n*n-.38f);f u=x*.8f-y*.6f;y=x*.6f+y*.8f;x=u;a*=.44f;s*=1.93f;}f r=LV+AM*h;if(SWA>0){f d=(x*0+SDX);(void)d;}return r;}
static inline f seaS(f x,f y,int oc){f r=sea(x,y,oc);if(SWA>0){f d=(x*SDX+y*SDY-SWX)/SWW;f e=expf(-d*d);f st=d>0?e*(1-.35f*d):e;r+=SWA*mx(0,st);}return r;}
static void env(const f*E,int ew,int eh,f rot,const f*d,f*o){f u=atan2f(d[1],d[0])/(2*M_PI)+.5f+rot;u-=floorf(u);u=1-u;f v=acosf(mx(-1,mn(1,d[2])))/M_PI;int x=(int)(u*ew)%ew,y=(int)mn(eh-1,v*eh);const f*p=E+3*((size_t)y*ew+x);o[0]=p[0];o[1]=p[1];o[2]=p[2];}
/* par: level amp scale time swellpos swellamp swellwidth sdx sdy | deep rgb | sun dir(3) rgb(3) | rot envgain foam clarity */
void ocean(f*rgb,f*z,int W,int H,const f*T,const f*E,int ew,int eh,const f*p){
  if(!ini)init();LV=p[0];AM=p[1];SC=p[2];TT=p[3];SWX=p[4];SWA=p[5];SWW=p[6];SDX=p[7];SDY=p[8];const f*dc=p+9,*sd=p+12,*sr=p+15;f rot=p[18],eg=p[19],fo=p[20],cl=p[21];f ft=T[12]*H*.5f;f top=LV+AM*1.2f+SWA*1.1f;
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;f a=(x+.5f-W*.5f)/ft,b=-(y+.5f-H*.5f)/ft;f d[3];for(int k=0;k<3;k++)d[k]=a*T[3+k]+b*T[6+k]+T[9+k];f zm=z[i];f t0=0;
    if(T[2]>top){if(d[2]>=-1e-5f)continue;t0=(top-T[2])/d[2];}if(t0>=zm)continue;f far=mn(zm,2500.f);f t=mx(t0,.05f),pt=t;int hit=0;f hh=0;
    for(int s=0;s<90&&t<far;s++){f X=T[0]+d[0]*t,Y=T[1]+d[1]*t,Z=T[2]+d[2]*t;hh=seaS(X,Y,3);f g=Z-hh;if(g<0){hit=1;break;}pt=t;t+=mx(g*.75f,.012f*t+.01f);}
    if(!hit){if(d[2]<0&&far>=2499.f){hit=1;t=pt=mn((LV-T[2])/d[2],2499);}else continue;}
    if(t>=zm&&zm<2499)t=zm;f lo=pt,hi=t;for(int s=0;s<6;s++){f m=(lo+hi)*.5f;f g=T[2]+d[2]*m-seaS(T[0]+d[0]*m,T[1]+d[1]*m,4);if(g<0)hi=m;else lo=m;}t=(lo+hi)*.5f;
    if(t>=zm)continue;f X=T[0]+d[0]*t,Y=T[1]+d[1]*t;f e=mx(.01f,t*.0016f);int oc=t<25/SC*.4f?6:t<120/SC*.4f?5:4;f h0=seaS(X,Y,oc),hx=seaS(X+e,Y,oc),hy=seaS(X,Y+e,oc);f n[3]={-(hx-h0)/e,-(hy-h0)/e,1};f fl=1/(1+t*.0035f*SC*4);n[0]*=fl;n[1]*=fl;f l=1/sqrtf(n[0]*n[0]+n[1]*n[1]+1);for(int k=0;k<3;k++)n[k]*=l;
    f L=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);f v[3]={d[0]/L,d[1]/L,d[2]/L};f dn=v[0]*n[0]+v[1]*n[1]+v[2]*n[2];f r[3]={v[0]-2*dn*n[0],v[1]-2*dn*n[1],v[2]-2*dn*n[2]};if(r[2]<.02f)r[2]=.02f;f sk[3];env(E,ew,eh,rot,r,sk);f F=.03f+.97f*powf(mx(0,1+mn(0,dn)),5);F=mn(F,.92f);
    f sp=powf(mx(0,r[0]*sd[0]+r[1]*sd[1]+r[2]*sd[2]),420);f thick=mx(0,zm-t);f tr=expf(-thick*cl);f sss=mx(0,(h0-LV)/(AM+SWA+.001f));f*o=rgb+3*i;
    f fm=0;if(fo>0){f nn=no(X*SC*9+TT*.8f,Y*SC*9)*.6f+no(X*SC*23,Y*SC*23-TT)*.4f;f crest=(h0-LV)/(AM*.75f+.001f)-(SWA>0?SWA*0:0);if(SWA>0)crest=(sea(X,Y,5)-LV)/(AM*.75f);fm=mx(0,mn(1,(crest-.75f)*2.2f))*nn;f sh=mx(0,1-thick/(AM*2.2f+.12f));if(zm<2400)fm+=sh*sh*nn*1.6f;if(SWA>0){f dd=(X*SDX+Y*SDY-SWX)/SWW;fm+=mx(0,1-fabsf(dd-.12f)*5)*nn*1.5f*mn(1,SWA/8);}fm=mn(1,fm*fo);}
    f am=(sk[0]+sk[1]+sk[2])*eg*.33f;for(int k=0;k<3;k++){f bd=o[k]*tr+(dc[k]*(1+2.2f*sss))*(1-tr);f c=bd*(1-F)+sk[k]*eg*F+sp*sr[k]*6;c=c*(1-fm)+fm*(.55f*am+.35f*sr[k]);o[k]=c;}z[i]=t;}
}
void tonemap(const f*in,uint8_t*out,int n,f ex){static uint8_t L[4097];static f le=-1;if(le!=ex){for(int i=0;i<=4096;i++){f x=i/4096.f;x=x*x*16*ex;x=(x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f);x=mx(0,mn(1,x));L[i]=(uint8_t)(powf(x,1/2.2f)*255+.5f);}le=ex;}
  for(int i=0;i<n;i++){f x=mx(0,mn(16,in[i]));out[i]=L[(int)(sqrtf(x/16)*4096)];}}
