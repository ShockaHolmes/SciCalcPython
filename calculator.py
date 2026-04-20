
import math


class Calculator:

    def __init__(self):
        # single-entry memory and last result tracking
        self.memory = None
        self.last_result = None

    def _store_last(self, result):
        self.last_result = result
        return result
    
    def add(self, x, y):
        return self._store_last(x + y)

    def sub(self, x, y):
        return self._store_last(x - y)

    def multiply(self, x, y):
        return self._store_last(x * y)

    def divide(self, x, y):
        if y == 0:
            raise ValueError("Cannot divide by zero")
        return self._store_last(x / y)

    def square(self, x):
        return self._store_last(x * x)

    def square_root(self, x):
        return self._store_last(x ** 0.5)

    def variable_exponentiation(self, x, y):
        return self._store_last(x ** y)

    def inverse(self, x):
        return self._store_last(1 / x)

    def invert_sign(self, x):
        return self._store_last(-x)

    def degrees_to_radians(self, x):
        return self._store_last(x * (3.141592653589793 / 180))

    def radians_to_degrees(self, x):
        return self._store_last(x * (180 / 3.141592653589793))

    def percent(self, x):
        return self._store_last(x / 100)
    
    def memory_test(self):
        self.memory = 0
        self.memory += 5
        print(self.memory)  # should print 5
        self.memory *= 2
        print(self.memory)  # should print 10

    def memory_clear(self):
        self.memory = 0
        print(self.memory)  # should print 0
