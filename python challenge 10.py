# ==================================================
#  Safe Number Input (Easy)
# Ask the user for a number and print its double. Wrap it in try/except so that
# entering text prints "Please enter a valid number" instead of crashing.
# Uses: try / except ValueError
# ==================================================
try:
    number = int(input("Enter a number: "))
    print(number * 2)
except ValueError:
    print("Please enter a valid number")

# ==================================================
#  Safe Division (Easy)
# Ask for two numbers and print the result of dividing them. Handle both
# ValueError (bad input) and ZeroDivisionError (dividing by zero) with clear
# messages.
# Uses: catching multiple exceptions
# ==================================================

try:
    numerator = float(input("Enter the numerator: "))
    denominator = float(input("Enter the denominator: "))
    result = numerator / denominator
except ValueError:
    print("Please enter valid numbers")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(result)




# ==================================================
# BASIC 1: Safe List Access (Easy)
# Given items = [10, 20, 30], ask the user for an index and print that item.
# Catch IndexError and print "No item there" if the index is out of range.
# Hint: except IndexError
# ==================================================
items = [10, 20, 30]
try:
    index = int(input("Enter an index: "))
    print(items[index])
except ValueError:
    print("Please enter a valid integer index")
except IndexError:
    print("No item there")


# ==================================================
# BASIC 2: Safe Dictionary Lookup (Easy)
# Given a phone book dictionary, ask for a name and print the number.
# Catch KeyError and print "Name not found".
# Compare this with using .get() from the dictionary lesson.
# Hint: except KeyError
# ==================================================

phone = {"name": 9192939291, "name1": 91929392211}
try:
    name = input("Enter a name: ")
    print(phone[name])
except KeyError:
    print("Name not found")

# remmber .get() function handles key error and returns none

phone = {"name":9192939291,"name1":91929392211}
a=input("Enter key")
print(phone.get(a))


# ==================================================
# BASIC 3: Always Say Goodbye (Easy)
# Write a try/except that converts user input to int.
# Add a finally block that always prints "Thanks for using the app!"
# whether or not there was an error.
# Hint: add a finally block.
# ==================================================


try:
    number = int(input("Enter a value: "))
    print(number)
except ValueError:
    print("Please enter a valid number")
finally:
    print("Thanks for using the app!")

# ==================================================
# MODERATE 1: Keep Asking Until Valid
# Using a while loop with try/except, keep asking the user for a number until
# they enter a valid one, then print it. Invalid input should re-prompt,
# not crash.
# Hint: loop, try the conversion, break on success, except to re-prompt.
# ==================================================

while True:
    try:
        number = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a valid number")
    else:
        print(number)
        break

   


# ==================================================
# MODERATE 2: Validate with raise
# Write a function set_age(age) that raises a ValueError if the age is negative
# or over 150, otherwise returns it. Call it inside a try/except and print
# the caught message.
# Hint: raise ValueError("...")
# ==================================================

def set_age(age):
    if age < 0 or age > 150:
        raise ValueError("Age must be between 0 and 150")
    return age

try:
    print(set_age(5))
except ValueError as error:
    print(error)


# ==================================================
# MODERATE 3: Batch Divider with else
# Loop over pairs [(10, 2), (5, 0), (9, 3)].
# For each pair, try to divide and print the result in an else block.
# Catch ZeroDivisionError in except and print "---" in finally after each pair.
# Hint: use try/except/else/finally together.
# ==================================================
pairs = [(10, 2), (5, 0), (9, 3)]

for numerator, denominator in pairs:
    try:
        result = numerator / denominator
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print(result)
    finally:
        print("---")


# ==================================================
# INTERVIEW 1: Predict the Output
# Without running it, predict what prints, then verify:
#
# def f():
#     try:
#         return "try"
#     finally:
#         print("finally runs")
# print(f())

# Tests: does finally run even when try returns?
# ==================================================

# ==================================================
# INTERVIEW 2: Custom Exception Bank
# Create a custom exception named InsufficientBalance.
# Write a withdraw(balance, amount) function that raises it when the amount
# exceeds the balance.
# Test both a successful and a failing withdrawal with try/except.
# Tests: defining and raising a custom exception.
# ==================================================
class InsufficientBalance(Exception):
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalance("Not enough money")
    return balance - amount


try:
    print("Remaining balance:", withdraw(1000, 100))
    print("Remaining balance:", withdraw(10, 100))
except InsufficientBalance as error:
    print("Error:", error)



# ==================================================
# INTERVIEW 3: Log and Re-raise
# Write a function that performs a risky int() conversion.
# Catch the ValueError, print "Logging: bad input", then re-raise it.
# In the calling code, catch the re-raised error and print "Handled at top level".
# Tests: re-raising with a bare raise and handling it further up.
# ==================================================

def risky(value):    
    return int(value)
    
try:
    try:
     risky("satyam")    
    except ValueError:
     print("logging : bad input ")
     raise
except ValueError:
   print("handled at top")