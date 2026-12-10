# ==========================================
# SOLVE IN VIDEO 1: Sum and Average Together (Easy)
# Write a function stats(nums) that returns BOTH the sum and the average as a
# tuple. Call it and unpack the result into two variables in one line, then print them.
# Uses: multiple return + unpacking
# ==========================================
def stats(nums):
    total = sum(nums)
    return total, total / len(nums)

total_val, avg_val = stats([10, 20, 30, 40])
print("Sum:", total_val, "| Average:", avg_val)


# ==========================================
# SOLVE IN VIDEO 2: Documented Area Function (Easy)
# Write a function area(length, width) that returns the area, with a docstring
# explaining what it does. Then print its docstring using area.__doc__.
# Uses: return + docstring
# ==========================================
def area(length, width):
    """Return the area of a rectangle given its length and width."""
    return length * width

print("Area:", area(10, 5))
print("Docstring:", area.__doc__)


# ==========================================
# HOMEWORK 1: Divide with Remainder (Easy)
# Write a function divide(a, b) that returns BOTH the quotient and the remainder
# as a tuple. Unpack and print them for divide(17, 5) -> expected 3 and 2.
# Hint: return a // b, a % b
# ==========================================
def divide(a, b):
    return a // b, a % b

quotient, remainder = divide(17, 5)
print("Quotient:", quotient, "| Remainder:", remainder)


# ==========================================
# HOMEWORK 2: Scope Detective (Medium)
# Write code with a global x = "global" and a function that creates a local
# x = "local" and prints it. Outside the function, print x too. In a comment,
# explain why the two prints differ.
# Hint: local vs global - Section 2.
# ==========================================
x = "global"

def scope_test():
    x = "local"
    print("Inside function:", x)

scope_test()
print("Outside function:", x)

# Explanation:
# Assigning x = "local" inside scope_test() creates a separate local variable
# that exists only inside the function. It does not change the global x,
# so printing x outside still outputs "global".


# ==========================================
# HOMEWORK 3: Trace the LEGB Ladder (Medium)
# Recreate the nested outer/inner example. Run it, then delete the local x, run
# again; then delete the enclosing x, run again. Note in comments which value
# prints each time and why.
# Hint: Python climbs L -> E -> G - Section 3.
# ==========================================
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print("LEGB output:", x)

    inner()

outer()

# LEGB Trace (Local -> Enclosing -> Global -> Built-in):
# 1. With x = "local" in inner(): prints "local" (found first in L - Local).
# 2. Delete x = "local" in inner(): prints "enclosing" (climbs to E - Enclosing in outer()).
# 3. Also delete x = "enclosing" in outer(): prints "global" (climbs to G - Global at file level).


# ==========================================
# HOMEWORK 4: Min, Max and Average (Medium)
# Write a function summary(nums) that returns the minimum, maximum, AND average
# (three values) as a tuple. Add a docstring. Unpack all three and print them.
# Hint: return min(nums), max(nums), sum(nums)/len(nums)
# ==========================================
def summary(nums):
    """Return the minimum, maximum, and average of a list of numbers."""
    return min(nums), max(nums), sum(nums) / len(nums)

low, high, avg = summary([12, 45, 7, 89, 34])
print(f"Min: {low}, Max: {high}, Average: {avg}")