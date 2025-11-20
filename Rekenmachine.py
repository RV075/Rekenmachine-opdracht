from Berekeningen import add, subtract, multiply, divide

def number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("invalid, try again")

while True:
    operator = input("enter operator (+ - * /): ")
    num1 = number("enter first number: ") # num1 = float(input ("enter first number: ")) # float(!)
    num2 = number("enter second number: ") # num1 = float(input ("enter first number: ")) # float(!)

    if operator == "+":
        result = add(num1, num2)
        print("result:" , str(result)) # print(round(result, 3))
    elif operator == "-":
        result = subtract(num1, num2)
        print("result:" , str(result)) # print(round(result, 3))
    elif operator == "*":
        result = multiply(num1, num2)
        print("result:" , str(result)) # print(round(result, 3))
    elif operator == "/":
        result = divide(num1, num2)
        print("result:" , str(result)) # print(round(result, 3))
    else:
        print(f"{operator} is an invalid operator, enter one of the following: + - * /") # (!)
        continue # (!)

    restart = input("calculate again? (yes/no): ")
    if restart != "yes": # (!)
        print("goodbye")
        break