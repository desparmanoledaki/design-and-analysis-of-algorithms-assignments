import numpy as np
import random

def Length_LCS(X,Y,m,n):
    c=np.zeros((m+1,n+1))
    b=np.zeros((m+1,n+1))
    for i in range(1,m+1):
        for j in range(1,n+1):
            if X[i-1]==Y[j-1]:
                c[i,j]=c[i-1,j-1]+1
                b[i,j]=0 
            elif c[i-1,j]>=c[i,j-1]:
                c[i,j]=c[i-1,j]
                b[i,j]=1  
            else:
                c[i,j]=c[i,j-1]
                b[i,j]=2
    return b

def PrintLCS(b,X,i,j):
    if i==0 or j==0:
        return []
    elif b[i,j]==0:
        return PrintLCS(b,X,i-1,j-1)+[X[i-1]]
    elif b[i,j]==1:
        return PrintLCS(b,X,i-1,j)
    else:
        return PrintLCS(b,X,i,j-1) 
    
#creates the list of the indices of the coordinates     
def coordinate_x_seq(listcoordinates,n):
    a=[]
    for i in range(-n,n+1):
        a.append(listcoordinates.index(i)+1)
    return a

n=random.randint(0,10)        
x=random.sample(range(-n,n+1),2*n+1)
y=random.sample(range(-n,n+1),2*n+1)

X=coordinate_x_seq(x,n)
Y=coordinate_x_seq(y,n)

b=Length_LCS(X,Y,len(X),len(Y))
Print=PrintLCS(b,X,len(X),len(Y))
print( f'Ο μέγιστος αριθμός μη τεμνόμενων ευθύγραμμων τμημάτων είναι {len(Print)} για τις x-συντεταγμένες {x} και {y} με y-συντεταγμένη 1 και -1 αντίστοιχα.')