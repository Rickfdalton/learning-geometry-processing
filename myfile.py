import gpytoolbox as gpy
import polyscope as ps
import numpy as np
import scipy as sp

# V, F = gpy.read_mesh("006_shading_perspective/data/spot_low_resolution.obj")
# centers = (V[F[:,0],:] + V[F[:,1],:] + V[F[:,2],:])/3.
# f = centers[:,0]**2 + centers[:,1]**2 + centers[:,2]**2
# f = V[:,2]
# ps.init()
# ps_spot=ps.register_surface_mesh("spot",V,F, smooth_shade=True, material="candy")
# ps_spot.add_scalar_quantity("f", f, cmap="reds", enabled=True)
# ps.set_view_projection_mode("orthographic")
# ps.set_ground_plane_mode("shadow_only")
# ps.set_shadow_darkness(0.7)
# ps.show()

# V,F = gpy.regular_square_mesh(2)
# ps.init()
# ps_square = ps.register_surface_mesh("square", V, F, smooth_shade=True, material="candy")
# ps.set_view_projection_mode("perspective")
# ps.set_ground_plane_mode("shadow_only")
# ps.show()

# computing boundary

V = np.array([[0,0],[0.5,0],[0,0.5],[-0.5,0],[0,-0.5 ], [0.5,0.5],[-0.5,0.5],[-0.5,-0.5],[0.5,-0.5]])
F = np.array([[0,1,2],[2,3,0],[3,4,0],[0,4,1],[2,1,5],[2,6,3],[3,7,4],[4,8,1]])

print("V:", V)
print("F:", F)

boundary_edges= gpy.boundary_edges(F)
print("boundary edges:", boundary_edges)

boundary_vertices = gpy.boundary_vertices(F)
print("boundary vertices:", boundary_vertices)

# custom implementation of get boundary edges function
def get_boundary_edges(f):
    edges = []
    boundary_edges = []
    alone_vertices= []
    boundary_edges = []
    for i in f:
        a,b,c = i
        edges.append({a,b})
        edges.append({b,c})
        edges.append({a,c})
    for i in edges:
        if (edges.count(i)==1):
            boundary_edges.append(list(i))
    return boundary_edges

# custom implementation of get boundary faces/triangles function
def get_boundary_faces(f):
    faces = list(f)
    boundary_edges = get_boundary_edges(f)
    boundary_faces= []
    for i in faces:
        a,b,c = i
        if [a,b] in boundary_edges or [b,a] in boundary_edges or [a,c] in boundary_edges or [c,a] in boundary_edges or [b,c] in boundary_edges or [c,b] in boundary_edges :
            boundary_faces.append(i)
    return boundary_faces

# implementation of get boundary length
def get_boundary_length(v,f):
   edge_vector_array= v[f[:,0]] - v[f[:,1]]
   norms =np.linalg.norm(edge_vector_array, axis= 1)
   return norms.sum()


bdry_edges = np.array(get_boundary_edges(F))
bdry_faces = np.array(get_boundary_faces(F))

print(bdry_edges, bdry_faces)
print(get_boundary_length(V,bdry_edges))