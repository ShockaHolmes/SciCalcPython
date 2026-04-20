import math


class ScientificCalculator:
    def __init__(self):
        self.display_mode = "decimal"
        self.angle_mode = "degree"
        self.memory = 0
        self.last_result = 0

    # Display Mode
    def switchDisplayMode(self, mode=None):
        modes = ["binary", "octal", "decimal", "hexadecimal"]

        if mode is None:
            index = modes.index(self.display_mode)
            self.display_mode = modes[(index + 1) % len(modes)]
        else:
            mode = mode.lower()
            if mode in modes:
                self.display_mode = mode
            else:
                return "Invalid display mode."

    def formatResult(self, value):
        if isinstance(value, str):
            return value

        if self.display_mode == "decimal":
            return str(value)

        if not float(value).is_integer():
            return "Error: non-decimal modes require whole numbers"

        value = int(value)

        if self.display_mode == "binary":
            return bin(value)[2:]
        elif self.display_mode == "octal":
            return oct(value)[2:]
        elif self.display_mode == "hexadecimal":
            return hex(value)[2:].upper()

        return str(value)

    # Angle Mode
    def switchAngleMode(self, mode=None):
        modes = ["degree", "radian"]

        if mode is None:
            index = modes.index(self.angle_mode)
            self.angle_mode = modes[(index + 1) % len(modes)]
        else:
            mode = mode.lower()
            if mode in modes:
                self.angle_mode = mode
            else:
                return "Invalid angle mode."

    # Memory
    def setLastResult(self, value):
        if not isinstance(value, str):
            self.last_result = value

    def memoryStore(self, value):
        self.memory = value

    def memoryRecall(self):
        return self.memory

    def memoryClear(self):
        self.memory = 0

    def memoryAdd(self, value):
        self.memory += value

    def memorySubtract(self, value):
        self.memory -= value

    # Scientific Functions
    def sqrt(self, x):
        if x < 0:
            return "Error: cannot take square root of negative"
        return math.sqrt(x)

    def sin(self, x):
        return math.sin(math.radians(x)) if self.angle_mode == "degree" else math.sin(x)

    def cos(self, x):
        return math.cos(math.radians(x)) if self.angle_mode == "degree" else math.cos(x)

    def tan(self, x):
        return math.tan(math.radians(x)) if self.angle_mode == "degree" else math.tan(x)
    
    def inverse(self, x):
        if x == 0:
            return "Error: cannot take inverse of zero"
        return 1 / x

    def log(self, x):
        if x <= 0:
            return "Error: log input must be > 0"
        return math.log10(x)

    def ln(self, x):
        if x <= 0:
            return "Error: ln input must be > 0"
        return math.log(x)

    def factorial(self, x):
        if x < 0 or not float(x).is_integer():
            return "Error: factorial requires whole number"
        return math.factorial(int(x))

    def percent(self, x):
        return x / 100

