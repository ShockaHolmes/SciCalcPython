import math

print("\n===== SCIENTIFIC CALCULATOR =====\n")
print("Welcome! Perform advanced calculations with ease.")
print("Supports scientific, trigonometric, and logarithmic operations.\n")


def getOneNumber():
    return float(input("Enter a number: "))


class ScientificCalculator:
    def __init__(self):
        self.display_mode = "decimal"

    def switchDisplayMode(self, mode=None):
        modes = ["binary", "octal", "decimal", "hexadecimal"]

        if mode is None:
            current_index = modes.index(self.display_mode)
            next_index = (current_index + 1) % len(modes)
            self.display_mode = modes[next_index]
        else:
            mode = mode.lower()
            if mode in modes:
                self.display_mode = mode
            else:
                print("Invalid display mode.")

    def formatResult(self, value):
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

    def sqrt(self, x):
        return math.sqrt(x)

    def power(self, a, b):
        return a ** b

    def sin(self, x):
        return math.sin(math.radians(x))

    def cos(self, x):
        return math.cos(math.radians(x))

    def tan(self, x):
        return math.tan(math.radians(x))

    def asin(self, x):
        return math.degrees(math.asin(x))

    def acos(self, x):
        return math.degrees(math.acos(x))

    def atan(self, x):
        return math.degrees(math.atan(x))

    def log(self, x):
        return math.log10(x)

    def exp10(self, x):
        return 10 ** x

    def ln(self, x):
        return math.log(x)

    def exp(self, x):
        return math.exp(x)

    def factorial(self, x):
        return math.factorial(int(x))

    def percent(self, x):
        return x / 100


def displayResult(calc, result):
    print("Result:", calc.formatResult(result))


def runScientificCalc():
    calc = ScientificCalculator()

    while True:
        print(f"\nCurrent display mode: {calc.display_mode}")
        print("Choose operation:")
        print("sqrt, pow, sin, cos, tan")
        print("asin, acos, atan")
        print("log, exp10, ln, exp")
        print("fact, percent")
        print("mode, setmode, q")

        op = input("Operation: ").lower()

        if op == "q":
            print("\nThank you for using Scientific Calculator. Goodbye!\n")
            break

        elif op == "mode":
            calc.switchDisplayMode()
            print("Display mode changed to:", calc.display_mode)

        elif op == "setmode":
            mode = input("Enter mode (binary, octal, decimal, hexadecimal): ").lower()
            calc.switchDisplayMode(mode)
            print("Display mode is now:", calc.display_mode)

        elif op == "sqrt":
            x = getOneNumber()
            if x < 0:
                print("Error: cannot take square root of a negative number")
            else:
                result = calc.sqrt(x)
                displayResult(calc, result)

        elif op == "pow":
            a = getOneNumber()
            b = getOneNumber()
            result = calc.power(a, b)
            displayResult(calc, result)

        elif op == "sin":
            x = getOneNumber()
            result = calc.sin(x)
            displayResult(calc, result)

        elif op == "cos":
            x = getOneNumber()
            result = calc.cos(x)
            displayResult(calc, result)

        elif op == "tan":
            x = getOneNumber()
            result = calc.tan(x)
            displayResult(calc, result)

        elif op == "asin":
            x = getOneNumber()
            if x < -1 or x > 1:
                print("Error: input must be between -1 and 1")
            else:
                result = calc.asin(x)
                displayResult(calc, result)

        elif op == "acos":
            x = getOneNumber()
            if x < -1 or x > 1:
                print("Error: input must be between -1 and 1")
            else:
                result = calc.acos(x)
                displayResult(calc, result)

        elif op == "atan":
            x = getOneNumber()
            result = calc.atan(x)
            displayResult(calc, result)

        elif op == "log":
            x = getOneNumber()
            if x <= 0:
                print("Error: input must be greater than 0")
            else:
                result = calc.log(x)
                displayResult(calc, result)

        elif op == "exp10":
            x = getOneNumber()
            result = calc.exp10(x)
            displayResult(calc, result)

        elif op == "ln":
            x = getOneNumber()
            if x <= 0:
                print("Error: input must be greater than 0")
            else:
                result = calc.ln(x)
                displayResult(calc, result)

        elif op == "exp":
            x = getOneNumber()
            result = calc.exp(x)
            displayResult(calc, result)

        elif op == "fact":
            x = getOneNumber()
            if x < 0 or not float(x).is_integer():
                print("Error: factorial only works with whole numbers 0 or greater")
            else:
                result = calc.factorial(x)
                displayResult(calc, result)

        elif op == "percent":
            x = getOneNumber()
            result = calc.percent(x)
            displayResult(calc, result)

        else:
            print("Invalid operation")


runScientificCalc()
