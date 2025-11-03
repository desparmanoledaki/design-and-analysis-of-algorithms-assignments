import math
from numpy import random
import time
class Array_Seq:
    def __init__(self):
        self.A = []
        self.size = 0
    
    def __len__(self): return self.size
    
    def __str__(self): return f"{self.A}"
    
    def __iter__(self): yield from self.A[:]
    
    def build(self, X):
        self.A = [a for a in X]
        self.size = len(self.A)
    
    def get_at(self, i): return self.A[i]
    def set_at(self, i, x): self.A[i] = x
    
    def _copy_fwd(self, i, n, A, j):
        for k in range(n):
            A[j+k] = self.A[i+k]
    def _copy_bwd(self, i, n, A, j):
        for k in range(n-1,-1,-1):
            A[j+k] = self.A[i+k]
    
    def insert_at(self, i, x):
        n = len(self)
        A=[None]*(n+1)
        self._copy_fwd(0, i, A, 0)
        A[i] = x
        self._copy_fwd(i, n-1-i, A, i+1)
        self.build(A)
   
    def delete_at(self, i):
        n = len(self)
        A =[None]*(n-1)
        self._copy_fwd(0, i, A, 0)
        x = self.A[i]
        self._copy_fwd(i+1, n-1-i, A, i)
        self.build(A)
        return x
    
    def insert_first(self, x): self.insert_at(0, x)
    def delete_first(self): return self.delete_at(0)
    def insert_last(self, x):
        self.insert_at(len(self), x)
    def delete_last(self):
        return self.delete_at(len(self)-1)
    
    def exchange_at(self,i,j):
        self.A[i],self.A[j]=self.A[j],self.A[i]


#define merge sort and merge sort reverse using properties of class Array_Seq 
def Merge(A,p,q,r):
   n_1=q-p+1
   n_2=r-q
   L=Array_Seq()
   R=Array_Seq()
  
   for i in range(0,n_1):
       L.insert_at(i, A.get_at(p+i))
   
   for i in range(0,n_2):
       R.insert_at(i, A.get_at(q+i+1))
    
   L.insert_last(math.inf)
   R.insert_last(math.inf)
   
   i,j=0,0

   for k in range(p,r+1):
       if L.get_at(i)<=R.get_at(j):
           A.set_at(k,L.get_at(i))
           i+=1
       else:
           A.set_at(k,R.get_at(j))
           j+=1
   return A

def Merge_sort(A,p,r):
    if p<r:
        q=math.floor((p+r)/2)
        Merge_sort(A,p,q)
        Merge_sort(A,q+1,r)
        Merge(A,p,q,r)
    return A

def Merge_reverse(A,p,q,r):
    n_1=q-p+1
    n_2=r-q
    L=Array_Seq()
    R=Array_Seq()
   
    for i in range(0,n_1):
        L.insert_at(i, A.get_at(p+i))
    
    for i in range(0,n_2):
        R.insert_at(i, A.get_at(q+i+1))
     
    L.insert_last(-math.inf)
    R.insert_last(-math.inf)
    
    i,j=0,0

    for k in range(p,r+1):
        if L.get_at(i)>=R.get_at(j):
            A.set_at(k,L.get_at(i))
            i+=1
        else:
            A.set_at(k,R.get_at(j))
            j+=1
    return A

def Merge_sort_reverse(A,p,r):
     if p<r:
         q=math.floor((p+r)/2)
         Merge_sort_reverse(A,p,q)
         Merge_sort_reverse(A,q+1,r)
         Merge_reverse(A,p,q,r)
     return A


#define heap sort and heap sort reverse using properties of Array_Seq
def parent(i):
    return math.floor(i/2)
def left(i):
    return 2*i
def right(i):
    return 2*i+1

def max_heapify(A,i,n):
    l=left(i)
    r=right(i)
    if l<n and A.get_at(l)>A.get_at(i):
        largest=l
    else:
        largest=i
    if r<n and A.get_at(r)>A.get_at(largest):
        largest=r
        
    if largest!=i:
        A.exchange_at(i,largest)
        max_heapify(A,largest,n)

def build_max_heap(A,n):
    for i in range(math.floor(n/2),-1,-1):
        max_heapify(A,i,n)

def heapsort(A,n):
    build_max_heap(A,n)
    for i in range(n-1,0,-1):
        A.exchange_at(0,i)
        max_heapify(A,0,i)
    return A

def min_heapify(A,i,n):
    l=left(i)
    r=right(i)
    if l<n and A.get_at(l)<A.get_at(i):
        smallest=l
    else:
        smallest=i
    if r<n and A.get_at(r)<A.get_at(smallest):
        smallest=r
        
    if smallest!=i:
        A.exchange_at(i,smallest)
        min_heapify(A,smallest,n)

def build_min_heap(A,n):
    for i in range(math.floor(n/2),-1,-1):
        min_heapify(A,i,n)

def heapsort_reverse(A,n):
    build_min_heap(A,n)
    for i in range(n-1,0,-1):
        A.exchange_at(0,i)
        min_heapify(A,0,i)
    return A


#define insertion and insertion sort reverse sort using the properties of Array_Seq
def insertion_sort(A,n):
    for j in range(1,n):
        key=A.get_at(j)
        i=j-1
        while i>=0 and A.get_at(i)>key:
            A.set_at(i+1,A.get_at(i))
            i-=1
        A.set_at(i+1,key)  
    return A

def insertion_sort_reverse(A,n):
    for j in range(1,n):
        key=A.get_at(j)
        i=j-1
        while i>=0 and A.get_at(i)<key:
            A.set_at(i+1,A.get_at(i))
            i-=1
        A.set_at(i+1,key)  
    return A

#compare the time that took for each sort to sort the list
for i in [100,200,400,800,1600,3200,6400]:
    x1,x2,x3,x4,x5,x6=0,0,0,0,0,0
    print('The time that took to sort a list of',i,'elements:\n')
    X=random.randint(0,10**5,i)
    A=Array_Seq()
    for _ in range(5):
        
        A.build(X)
        
        start1=time.time()
        Merge_sort(A,0,A.__len__()-1)
        end1=time.time()
        x1+=(end1-start1)

        A.build(X)
       
        start2=time.time()
        heapsort(A,A.__len__())
        end2=time.time()
        x2+=(end2-start2)
       
        A.build(X)
        
        start3=time.time()
        insertion_sort(A,A.__len__())
        end3=time.time()
        x3+=(end3-start3)
        
        A.build(X)
       
        start4=time.time()
        Merge_sort_reverse(A,0,A.__len__()-1)
        end4=time.time()
        x4+=(end4-start4)
       
        A.build(X)
        
        start5=time.time()
        heapsort_reverse(A,A.__len__())
        end5=time.time()
        x5+=(end5-start5)
        
        A.build(X)
        
        start6=time.time()
        insertion_sort_reverse(A,A.__len__())
        end6=time.time()
        x6+=(end6-start6)
        
    print('with the Merge Sort is',x1/5,'seconds')   
    print('with the Heapsort is',x2/5,'seconds')
    print('with the Insertion Sort is',x3/5,'seconds')
    print('with the Merge Sort Reverse is',x4/5,'seconds')   
    print('with the Heapsort Reverse is',x5/5,'seconds')
    print('with the Insertion Sort Reverse is',x6/5,'seconds\n')