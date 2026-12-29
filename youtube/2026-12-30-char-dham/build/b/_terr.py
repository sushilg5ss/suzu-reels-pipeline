from lib2 import *
import json
G='/home/claude/cd/geo'
def terrain(geo,sc,zex=1.15,step=1,snow=(4300,5200),tint=(1,1,1),sat=.75,dark=.55,xy0=None):
    """whole DEM tile as mesh, scene unit = sc metres^-1; origin at lon/lat xy0, z in scaled metres"""
    g=json.load(open(f'{G}/{geo}.json'));H=np.fromfile(f'{G}/{geo}_h.f32',np.float32).reshape(g['hh'],g['hw'])[::step,::step];b=g['b'];mm=lambda q:math.asinh(math.tan(math.radians(q)));wm,hm=g['wm'],g['hm']
    x0=(xy0[0]-b[0])/(b[2]-b[0])*wm;y0=(mm(b[3])-mm(xy0[1]))/(mm(b[3])-mm(b[1]))*hm;ny,nx=H.shape;X,Y=np.meshgrid(np.linspace(0,wm,nx)-x0,y0-np.linspace(0,hm,ny));v=np.stack([X*sc,Y*sc,H*sc*zex],-1).reshape(-1,3).astype(np.float32)
    q=bpy.data.meshes.new('t');I=np.arange(nx*ny).reshape(ny,nx);f=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4);n=len(f)
    q.vertices.add(nx*ny);q.vertices.foreach_set('co',v.ravel());q.loops.add(n*4);q.loops.foreach_set('vertex_index',f.ravel().astype(np.int32));q.polygons.add(n);q.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype=np.int32));q.polygons.foreach_set('use_smooth',np.ones(n,bool));q.update()
    u=q.uv_layers.new(name='uv');UV=np.stack([f%nx/(nx-1),1-f//nx/(ny-1)],-1).astype(np.float32);u.data.foreach_set('uv',UV.ravel())
    o=bpy.data.objects.new('t',q);bpy.context.scene.collection.objects.link(o)
    import cv2;tx=f'{G}/{geo}_tex.png'
    if not os.path.isfile(tx):cv2.imwrite(tx,np.fromfile(f'{G}/{geo}_t.bgr',np.uint8).reshape(g['th'],g['tw'],3))
    m=bpy.data.materials.new('terr');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.95;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(tx);i.interpolation='Cubic'
    hs=t.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=sat;hs.inputs['Value'].default_value=dark;t.links.new(i.outputs[0],hs.inputs['Color']);mu=t.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;mu.inputs[7].default_value=(*tint,1);t.links.new(hs.outputs[0],mu.inputs[6])
    ge=t.nodes.new('ShaderNodeNewGeometry');s1=t.nodes.new('ShaderNodeSeparateXYZ');s2=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(ge.outputs['Position'],s1.inputs[0]);t.links.new(ge.outputs['Normal'],s2.inputs[0]);nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.1/(sc*1000);nz.inputs['Detail'].default_value=9;nz.inputs['Roughness'].default_value=.62
    def ma(op,a,b,c=None):
        n=t.nodes.new('ShaderNodeMath');n.operation=op
        for k,x in enumerate((a,b,c)):
            if x is None:continue
            if isinstance(x,(int,float)):n.inputs[k].default_value=x
            else:t.links.new(x,n.inputs[k])
        return n.outputs[0]
    hh=ma('ADD',ma('DIVIDE',s1.outputs[2],sc*zex),ma('MULTIPLY',ma('SUBTRACT',nz.outputs[0],.5),2200));a=ma('DIVIDE',ma('SUBTRACT',hh,snow[0]),snow[1]-snow[0]);a=ma('MULTIPLY',ma('MINIMUM',ma('MAXIMUM',a,0),1),ma('MINIMUM',ma('MAXIMUM',ma('MULTIPLY',ma('SUBTRACT',s2.outputs[2],.42),4.5),0),1))
    x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';t.links.new(a,x.inputs[0]);t.links.new(mu.outputs[2],x.inputs[6]);x.inputs[7].default_value=(.84,.90,.98,1);t.links.new(x.outputs[2],p.inputs['Base Color'])
    n2=t.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=7/(sc*1000);n2.inputs['Detail'].default_value=8;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=sc*90;t.links.new(n2.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],p.inputs['Normal']);q.materials.append(m)
    def at(lon,lat,up=0):
        x=(lon-b[0])/(b[2]-b[0])*wm-x0;y=y0-(mm(b[3])-mm(lat))/(mm(b[3])-mm(b[1]))*hm;i=int(np.clip((x+x0)/wm*(nx-1),0,nx-1));j=int(np.clip((y0-y)/hm*(ny-1),0,ny-1));return x*sc,y*sc,(H[j,i]*zex+up)*sc
    def cm(lon,lat,dist,hgt,az,fov,up=0):
        """camera dist km from target looking to compass az, hgt km above target"""
        X_,Y_,Z_=at(lon,lat);a=math.radians(az);return (X_-math.sin(a)*dist*1000*sc,Y_-math.cos(a)*dist*1000*sc,Z_+hgt*1000*sc),(X_,Y_,Z_+up*1000*sc),fov
    return at,cm
