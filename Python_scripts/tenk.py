# Tenkey Calculator Script
# This script provides a simple command-line calculator that performs
# basic arithmetic operations (addition, subtraction, multiplication, division)
# on a running total, starting from an initial value provided by the user.

# The substring function returns a portion of a string provided that is located
# between the start index and the end index
def substring(string, start_index, end_index):
    return string[start_index:end_index]

# The get_initial_value function obtains an input from the
# user and returns the value as a float or zero if no input is
# provided

def get_initial_value():

    response = input("Initial value: ")
    if response == "":
        return 0.0
    else:
        return float(response)

# The calculate function receives an operation as a string, and two
# numbers which are the ones which will be combined, and performs
# the mathematical operation designated on the operands

def calculate(operation, op1, op2): # helper function
    if operation.startswith("a"):
        return op1 + op2
    elif operation.startswith("s"):
        return op1 - op2
    elif operation.startswith("m"):
        return op1 * op2
    elif operation.startswith("d"):
        return op1 / op2
    else:
        return op1 # unchanged
    
# The do_operation function takes a floating value as an argument
# and returns a modified value after performing a mathematical
# operation to it

def do_operation(current_value): 
    # get input from user
    response = input("Current value is: " + str(round(current_value, 2)) + ", Enter new operation and new value: ") # going to look like "add 3"
    if response != "":
    
        # decide what command to do
        space_location = response.find(" ")
        operation = substring(response, 0, space_location)
        value = float(substring(response, space_location + 1, len(response)))
         
        # do that math to produce new value
        new_value = calculate(operation, current_value, value)

        # also, do another operation (recursion)
        next_value = do_operation(new_value)

        return round(next_value, 2) # what I want to do in the end

    else:
        return round(current_value, 2)

# The use_calculator function executes the get_initial_value and the do_operation
# functions and prints the result of the full execution together

def use_calculator():
    value = get_initial_value()
    result = do_operation(value) # pass the initial value to perform the operation
    print("Final value:", result)

if __name__ == "__main__":
    use_calculator()
