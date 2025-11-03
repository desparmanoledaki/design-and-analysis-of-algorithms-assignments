import numpy as np
# Define infinity as:
oo = np.iinfo(np.int32).max

# ------------------------------------------------------------------------------
# The Queue class

class Queue:
    def __init__(self, size=150):
        self.queue = [None] * size
        self.size  = size
        self.head  = 1
        self.tail  = 1

    def Enqueue(self, item):
        self.queue[self.tail] = item
        if self.tail == self.size:
            self.tail = 1
        else:
            self.tail += 1

    def Dequeue(self):
        item = self.queue[self.head]
        if self.head == self.size:
            self.head = 1
        else:
            self.head += 1
        return item

    def NotEmpty(self):
        return self.head != self.tail
# ------------------------------------------------------------------------------
# The Vertex class

class Vertex:
    def __init__(self, label, color='WHITE', predec=None):
        self.label = label
        self.color = color
        self.dist = oo
        self.predec = predec
        
# ------------------------------------------------------------------------------
# Print shortest path
def PrintPath(s, v):
    if v.label == s.label:
        print(f'{s.label}', end=' ')
    elif v.predec == None:
        print(f'No path from {s.label} to {v.label}') 
    else:
        PrintPath(s, v.predec)
        print(f'{v.label}', end=' ')
    
#-------------------------------------------------------------------------------
#Knight moves
def knight_moves(x, y):
    return [ 
        (x+2,y-1), (x+2,y+1), (x+1,y+2), (x+1,y-2), 
        (x-2,y+1), (x-2,y-1), (x-1,y+2), (x-1,y-2) 
        ]

#-------------------------------------------------------------------------------
# Checks if position is valid
def isValid(x, y):
    return not (x < 0 or x > 7 or y < 0 or y > 7)

#-------------------------------------------------------------------------------
# BFS for knight moves
def BFS_knight_moves(start, end):
    # Vertex map of possible moves
    vdict = {}
    for i in range(8):
        for j in range(8):
            vdict[(i, j)] = Vertex((i, j))
            
    # Initialize the start vertex
    s = vdict[start]
    s.color = 'GRAY'
    s.dist = 0

    
    # Initialize the priority queue and enqueue the source vertex
    Q = Queue()
    Q.Enqueue(start)
    
    while Q.NotEmpty():
        u = Q.Dequeue()
        uvert = vdict[u]    
        for move_x, move_y in knight_moves(u[0], u[1]):
            if isValid(move_x, move_y):
                v = vdict[(move_x, move_y)]
                if v.color == 'WHITE':
                    v.color = 'GRAY'
                    v.dist = uvert.dist + 1
                    v.predec = uvert
                    Q.Enqueue((move_x, move_y))
        uvert.color = 'BLACK'
    return vdict

#-------------------------------------------------------------------------------
#Initailize conditions
start_square = eval(input('Enter the start square of the knight in form (x, y):'))
end_square = eval(input('Enter the square you want to go in form (x, y):'))

#-------------------------------------------------------------------------------        
#Minimum moves
min_moves = BFS_knight_moves(start_square, end_square)
print(f'Minimum moves from {start_square} to {end_square} : {min_moves[end_square].dist}')
# Print path from start to end
print("Path from start to end:")
PrintPath(min_moves[start_square], min_moves[end_square])
print()
