import numpy as np

# ------------------------------------------------------------------------------
# Global variable for timestamping
time = 0

# ------------------------------------------------------------------------------
# The Vertex class
class Vertex:
    def __init__(self, label, color='WHITE', predec=None):
        self.label = label
        self.color = color
        self.predec = predec
        self.d = 0  
        self.f = 0

# ------------------------------------------------------------------------------
# The DFS-Visit function
def DFS_Visit(V, adj, start):
    global time
    stack = [start]

# Solve with stack instead of recursive function
    while len(stack)!=0:
        a = stack[-1]          
        u = V[a]      
        if u.color == 'WHITE':  
            time = time + 1
            u.d = time
            u.color = 'GRAY'
        
        visit_neighbors = 1              # When all neighbors have been visited
        for k, akmi in enumerate(adj[a]):
            if akmi == 1:
                v = V[k]
                if v.color == 'WHITE':  
                    v.predec = u
                    stack.append(k)
                    visit_neighbors = 0
                    break
        
        if visit_neighbors == 1: 
            stack.remove(stack[-1])
            time = time + 1
            u.f = time
            u.color = 'BLACK'

# ------------------------------------------------------------------------------
# Converts an adjacency list in adjacenxy matrix
def adj_mtrx(L):     
    v = list(L.keys())
    n = len(v)
    v_map = {}
    for i, k in enumerate(v):
        v_map[k] = i
    adj_mtrx = np.zeros((n, n))
    for prdc, nbr in L.items():
        for neighbor in nbr:
            adj_mtrx[v_map[prdc], v_map[neighbor]] = 1
    return adj_mtrx, v

# ------------------------------------------------------------------------------
# The input graph
adj_list = {
    'u': ['v', 'x'],
    'v': ['y'],
    'w': ['y', 'z'],
    'x': ['v'],
    'y': ['x'],
    'z': ['z']
}

#-------------------------------------------------------------------------------
# Convert to adjacency matrix
adj_matrix, v = adj_mtrx(adj_list)

# ------------------------------------------------------------------------------
# Initialize the vertices
V = {}
for i, label in enumerate(v) : 
    V[i] = Vertex(label)

# ------------------------------------------------------------------------------
# Do DFS traversal
for i in V.keys():
    u = V[i]
    if u.color == 'WHITE':
        DFS_Visit(V, adj_matrix, i)

# ------------------------------------------------------------------------------
for v in V.keys():
    u = V[v]
    print(f'Vertex: {u.label}  Times: {u.d}/{u.f}')