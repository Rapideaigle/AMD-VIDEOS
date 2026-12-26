# Studio 3D AMD Parfum (Blender Cycles via « pip install bpy ») : verre, parfum, métal, bois, lumière de studio.
import bpy, math, sys, os, random
from mathutils import Vector
GF='/usr/share/fonts/truetype/google-fonts/'
def reset(w=720,h=1280,samples=48):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.04
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=14; c.transmission_bounces=12; c.transparent_max_bounces=12; c.glossy_bounces=5; c.diffuse_bounces=2
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6; c.blur_glossy=.5
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.fps=30; s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.012,.009,.008,1); b.inputs[1].default_value=1
    return s
def mat(name,col=(.8,.8,.8),rough=.4,metal=0,trans=0,ior=1.45,coat=0,emit=0,spec=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; I=p.inputs
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat; I['Specular IOR Level'].default_value=spec
    if emit: I['Emission Color'].default_value=(*col,1); I['Emission Strength'].default_value=emit
    return m
def glass(name='verre',col=(1,1,1),rough=0.0):
    # verre qui laisse passer la lumière (ombres claires) sans calculer les caustiques
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new
    g=N('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value=(*col,1); g.inputs['Roughness'].default_value=rough; g.inputs['IOR'].default_value=1.48
    t=N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*[c*.92 for c in col],1); l=N('ShaderNodeLightPath'); mx=N('ShaderNodeMixShader'); o=N('ShaderNodeOutputMaterial')
    n.links.new(l.outputs['Is Shadow Ray'],mx.inputs[0]); n.links.new(g.outputs[0],mx.inputs[1]); n.links.new(t.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o.inputs[0]); return m
def liquid(col=(1,.62,.22),dens=1.1):
    m=glass('parfum',(1,1,1)); n=m.node_tree; g=[x for x in n.nodes if x.type=='BSDF_GLASS'][0]; g.inputs['IOR'].default_value=1.36; g.inputs['Color'].default_value=(.94,1,1,1)
    v=n.nodes.new('ShaderNodeVolumeAbsorption'); v.inputs['Color'].default_value=(*col,1); v.inputs['Density'].default_value=dens
    o=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0]; n.links.new(v.outputs[0],o.inputs['Volume']); return m
def noise_bump(m,scale=40,strength=.2,col2=None,dist=.02,stretch=(1,1,1)):
    n=m.node_tree; p=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=8
    n.links.new(tc.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],t.inputs['Vector']); b=n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist
    n.links.new(t.outputs[0],b.inputs['Height']); n.links.new(b.outputs[0],p.inputs['Normal'])
    if col2:
        r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=p.inputs['Base Color'].default_value[:]; r.color_ramp.elements[1].color=(*col2,1); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68
        n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],p.inputs['Base Color'])
    return m
def obj(name,verts,faces,m=None,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update(); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def bevel(o,w=.03,seg=4,smooth=True):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=.5; b.harden_normals=False
    if smooth: o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); 
    n=o.modifiers.new('n','WEIGHTED_NORMAL'); n.keep_sharp=True
    return o
