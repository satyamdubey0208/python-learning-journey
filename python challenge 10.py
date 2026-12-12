# ==================================================
#  Safe Number Input (Easy)
# Ask the user for a number and print its double. Wrap it in try/except so that
# entering text prints "Please enter a valid number" instead of crashing.
# Uses: try / except ValueError
# ==================================================
# try:
#     a = int(input("Enter a number"))
#     print(a)
# except ValueError :
#     print("Enter a valid number")

# ==================================================
#  Safe Division (Easy)
# Ask for two numbers and print the result of dividing them. Handle both
# ValueError (bad input) and ZeroDivisionError (dividing by zero) with clear
# messages.
# Uses: catching multiple exceptions
# ==================================================

# try:
#     a=int (input("Enter a number "))
#     b=int (input("Enter b number "))
    
# except ValueError:
#     print("Enter valid inputs ")
# try:
#     r = a/b
#     print(r)
# except (ZeroDivisionError,NameError):
#     print("enter numeric value > 0")




# ==================================================
# BASIC 1: Safe List Access (Easy)
# Given items = [10, 20, 30], ask the user for an index and print that item.
# Catch IndexError and print "No item there" if the index is out of range.
# Hint: except IndexError
# ==================================================
# items = [10, 20, 30]
# try:
#     i = int(input("Enter an index value"))
#     print(items[i])
# except (ValueError,IndexError):
#     print("you entered an invalid index or index which does not exist")


# ==================================================
# BASIC 2: Safe Dictionary Lookup (Easy)
# Given a phone book dictionary, ask for a name and print the number.
# Catch KeyError and print "Name not found".
# Compare this with using .get() from the dictionary lesson.
# Hint: except KeyError
# ==================================================

# phone = {"name":9192939291,"name1":91929392211}
# try:
#     a=input("Enter key")
#     print(phone[a])
# except KeyError:
#     print("key does not exist")

# remmber .get() function handles key error and returns none

# phone = {"name":9192939291,"name1":91929392211}
# a=input("Enter key")
# print(phone.get(a))


# ==================================================
# BASIC 3: Always Say Goodbye (Easy)
# Write a try/except that converts user input to int.
# Add a finally block that always prints "Thanks for using the app!"
# whether or not there was an error.
# Hint: add a finally block.
# ==================================================

# try:
#     a = int(input("enter a value"))
    
# except ValueError:
#     print("Enter a valid number ")
# finally:
#     print("thanks for using app !")

# ==================================================
# MODERATE 1: Keep Asking Until Valid
# Using a while loop with try/except, keep asking the user for a number until
# they enter a valid one, then print it. Invalid input should re-prompt,
# not crash.
# Hint: loop, try the conversion, break on success, except to re-prompt.
# ==================================================

# while(1):
#     try:
#      a = int(input("Enter a number"))
#     except ValueError:
#        print("enter a valid number ")
#        continue
#     else:
#        print(a)
#        break

   


# ==================================================
# MODERATE 2: Validate with raise
# Write a function set_age(age) that raises a ValueError if the age is negative
# or over 150, otherwise returns it. Call it inside a try/except and print
# the caught message.
# Hint: raise ValueError("...")
# ==================================================

# def set_age(age):
#     if age<0 or age>150:
#         raise ValueError
#     else:
#         print(age)

# try:
#     set_age(5)
# except ValueError:
#     print("invalid age")    


# ==================================================
# MODERATE 3: Batch Divider with else
# Loop over pairs [(10, 2), (5, 0), (9, 3)].
# For each pair, try to divide and print the result in an else block.
# Catch ZeroDivisionError in except and print "---" in finally after each pair.
# Hint: use try/except/else/finally together.
# ==================================================
# pairs = [(10, 2), (5, 0), (9, 3)]

# for numerator, denominator in pairs:
#     try:
#         result = numerator / denominator
#     except ZeroDivisionError:
#         print("Cannot divide by zero")
#     else:
#         print(result)
#     finally:
#         print("---")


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
# class insufficcientbalance(Exception):
#     pass
# def withdraw(balance , amount):
#      if balance<amount:
#         raise insufficcientbalance("low balance")
#      else:
#         return balance-amount
# try:
#     print(withdraw(10,100))   
# except insufficcientbalance:
#     print("low balance")
# try:
#     print(withdraw(1000,100))   
# except insufficcientbalance:
#     print("low balance")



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