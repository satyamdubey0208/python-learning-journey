# ==========================================
# HOMEWORK 1: Squares List (Easy)
# Use a list comprehension to build the squares of numbers 1 to 10.
# Then make a second version that keeps only the even squares.
# Hint: add if x % 2 == 0 for the filtered version.
# ==========================================
l0 = [num for num in range(1,11)]
print(l0)
l1 = [num for num in range(1,11) if num%2 == 0]
print(l1)


# ==========================================
# HOMEWORK 2: Cube Lookup Table (Medium)
# Use a dictionary comprehension to build {n: n*n*n} (cubes) for numbers 1 to 6.
# Then look up and print the cube of 4.
# Hint: build the dict, then access table[4].
# ==========================================

d0 = {num:num*num*num for num in range(1,7)}
print(d0)
d1 = {num:num*num*num for num in range(1,7) if num == 4}
print(d1)

# ==========================================
# HOMEWORK 3: Vowel Set (Medium)
# Take a word from the user. Use a set comprehension to collect all the
# unique vowels that appear in it. Example: "varanasi" -> {'a', 'i'}.
# Hint: {ch for ch in word if ch in "aeiou"}
# ==========================================

str = input("Enter a string  ")
uniqV = {ch for ch in(str) if ch in("aeiou")}
print(uniqV)

# ==========================================
# HOMEWORK 4: Price with Tax (Medium)
# Given prices = {"pen": 10, "book": 50, "bag": 200}, use a dictionary
# comprehension to build a new dict where every price is increased by 18% tax.
# Hint: {item: price * 1.18 for item, price in prices.items()}
# ==========================================

prices = {"pen": 10, "book": 50, "bag": 200}
new_prices = {k : v*1.18 for k , v in prices.items()}
print(new_prices)

# ==========================================
# HOMEWORK 5: Word Frequency (Tricky)
# Take a sentence from the user. Using a dictionary comprehension over the
# unique words, build {word: count} showing how many times each word appears.
# Example: "abacba a" -> {'a': 3, 'b': 2, 'c': 1}.
# Hint: split into words, then {w: words.count(w) for w in set(words)}.
# ==========================================

sentence  = input("Enter a string ")
word = sentence.split()
uniq = {value : word.count(value) for value in set(word)}
print(uniq)
