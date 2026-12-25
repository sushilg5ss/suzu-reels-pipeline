"""x4 super resolution (SRVGGNetCompact) without torch: safe unpickle -> ONNX -> onnxruntime. sr.py OUTDIR W files..."""
import zipfile,pickle,io,sys,os,numpy as np,cv2,time
def load(p):
    z=zipfile.ZipFile(p);root=[n for n in z.namelist() if n.endswith("data.pkl")][0][:-8]
    class S: 
        def __init__(s,k):s.k=k
    T={"FloatStorage":np.float32,"HalfStorage":np.float16}
    def rebuild(st,off,size,stride,*a):
        x=st[off:off+int(np.prod(size))];return x.reshape(size)
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n in T:return n
            if n=="_rebuild_tensor_v2":return rebuild
            if n=="_rebuild_parameter":return lambda d,*a:d
            if (m,n)==("collections","OrderedDict"):
                from collections import OrderedDict;return OrderedDict
            raise pickle.UnpicklingError((m,n))
        def persistent_load(s,pid): return np.frombuffer(z.read(f"{root}data/{pid[2]}"),T[pid[1]]).astype(np.float32)
    d=U(io.BytesIO(z.read(root+"data.pkl"))).load();return d.get("params",d)
def build(w,out):
    import onnx;from onnx import helper as h,numpy_helper as nh,TensorProto as TP
    ks=sorted({int(k.split(".")[1]) for k in w});N=[];I=[];cur="x"
    for i in ks:
        a=w[f"body.{i}.weight"]
        if a.ndim==4:
            I+=[nh.from_array(a.copy(),f"w{i}"),nh.from_array(w[f"body.{i}.bias"].copy(),f"b{i}")];N.append(h.make_node("Conv",[cur,f"w{i}",f"b{i}"],[f"o{i}"],pads=[1,1,1,1],kernel_shape=[3,3]))
        else: I.append(nh.from_array(a.reshape(-1,1,1).copy(),f"w{i}"));N.append(h.make_node("PRelu",[cur,f"w{i}"],[f"o{i}"]))
        cur=f"o{i}"
    N.append(h.make_node("DepthToSpace",[cur],["ps"],blocksize=4,mode="CRD"));I.append(nh.from_array(np.array([1,1,4,4],np.float32),"sc"));N.append(h.make_node("Resize",["x","","sc"],["up"],mode="nearest",coordinate_transformation_mode="asymmetric",nearest_mode="floor"));N.append(h.make_node("Add",["ps","up"],["y"]))
    g=h.make_graph(N,"sr",[h.make_tensor_value_info("x",TP.FLOAT,[1,3,None,None])],[h.make_tensor_value_info("y",TP.FLOAT,[1,3,None,None])],I);m=h.make_model(g,opset_imports=[h.make_opsetid("",17)]);m.ir_version=9;onnx.save(m,out)
if __name__=="__main__":
    if not os.path.isfile("/tmp/sr.onnx"):
        a,b=load("/tmp/sr.pth"),load("/tmp/srw.pth");build({k:a[k]*.6+b[k]*.4 for k in a},"/tmp/sr.onnx")
    import onnxruntime as ort;o=ort.SessionOptions();o.intra_op_num_threads=2;s=ort.InferenceSession("/tmp/sr.onnx",o,providers=["CPUExecutionProvider"]);out,W=sys.argv[1],int(sys.argv[2]);os.makedirs(out,exist_ok=True)
    for f in sys.argv[3:]:
        q=f"{out}/{os.path.basename(f)[:-4]}.jpg"
        if os.path.isfile(q):continue
        t=time.time();im=cv2.imread(f);x=im[...,::-1].astype(np.float32).transpose(2,0,1)[None]/255;H,Wi=im.shape[:2];Y=np.zeros((H*4,Wi*4,3),np.uint8);S=384;P=16
        for y0 in range(0,H,S):
            for x0 in range(0,Wi,S):
                a,b,c,d=max(0,y0-P),min(H,y0+S+P),max(0,x0-P),min(Wi,x0+S+P);r=s.run(None,{"x":x[:,:,a:b,c:d]})[0][0].transpose(1,2,0)[...,::-1];y1,x1=min(H,y0+S),min(Wi,x0+S);Y[y0*4:y1*4,x0*4:x1*4]=np.clip(r[(y0-a)*4:(y1-a)*4,(x0-c)*4:(x1-c)*4]*255+.5,0,255).astype(np.uint8)
        Y=cv2.resize(Y,(W,round(H*4*W/(Wi*4))),interpolation=cv2.INTER_AREA);cv2.imwrite(q,Y,[1,95]);print(q,Y.shape,round(time.time()-t,1),flush=True)
