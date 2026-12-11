from functools import reduce
# ==========================================
#  Double Every Number (Easy)
# Given nums = [1, 2, 3, 4, 5], use map() with a lambda to build a list where
# every number is doubled.
# Uses: map + lambda
# ==========================================

nums = [1, 2, 3, 4, 5]
new_nums = list(map(lambda n:n+n,nums))
print(new_nums)

# ==========================================
#  Keep the Positives (Easy)
# Given nums = [-3, 5, -1, 8, 0, -7, 2], use filter() with a lambda to keep
# only the positive numbers.
# Uses: filter + lambda
# ==========================================

nums = [-3, 5, -1, 8, 0, -7, 2]
new_nums = list(filter(lambda n:n>0 , nums))
print(new_nums)

# ==========================================
# HOMEWORK — BASIC
# ==========================================

# BASIC 1: Cube with Lambda (Easy)
# Write a lambda cube that returns the cube of a number. Test it on 2, 3, and 5.
# Hint: cube = lambda x: x ** 3

cube = lambda n:n**3
print(cube(3))
print(cube(2))
print(cube(4))

# BASIC 2: Uppercase All (Easy)
# Given words = ["python", "lambda", "map"], use map() to build a list of the
# words in UPPERCASE.
# Hint: map(lambda w: w.upper(), words)

words = ["python", "lambda", "map"]
capital_words = list(map(lambda w:w.upper(),words))
print(capital_words)

# BASIC 3: Filter the Odds (Easy)
# Given numbers 1 to 20, use filter() to keep only the odd numbers.
# Hint: filter(lambda x: x % 2 != 0, range(1, 21))

nums = [2,4,5,39,495,204,21,20,304,50]
odd_nums = list(filter(lambda n:n%2 != 0,nums))
print(odd_nums)

# MODERATE 1: Sum with reduce (Medium)
# Using reduce(), find the sum of all numbers in [5, 10, 15, 20]. Then modify it
# to find the maximum instead.
# Hint: for max, reduce(lambda a, b: a if a > b else b, nums).

num = [5, 10, 15, 200]
addition = reduce(lambda a,b:a+b,num)
print(addition)

max = reduce(lambda a,b:a if(a>b) else b,num)
print(max)


# MODERATE 2: Sort by Last Letter (Medium)
# Given names = ["Amit", "Neha", "Ravi", "Sara"], sort them by their last letter
# using sorted() with a lambda key.
# Hint: sorted(names, key=lambda n: n[-1])

names = ["Amit", "Neha", "Ravi", "Sara"]
sort_list = lambda List : sorted (List,key = lambda n:n[-1])
sort_names = sort_list(names)
print(sort_names)


# MODERATE 3: Clean the Prices (Medium)
# Given raw = ["$100", "$250", "$99"], use map() to strip the $ and convert
# each to an integer. Then use filter() to keep only prices above 100.
# Hint: chain map then filter; p.replace("$", "").

raw = ["$100", "$250", "$99"]

new_raw = list(map(lambda n:int(n.replace("$","")),raw))
list_above100 = list(filter(lambda n:int(n)>100 , new_raw))
print(new_raw)
print(list_above100)


# ==========================================
# INTERVIEW 1: map + filter vs Comprehension [Tier: Interview / Tricky]
# Using range(1, 11), generate a list of squares of all even numbers
# from 1 to 10 (expected: [4, 16, 36, 64, 100]) in two ways:
# 1. Using map() + filter() with lambdas
# 2. Using a list comprehension
# Add a comment explaining which version is more readable and why.
# ==========================================

even_sqr = list(map(lambda n:n**2,filter(lambda n:n%2==0,range(1,11))))
print(even_sqr)

even_sqr2 =list( (n**2 for n in range(1,11)  if n%2 ==0))
print(even_sqr2)

# ==========================================
# INTERVIEW 2: Longest Word with reduce [Tier: Interview / Tricky]
# Given words = ["hi", "python", "lambda", "ok"], use reduce() and a
# lambda to find the longest word. (If two words tie in length, keep
# the first one.)
# ==========================================

words = ["hi", "python", "lambda", "ok"]
longest_word = reduce(lambda a, b: a if len(a) >= len(b) else b, words)
print(longest_word)


# ==========================================
# INTERVIEW 3: Predict the Output [Tier: Interview / Tricky]
# Without running it first, write a comment predicting the output of:
r = list(map(lambda x: x * 2, filter(lambda x: x > 2, [1, 2, 3, 4, 5])))  # Prediction: [6, 8, 10]
# Then run it and verify your prediction.
# ==========================================