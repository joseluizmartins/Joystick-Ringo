import trimesh, numpy as np, manifold3d as mf
from shapely.geometry import LineString
def M(m): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices,np.float32),tri_verts=np.asarray(m.faces,np.uint32)))
def T(m): r=m.to_mesh(); return trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts)
CX,CY = 18.0,-38.5
BW,BH = 34,11; GAP=0.2; DEPTH=1.2
R=BH/2+GAP                                   # raio máximo: cápsula
p=LineString([(-(BW/2-BH/2),0),((BW/2-BH/2),0)]).buffer(R,resolution=64)
pk=trimesh.creation.extrude_polygon(p,DEPTH+2); pk.apply_translation([CX,CY,12.5-DEPTH])
top=trimesh.load('top_ringo_model.stl'); top.merge_vertices()
out=T(M(top)-M(pk)); print('top watertight',out.is_watertight)
out.export('top_ringo_badge_model.stl')
Rm=trimesh.transformations.rotation_matrix(np.pi,[0,1,0])
pr=out.copy(); pr.apply_transform(Rm); pr.apply_translation([0,0,-pr.bounds[0][2]])
pr.export('C64_Joystick_Top_Ringo_print.stl')
b=trimesh.load('badge_base.stl'); l=trimesh.load('badge_letters.stl')
T(M(b)+M(l)).export('RetroLABS_Badge.stl')
print('badge', trimesh.load('RetroLABS_Badge.stl').extents.round(2))
