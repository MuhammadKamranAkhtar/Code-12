a = int(input("Enter a number :"))
b = int(input("Enter second number :"))

if(b == 0):
    raise ZeroDivisionError("it cannot divide by zero")
else:
    print(f"the division a/b is {a/b}")