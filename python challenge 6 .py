# ==========================================
#  Greet with a Default (Easy)
# Write a function greet(name, msg="welcome") that prints a greeting.
# Call it once with just a name, and once with both a name and a custom message.
# Uses: def + default arguments
# ==========================================

def greet(name , msg = "Wellcome"):
    print(name , msg)

greet("satyam")    
greet("satyam","wellcome to mumbai")    

# ==========================================
#  Rectangle Area (Easy)
# Write a function area(length, width) that returns the area (not prints).
# Call it, store the result in a variable, and print it.
# Uses: return value
# ==========================================

def area(length , width):
    return length*width

rectangle = area(10,20)
print(rectangle)
    
# ==========================================
# HOMEWORK 1: Is Even? (Easy)
# Write a function is_even(n) that returns True if n is even, else False.
# Test it with a few numbers.
# Hint: return n % 2 == 0
# ==========================================

def Even(num):
    return num%2 == 0
print( Even(3))
print( Even(2))

# ==========================================
# HOMEWORK 2: Simple Interest (Medium)
# Write a function interest(principal, rate, years) that returns the simple
# interest (P * R * T / 100). Give rate a default of 5. Call it once using the
# default and once overriding it.
# Hint: return the formula; use a default argument for rate.
# ==========================================

def Sintrest(principle,years,rate=0.7):
    return (principle * rate * years)/100

print("simple intrest =" ,Sintrest(10000,2,1.2))
print("simple intrest =" ,Sintrest(10000,2))

# ==========================================
# HOMEWORK 3: Greatest of Three (Medium)
# Write a function biggest(a, b, c) that returns the largest of three numbers
# without using max().
# Hint: compare with if/elif; the "best so far" idea from #11.2.
# ==========================================

def greatest(num1,num2,num3):
    if(num1>num2 and num1>num3 ):
        return num1
    elif(num2>num1 and num2>num3):
        return num2
    else:
        return num3

g = greatest(10,30,20)    
print(g)

# ==========================================
# HOMEWORK 4: Grade from Marks (Medium)
# Write a function grade(marks) that returns "A", "B", "C", or "Fail" based on
# the marks (your own cutoffs). Test it with a few values.
# Hint: if/elif inside the function, then return the grade string.
# ==========================================



# ==========================================
# HOMEWORK 4: Grade from Marks
# ==========================================
def grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"

for m in [88, 65, 45, 30]:
    print(f"Marks {m} -> Grade: {grade(m)}")


# ==========================================
# HOMEWORK 5: Temperature Converter
# ==========================================
def convert(temp, to="F"):
    if to.upper() == "F":
        return (temp * 9 / 5) + 32
    elif to.upper() == "C":
        return (temp - 32) * 5 / 9

print("37°C to F:", round(convert(37), 2))
print("98.6°F to C:", round(convert(98.6, to="C"), 2))