from render import *
P=poster();fr=P.copy();fr=np.clip(fr.astype(np.float32)*1.04,0,255).astype(np.uint8)
fr=lay(fr,goldtext('कलियुग के',132),W/2,385);fr=lay(fr,goldtext('न्याय के देवता',184),W/2,540)
st=strip('बाबा सिद्ध चानो की कथा',74);blend(fr,st,(W-st.shape[1])//2,1330)
a=rich('श्रीकृष्ण से *22 दिन का युद्ध!*',78,980);blend(fr,a,(W-a.shape[1])//2,1515)
top(fr);cv2.imwrite('chautha-yug-reel-cover.jpg',fr[...,::-1],[1,93])
