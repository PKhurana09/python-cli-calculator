def printMenu():
    print("Hi user!! Hope you had a nice day. How can I help you ?")
    print("1. Addition")
    print("2. Subtract")
    print("3. Multiplication")
    print("4. Divide")
    print("5. Exit")

def add():
    num1, num2 = twoNumbers()
    print(f"Result: {num1 + num2}")

def subtract():
    num1, num2 = twoNumbers()
    print(f"Result: {num1 - num2}")

def multiply():
    num1, num2 = twoNumbers()
    print(f"Result: {num1 * num2}")

def divide():
    num1, num2 = twoNumbers()
    if(num2 == 0):
        print("Error! A divisor can not be 0")
    else:
        print(f"Result: {num1 / num2}") 

def twoNumbers():
    while True:
        num1 = input("Please enter the first Number: ")
        try:
            number1 = float(num1)
            break
        except ValueError:
            print("Invalid Input. Please enter the number again")

    while True:
        num2 = input("Please enter the second Number: ")
        # num2 = input("Please enter the second Number: ")
        try:
            number2 = float(num2)
            break
        except ValueError:
            print("Invalid Input. Please enter the number again")

    return number1, number2

def run():
    retVal = True

    while(retVal):
        printMenu()
        try:
            num = int(input("Please enter what operation you want to perform: "))
        except ValueError:
            print("Invalid Input! please enter an integer from 1 to 5.")
            continue
        if(num == 1):
            add()
        elif(num == 2):
            subtract()
        elif(num == 3):
            multiply()
        elif(num == 4):
            divide()
        elif(num == 5):
            retVal = False
        else:
            print("Wrong Input please choose from the below menu(Only in integer form)")

    print("Thanks for choosing us! Hope to see you again")


run()