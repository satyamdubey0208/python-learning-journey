# ==================================================
#  Student Pass Check
# Create a Student class with name and marks attributes.
# Add has_passed() that returns True when the marks are at least 40.
# ==================================================
class student:
    def passed(self,marks):
        if int(marks) >= 40:
            return "pass"
        else:
            return "fail"

s1 = student()        
s2 = student()        
s3 = student()        
print(s1.passed(40))
print(s2.passed(90))
print(s3.passed(30))

# ==================================================
#  Rectangle Measurements
# Create a Rectangle class with width and height.
# Add area() and perimeter() methods.
# ==================================================
class rectangle:
    
    def __init__(self,a,b):
       self. width = a
       self.hieght = b

    def area(self):
        return self.hieght * self.width
    def perimeter(self):
        return 2*(self.width+self.hieght)

shape1 = rectangle(10,20)
print(shape1.perimeter())
print(shape1.area())
    




# ==================================================
# BASIC 1: Car Details
# Make a Car class with brand and speed attributes.
# Add show() to display both values clearly.
# ==================================================

class Car:
    def __init__(self):
        self.brand = str(input("Enter brand"))
        self.speed = float(input("Enter Speed"))
    def show(self):
        print(f"Car brand is {self.brand}")
        print(f"Car  speed =  {self.speed}")

c1 = Car()
c1.show()
        


# ==================================================
# BASIC 2: Book Titles
# Create a Book class with title and author attributes.
# Make three Book objects and print their titles in a loop.
# ==================================================

class Book:
    def __init__(self):
        self.title = input("Enter title")
        self.author= input("Enter author")
    def show(self):
        print(self.title)
        print(self.author)

b1 = Book()
b1.show()

# ==================================================
# BASIC 3: Counter
# Create a Counter class initialized with a count of zero.
# Add increment(). Increment one object five times and print its count.
# ==================================================
class counter:
    count = 0
    def increment(self):
        self.count += 1
        print(self.count)
obj = counter()
obj.increment()
obj.increment()
obj.increment()
obj.increment()

# ==================================================
# MODERATE 1: Count Bank Accounts
# Extend BankAccount with a shared total_accounts class attribute.
# Increase it whenever an account is created, then display the total
# after creating three accounts.
# Hint: update the class attribute from __init__.
# ==================================================
class bankaccount:
    total_acc = 0
    def __init__(self):
        bankaccount.total_acc += 1
        print(self.total_acc)
        

        

account1 = bankaccount()
account2 = bankaccount()
account3 = bankaccount()
account4 = bankaccount()




# ==================================================
# MODERATE 2: Temperature Conversion
# Create a Temperature class that stores a Celsius value.
# Add static method c_to_f(c) to convert Celsius to Fahrenheit, and
# instance method fahrenheit() that uses the static method.
# ==================================================
class Temperature:
    def get(self):
        self.celsius = float(input("Enter temperature in celsius: "))

    @staticmethod
    def c_to_f(celsius):
        return (celsius * 1.8) + 32

    def show_fahrenheit(self):
        f = Temperature.c_to_f(self.celsius)
        print("Fahrenheit:", f)


t1 = Temperature()
t1.get()
t1.show_fahrenheit()





        
        



# ==================================================
# MODERATE 3: Playlist
# Create a Playlist class that stores songs in a list.
# Add add_song(), remove_song(), and total() methods.
# ==================================================

class playlist:
    song_list =[]
    def add_song(self):
        self.song = input("Enter song name")
        playlist.song_list.append(self.song)
    def remove_song(self):
        self.songd = input(f"choose song to delete{playlist.song_list}")
        playlist.song_list.remove(self.songd)

    def total(self):
        print(playlist.song_list)


p1 = playlist()
p1.add_song()
p1.add_song()
p1.add_song()
p1.add_song()
p1.add_song()
p1.add_song()
p1.total()
p1.remove_song()
p1.remove_song()
p1.total()

        

# ==================================================
# INTERVIEW 1: Alternate Person Constructor
# Add class method from_string() to Person. It should create a Person
# from a string containing a name and age separated by a hyphen.
# ==================================================
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls,name_age):
        d = name_age.split("-")
        
        
      
        return cls(d[0],d[1])

    
    def pri(self):
        print(self.name)
        print(self.age)
        


p1 = person("satyam",19)    
p2 = person.from_string("satyam-19")    
p1.pri()
p2.pri()


        




# ==================================================
# INTERVIEW 2: Class and Instance Attributes
# Use Dog.species = ... to change the class attribute, then compare with
# setting d1.species = ... on one instance. Show what d2 sees in each case.
# Hint: an instance attribute can shadow the class attribute.
# ==================================================
class dog:
    species = "mammal"

d1 = dog()
d2 = dog()

# Case 1: Class attribute change kiya -> d1 aur d2 dono ke liye badla
dog.species = "Birds"
print("Case 1 - d1:", d1.species)  # Birds
print("Case 1 - d2:", d2.species)  # Birds

# Case 2: Sirf d1 par set kiya -> d1 ne apna personal variable bana liya, d2 par koi asar nahi
d1.species = "Reptile"
print("Case 2 - d1:", d1.species)  # Reptile
print("Case 2 - d2:", d2.species)  # Birds

# ==================================================
# INTERVIEW 3: Stack
# Build a LIFO Stack class backed by a list.
# Implement push(), pop(), peek(), and is_empty().
# Handle attempts to pop from an empty stack gracefully.
# ==================================================
class Stack:
    def __init__(self):
        self.stak = []

    def is_empty(self):
        return len(self.stak) == 0

    def push(self, item):
        self.stak.append(item)

    def pop(self):
        if self.is_empty():
            print("Empty stack")
            return None
        val = self.stak.pop()
        print(f"{val} popped")
        return val

    def peek(self):
        if self.is_empty():
            print("Empty stack")
            return None
        return self.stak[-1]



s = Stack()
s.push(10)
s.push(20)
print("Top element:", s.peek())  
s.pop()                          
s.pop()                          
s.pop()                          