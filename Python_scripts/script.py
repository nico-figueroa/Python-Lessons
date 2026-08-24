# Simple Greeting and Number Increment Script
# This script asks for the user's name and a number, then greets the user
# and prints a number incremented by 3.

def greet(name):
    return "Hello, " + name

print(__name__)

if __name__ == "__main__":
    # is this being run from the command line
    name = input("What is your name? ")
    greeting = greet(name)
    print(greeting)

    num_as_number = int(input("Give me a number: "))
    bigger_num = num_as_number + 3
    print("Can I have $"+str(bigger_num))
