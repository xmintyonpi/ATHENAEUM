"""Small deterministic, offline educational experiments. No dependencies."""
import random
from collections import Counter

def bell():
    # H on first qubit, then controlled NOT; Born probabilities.
    a=2**-.5
    state=[a,0,0,a]
    return [round(abs(z)**2,15) for z in state]

def life(cells):
    counts=Counter((x+dx,y+dy) for x,y in cells for dx in (-1,0,1) for dy in (-1,0,1) if dx or dy)
    return {p for p,n in counts.items() if n==3 or (n==2 and p in cells)}

def recall(patterns, cue, sweeps=10):
    n=len(cue); x=list(cue)
    w=[[sum(p[i]*p[j] for p in patterns)/n if i!=j else 0 for j in range(n)] for i in range(n)]
    for _ in range(sweeps):
        old=x[:]
        for i in range(n):
            h=sum(w[i][j]*x[j] for j in range(n))
            if h: x[i]=1 if h>0 else -1
        if x==old: break
    return x

def evolve(n=16,seed=42,steps=1000):
    r=random.Random(seed); x=[r.randrange(2) for _ in range(n)]; history=[sum(x)]
    for _ in range(steps):
        y=x[:]; i=r.randrange(n); y[i]^=1
        if sum(y)>=sum(x): x=y
        history.append(sum(x))
    return history

def components(vertices,edges):
    adj={v:set() for v in vertices}
    for a,b in edges: adj[a].add(b); adj[b].add(a)
    remaining=set(vertices); count=0
    while remaining:
        count+=1; stack=[remaining.pop()]
        while stack:
            for v in adj[stack.pop()] & remaining:
                remaining.remove(v); stack.append(v)
    return count

def compose(f,g): return {x:g[y] for x,y in f.items()}

if __name__=='__main__':
    print('Bell probabilities:',bell())
    print('Hopfield recall:',recall([[1,1,-1,-1]],[1,-1,-1,-1]))
    print('Evolution fitness:',evolve()[-1])
    print('Connected components:',components({0,1,2},[(0,1)]))
