"""Offline cosine similarity for Minty's sparse and dense embeddings."""
import math
from collections.abc import Mapping

def _unit(values):
    x = [float(v) for v in values]
    if not all(math.isfinite(v) for v in x):
        raise ValueError('Non-finite embedding value')
    scale = max(map(abs, x), default=0.0)
    if scale == 0.0:
        return None
    # Scale before calculating the norm to avoid overflow and underflow.
    scaled = [v / scale for v in x]
    norm = math.sqrt(math.fsum(v*v for v in scaled))
    return [v/norm for v in scaled]

def _cosine(a, b):
    """Return cosine in [-1,1]; zero vectors return 0 by retrieval policy."""
    sparse = isinstance(a, Mapping)
    if sparse != isinstance(b, Mapping):
        raise TypeError('Embedding representations must match')
    if sparse:
        keys = list(a)
        keys.extend(k for k in b if k not in a)
        x = _unit(a.get(k, 0.0) for k in keys)
        y = _unit(b.get(k, 0.0) for k in keys)
    else:
        if isinstance(a, (str, bytes)) or isinstance(b, (str, bytes)):
            raise TypeError('Expected numeric vectors')
        a, b = list(a), list(b)
        if len(a) != len(b):
            raise ValueError('Embedding dimensions differ')
        x, y = _unit(a), _unit(b)
    if x is None or y is None:
        return 0.0
    return max(-1.0, min(1.0, math.fsum(u*v for u,v in zip(x,y))))
