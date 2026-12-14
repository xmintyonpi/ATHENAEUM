"""Optional synthetic experiments, Python standard library only."""
import math
from itertools import product

def entropy(p):
    if any(not math.isfinite(x) or x < 0 for x in p) or not math.isclose(sum(p),1):
        raise ValueError('Expected a probability distribution')
    return -sum(x*math.log2(x) for x in p if x)

def posterior(prior, sensitivity, false_positive):
    if not all(0 <= x <= 1 for x in (prior,sensitivity,false_positive)):
        raise ValueError('Probabilities must be in [0,1]')
    n=prior*sensitivity
    d=n+(1-prior)*false_positive
    if d==0: raise ValueError('Impossible observation')
    return n/d

def feedback(a=1.2,b=1,k=.7,x=8,n=10):
    out=[x]
    for _ in range(n):
        x=(a-b*k)*x; out.append(x)
    return out

def logistic(r,x=.21,n=100):
    if not 0<=r<=4 or not 0<=x<=1: raise ValueError('Outside domain')
    out=[x]
    for _ in range(n):
        x=r*x*(1-x);out.append(x)
    return out

def pareto(candidates):
    # Every objective is maximized; negate costs first.
    return [a for a in candidates if not any(all(y>=x for x,y in zip(a,b)) and any(y>x for x,y in zip(a,b)) for b in candidates)]

def blends():
    return list(product(['memory','interface','network'],['feedback','symmetry','compression']))

if __name__=='__main__':
    print('Feedback:',feedback(n=4))
    print('Entropy:',entropy([.9,.1]))
    print('Bayesian posterior:',posterior(.01,.9,.05))
    print('Adjusted synthetic rates:',(.9+.3)/2,(.8+.2)/2)
    print('Logistic tail:',logistic(3.85)[-5:])
    print('Pareto:',pareto([(3,2),(2,3),(1,1)]))
    print('Creative combinations:',blends())
    assert math.isclose(entropy([.5,.5]),1)
    assert math.isclose(posterior(.01,.9,.05),.009/.0585)
    assert math.isclose(feedback(n=3)[-1],1)
    assert all(0<=x<=1 for x in logistic(4))
    assert pareto([(3,2),(2,3),(1,1)])==[(3,2),(2,3)]
    print('All five smoke checks passed.')
