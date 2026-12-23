import trimesh,numpy as np
from shapely.geometry import Polygon,box
from trimesh.creation import extrude_polygon as ex, cylinder
from trimesh.transformations import rotation_matrix as R
import os;_H=os.path.dirname(os.path.abspath(__file__))
A=os.path.join(_H,'..','stl','assembly','')
P=os.environ.get('DISCOVERY_P4_DIR','discovery_p4')+'/'  # only needed for the clash check
low=trimesh.load(A+'MANET_V3_D6_shell_lower.stl')
fp=Polygon(low.section([0,0,1],[0,0,1]).discrete[0][:,:2]).convex_hull
RISE,DEPTH,CLR,WALL=17.,15.,.35,3.6
H=RISE+DEPTH; FY=-20.95
sock=fp.buffer(CLR); outf=sock.buffer(WALL)
out=outf.intersection(box(-99,FY,99,99))
U=lambda l:trimesh.boolean.union(l,engine='manifold')
D=lambda l:trimesh.boolean.difference(l,engine='manifold')
I=lambda l:trimesh.boolean.intersection(l,engine='manifold')
def at(p,h,z):m=ex(p,h);m.apply_translation([0,0,z]);return m
hull=trimesh.convex.convex_hull
def frus(p0,z0,p1,z1):
    a=np.array(p0.exterior.coords);b=np.array(p1.exterior.coords)
    return hull(np.vstack([np.c_[a,np.full(len(a),z0)],np.c_[b,np.full(len(b),z1)]]))
def prism_y(p,y0,y1):
    m=ex(Polygon(p),y1-y0);m.apply_transform(R(np.pi/2,[1,0,0]));m.apply_translation([0,y1,0]);return m
def prism_x(p,x0,x1):
    m=ex(Polygon(p),x1-x0);m.vertices=np.c_[m.vertices[:,2]+x0,m.vertices[:,0],m.vertices[:,1]];m.fix_normals();return m
def ycyl(r,y0,y1,x,z):
    m=cylinder(radius=r,height=y1-y0,sections=64);m.apply_transform(R(np.pi/2,[1,0,0]));m.apply_translation([x,(y0+y1)/2,z]);return m
GAP=.65; XI=35.85+GAP            # clearance beside the Discovery+ case
def lay(pts,z):return [(x,y,z) for x,y in pts]
def front(s):
    X=47;pad=[(XI,-46),(X-4,-46),(X,-42),(X,-18),(X-3,-12),(XI,-12)]
    top=[(XI,-12),(40.2,-12),(40.2,-9),(XI,-9)]
    return hull(np.array([(s*x,y,z) for x,y,z in lay(pad,0)+lay(pad,3)+lay(top,0)+lay(top,22)]))
def rear(s):
    X,Y=47,35;pad=[(26,Y),(X-6,Y),(X,Y-6),(X,14),(30,14),(26,18)]
    top=[(26,24.5),(36,24.5),(40.2,20),(40.2,12),(30,12),(26,18)]
    return hull(np.array([(s*x,y,z) for x,y,z in lay(pad,0)+lay(pad,3)+lay(top,0)+lay(top,22)]))
block=at(out,H-1,0)
parts=[block,I([frus(outf,H-1,outf.buffer(-1),H),at(box(-99,FY,99,99),99,0)])]+[f(s) for s in(1,-1) for f in(front,rear)]
cuts=[at(sock,DEPTH+5,RISE),frus(sock,H-1.2,sock.buffer(1.2),H+.01),
  at(box(-35,-30,35,-10),50,RISE),                                  # open front so the Discovery+ sits flat
  prism_y([(-16,-1),(-16,0),(-7,9),(7,9),(16,0),(16,-1)],-13,60),   # rear arch
  prism_x([(-9,-1),(-9,0),(-3,6),(3,6),(9,0),(9,-1)],-90,90),       # side arches
  prism_y([(-19,H+1),(-19,H),(-12,H-7),(12,H-7),(19,H),(19,H+1)],0,60)]
for s in(1,-1):
    cuts+=[ycyl(1.7,15,40,s*29.58,RISE+10),ycyl(3.2,23.6,60,s*29.58,RISE+10)]
base=D([U(parts)]+cuts)
gauge=I([base,trimesh.creation.box(bounds=[[-60,-60,RISE+4],[60,60,RISE+9]])]);gauge=I([gauge,at(outf,99,0)]);gauge.apply_translation([0,0,-RISE-4])
for n,m in(('MANET_V3_base_17mm',base),('MANET_V3_base_17mm_fit_test',gauge)):
    m.merge_vertices();m.export(n+'.stl');m=trimesh.load(n+'.stl')
    print(n,m.extents.round(2),m.bounds.round(2).tolist(),'wt',m.is_watertight,m.is_winding_consistent,'bodies',len(m.split()),'cm3',round(m.volume/1e3,1))
def place(z0):
    o=[]
    for f,off,fl in((P+'DiscoveryPlus_P4_front.stl',0,0),(P+'DiscoveryPlus_P4_rear.stl',20.9,1)):
        m=trimesh.load(f);v=m.vertices.copy()
        if fl: v=np.c_[v[:,0],-v[:,1],20.9-v[:,2]]   # undo print flip: exterior face at 20.9
        m=trimesh.Trimesh(np.c_[-v[:,0],v[:,2]-41.85,v[:,1]+56+z0],m.faces);
        if m.volume<0:m.invert()
        o.append(m)
    return o
if __name__=='__main__':
    dp=place(0);print('disc',[m.bounds.round(2).tolist() for m in dp])
    for f in('MANET_V3_D6_shell_lower','MANET_V3_battery_cover','MANET_V3_bezel','MANET_V3_bezel_bottom'):
        m=trimesh.load(A+f+'.stl');m.apply_translation([0,0,RISE+.01])
        print(f,'clash',round(I([base,m]).volume,3),'disc clash',[round(I([d,m]).volume,3) for d in dp])
    print('disc/base',[round(I([base,d]).volume,3) for d in dp])
    n=base.face_normals;c=base.triangles_center;k=(n[:,2]<-.72)&(c[:,2]>.01)
    print('flat overhangs z:area',{float(z):round(float(base.area_faces[k&(abs(c[:,2]-z)<.06)].sum())) for z in np.unique(c[k,2].round(1))})
    fx=base.copy();s=fx.section([0,1,0],[0,FY-.01,0]);print('foot height at front plane',s.bounds[1,2].round(1))
    for cy in(-8,-15,-20):print(cy,'fwd',round(np.degrees(np.arctan((46+cy)/175)),1),'back',round(np.degrees(np.arctan((35-cy)/175)),1))
    import cv2;from ren import rend
    g=(120,118,115);t=(120,165,195);w=(200,140,70);it=[(base,g)]
    for f in('MANET_V3_D6_shell_lower','MANET_V3_D6_shell_upper','MANET_V3_battery_cover','MANET_V3_electronics_cover','MANET_V3_bezel','MANET_V3_bezel_bottom'):
        m=trimesh.load(A+f+'.stl');m.apply_translation([0,0,RISE]);it.append((m,t))
    m=trimesh.load(A+'MANET_V3_D7_cap.stl');m.apply_translation([0,0,280+RISE]);it.append((m,t))
    full=it+[(d,w) for d in dp]
    cv2.imwrite('a2.png',np.hstack([rend([(base,g)],30,35),rend([(base,g)],155,30),rend([(base,g)],35,-35)]))
    cv2.imwrite('b2.png',np.hstack([rend(full,28,12),rend(full,90,3),rend(it,150,12)]))
