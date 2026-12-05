# v1.4 — reforço do casco superior para impressão em PLA
import trimesh, numpy as np, manifold3d as mf
from shapely.geometry import Point
def M(m): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices,np.float32),tri_verts=np.asarray(m.faces,np.uint32)))
def T(m): r=m.to_mesh(); return trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts)

STICK=(0,-11); CLEAR_D=56.0     # zona livre da alavanca (tampo original de 3 mm) — ajustar com a alavanca na mão
WELLS=[(-27.9,39.9),(27.9,39.9)]; WELL_R=19.0   # mantém a espessura original nos botões
EXTRA=2.0                        # tampo passa de 3 para 5 mm fora da zona livre
BOSSES=[(-35,19),(35,19),(0,-47)]
INS_D=4.0; INS_DEPTH=6.0         # furo para inserto térmico M3 (Ø4,0 x 6 mm)

top=trimesh.load('top_ringo_badge_model.stl'); top.merge_vertices()
s=top.section(plane_origin=[0,0,8.5],plane_normal=[0,0,1]); T4=np.eye(4); T4[2,3]=8.5
s2,_=s.to_2D(T4)
outer=max(s2.polygons_full,key=lambda q:q.area)
inner=max([trimesh.path.polygons.Polygon(h) for h in outer.interiors],key=lambda q:q.area)
reg=inner.buffer(0.3).difference(Point(*STICK).buffer(CLEAR_D/2,resolution=64))
for w in WELLS: reg=reg.difference(Point(*w).buffer(WELL_R,resolution=64))
geoms=[reg] if reg.geom_type=='Polygon' else list(reg.geoms)
add=None
for g in geoms:
    e=trimesh.creation.extrude_polygon(g,EXTRA+0.2); e.apply_translation([0,0,9.5-EXTRA])
    add=M(e) if add is None else add+M(e)
res=M(top)+add
for (x,y) in BOSSES:
    c=trimesh.creation.cylinder(radius=INS_D/2,height=INS_DEPTH+1,sections=64)
    c.apply_translation([x,y,-12.5-0.5+(INS_DEPTH+1)/2]); res=res-M(c)
out=T(res); print('watertight',out.is_watertight)
out.export('top_v14_model.stl')
R=trimesh.transformations.rotation_matrix(np.pi,[0,1,0])
pr=out.copy(); pr.apply_transform(R); pr.apply_translation([0,0,-pr.bounds[0][2]])
pr.export('C64_Joystick_Top_Ringo_print.stl')
