import unittest, math
from experiments import bell, life, recall, evolve, components, compose
class Labs(unittest.TestCase):
 def test_bell(self):
  self.assertEqual(bell(),[.5,0,0,.5])
 def test_blinker(self):
  s={(0,0),(0,1),(0,2)}; self.assertEqual(life(life(s)),s)
 def test_memory(self):
  self.assertEqual(recall([[1,1,-1,-1]],[1,-1,-1,-1]),[1,1,-1,-1])
 def test_evolution(self):
  self.assertEqual(evolve(8,42)[-1],8)
 def test_components(self):
  self.assertEqual(components({0,1,2},[(0,1)]),2)
 def test_composition(self):
  self.assertEqual(compose({0:1},{1:2}),{0:2})
if __name__=='__main__': unittest.main()
