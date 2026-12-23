import trimesh,numpy as np,cv2
import os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','stl','assembly','')
def rend(items,az,el,W=900,Hh=900,pad=40):
    a,e=np.radians([az,el]);d=np.array([np.cos(e)*np.sin(a),-np.cos(e)*np.cos(a),np.sin(e)])
    r=np.array([np.cos(a),np.sin(a),0]);u=np.cross(d,r);V=np.vstack([m.vertices for m,_ in items])
    x,y=V@r,V@u;s=min((W-2*pad)/np.ptp(x),(Hh-2*pad)/np.ptp(y));cx,cy=(x.max()+x.min())/2,(y.max()+y.min())/2
    img=np.full((Hh,W,3),238,np.uint8);zb=np.full((Hh,W),-1e9)
    l=d*.6+u*.7-r*.4;l/=np.linalg.norm(l)
    for m,c in items:
        k=m.face_normals@d>0
        for T,n in zip(m.triangles[k],m.face_normals[k]):
            px=np.c_[(T@r-cx)*s+W/2,Hh/2-(T@u-cy)*s];z=T@d
            x0,y0=np.maximum(np.floor(px.min(0)).astype(int),0);x1,y1=np.minimum(np.ceil(px.max(0)).astype(int)+1,[W,Hh])
            if x1<=x0 or y1<=y0:continue
            X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));(ax,ay),(bx,by),(qx,qy)=px
            D=(by-qy)*(ax-qx)+(qx-bx)*(ay-qy)
            if abs(D)<1e-9:continue
            w0=((by-qy)*(X-qx)+(qx-bx)*(Y-qy))/D;w1=((qy-ay)*(X-qx)+(ax-qx)*(Y-qy))/D;w2=1-w0-w1
            zz=w0*z[0]+w1*z[1]+w2*z[2];M=(w0>=-1e-3)&(w1>=-1e-3)&(w2>=-1e-3)&(zz>zb[y0:y1,x0:x1])
            zb[y0:y1,x0:x1][M]=zz[M];img[y0:y1,x0:x1][M]=np.clip(np.array(c)*(.35+.75*max(n@l,0)),0,255)
    return img
if __name__=='__main__':
    b=trimesh.load('MANET_V3_foot_base_20mm.stl');g=(120,118,115);t=(120,165,195)
    it=[(b,g)]
    for f in('MANET_V3_D6_shell_lower','MANET_V3_D6_shell_upper','MANET_V3_battery_cover','MANET_V3_electronics_cover','MANET_V3_bezel','MANET_V3_bezel_bottom'):
        m=trimesh.load(A+f+'.stl');m.apply_translation([0,0,20]);it.append((m,t))
    c=trimesh.load(A+'MANET_V3_D7_cap.stl');c.apply_translation([0,0,300]);it.append((c,t))
    cv2.imwrite('a.png',np.hstack([rend([(b,g)],30,30),rend([(b,g)],35,-35)]))
    cv2.imwrite('b.png',np.hstack([rend(it,28,12),rend(it,90,3)]))
