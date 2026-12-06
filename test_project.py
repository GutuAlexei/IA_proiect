import unittest
import numpy as np
from de import optimize
from problems import Traffic

class Tests(unittest.TestCase):
    def test_de(self):
        x,s,h=optimize(lambda x:np.dot(x,x),[(-5,5)]*3,20,60,seed=1)
        self.assertLess(s,.01); self.assertTrue(np.all(np.diff(h)<=0)); self.assertTrue(np.all(abs(x)<=5))
    def test_invalid(self):
        with self.assertRaises(ValueError): optimize(lambda x:0,[(0,1)],3)
    def test_traffic_conservation(self):
        p=Traffic(); d=p.evaluate(p.baseline,True); self.assertAlmostEqual(d['arrivals'],d['exited']+d['residual']); self.assertGreaterEqual(d['delay'],0)
    def test_traffic_determinism(self):
        p=Traffic(); self.assertEqual(p.evaluate(p.baseline),p.evaluate(p.baseline))

if __name__ == '__main__': unittest.main()
