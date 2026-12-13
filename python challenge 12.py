# ==================================================
#  Your First Module (Easy)
# Create a module named mymath.py with add(a, b) and multiply(a, b)
# functions. In main.py, import and use both functions.
# Try both "import mymath" and "from mymath import add".
# Uses: creating and importing a module
# ==================================================
# import mymath
# print(mymath.add(10, 20 , 30 ,40))

# from mymath import add
# add(10,20,30,40)


# ==================================================
#  The main Guard (Easy)
# Add an if __name__ == "__main__": block to mymath.py that tests
# your functions. Confirm the test runs when you run mymath.py directly,
# but does NOT run when you import it into main.py.
# Uses: __name__ == "__main__"
# ==================================================

# from mymath import adds
# print(adds(10,20,30,40))




# ==================================================
# BASIC 1: Random Dice (Easy)
# Use the random module to simulate rolling a die 5 times and print
# each result.
# Hint: random.randint(1, 6) in a loop.
# ==================================================
# from random import randint
# for i in range(0,5):

#     print(randint(1,6))




# ==================================================
# BASIC 2: Today's Date (Easy)
# Use the datetime module to print today's date and the current year
# separately.
# Hint: datetime.date.today(), then .year.
# ==================================================

# import datetime
# print(datetime.date.today())
# print(datetime.date.today().year)


# ==================================================
# BASIC 3: Import with Alias (Easy)
# Create a module named greetings.py with a hello(name) function.
# Import it into another file using an alias and call the function.
# Hint: import greetings as g.
# ==================================================
# from GREETING import greet
# greet("satyam","chaitri","naitik","rahul")


# ==================================================
# MODERATE 1: Build a Package
# Create a package folder utils/ with an __init__.py, a strings.py module
# containing shout(text), which uppercases text, and a numbers.py module
# containing is_even(n).
# Import and use both functions from a main.py outside the package folder.
# Hint: from utils.strings import shout.
# ==================================================
# from python_tools.string import shouts
# from python_tools.Numbers import iseven
# shouts("sajdd","satyam ","maytas","sidhant")

# iseven(10,20,23,93,103)

# ==================================================
# MODERATE 2: Save & Load JSON
# Using the json module, save a dictionary of student data to a file,
# then load it back and print it.
# Hint: json.dump() to write and json.load() to read.
# ==================================================
# import json
# student = {
#     "satyam":92,
#     "vijay":12,
#     "jay":22,
#     "sam":32
#           }
# with open("students.json","w") as file:
#     json.dump(student,file)
# with open("students.json","r") as file:
#     content = json.load(file)
#     print(content)




# ==================================================
# MODERATE 3: Password Generator
# Use random to generate a random 8-character password from letters
# and digits.
# Bonus: let the user choose the password length.
# Hint: use random.choice over a string of allowed characters in a loop.
# ==================================================

# from random import choice
# import string
# available_chars = string.ascii_letters + string.digits
# lenghth = input("choose the length of password or press for default length")
# if lenghth == "":
#     lenghth = 8
# password = ""    
# for i in range (0,int(lenghth)):
#     password = choice(available_chars)+password
# print(password)    







# ==================================================
# INTERVIEW 2: Mini Calculator Package
# Build a package named calc/ with:
# - basic.py containing add and subtract
# - advanced.py containing power and factorial (use math)
# Use __init__.py so "from calc import add, power" works directly.
# In main.py, use all four functions.
# Tests: exposing names via __init__.py, e.g. "from .basic import add".
# ==================================================
# from python_tools.basic import add,sub
# from python_tools.advance import power,fact
# print(add(10,20))
# print(sub(10,20))
# print(power(10,2))
# print(fact(5))


# ====power==0,2=====================================
# INTERVIEW 3: Standard Library Scavenger Hunt
# Use the correct standard-library module to:
# (a) find how many days remain until New Year,
# (b) randomly shuffle a list of cards,
# (c) get the current working directory.
# Tests: datetime, random.shuffle, and os.getcwd().
# ==================================================

from datetime import date
today = date.today()
next_year = date(today.year+1,1,1)
day_left = next_year-today
print((day_left).days)


import random 
cards = ["jack","queen","ace","kings"]
random.shuffle(cards)
print(cards)


import os
current_dir = os.getcwd()
print("Current working directory:", current_dir)