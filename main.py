def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y):
    return "Cannot divide by zero" if y == 0 else x / y

print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Choose: ")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == "1":
    print(add(a, b))
elif choice == "2":
    print(subtract(a, b))
elif choice == "3":
    print(multiply(a, b))
elif choice == "4":
    print(divide(a, b))
else:
    print("Invalid choice")