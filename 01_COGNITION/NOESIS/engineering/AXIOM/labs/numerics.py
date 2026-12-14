"""Educational numerical tools; finite binary64 inputs, no external dependencies."""
import math
from fractions import Fraction
from decimal import Decimal, localcontext

def vectors(a,b):
    a,b=list(map(float,a)),list(map(float,b))
    if len(a)!=len(b) or not a: raise ValueError('Equal nonempty dimensions required')
    if not all(map(math.isfinite,a+b)): raise ValueError('Finite inputs required')
    return a,b

def cosine(a,b):
    a,b=vectors(a,b)
    sa,sb=max(map(abs,a)),max(map(abs,b))
    if not sa or not sb: return None
    a=[x/sa for x in a];b=[x/sb for x in b]
    na,nb=math.hypot(*a),math.hypot(*b)
    return max(-1.,min(1.,math.fsum((x/na)*(y/nb) for x,y in zip(a,b))))

def reference_cosine(a,b,precision=80):
    a,b=vectors(a,b)
    with localcontext() as ctx:
        ctx.prec=precision
        # Exact rational accumulation of the supplied binary floats.
        a,b=list(map(Fraction,a)),list(map(Fraction,b))
        aa,bb=sum(x*x for x in a),sum(y*y for y in b)
        if not aa or not bb: return None
        ab=sum(x*y for x,y in zip(a,b))
        def dec(x): return Decimal(x.numerator)/Decimal(x.denominator)
        return dec(ab)/dec(aa*bb).sqrt()

def interval_add(a,b):
    if not all(map(math.isfinite,(*a,*b))) or a[0]>a[1] or b[0]>b[1]: raise ValueError('Finite ordered endpoints required')
    return math.nextafter(a[0]+b[0],-math.inf),math.nextafter(a[1]+b[1],math.inf)

def exact_sum(values): return sum(map(Fraction,values),Fraction(0))

def cancellation(values):
    v=list(map(Fraction,values)); s=abs(sum(v)); n=sum(map(abs,v))
    return n/s if s else (math.inf if n else None)

def backward_error(a,b,x):
    # Scalar normwise residual relative to |a||x|+|b|, evaluated exactly.
    a,b,x=map(Fraction,(a,b,x)); d=abs(a)*abs(x)+abs(b)
    return abs(b-a*x)/d if d else None

if __name__=='__main__':
    v=[1e16,1.,-1e16]
    print('Ordinary sum:',sum(v),'fsum:',math.fsum(v),'exact:',exact_sum(v))
    print('Cancellation condition:',cancellation(v))
    print('Cosine extreme:',cosine([1e308,1e308],[1e308,1e308]))
    print('Interval 0.1+0.2:',interval_add((.1,.1),(.2,.2)))
