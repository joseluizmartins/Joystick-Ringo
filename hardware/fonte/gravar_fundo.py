# Grava o texto (txt.stl, gerado por fundo_texto.scad no OpenSCAD) no fundo
import trimesh, numpy as np, manifold3d as mf
def M(m): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices,np.float32),tri_verts=np.asarray(m.faces,np.uint32)))
b=trimesh.load('C64_Joystick_Bottom_print.stl'); b.merge_vertices()
t=trimesh.load('txt.stl'); t.merge_vertices()
r=(M(b)-M(t)).to_mesh()
trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts).export('C64_Joystick_Bottom_RetroLABS_print.stl')
