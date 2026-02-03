def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

print("1. Add"
    "2. Subtract"
    "3. Multiply"
    "4. Divide")

sel = int(input("Select operation (1-4): "))

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if sel == 1:
    print(add(a, b))
elif sel == 2:
    print(sub(a, b))
elif sel == 3:
    print(mul(a, b))
elif sel == 4:
    print(div(a, b))
else:
    print("oops error")