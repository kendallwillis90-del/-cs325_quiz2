def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

run = True

while run:
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Exit")
    choice = input("Enter choice (1/2/3): ")
    if choice in ['1', '2']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice == '2':
            print(f"{num1} - {num2} = {subtract(num1, num2)}")
    elif choice == '3':
        run = False
        print("Exiting the calculator. Goodbye!")
    else:
        print("Invalid input. Please enter a number between 1 and 3.")