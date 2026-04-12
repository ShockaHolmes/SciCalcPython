print("\n===== CORE CALCULATOR =====\n")
print("Welcome! This calculator supports basic math operations.")
print("Type 'q' at any time to quit.\n")


def getTwoNumbers():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a, b


class CoreCalculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: cannot divide by zero"
        return a / b

    def power(self, a, b):
        return a ** b


def displayResult(result):
    print("Result:", result)


def runCoreCalc():
    calc = CoreCalculator()

    while True:
        print("\nChoose operation:")
        print("add, sub, mul, div, pow, q")

        op = input("Operation: ").lower()

        if op == "q":
            print("Thank you for using Scientific Calculator, Goodbye!")
            break

        elif op == "add":
            a, b = getTwoNumbers()
            result = calc.add(a, b)
            displayResult(result)

        elif op == "sub":
            a, b = getTwoNumbers()
            result = calc.subtract(a, b)
            displayResult(result)

        elif op == "mul":
            a, b = getTwoNumbers()
            result = calc.multiply(a, b)
            displayResult(result)

        elif op == "div":
            a, b = getTwoNumbers()
            result = calc.divide(a, b)
            displayResult(result)

        elif op == "pow":
            a, b = getTwoNumbers()
            result = calc.power(a, b)
            displayResult(result)

        else:
            print("Invalid operation")


runCoreCalc()
