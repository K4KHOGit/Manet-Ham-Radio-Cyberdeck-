from base2 import *
def ft(s,Yf,X=47):   # corner foot; Yf<0 front, >0 rear
    t=1 if Yf>0 else -1;Y=abs(Yf)
    pad=[(26,Y),(X-6,Y),(X,Y-6),(X,14),(30,14),(26,18)]
    top=[(24,24),(35.5,24),(40,19.5),(40,11),(28,11),(24,16)]
    return hull(np.array([(s*x,t*y,z) for x,y,z in lay(pad,0)+lay(pad,3)+lay(top,0)+lay(top,22)]))
parts=[at(outf,H-1,0),frus(outf,H-1,outf.buffer(-1),H)]+[ft(s,y) for s in(1,-1) for y in(-46,35)]
dip=[(-19,H+1),(-19,H),(-12,H-7),(12,H-7),(19,H),(19,H+1)]
cuts=[at(sock,DEPTH+5,RISE),frus(sock,H-1.2,sock.buffer(1.2),H+.01),
  prism_y([(-16,-1),(-16,0),(-7,9),(7,9),(16,0),(16,-1)],-70,70),
  prism_x([(-9,-1),(-9,0),(-3,6),(3,6),(9,0),(9,-1)],-90,90),prism_y(dip,-60,60)]
for s in(1,-1):cuts+=[ycyl(1.7,15,40,s*29.58,RISE+10),ycyl(3.2,23.6,60,s*29.58,RISE+10)]
b=D([U(parts)]+cuts);b.merge_vertices();n='MANET_V3_feet_standalone_17mm.stl';b.export(n);b=trimesh.load(n)
print(b.extents.round(2),b.bounds.round(2).tolist(),'wt',b.is_watertight,b.is_winding_consistent,'bodies',len(b.split()),'cm3',round(b.volume/1e3,1))
r=b.ray.intersects_location([[0,0,60]],[[0,0,-1]])[0];print('seat',r[:,2].max())
import cv2;from ren import rend
g=(120,118,115);t=(120,165,195);it=[(b,g)]
for f in('MANET_V3_D6_shell_lower','MANET_V3_D6_shell_upper','MANET_V3_battery_cover','MANET_V3_electronics_cover','MANET_V3_bezel','MANET_V3_bezel_bottom','MANET_V3_D7_cap'):
    m=trimesh.load(A+f+'.stl');m.apply_translation([0,0,RISE+.01+(280 if 'cap' in f else 0)]);it.append((m,t));print(f,'clash',round(I([b,m]).volume,3))
nn=b.face_normals;c=b.triangles_center;k=(nn[:,2]<-.72)&(c[:,2]>.01)
print({float(z):round(float(b.area_faces[k&(abs(c[:,2]-z)<.06)].sum())) for z in np.unique(c[k,2].round(1))})
cv2.imwrite('MANET_V3_feet_standalone_preview.png',np.hstack([rend([(b,g)],30,33),rend(it,28,12),rend(it,90,3)]))
