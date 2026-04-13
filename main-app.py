
from calculator import Calculator


def getTwoNumbers():
    a = float(input("first number? "))
    b = float(input("second number? "))
    return a, b


def displayResult(x: float):
    print(x, "\n")


def performCalcLoop(calc):
    while True:
        choice = input("Operation? ")
        if choice == 'q':
            break  # user types q to quit calulator.
        elif choice == 'add':
            a, b = getTwoNumbers()
            displayResult(calc.add(a, b))
        elif choice == 'subtract':
            a, b = getTwoNumbers()
            displayResult(calc.subtract(a, b))
        elif choice == 'multiply':
            a, b = getTwoNumbers()
            displayResult(calc.multiply(a, b))
        elif choice == 'square':
            a, b = getTwoNumbers()
            displayResult(calc.square(a, b))
        elif choice == 'inverse':
            a, b = getTwoNumbers()
            displayResult(calc.inverse(a, b))
        elif choice == 'invert_sign':
            a, b = getTwoNumbers()
            displayResult(calc.invert_sign(a, b))
        elif choice == 'degrees_to_radians':
            a, b = getTwoNumbers()
            displayResult(calc.degrees_to_radians(a, b))
        elif choice == 'radians_to_degrees':
            a, b = getTwoNumbers()
            displayResult(calc.radians_to_degrees(a, b))
        elif choice == 'percent':
            a, b = getTwoNumbers()
            displayResult(calc.percent(a, b))
        elif choice == 'memory_test':
            calc.memory_test()
        elif choice == 'memory_clear':
            calc.memory_clear()
        else:
            print("That is not a valid input.")

 
def memoryClear(calc):
    calc.memory = 0
    print(calc.memory)  # should print 0

# main start
def main():
    calc = Calculator()
    performCalcLoop(calc)
    print("Done Calculating.")


if __name__ == '__main__':
    main()
