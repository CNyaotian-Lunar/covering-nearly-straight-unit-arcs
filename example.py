"""Exact examples. Python 3.10+ standard library."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import prod

def turn(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def hull(points):
    pts=sorted(set(points))
    def side(seq):
        h=[]
        for v in seq:
            while len(h)>1 and turn(h[-2],h[-1],v)<=0:
                h.pop()
            h.append(v)
        return h[:-1]
    return tuple(side(pts)+side(reversed(pts)))

def representatives(n):
    shapes=set()
    def walk(path,rem):
        x,y=path[-1]
        if x==n:
            if y==0:
                shapes.add(hull(path))
            return
        if len(path)==10:
            return
        for h in range(1,n-x+1):
            for k in range(-n,n+1):
                cost=Q(k*k,h)
                if cost<=rem:
                    walk(path+[(x+h,y+k)],rem-cost)
    walk([(0,0)],Q(n))
    def orbit(p):
        return min(tuple(sorted((n-x if rev else x,sign*y) for x,y in p))
                   for rev,sign in product((0,1),(-1,1)))
    return sorted({orbit(p) for p in shapes if not any(
        p!=q and hull(p+q)==q for q in shapes)})

def poses(n,p):
    return Counter(tuple(sorted((a+(n-x if rev else x),(n-x)*b+x*d+sign*n*y)
                                for x,y in p))
                   for a,b,d in product(range(n+1),repeat=3)
                   for rev,sign in product((0,1),(-1,1)))

def twice(points):
    h=hull(points)
    return sum(turn((0,0),a,b) for a,b in zip(h,h[1:]+h[:1]))

for n in (2,4):
    reps=representatives(n)
    m=len(reps)
    print(n,reps,flush=True)
    hist=Counter()
    for config in product(*(poses(n,p).items() for p in reps)):
        vertices,weights=zip(*config)
        hist[twice(sum(vertices,()))]+=prod(weights)
    total=sum(hist.values())
    assert total==(4*(n+1)**3)**m
    print('placements',total,'min',min(hist),'count',hist[min(hist)],'bins',len(hist))
    power=m*n**3
    moment=sum(count*Q(2*n**3,j)**power for j,count in hist.items())/total
    scale=10**15
    lo,hi=0,4*scale
    while hi-lo>1:
        mid=(lo+hi)//2
        if moment*Q(mid,scale)**power<=1:
            lo=mid
        else:
            hi=mid
    print('Q in [',lo,',',hi,') /',scale)
