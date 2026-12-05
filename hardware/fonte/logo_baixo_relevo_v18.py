# v1.7/v1.8 — logotipo RetroLABS em baixo relevo direto no casco (substitui o badge encaixado)
import trimesh, numpy as np, manifold3d as mf, pickle
from shapely.geometry import LineString
from shapely import affinity
def M(m): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices,np.float32),tri_verts=np.asarray(m.faces,np.uint32)))
def T(m): r=m.to_mesh(); return trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts)
CX,CY = 18.0,-38.5        # centro (mesmo lugar do badge antigo)
LOGO_W = 34.7             # largura do logotipo (mm)
DEPTH  = 0.7              # profundidade do baixo relevo
ZTOP   = 12.5             # face de cima do casco
top=trimesh.load('top_v18_cabo_model.stl'); top.merge_vertices(); m=M(top)
# 1) fecha o rebaixo em cápsula do badge (34 x 11 mm, 1,2 mm)
cap=LineString([(-11.5,0),(11.5,0)]).buffer(5.7+0.1,resolution=64)
f=trimesh.creation.extrude_polygon(cap,1.3); f.apply_translation([CX,CY,ZTOP-1.3]); m=m+M(f)
# 2) grava o logotipo
g=pickle.load(open('logo_geom.pkl','rb'))
minx,miny,maxx,maxy=g.bounds; s=LOGO_W/(maxx-minx)
g=affinity.translate(g,-(minx+maxx)/2,-(miny+maxy)/2); g=affinity.scale(g,s,s,origin=(0,0)); g=affinity.translate(g,CX,CY)
cut=None
for poly in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
    e=trimesh.creation.extrude_polygon(poly,DEPTH+1); e.apply_translation([0,0,ZTOP-DEPTH]); cut=M(e) if cut is None else cut+M(e)
m=m-cut
out=T(m); out.merge_vertices(); print('watertight',out.is_watertight,'logo mm',round(LOGO_W,1),'x',round((maxy-miny)*s,1))
out.export('top_v18_model.stl')
R=trimesh.transformations.rotation_matrix(np.pi,[0,1,0])
pr=out.copy(); pr.apply_transform(R); pr.apply_translation([0,0,-pr.bounds[0][2]]); pr.export('C64_Joystick_Top_Ringo_print.stl')
