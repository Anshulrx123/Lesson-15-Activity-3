def add(P,Q):
    return P + Q
def subtract(P,Q):
    return P - Q
def multiply(P,Q):
    return P*Q
def divide(P,Q):
    return P/Q
x = float(input("Enter the first number: "))
y = float(input("Enter the second number: "))
print("Please select the operation")
print("1. Add")
print("2. Subtract")
print("3. multiply")
print("4. divide")
ch = int(input("Please enter your choice: "))
if ch == 1:
    print("The addition of the numbers", x, "and", y, "is", add(x,y))
elif ch == 2:
    print("The difference between the numbers", x, "and", y, "is", subtract(x,y))
elif ch == 3:
    print("The multiplication of the numbers", x, "and", y, "is", multiply(x,y)) 
elif ch == 4:
    print("The division of the numbers", x, "and", y, "is", divide(x,y))
else:
    print("Invalid choice")