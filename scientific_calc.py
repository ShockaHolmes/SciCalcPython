print("\n===== SCIENTIFIC CALCULATOR =====\n")

import math


def getOneNumber():
    x = float(input("Enter a number: "))
    return x


class ScientificCalculator:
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

    def log(self, x):
        return math.log10(x)

    def ln(self, x):
        return math.log(x)

    def factorial(self, x):
        return math.factorial(int(x))


def displayResult(result):
    print("Result:", result)


def runScientificCalc():
    calc = ScientificCalculator()

    while True:
        print("\nChoose operation:")
        print("sqrt, pow, sin, cos, tan, log, ln, fact, q")

        op = input("Operation: ").lower()

        if op == "q":
            print("Goodbye!")
            break

        elif op == "sqrt":
            x = getOneNumber()
            result = calc.sqrt(x)
            displayResult(result)

        elif op == "pow":
            a = getOneNumber()
            b = getOneNumber()
            result = calc.power(a, b)
            displayResult(result)

        elif op == "sin":
            x = getOneNumber()
            result = calc.sin(x)
            displayResult(result)

        elif op == "cos":
            x = getOneNumber()
            result = calc.cos(x)
            displayResult(result)

        elif op == "tan":
            x = getOneNumber()
            result = calc.tan(x)
            displayResult(result)

        elif op == "log":
            x = getOneNumber()
            result = calc.log(x)
            displayResult(result)

        elif op == "ln":
            x = getOneNumber()
            result = calc.ln(x)
            displayResult(result)

        elif op == "fact":
            x = getOneNumber()
            result = calc.factorial(x)
            displayResult(result)

        else:
            print("Invalid operation")


runScientificCalc()
