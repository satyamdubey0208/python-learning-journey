# ==================================================
# Write & Read Back (Easy)
# Using with, write three lines of text to diary.txt.
# Then open it again and print the whole file.
# Uses: with + write + read
# ==================================================
with open("diary.txt", "w") as file:
    file.write("Today is a new day.\n")
    file.write("I am learning Python file handling.\n")
    file.write("Practice helps me improve.\n")

with open("diary.txt", "r") as file:
    content = file.read()
    print(content)



# ==================================================
#  Safe File Reader (Easy)
# Ask the user for a filename and print its contents.
# Use try/except so a missing file prints "File not found"
# instead of crashing.
# Uses: with + FileNotFoundError
# ==================================================

filename = input("Enter filename: ")
try:
    with open(filename, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found")

# ==================================================
# BASIC 1: Save a Quote (Easy)
# Write your favourite quote to quote.txt using with and write mode.
# Then read it back and print it.
# Hint: with open("quote.txt", "w") as f:
# ==================================================

with open("quote.txt", "w") as file:
    content = input("Write your favourite quote: ")
    file.write(content + "\n")
with open("quote.txt", "r") as file:
    content = file.read()
    print(content)



# ==================================================
# BASIC 2: Append a Log (Easy)
# Open log.txt in append mode and add a new line each time the program runs.
# Run it 3 times and confirm all three lines are there (nothing erased).
# Hint: mode "a".
# ==================================================
with open("log.txt", "a") as file:
    content = input("Enter your log entry: ")
    file.write(f"{content}\n")

# ==================================================
# BASIC 3: Count the Lines (Easy)
# Read a text file and print how many lines it contains.
# Hint: readlines() gives a list — use len().
# ==================================================
with open("log.txt", "r") as file:
    lines = file.readlines()
    print("Number of lines in file:", len(lines))



# ==================================================
# MODERATE 1: Word Counter
# Read a text file and count the total number of words in it.
# Split each line and add up the word counts.
# Hint: loop through the file, use len(line.split()), and accumulate.
# ==================================================

with open("log.txt", "r") as file:
    words_count = 0
    for line in file:
        words_count += len(line.split())
    print("Total number of words in file:", words_count)


# ==================================================
# MODERATE 2: Copy a File
# Read all content from source.txt and write it into copy.txt.
# Use two with blocks (or one nested block).
# Handle the case where the source file is missing.
# Hint: read from one file, write to another, and wrap in try/except.
# ==================================================

try:
    with open("source.txt", "r") as source_file:
        content = source_file.read()
    with open("copy.txt", "w") as copy_file:
        copy_file.write(content)
except FileNotFoundError:
    print("Source file not found")




# ==================================================
# MODERATE 3: Simple Notes App
# Ask the user to type notes line by line until they type "quit".
# Save all notes to notes.txt, then read the file back and print every note
# numbered.
# Hint: loop and append notes to a list, then write them; use enumerate()
# to number them.
# ==================================================
notes = []
while True:
    note = input("Enter a note (or type 'quit' to finish): ").strip()
    if note.lower() == "quit":
        break
    notes.append(note)

with open("notes.txt", "w") as file:
    for note in notes:
        file.write(note + "\n")

with open("notes.txt", "r") as file:
    for number, note in enumerate(file, start=1):
        print(f"{number}. {note.strip()}")



# ==================================================
# INTERVIEW 1: Most Common Word
# Read a text file and find the word that appears most often.
# Use Counter from the collections module. Print the word and its count.
# Tests: file reading + Counter(...).most_common(1).
# ==================================================

from collections import Counter

with open("log.txt", "r") as file:
    words = []
    for line in file:
        words.extend(line.split())

word_counts = Counter(words)
if word_counts:
    word, count = word_counts.most_common(1)[0]
    print(f"Most common word: {word} ({count} times)")
else:
    print("The file contains no words.")


# ==================================================
# INTERVIEW 2: Remove Duplicate Lines
# Read a file that may have duplicate lines.
# Write a new file containing only the unique lines, keeping their
# first order of appearance.
# Tests: track seen lines with a set and write the filtered output.
# ==================================================

seen_lines = set()
unique_lines = []

with open("log.txt", "r") as source_file:
    for line in source_file:
        if line not in seen_lines:
            seen_lines.add(line)
            unique_lines.append(line)

with open("unique_lines.txt", "w") as output_file:
    output_file.writelines(unique_lines)

# ==================================================
# INTERVIEW 3: Predict the Output
# You run this twice. What is in data.txt after the SECOND run, and why?
# with open("data.txt", "w") as f:
#     f.write("hello\n")
# with open("data.txt", "a") as f:
#     f.write("world\n")
# Tests: understand that "w" erases the file each run, while "a" appends.
# ==================================================