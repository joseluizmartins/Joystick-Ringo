# v1.8 — saída do cabo: entalhe antigo de ~9 mm fechado e furo de 7 mm dividido igualmente entre casco e fundo
# O casco termina em z=-12,5 e a parede externa do fundo em z=-14,5 (montado): centro do furo em z=-13,5,
# assim cada peça recebe 2,5 mm de abertura na face externa.
import trimesh, numpy as np, manifold3d as mf
def M(m): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices,np.float32),tri_verts=np.asarray(m.faces,np.uint32)))
def T(m): r=m.to_mesh(); return trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts)
def box(x0,x1,y0,y1,z0,z1):
    b=trimesh.creation.box(extents=[x1-x0,y1-y0,z1-z0]); b.apply_translation([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); return M(b)
FURO=7.0
def fix(mesh,seam,zlo,zhi):
    m=M(mesh)
    # 1) tapa o entalhe antigo copiando um trecho reto da mesma parede (x 6..18) para x -6..6
    chunk=m ^ box(6,18,48,62,zlo,zhi)
    filler=chunk.translate([-12,0,0])
    m=m+filler
    # 2) abre o furo novo de 5 mm, centrado na emenda casco/fundo
    cyl=trimesh.creation.cylinder(radius=FURO/2,height=20,sections=96)
    cyl.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])); cyl.apply_translation([0,55,seam])
    return T(m-M(cyl))
top=trimesh.load('top_model.stl'); top.merge_vertices()
bot=trimesh.load('Joystick_Ringo_v1.5/STL/C64_Joystick_Bottom_RetroLABS_print.stl'); bot.merge_vertices()
top2=fix(top,-13.5,-12.5,-6.0)      # casco superior (coordenadas do modelo; centro na emenda externa)
bot2=fix(bot,19.0,13.0,20.0)        # fundo (impressão: z=19 equivale a -13,5 montado)
print('watertight',top2.is_watertight,bot2.is_watertight)
top2.export('top_v18_cabo_model.stl')
R=trimesh.transformations.rotation_matrix(np.pi,[0,1,0])
tp=top2.copy(); tp.apply_transform(R); tp.apply_translation([0,0,-tp.bounds[0][2]])
tp.export('C64_Joystick_Top_Ringo_print.stl'); bot2.export('C64_Joystick_Bottom_RetroLABS_print.stl')
# conferência: abertura vertical em x=0 na parede traseira
def ray(m,o,d):
    loc,_,_=m.ray.intersects_location(np.array([o],float),np.array([d],float)); return sorted(np.round(loc[:,2],2).tolist())
print('casco, raio vertical no furo (x=0,y=57):',ray(top2,[0,57,10],[0,0,-1]))
print('fundo, raio vertical no furo (x=0,y=55.5):',ray(bot2,[0,55.5,30],[0,0,-1]))
for x in [-3,0,3]:
    print('x',x,'casco z-11:',ray(top2,[x,0,-11],[0,0,0]) if False else '', end='')
