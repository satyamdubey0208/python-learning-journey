# Create a list of your 5 favourite programming languages. Print the first and the 
#  last one using both positive and negative indexing. 

X = ['C','C++','Python','C#','Java']
print (X[0],X[4])
print (X[-5],X[-1])

# Given 
# marks = [45, 67, 89, 23, 90, 56, 78] :
# Print the first 3 marks
# Print the last 2 marks
# Print every alternate mark
# Print the list in reverse

marks = [45, 67, 89, 23, 90, 56, 78]

print(marks[0:3:1])
print(marks[-1:-3:-1])
print(marks[0:len(marks):2])
print(marks[-1:-(len(marks)):-1])

# ==========================================
# PROBLEM 3: Todo List Manager (Medium)
# Start with todos = ["wake up", "study"]. Then:
# - Add "exercise" at the end
# - Add "meditate" at the very beginning
# - Remove "study"
# - Replace the last item with "sleep"
# - Print the final list
# ==========================================

todos = ["wake up", "study"]
todos.append("excercise")
print(todos)
todos.insert(0,"meditate")
print(todos)
todos.remove("study")
print(todos)
todos.pop()
todos.append("sleep")
print(todos)



# ==========================================
# PROBLEM 4: Student Record (Nested) (Medium)
# Create a nested list where each inner list is [name, marks] for 3 students.
# Print the name of the 2nd student and the marks of the 3rd student.
# ==========================================


record = [
    ["satyam",94],
    ["rahul",89],
    ["chaitri",79]
]
print(record)
print(record[1][0])
print(record[2][1])




# ==========================================
# PROBLEM 5: Unpack the Coordinates (Medium)
# You have data = [101, "Varanasi", 25.3, 82.9] (id, city, lat, lon).
# Unpack it into four named variables in a single line and print a sentence using them.
# ==========================================

data = [101, "Varanasi", 25.3, 82.9]
id = data[0]
city = data[1]
lat = data[2]
lon= data[3]

print(f"\nid = {id} \n city = {city} \n lat = {lat} \n lon = {lon}")

# ==========================================
# PROBLEM 6: The Copy Trap (Tricky)
# Create original = [1, 2, 3]. Make a copy called backup. Append 99 to backup.
# Print both lists and explain (in a comment) why original did NOT change.
# Then deliberately create the bug using = and observe the difference.
# ==========================================

orignal = [1,2,3]
backup = orignal
backup.append(99)
print(backup)      #backup = 1,2,3,4,99
print(orignal)      # orignal list changed too bcoz backup and orignal point on a same list
                    # to cretae new list follow the follwing syntax

backup = list(orignal)     #or
backup = orignal[0:len(orignal)]        #or
backup = orignal.copy()            
backup.append(99)
print(backup)      #backup = 1,2,3,4,99,99
print(orignal)     #orignal = 1,2,3,4,99



# ==========================================
# CHALLENGE: Mini Leaderboard (Bonus)
# Given scores = [40, 80, 65, 95, 70], without using sort() yet -
# find the highest and lowest using slicing tricks after you learn them,
# OR rearrange manually using index assignment.
# Print "Winner is at position X". (We'll improve this in a later video.)
# ==========================================




                  

scores = [40, 80, 65, 95, 70]

highest = scores[0]
lowest = scores[0]
winner_index = 0

for i in range(0,len(scores)):
    if scores[i] > highest:
        highest = scores[i]
        winner_index = i

for j in range(0,len(scores)):
    if scores[j] < lowest:
        lowest = scores[j]

print("Highest:", highest)
print("Lowest:", lowest)
print(f"Winner is at position {winner_index}")