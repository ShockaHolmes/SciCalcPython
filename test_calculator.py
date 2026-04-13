from core_calc import CoreCalculator
from scientific_calc import ScientificCalculator

core = CoreCalculator()
sci = ScientificCalculator()

print("===== RUNNING TESTS =====\n")

# CORE TESTS
print("Add Test:", core.add(5, 3))          # 8
print("Subtract Test:", core.subtract(10, 4))  # 6
print("Multiply Test:", core.multiply(6, 7))   # 42
print("Divide Test:", core.divide(10, 2))      # 5
print("Divide by Zero Test:", core.divide(10, 0))  # Error
print("Power Test:", core.power(2, 4))         # 16

# SCIENTIFIC TESTS
print("\n--- Scientific ---")
print("Sqrt Test:", sci.sqrt(9))              # 3
print("Sin Test (deg):", sci.sin(30))         # ~0.5
print("Cos Test:", sci.cos(60))               # ~0.5
print("Tan Test:", sci.tan(45))               # ~1
print("Log Test:", sci.log(100))              # 2
print("Ln Test:", sci.ln(2.71828))            # ~1
print("Factorial Test:", sci.factorial(5))    # 120
print("Percent Test:", sci.percent(75))       # 0.75

# DISPLAY MODE TEST
print("\n--- Display Mode ---")
sci.switchDisplayMode("binary")
print("Binary Mode Test (8):", sci.formatResult(8))  # 1000

# ANGLE MODE TEST
print("\n--- Angle Mode ---")
sci.switchAngleMode("radian")
print("Sin Test (rad):", sci.sin(1.5708))     # ~1

# MEMORY TEST
print("\n--- Memory ---")
sci.setLastResult(10)
sci.memoryStore(10)
print("Memory Recall:", sci.memoryRecall())   # 10
sci.memoryAdd(5)
print("Memory Add:", sci.memoryRecall())      # 15
sci.memorySubtract(5)
print("Memory Subtract:", sci.memoryRecall()) # 10
sci.memoryClear()
print("Memory Cleared:", sci.memoryRecall())  # 0

print("\n===== TESTS COMPLETE =====")
