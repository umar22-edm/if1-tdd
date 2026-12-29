import unittest
from main import is_perfect_square

class TestPerfection(unittest.TestCase):
    def test_happy(self):
        self.assertTrue(is_perfect_square(5), "4 should be a perfect square")

if __name__ =='__main__':
    unittest.main() 