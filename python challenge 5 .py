# ==========================================
# : Student Profile CRUD (Easy)
# Create a dict student with name and age. Then: add a course key, update the
# age, safely read a missing email key with .get(), and delete the course.
# Print the dict after each step.
# Uses: add, update, get, delete
# ==========================================

from collections import defaultdict, Counter

# student = {"name":"satyam","age":19}
# print(student)
# student["course"] = "computer engineer"
# print(student)
# student["age"] = "20"
# print(student)
# print(student.get("email","not available"))
# del student["course"]
# print(student)


# ==========================================
#  Print a Price List (Easy)
# Given prices = {"pen": 10, "book": 50, "bag": 200}, loop over it with
# .items() and print each line as "pen costs 10".
# Uses: .items() looping
# ==========================================

# prices = {"pen": 10, "book": 50, "bag": 200}
# for k,v in prices.items():
#     print(f"{k} cost {v}")

# ==========================================
# HOMEWORK 1: Phone Book (Easy)
# Build a phone book dict with 3 name -> number entries. Ask the user for a name
# and print the number using .get() so a missing name prints "Not found"
# instead of crashing.
# Hint: book.get(name, "Not found")
# ==========================================

# Phone = {"name1":"num1","name2":"num2","name3":"num3"}
# for k,v in Phone.items():
#    k1 = input("Enter name")
#    print( Phone.get(k1,"not found"))
#    break

# ==========================================
# HOMEWORK 2: Total & Highest (Medium)
# Given marks = {"math": 90, "sci": 85, "eng": 78}, use looping to print the
# total marks and the subject with the highest marks.
# Hint: loop .values() for the total; loop .items() tracking the best.
# ==========================================

# marks = {"math": 90, "sci": 85, "eng": 78}
# total = 0
# highest = 0

# for k,v in marks.items():
#     total = sum(marks.values())
#     print(total)
#     break
    
# for k,v in marks.items():
#     if v > highest:
#         highest = v
#         bestsub = k

# print(f"subject {bestsub} marks {highest}")                

# ==========================================
# HOMEWORK 3: Nested Student Records (Medium)
# Create a nested dict of 3 students, each with name and gpa. Loop over it and
# print each student's name and gpa. Then print the name of the student with
# the highest gpa.
# Hint: nested dict + .items() + best-so-far tracking.
# ==========================================

# student = {"rahul":10,"karan":9.2,"virat":11}
# for k,v in student.items(): 
#     print(f"{k}  {v}")
# hgpa = 0
# name = ""
# for k,v in student.items():
#     if v > hgpa:
#         hgpa = v
#         name = k

# print(f"{name}  {hgpa}") 



# ==========================================
# HOMEWORK 4: Count Letters with defaultdict (Medium)
# Take a word from the user. Use defaultdict(int) to count how many times each
# letter appears, and print the result.
# Hint: counts = defaultdict(int), then counts[ch] += 1.
# ==========================================       

# word = input("Enter a word ")
# count = defaultdict(int)
# for ch in word:
#     count[ch] += 1

# print(count) 


# ==========================================
# HOMEWORK 5: Word Frequency with Counter (Tricky)
# Take a sentence from the user. Split it into words and use Counter to find
# the 3 most common words. Print them with their counts.
# Hint: Counter(sentence.split()).most_common(3)
# ==========================================


sentence = input("Enter a a sentence")
words = sentence.split()
print(Counter(words).most_common(3))

