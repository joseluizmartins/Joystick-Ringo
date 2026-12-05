import trimesh, numpy as np, manifold3d as mf
from shapely.geometry import Polygon
top=trimesh.load('/home/claude/c64/top.stl'); top.merge_vertices()

RIB_CENTERS=[-3.0, 0.4, 3.8, 7.2]   # alturas (z do modelo original; topo em +12.5)
H=2.0          # altura de cada friso
P=0.8          # quanto o friso sai da parede
DZ=0.1
INSET=1.2      # quanto o friso penetra na parede (fusão)

def outer_poly(z):
    s=top.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
    T=np.eye(4); T[2,3]=z
    s2,_=s.to_2D(T)
    polys=[p for p in s2.polygons_closed if p is not None]
    return max(polys,key=lambda q:q.area).simplify(0.02)

def to_manifold(mesh):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(mesh.vertices,np.float32),
                               tri_verts=np.asarray(mesh.faces,np.uint32)))
def from_manifold(m):
    me=m.to_mesh(); return trimesh.Trimesh(me.vert_properties[:,:3],me.tri_verts)

def profile(t):   # t em [0,H]: rampa 45°, plano, rampa 45°
    return max(0.0,min(P, t, H-t))

pieces=[]
for zc in RIB_CENTERS:
    z0=zc-H/2
    for k in range(int(round(H/DZ))):
        zb=z0+k*DZ; zm=zb+DZ/2
        p=profile(zm-z0)
        if p<0.05: p=0.05
        op=outer_poly(zm)
        ring=op.buffer(p,join_style=1).difference(op.buffer(-INSET,join_style=1))
        geoms=[ring] if ring.geom_type=='Polygon' else list(ring.geoms)
        for g in geoms:
            ex=trimesh.creation.extrude_polygon(g,DZ+0.002)
            ex.apply_translation([0,0,zb-0.001])
            pieces.append(to_manifold(ex))
ribs=mf.Manifold.batch_boolean(pieces, mf.OpType.Add)
Y_END=21.0   # frisos param antes dos módulos dos botões (traseira)
clip=mf.Manifold.cube([200,Y_END+100,100]).translate([-100,-100,-50])
ribs=ribs^clip
res=to_manifold(top)+ribs
out=from_manifold(res)
print('watertight',out.is_watertight,'faces',len(out.faces),'bounds',out.bounds.round(2).tolist())
out.export('top_ringo_model.stl')
# orientação de impressão: igual ao original (topo na mesa)
R=trimesh.transformations.rotation_matrix(np.pi,[0,1,0])
pr=out.copy(); pr.apply_transform(R); pr.apply_translation([0,0,-pr.bounds[0][2]])
pr.export('C64_Joystick_Top_Ringo_print.stl')
