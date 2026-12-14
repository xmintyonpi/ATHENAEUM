import unittest, math, random
from similarity import _cosine
class SimilarityTests(unittest.TestCase):
    def test_sparse_identical(self): self.assertAlmostEqual(_cosine({'math':1.0},{'math':1.0}),1)
    def test_sparse_overlap(self): self.assertAlmostEqual(_cosine({'a':1,'b':1},{'a':1}),1/math.sqrt(2))
    def test_sparse_disjoint(self): self.assertEqual(_cosine({'a':2},{'b':3}),0)
    def test_dense_identical(self): self.assertAlmostEqual(_cosine([3,4],[3,4]),1)
    def test_scale_invariance(self): self.assertAlmostEqual(_cosine([3,4],[6,8]),1)
    def test_opposite(self): self.assertAlmostEqual(_cosine([3,4],[-3,-4]),-1)
    def test_orthogonal(self): self.assertEqual(_cosine([1,0],[0,2]),0)
    def test_zero(self): self.assertEqual(_cosine([0,0],[1,2]),0)
    def test_empty(self): self.assertEqual(_cosine({},{}),0)
    def test_dimension_mismatch(self):
        with self.assertRaises(ValueError): _cosine([1],[1,2])
    def test_mixed(self):
        with self.assertRaises(TypeError): _cosine({'a':1},[1])
    def test_nan(self):
        with self.assertRaises(ValueError): _cosine([float('nan')],[1])
    def test_inf(self):
        with self.assertRaises(ValueError): _cosine({'a':float('inf')},{'a':1})
    def test_huge(self): self.assertAlmostEqual(_cosine([1.7e308,1.7e308],[1,1]),1)
    def test_tiny(self): self.assertAlmostEqual(_cosine([5e-324,5e-324],[1,1]),1)
    def test_symmetry_and_bounds(self):
        r=random.Random(42)
        for _ in range(100):
            a=[r.uniform(-20,20) for _ in range(12)]; b=[r.uniform(-20,20) for _ in range(12)]
            s=_cosine(a,b); self.assertTrue(-1<=s<=1); self.assertAlmostEqual(s,_cosine(b,a))
    def test_sparse_order(self): self.assertAlmostEqual(_cosine({'a':3,'b':4},{'b':4,'a':3}),1)
    def test_no_mutation(self):
        a={'a':1}; b={'a':2,'b':3}; _cosine(a,b); self.assertEqual(a,{'a':1}); self.assertEqual(b,{'a':2,'b':3})
if __name__=='__main__': unittest.main()
