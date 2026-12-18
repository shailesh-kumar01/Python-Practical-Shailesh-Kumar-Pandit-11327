# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, x, y=None):
    if choice == "1": return x + y
    if choice == "2": return x - y
    if choice == "3": return x * y
    if choice == "4": return x / y
    if choice == "5": return x ** y
    if choice == "6":
        if x < 0: raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
        return math.sqrt(x)
    if choice == "7": return math.log(x)
    if choice == "8": return math.sin(math.radians(x))
    if choice == "9": return math.cos(math.radians(x))
    raise ValueError("Invalid operation.")

while True:
    print("\n1 Add 2 Subtract 3 Multiply 4 Divide 5 Power")
    print("6 Square root 7 Natural log 8 Sine (degrees) 9 Cosine (degrees) 0 Exit")
    choice = input("Choose: ")
    if choice == "0":
        break
    try:
        x = float(input("Enter first number: "))
        y = None
        if choice in {"1", "2", "3", "4", "5"}:
            y = float(input("Enter second number: "))
        result = calculate(choice, x, y)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except ValueError as error:
        print("Input/operation error:", error)
    except OverflowError:
        print("Error: Result is too large.")
    else:
        print("Result:", result)
        history.append({"operation": choice, "input_1": x, "input_2": y, "result": result})
    finally:
        print("Audit status: calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
print("Total valid calculations:", len(history))
