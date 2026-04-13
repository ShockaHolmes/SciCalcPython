def getOneNumber():
    return float(input("Enter a number: "))


def getTwoNumbers():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a, b


def displayResult(calc, result):
    print("Result:", calc.formatResult(result))


def printTitle():
    print("\n========================================")
    print("        SCIENTIFIC CALCULATOR")
    print("========================================")
    print(" Core + Scientific + Memory System")
    print(" Display Modes | Angle Modes | Help Menu")
    print("========================================\n")

    print("Welcome! This calculator supports core and scientific functions.")
    print("Display modes: binary, octal, decimal, hexadecimal")
    print("Angle modes: degree, radian")
    print("Type 'help' for full command list.\n")

def printMenu(calc):
    print(f"\nDisplay Mode: {calc.display_mode}")
    print(f"Angle Mode: {calc.angle_mode}")
    print(f"Memory: {calc.formatResult(calc.memoryRecall())}")
    print("Commands:")
    print("add sub mul div pow")
    print("sqrt sin cos tan log ln fact percent")
    print("mode setmode angle setangle")
    print("ms mr mc m+ m-")
    print("help q")


def printHelp():
    print("\n===== HELP =====")
    print("Core: add, sub, mul, div, pow")
    print("Scientific: sqrt, sin, cos, tan, log, ln, fact, percent")
    print("Display: mode, setmode")
    print("Angle: angle, setangle")
    print("Memory: ms, mr, mc, m+, m-")
    print("Other: help, q\n")
