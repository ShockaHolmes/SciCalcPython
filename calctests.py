import unittest
from calculator import Calculator


class TestStringMethods(unittest.TestCase):

    def test_add(self):
        c = Calculator()
        self.assertEqual(c.add(3, 3), 6)

    def test_add2(self):
        c = Calculator()
        self.assertEqual(c.add(12, -10), 2)

    def test_add3(self):
        c = Calculator()
        self.assertEqual(c.add(5, 8), 13)

    def test_sub(self):
        c = Calculator()
        self.assertEqual(c.sub(9, 3), 6)
    def test_sub2(self):
        c = Calculator()
        self.assertEqual(c.sub(12, -10), 22)
    def test_sub3(self):
        c = Calculator()
        self.assertEqual(c.sub(5, 8), -3)
    def test_multiply(self):
        c = Calculator()
        self.assertEqual(c.multiply(3, 4), 12)
    def test_multiply2(self):
        c = Calculator()
        self.assertEqual(c.multiply(5, -2), -10)
    def test_multiply3(self):
        c = Calculator()
        self.assertEqual(c.multiply(7, 6), 42)
    def test_divide(self):
        c = Calculator()
        self.assertEqual(c.divide(10, 2), 5)
    def test_divide2(self):
        c = Calculator()
        self.assertEqual(c.divide(9, -3), -3)
    def test_divide3(self):
        c = Calculator()
        self.assertEqual(c.divide(7, 7), 1)
    def test_square(self):
        c = Calculator()
        self.assertEqual(c.square(5), 25)
    def test_square2(self):
        c = Calculator()
        self.assertEqual(c.square(9), 81)
    def test_square3(self):
        c = Calculator()
        self.assertEqual(c.square(0), 0)
    def test_square_root(self):
        c = Calculator()
        self.assertEqual(c.square_root(25), 5)
        self.assertEqual(c.square_root(0), 0)
    def test_variable_exponentiation(self):
        c = Calculator()
        self.assertEqual(c.variable_exponentiation(2, 3), 8)
        self.assertEqual(c.variable_exponentiation(5, 0), 1)
    def test_inverse(self):
        c = Calculator()
        self.assertEqual(c.inverse(2), 0.5)
        self.assertEqual(c.inverse(4), 0.25)
    def test_invert_sign(self):
        c = Calculator()
        self.assertEqual(c.invert_sign(5), -5)
        self.assertEqual(c.invert_sign(-3), 3)
    def test_degrees_to_radians(self):
        c = Calculator()
        self.assertAlmostEqual(c.degrees_to_radians(180), 3.141592653589793)
        self.assertAlmostEqual(c.degrees_to_radians(90), 1.5707963267948966)
    def test_radians_to_degrees(self):
        c = Calculator()
        self.assertAlmostEqual(c.radians_to_degrees(3.141592653589793), 180)
        self.assertAlmostEqual(c.radians_to_degrees(1.5707963267948966), 90)
    def test_percent(self):
        c = Calculator()
        self.assertEqual(c.percent(50), 0.5)
        self.assertEqual(c.percent(25), 0.25)
        self.assertEqual(c.percent(100), 1)

if __name__ == '__main__':
    unittest.main()
