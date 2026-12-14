import unittest, math, random
from fractions import Fraction
from numerics import cosine, reference_cosine, interval_add, cancellation, backward_error, exact_sum
class Tests(unittest.TestCase):
 def test_extreme(self): self.assertAlmostEqual(cosine([1e308,1e308],[1e308,1e308]),1)
 def test_tiny(self): self.assertAlmostEqual(cosine([5e-324,0],[5e-324,0]),1)
 def test_zero(self): self.assertIsNone(cosine([0,0],[1,2]))
 def test_dimensions(self):
  with self.assertRaises(ValueError): cosine([1],[1,2])
 def test_invalid(self):
  with self.assertRaises(ValueError): cosine([math.nan],[1])
 def test_properties(self):
  r=random.Random(42)
  for _ in range(100):
   a=[r.uniform(-10,10) for _ in range(8)]; b=[r.uniform(-10,10) for _ in range(8)]
   self.assertAlmostEqual(cosine(a,b),cosine(b,a),places=14)
   self.assertAlmostEqual(cosine(a,b),cosine([x*8 for x in a],b),places=14)
   self.assertAlmostEqual(cosine(a,b),float(reference_cosine(a,b)),places=14)
 def test_interval(self):
  lo,hi=interval_add((.1,.1),(.2,.2)); exact=Fraction(.1)+Fraction(.2)
  self.assertLessEqual(Fraction(lo),exact);self.assertGreaterEqual(Fraction(hi),exact)
 def test_sum(self): self.assertEqual(exact_sum([1e16,1,-1e16]),1)
 def test_cancel(self): self.assertTrue(math.isinf(cancellation([1,-1])))
 def test_backward(self): self.assertEqual(backward_error(2,4,2),0)
 def test_backward_zero(self): self.assertIsNone(backward_error(0,0,0))
if __name__=='__main__': unittest.main()
