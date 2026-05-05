# Function definitions for operations
def calculate(n1, n2, op):
    if op == '+': return n1 + n2
    if op == '-': return n1 - n2
    if op == '*': return n1 * n2
    if op == '/': return n1 / n2 if n2 != 0 else "Error"

# Main loop for user input
while True:
    try:
        num1 = float(input("Enter first number: "))
        op = input("Enter operator (+,-,*,/): ")
        num2 = float(input("Enter second number: "))
        print("Result:", calculate(num1, num2, op))
        if input("Continue? (y/n): ") != 'y': break
    except ValueError:
        print("Invalid number input.")