def box(cx,cy,cz,sx,sy,sz,m,bv=.02,name='box'):
    x,y,z=sx/2,sy/2,sz/2; o=obj(name,[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m); o.location=(cx,cy,cz)
    return bevel(o,bv) if bv else o
def lathe(name,prof,m,n=96,loc=(0,0,0)):
    # profil [(rayon, z)] tourné autour de z ; rayon 0 = pôle
    V,F,rings=[],[],[]
    for r,z in prof:
        if r<1e-6: rings.append([len(V)]); V.append((0,0,z))
        else: rings.append(list(range(len(V),len(V)+n))); V+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for a,b in zip(rings,rings[1:]):
        for i in range(n):
            j=(i+1)%n
            if len(a)==1: F.append((a[0],b[j],b[i]))
            elif len(b)==1: F.append((a[i],a[j],b[0]))
            else: F.append((a[i],a[j],b[j],b[i]))
    o=obj(name,V,F,m,True); o.location=loc; import bmesh
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=.6; return o
def rnd(pts,r=.03,k=5):   # arrondit les coins d'un profil
    out=[]
    for i,p in enumerate(pts):
        if i in(0,len(pts)-1): out.append(p); continue
        P,A,B=Vector(p),Vector(pts[i-1]),Vector(pts[i+1]); a,b=(A-P),(B-P); q=min(r,a.length*.45,b.length*.45); a,b=P+a.normalized()*q,P+b.normalized()*q
        for j in range(k+1): t=j/k; v=a*(1-t)**2+P*2*t*(1-t)+b*t*t; out.append((v.x,v.y))
    return out
def text(s,font,size,m,loc,rot=(math.pi/2,0,0),ext=.002,align='CENTER',space=1):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=bpy.data.fonts.load(GF+font,check_existing=True); c.size=size; c.align_x=align; c.align_y='CENTER'; c.extrude=ext; c.space_character=space; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=rot; return o
def group(objs,loc=(0,0,0),rot=(0,0,0),s=1):
    e=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(e)
    for o in objs: o.parent=e
    e.location=loc; e.rotation_euler=rot; e.scale=(s,s,s); return e
def area(loc,target,size,power,col=(1,.93,.84),sy=None,cam=False):
    l=bpy.data.lights.new('l','AREA'); l.energy=power; l.color=col; l.shape='RECTANGLE'; l.size=size; l.size_y=sy or size; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
def camera(loc,target,lens=70,fstop=None,focus=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o; c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36
    t=bpy.data.objects.new('cible',None); bpy.context.collection.objects.link(t); t.location=target; k=o.constraints.new('TRACK_TO'); k.target=t; k.track_axis='TRACK_NEGATIVE_Z'; k.up_axis='UP_Y'; o.location=loc
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_object=focus or t
    return o,t
def key(o,prop,f,v,interp=None): setattr(o,prop,v); o.keyframe_insert(prop,frame=f)

# ---------- matières ----------
class M: pass
def mats():
    M.glass=glass(); M.liq=liquid(); M.gold=mat('or',(.83,.58,.27),.18,1); noise_bump(M.gold,220,.02)
    M.black=mat('noir',(.012,.011,.012),.12,0,coat=.6); M.steel=mat('acier',(.8,.8,.82),.16,1); M.paper=mat('papier',(.86,.81,.71),.7); noise_bump(M.paper,300,.12)
    M.ink=mat('encre',(.03,.02,.018),.5); M.tube=mat('tube',(.9,.9,.9),.2,0,.85); M.marble=mat('marbre',(.022,.018,.017),.12,coat=.4); noise_bump(M.marble,2.4,0,(.075,.055,.042)); 
    M.brown=mat('brun',(.45,.25,.09),.5)
    M.wood=mat('bois',(.10,.045,.02),.35,coat=.3); noise_bump(M.wood,3,.12,(.27,.13,.06),stretch=(1,8,8))
# ---------- flacon d'origine : bloc octogonal en verre épais, bouchon taillé ----------
OCT=[(-.62,-1.0),(.62,-1.0),(1,-.62),(1,.62),(.62,1.0),(-.62,1.0),(-1,.62),(-1,-.62)]
def prism(name,sx,sz,y,m,zoff=0,bv=.05):
    n=8; V=[(a*sx,-y,b*sz+zoff) for a,b in OCT]+[(a*sx,y,b*sz+zoff) for a,b in OCT]; F=[tuple(range(8)),tuple(range(15,7,-1))]+[(i,i+8,(i+1)%8+8,(i+1)%8) for i in range(8)]
    o=obj(name,V,F,m); import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return bevel(o,bv,4)
def liqprism(sx,sz,y,m,fill,zoff):
    # parfum : l'octogone coupé à la hauteur voulue
    top=-sz+2*sz*fill; P=[(a*sx,b*sz) for a,b in OCT]; out=[]
    for i in range(8):
        (x0,z0),(x1,z1)=P[i],P[(i+1)%8]
        if z0<=top: out.append((x0,z0))
        if (z0-top)*(z1-top)<0: u=(top-z0)/(z1-z0); out.append((x0+(x1-x0)*u,top))
    n=len(out); V=[(x,-y,z+zoff) for x,z in out]+[(x,y,z+zoff) for x,z in out]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=obj('jus',V,F,m); import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return bevel(o,.03,3)
def orig(fill=.75,cap=True,label=None,liqm=None):
    L=[prism('ext',1.0,1.05,.42,M.glass,1.05)]
    inn=prism('int',.86,.86,.29,M.glass,1.10,.04); inn.data.flip_normals(); L.append(inn)
    if fill>0: L.append(liqprism(.853,.853,.283,liqm or M.liq,fill,1.10))
    L.append(lathe('col',rnd([(0,2.08),(.27,2.08),(.27,2.30),(.22,2.34),(0,2.34)],.02),M.gold)); L.append(lathe('tube',[(0,.32),(.022,.32),(.022,2.1),(0,2.1)],M.tube,16))
    if cap:
        c=lathe('bouchon',[(0,2.33),(.24,2.33),(.42,2.55),(.42,2.72),(.27,2.98),(0,2.98)],M.cap if hasattr(M,'cap') else M.gold,8); c.data.polygons.foreach_set('use_smooth',[False]*len(c.data.polygons)); L.append(c)
    if label: L.append(box(0,-.425,1.0,1.0,.012,.42,M.paper,.004)); L.append(text(label,'Poppins-Medium.ttf',.17,M.ink,(0,-.435,1.0),space=1.15))
    return L
# ---------- décante : tube en verre, col doré, capot noir ----------
def vapo(fill=.78,cap=True,label=True,liqm=None,capm=None):
    H=2.0; R=.46
    L=[lathe('ext',rnd([(0,0),(R,0),(R,H),(.30,H+.12),(.30,H+.2),(.25,H+.2),(.25,H+.1),(R-.055,H-.03),(R-.055,.15),(0,.13)],.05),M.glass)]
    if fill>0: t=.15+(H-.25)*fill; L.append(lathe('jus',rnd([(0,.136),(R-.058,.156),(R-.058,t),(0,t-.004)],.012),liqm or M.liq))
    L.append(lathe('col',rnd([(0,H+.1),(.345,H+.1),(.345,H+.33),(0,H+.33)],.02),M.gold)); L.append(lathe('tube',[(0,.18),(.018,.18),(.018,H+.1),(0,H+.1)],M.tube,16))
    if cap: L.append(lathe('capot',rnd([(0,H+.33),(.335,H+.33),(.335,H+.98),(0,H+.98)],.03),capm or M.black))
    else: L.append(lathe('pompe',rnd([(0,H+.33),(.13,H+.33),(.13,H+.42),(.215,H+.42),(.215,H+.66),(0,H+.67)],.02),M.gold)); b=lathe('buse',[(0,0),(.035,0),(.035,.02),(0,.02)],M.black,24); b.rotation_euler=(math.pi/2,0,0); b.location=(0,-.206,H+.55); L.append(b)
    if label:
        n=40; a0=1.15; V=[]; r=R+.004
        for z in(.55,1.32): V+=[(r*math.sin(-a0+2*a0*i/n),-r*math.cos(-a0+2*a0*i/n),z) for i in range(n+1)]
        L.append(obj('etiq',V,[(i,i+1,i+n+2,i+n+1) for i in range(n)],M.paper,True))
        for s,f,sz,z,mm in(('IMAGINATION','Poppins-Bold.ttf',.098,1.06,M.ink),('DÉCANTE 50 ML','Poppins-Medium.ttf',.068,.84,M.brown)):
            t=text(s,f,sz,mm,(0,0,0),ext=0); t.data.resolution_u=3; dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(t.evaluated_get(dg)); bpy.data.objects.remove(t)
            import bmesh; bm=bmesh.new(); bm.from_mesh(me); [bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(x/40,0,0),plane_no=(1,0,0)) for x in range(-20,21)]; bm.to_mesh(me); bm.free()
            for v in me.vertices: a=v.co.x/r; zz=v.co.y; v.co=((r+.003)*math.sin(a),-(r+.003)*math.cos(a),z+zz)
            me.materials.clear(); me.materials.append(mm); o=bpy.data.objects.new('tt',me); bpy.context.collection.objects.link(o); L.append(o)
    return L
def stage(back=(.05,.032,.022),floor=True,glowp=260,glowcol=(1,.62,.30),bz=1.6):
    # plateau de marbre noir + mur sombre éclairé par un halo chaud
    if floor: f=obj('sol',[(-30,-14,0),(30,-14,0),(30,9,0),(-30,9,0)],[(0,1,2,3)],M.marble)
    m=mat('mur',back,.9); noise_bump(m,1.5,.05); obj('mur',[(-30,7,-6),(30,7,-6),(30,7,24),(-30,7,24)],[(0,1,2,3)],m)
    if glowp: area((0,3.2,bz),(0,7,bz+.6),1.6,glowp,glowcol)
def lights(k=1.0):
    area((-3.6,-2.2,4.2),(0,0,1.2),1.1,330*k,(1,.95,.88),sy=4.5); area((3.8,-.6,3.0),(0,0,1.2),.6,240*k,(1,.86,.68),sy=4.5); area((0,1.8,6.5),(0,0,.8),2.4,260*k,(1,.9,.78)); area((0,-7,5),(0,0,1.3),4,110*k,(1,.94,.88))
def render(path): bpy.context.scene.render.image_settings.file_format='PNG'; bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
# ---------- ingrédients et accessoires ----------
def citrus(R=.5,half=True):
    # bergamote : écorce granuleuse, tranche avec quartiers et pulpe
    pe=mat('ecorce',(.42,.46,.04),.32,coat=.25); noise_bump(pe,26,.35,(.62,.55,.05),.02)
    if not half: o=lathe('fruit',[(R*math.sin(a),-R*1.04*math.cos(a)*(1+.10*max(0,-math.cos(a))**9)) for a in [i/40*math.pi for i in range(41)]],pe); o.location=(0,0,R); return [o]
    L=[lathe('demi',[(R*math.sin(a),-R*math.cos(a)) for a in [i/24*math.pi/2 for i in range(25)]],pe)]
    m=mat('pulpe',(.8,.8,.5),.22,coat=.5); n=m.node_tree; N=n.nodes.new; lk=n.links.new; p=n.nodes['Principled BSDF']
    tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); lk(tc.outputs['Object'],sp.inputs[0])
    def ma(op,a,b=None):
        q=N('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: lk(v,q.inputs[i])
        return q.outputs[0]
    r=ma('DIVIDE',ma('SQRT',ma('ADD',ma('MULTIPLY',sp.outputs[0],sp.outputs[0]),ma('MULTIPLY',sp.outputs[1],sp.outputs[1]))),R); an=ma('ARCTAN2',sp.outputs[1],sp.outputs[0])
    seg=ma('ABSOLUTE',ma('SINE',ma('MULTIPLY',an,5)))                       # 10 quartiers
    wall=ma('MULTIPLY',seg,r); inn=ma('MULTIPLY',ma('GREATER_THAN',wall,.085),ma('MULTIPLY',ma('LESS_THAN',r,.86),ma('GREATER_THAN',r,.07)))
    t=N('ShaderNodeTexNoise'); t.inputs['Detail'].default_value=5; mp=N('ShaderNodeCombineXYZ'); lk(ma('MULTIPLY',an,16),mp.inputs[0]); lk(ma('MULTIPLY',r,3.5),mp.inputs[1]); lk(mp.outputs[0],t.inputs['Vector']); t.inputs['Scale'].default_value=1.4
    cr=N('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(.50,.54,.05,1); cr.color_ramp.elements[1].color=(.80,.79,.28,1); cr.color_ramp.elements[0].position=.32; cr.color_ramp.elements[1].position=.66; lk(t.outputs[0],cr.inputs[0])
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; lk(inn,mx.inputs[0]); mx.inputs[6].default_value=(.86,.84,.62,1); lk(cr.outputs[0],mx.inputs[7]); lk(mx.outputs[2],p.inputs['Base Color'])
    b=N('ShaderNodeBump'); b.inputs['Strength'].default_value=.45; b.inputs['Distance'].default_value=.02; lk(ma('MULTIPLY',t.outputs[0],inn),b.inputs['Height']); lk(b.outputs[0],p.inputs['Normal'])
    p.inputs['Subsurface Weight'].default_value=.25; p.inputs['Subsurface Radius'].default_value=(.1,.1,.04)
    L.append(lathe('face',[(0,.004),(R*.5,.004),(R*.97,.003),(R,-.004)],m)); return L
def ginger(s=1):
    m=mat('gingembre',(.30,.165,.065),.7); noise_bump(m,7,.8,(.60,.40,.19),.05,(1,1,5)); m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.1
    mb=bpy.data.metaballs.new('g'); mb.resolution=.045; mb.render_resolution=.03; mb.threshold=.35; o=bpy.data.objects.new('g',mb); bpy.context.collection.objects.link(o)
    for a,b,r0,r1 in (((-.8,0,.2),(.7,.05,.22),.20,.21),((-.35,0,.25),(-.62,-.08,.66),.17,.12),((.12,0,.25),(.06,.05,.80),.17,.13),((.06,.05,.72),(.34,.0,.98),.12,.09),((.6,0,.2),(1.02,-.12,.50),.17,.11),((-.75,0,.2),(-1.15,-.2,.16),.17,.12),((.4,0,.2),(.55,-.42,.16),.16,.12)):
        for i in range(10): u=i/9; e=mb.elements.new(); e.co=[a[k]+(b[k]-a[k])*u for k in range(3)]; e.radius=(r0+(r1-r0)*u)*1.45*(1+.11*math.sin(i*2.6+a[0]*5))
    mb.materials.append(m); o.scale=(s,s,s); return [o]
def tealeaves(n=170,cx=0,cy=0,r=.55,seed=2):
    rg=random.Random(seed); m=mat('the',(.022,.012,.007),.6); noise_bump(m,60,.5,(.075,.038,.018)); L=[]
    for q in range(n):
        ln,wd,tw=.10+rg.random()*.17,.012+rg.random()*.016,rg.uniform(3,8); V=[];F=[]; k=12; bend=rg.uniform(-1.1,1.1)
        for i in range(k+1):
            u=i/k-.5; w=wd*math.sin(math.pi*(i+.5)/(k+1))**.5
            for j in range(5): a=j/5*6.283+u*tw; V.append((u*ln,math.cos(a)*w+bend*u*u*ln,math.sin(a)*w*.55))
        F=[(i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(k) for j in range(5)]; o=obj('f',V,F,m,True); a=rg.random()*6.283; d=r*math.sqrt(rg.random()); h=max(0,(1-d/r))*.24
        o.location=(cx+d*math.cos(a),cy+d*math.sin(a)*.8,.025+h*rg.random()**.5); o.rotation_euler=(rg.uniform(-.4,.4),rg.uniform(-.5,.5),rg.random()*6.283); L.append(o)
    return L
def syringe(vol=.6):
    # aiguille vers le bas, pointe en z=0
    L=[lathe('aig',[(0,0),(.012,.03),(.018,.9),(0,.9)],M.steel,20),lathe('embase',rnd([(0,.86),(.05,.86),(.085,1.12),(0,1.12)],.02),M.gold),lathe('corps',rnd([(.0,1.1),(.10,1.12),(.23,1.24),(.23,2.55),(.33,2.55),(.33,2.60),(.205,2.60),(.205,1.27),(0,1.18)],.02),M.glass)]
    zt=1.30+1.05*vol; L.append(lathe('jus',[(0,1.20),(.20,1.28),(.20,zt),(0,zt)],M.liq)); L.append(lathe('joint',rnd([(0,zt),(.203,zt),(.203,zt+.10),(0,zt+.10)],.02),M.black)); L.append(lathe('tige',[(0,zt+.1),(.045,zt+.1),(.045,zt+1.42),(0,zt+1.42)],M.steel,32)); L.append(lathe('pouce',rnd([(0,zt+1.4),(.21,zt+1.4),(.21,zt+1.47),(0,zt+1.47)],.02),M.gold))
    m=mat('grad',(.95,.93,.88),.4,emit=.25)
    for i in range(9): L.append(box(.0,-.236,1.38+i*.12,.13 if i%4==0 else .08,.003,.010,m,0))
    return L
def pedestal(x,y,r,h,m): return lathe('socle',rnd([(0,0),(r,0),(r,h),(0,h)],.03),m,128,(x,y,0))

def halowall(halos,base=(.030,.018,.013),col=(1,.76,.50)):
    # mur du fond : halos lumineux doux (x, z, rayon, force) qui éclairent le verre et le parfum par derrière
    m=mat('halo',base,.95); n=m.node_tree; N=n.nodes.new; lk=n.links.new; g=N('ShaderNodeNewGeometry'); tot=None
    for x,z,r,f in halos:
        v=N('ShaderNodeVectorMath'); v.operation='DISTANCE'; lk(g.outputs['Position'],v.inputs[0]); v.inputs[1].default_value=(x,7,z)
        a=N('ShaderNodeMath'); a.operation='DIVIDE'; lk(v.outputs['Value'],a.inputs[0]); a.inputs[1].default_value=r
        b=N('ShaderNodeMath'); b.operation='POWER'; lk(a.outputs[0],b.inputs[0]); b.inputs[1].default_value=2
        c=N('ShaderNodeMath'); c.operation='MULTIPLY'; lk(b.outputs[0],c.inputs[0]); c.inputs[1].default_value=-1
        e=N('ShaderNodeMath'); e.operation='EXPONENT'; lk(c.outputs[0],e.inputs[0]); h=N('ShaderNodeMath'); h.operation='MULTIPLY'; lk(e.outputs[0],h.inputs[0]); h.inputs[1].default_value=f
        if tot is None: tot=h.outputs[0]
        else: q=N('ShaderNodeMath'); q.operation='ADD'; lk(tot,q.inputs[0]); lk(h.outputs[0],q.inputs[1]); tot=q.outputs[0]
    P=n.nodes['Principled BSDF']; P.inputs['Emission Color'].default_value=(*col,1); lk(tot,P.inputs['Emission Strength'])
    obj('mur2',[(-30,6.99,-6),(30,6.99,-6),(30,6.99,24),(-30,6.99,24)],[(0,1,2,3)],m)
