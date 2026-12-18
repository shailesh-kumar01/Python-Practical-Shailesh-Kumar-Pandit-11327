# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations = 0

def fibonacci(n):
    if n <= 1: return n
    return fibonacci(n-1) + fibonacci(n-2)

def factorial(n):
    if n < 0: raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n-1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target):
    if not values: return -1
    mid = len(values) // 2
    if values[mid] == target: return mid
    if target < values[mid]: return binary_search(values[:mid], target)
    result = binary_search(values[mid+1:], target)
    return -1 if result == -1 else mid + 1 + result

def add(a, b=0):
    global operations
    operations += 1
    return a + b

def show_scope():
    local_message = "This is a local variable"
    print(local_message, "| Global operation count:", operations)

def main():
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive list sum")
        print("4 Binary search  5 Function arguments/scope  6 Lambda pipeline  0 Exit")
        choice = input("Choice: ")
        try:
            if choice == "1":
                n = int(input("How many Fibonacci terms? "))
                if not 0 <= n <= 30: raise ValueError("Enter a number from 0 to 30.")
                print([fibonacci(i) for i in range(n)])
            elif choice == "2":
                print("Factorial:", factorial(int(input("Enter n: "))))
            elif choice == "3":
                nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(nums))
            elif choice == "4":
                nums = sorted(map(int, input("Enter numbers separated by spaces: ").split()))
                target = int(input("Target: "))
                print("Sorted list:", nums, "| Index:", binary_search(nums, target))
            elif choice == "5":
                print("Default argument add(5):", add(5))
                print("Keyword argument add(a=5, b=7):", add(a=5, b=7))
                show_scope()
            elif choice == "6":
                nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
                clean = list(filter(lambda x: x >= 0, nums))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                transformed = list(map(lambda x: round(x * 0.90, 2), evens))
                squared = list(map(lambda x: x*x, transformed))
                print("Non-negative:", clean, "Evens:", evens)
                print("10% discounted:", transformed, "Squared:", squared)
            elif choice == "0":
                print("Total operations executed:", operations)
                break
            else:
                print("Invalid choice.")
        except (ValueError, RecursionError) as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
