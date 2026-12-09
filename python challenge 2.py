# ==========================================
# PROBLEM 3: Find the Largest Number (Difficulty: Medium)
# Find the largest element in a list without using max().
# Uses: Lists, Loop, if
# ==========================================

marks = [10,20,30,70,20,45,450,39,294,42]
M = marks[0]
for i in range(0,len(marks)):
    if(marks[i]>M):
        M=marks[i]

print(M)


print("\n * 20")

# ==========================================
# PROBLEM 4: Prime Number Check (Difficulty: Medium)
# Check whether a given number is Prime or Not Prime.
# Uses: Loop, if, % operator
# ==========================================
import math

num = int(input("Enter a number: "))

if num < 2:
    print("not prime")
else:
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            print("not prime")
            break
    else:
        print("is prime")

# ==========================================
# PROBLEM 5: Count Duplicates in a List (Difficulty: Tricky)
# Find the duplicate elements in a list and display how many times
# each duplicate occurs.
# Uses: Lists, Nested Loops or Dictionary
# ==========================================

marks = [10,20,30,70,20,45,20,450,39,294,42]

# dup = list(marks)
dup = []
for i in marks:
    count = 0
    for j in marks:
        if(i==j):
            count += 1
    if(count > 1 and i not in dup):
      dup.append(i)
print(dup)    
