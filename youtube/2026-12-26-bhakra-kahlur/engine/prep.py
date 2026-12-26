import cv2,numpy as np
a=cv2.imread("ep/art/b-gs-fig-1.jpg");s=.5;b=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);m=np.full(b.shape[:2],cv2.GC_BGD,np.uint8)
P=np.array([(915,95),(1070,75),(1170,140),(1250,215),(1345,520),(1350,730),(1372,860),(1130,935),(950,935),(800,900),(715,855),(735,700),(735,470),(790,310),(870,160)])*s
Q=np.array([(960,140),(1100,150),(1200,260),(1290,480),(1300,850),(960,900),(790,830),(790,480),(900,200)])*s
cv2.fillPoly(m,[P.astype(int)],cv2.GC_PR_FGD);cv2.fillPoly(m,[Q.astype(int)],cv2.GC_FGD)
cv2.grabCut(b,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);M=((m==1)|(m==3)).astype(np.uint8)*255
n,l,st,_=cv2.connectedComponentsWithStats(M);M=(l==1+st[1:,4].argmax()).astype(np.uint8)*255;M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((9,9)));M=cv2.erode(M,np.ones((3,3)));M=cv2.GaussianBlur(cv2.resize(M,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),1.6)
x0,x1,y0,y1=700,1390,60,945;c=cv2.convertScaleAbs(a,alpha=1.22,beta=8);cv2.imwrite("th/temple.png",np.dstack([c,M])[y0:y1,x0:x1])
