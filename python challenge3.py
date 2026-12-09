# ==========================================
# : Create a Book Record (Easy)
# Create a named tuple Book with fields title, author, year.
# Make one book and print a sentence using field names,
# like "Wings of Fire by Kalam (1999)"
# Uses: namedtuple + attribute access
# ==========================================
from collections import namedtuple
Book = namedtuple("Book",["title","author","year"])
b1 = Book("Wings of fire","A.P.J Abdul Kalam ",1999)
print(b1)

# ==========================================
#  Build from a Row with _make() (Easy)
# Using the same Book tuple, you have a row ["Ignited Minds", "Kalam", 2002].
# Use _make() to turn it into a Book, then print the author.
# Uses: _make()
# ==========================================
l1 = ["ignited minds","Kalam",2002]
s2 = Book._make(l1)
print(s2)

# ==========================================
# HOMEWORK 1: Point in 2D (Easy)
# Create a named tuple Point with fields x and y.
# Make a point (3, 7) and print its coordinates using field names.
# Hint: Point = namedtuple("Point", ["x", "y"])
# ==========================================

point = namedtuple("point",["x","y"])
p1 = point(1,2)
print(p1)

# ==========================================
# HOMEWORK 2: Record to Dictionary (Medium)
# Create an Employee named tuple with name, dept, salary.
# Make one employee, then convert it to a dictionary using _asdict() and print it.
# Hint: emp._asdict()
# ==========================================

Employee = namedtuple("Employee", ["name", "dept", "salary"])
e1 = Employee("Satyam", "AI ML", 72000)
d2 = Employee._asdict(e1)
print(d2)

# ==========================================
# HOMEWORK 3: Give a Raise with _replace() (Medium)
# Using your Employee tuple, create a new record where the salary is
# increased by 5000 using _replace(). Print both the original and the
# updated record to prove the original didn't change.
# Hint: emp._replace(salary=emp.salary + 5000)
# ==========================================

e2 = e1._replace(salary = e1.salary+5000)
print(e1)
print(e2)


# ==========================================
# HOMEWORK 4: Print the Field Names (Medium)
# Create a Movie named tuple with title, director, rating.
# Print all its field names using _fields.
# Hint: Movie._fields
# ==========================================

movie = namedtuple("movie",["title","director","rating"])
print(movie._fields)

# ==========================================
# HOMEWORK 5: Rows to Records (Tricky)
# You have a list of rows:
# rows = [["Amit", 21, 8.5], ["Neha", 20, 9.1], ["Ravi", 22, 7.8]]
# Create a Student named tuple (name, age, gpa). Loop over the rows,
# use _make() to convert each into a Student, and print each student's name and gpa.
# Hint: loop the rows, call Student._make(row) each time.
# ==========================================

rows = [["Amit", 21, 8.5], ["Neha", 20, 9.1], ["Ravi", 22, 7.8]]



student = namedtuple("student",["name","age","gpa"])
s1 = student._make(rows[0])
s2 = student._make(rows[1])
s3 = student._make(rows[2])
print(s1)
print(s2)
print(s3)