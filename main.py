from core_calc import CoreCalculator
from scientific_calc import ScientificCalculator
from helpers import *


def runCalculator():
    core = CoreCalculator()
    sci = ScientificCalculator()

    printTitle()

    while True:
        printMenu(sci)
        op = input("Operation: ").lower()

        if op == "help":
            printHelp()

        elif op == "q":
            print("Thank you for using Niciah's and Shocka's Scientific Calculator, Goodbye!")
            break

        elif op == "mode":
            sci.switchDisplayMode()

        elif op == "setmode":
            sci.switchDisplayMode(input("Enter mode: "))

        elif op == "angle":
            sci.switchAngleMode()

        elif op == "setangle":
            sci.switchAngleMode(input("Enter angle mode: "))

        elif op == "ms":
            sci.memoryStore(sci.last_result)

        elif op == "mr":
            print("Memory:", sci.formatResult(sci.memoryRecall()))

        elif op == "mc":
            sci.memoryClear()

        elif op == "m+":
            sci.memoryAdd(sci.last_result)

        elif op == "m-":
            sci.memorySubtract(sci.last_result)

        elif op in ["add", "sub", "mul", "div", "pow"]:
            a, b = getTwoNumbers()
            result = getattr(core, {"add":"add","sub":"subtract","mul":"multiply","div":"divide","pow":"power"}[op])(a,b)
            sci.setLastResult(result)
            displayResult(sci, result)

        elif op in ["sqrt","sin","cos","tan","log","ln","fact","percent"]:
            x = getOneNumber()
            result = getattr(sci, {"fact":"factorial"}.get(op, op))(x)
            sci.setLastResult(result)
            displayResult(sci, result)

        else:
            print("Invalid operation")


runCalculator()
