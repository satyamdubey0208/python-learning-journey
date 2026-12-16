# ==================================================
#  Dog Counter
# Give a Dog class a class attribute count that increases by 1 every time
# a new dog is created. Add a @classmethod how_many() that prints the total.
# Create 3 dogs and call the method.
# ==================================================
# class Dog:
#     count = 0
#     def __init__(self):
#         Dog.count += 1  

#     @classmethod
#     def how_many(cls):
#         print(cls.count)


# d1 = Dog()
# d2 = Dog()
# d3 = Dog()
# Dog.how_many()  

   

     

      


# ==================================================
#  Person Alternate Constructor
# Add a @classmethod from_string() to a Person class so that
# Person.from_string("Rajeev-30") returns a Person with name "Rajeev"
# and age 30. This is the alternate constructor pattern.
# ======================================================

# class person:
#     def __init__(self,name,age):
#         self.name = name 
#         self.age = age

#     @classmethod
#     def from_string(self,name_age):
#         self.D = name_age.split("-")
#         self.name = self.D[0]
#         self.age = self.D[1]
#         return self(self.name,self.age)
#     def show(self):
#         print(self.name)
#         print(self.age)

# p1 = person("satyam",19)
# p1.show()
# p2 = person.from_string("satyam-19")
# p2.show()






# ==================================================
#  Temperature Conversion
# Build a Temperature class with a @staticmethod c_to_f(c) and an
# instance method fahrenheit() that reuses it.
# Test both methods.
# ==================================================

# class temperature:
   
#     @staticmethod
#     def c_to_f(cel)    :
#         return int((cel*1.8)+32)
#     def feh(self,celcius):
#         print(f"Temperature = {self.c_to_f(celcius)} in fahrenheit")

# t1 = temperature()        
# t1.feh(100)



    


# ==================================================
# BASIC 1: Circle Area
# Create a Circle class with a @staticmethod area(r) that returns
# pi multiplied by r squared. Call it without creating an object.
# ==================================================
# import math
# class circle:
#     @staticmethod
#     def area(r):
#         return float(math.pi*(r**2))

# print(circle.area(24)    )






# ==================================================
# MODERATE 1: Product from CSV
# Add a @classmethod from_csv_line() to a Product class that parses
# "Pen,10,50" (name, price, quantity) into a Product object.
# Hint: split on the comma and convert the numbers with int().
# ==================================================

# class product:
#     def __init__(self,n,p,q):
#         self.name = n
#         self.price = p
#         self.quantity = q
#     @classmethod
#     def from_string(self,st)        :
#         self.D = st.split(",")
#         self.name = self.D[0]
#         self.price = self.D[1]
#         self.quantity = self.D[2]
#         return self(self.name,self.price,self.quantity)
#     def show(self):
#         print(self.name)
#         print(self.price)
#         print(self.quantity)

# p1 = product("montex",10,1000)
# p1.show()
# p2 = product.from_string("monx,100,10000")
# p2.show()

# ==================================================
# MODERATE 3: Email Validator
# Create a Validator class with a @staticmethod is_valid_email(email)
# that returns True if the string contains "@" and ".".
# Test it on 3 strings.
# ==================================================

# class validator:
#     @staticmethod
#     def is_valid_email(email):
#         return( "@" in email and "." in email)

# print(validator.is_valid_email("mynameis93227@gmail.com"))    
# print(validator.is_valid_email("mynameis93227gmail.com"))    
# print(validator.is_valid_email("mynameis93227@gmailcom"))    
    

# ==================================================
# INTERVIEW 1: Why Use cls in an Alternate Constructor?
# Explain with code why an alternate constructor uses cls(...) instead
# of a hard-coded class name. Show what breaks if a subclass calls the
# hard-coded version.
# ==================================================
# class SectionA:
#     def __init__(self,name,age = 18):
#         self.name = name
#         self.age = age
#     @classmethod
#     def alt(cls , name ,age):
#         cls.name = name
#         cls.age = age
#         return cls(cls.name,cls.age)
#     @classmethod
#     def hard_coaded(cls,name_age):
#        cls.name,cls.age = name_age.split("-")
#        return SectionA(cls.name,cls.age)
#     def show(self):
#         print(self.name)
#         print(self.age)

# class SectionB(SectionA):
#     pass

# B = SectionB.hard_coaded("satyam-19")
# B1 = SectionB("satyam",20)
# B.show()
# B1.show()
# print(isinstance(B,SectionB))
# print(isinstance(B1,SectionB))
    



# ==================================================
# INTERVIEW 2: Static Method or Module-Level Function?
# When would you choose a @staticmethod over a module-level plain
# function? Give one code example supporting each side.
# Hint: consider grouping/namespacing versus having no real link to
# the class.
# ==================================================


# Answer use @static methods when your function needs to be tied from class
# use modular functions when there is a need of general functions


# ==================================================
# INTERVIEW 3: Date Alternate Constructors
# Build a Date class taking day, month, and year.
# Add two alternate constructors: from_string("25-07-2026") and
# today() (use the datetime module).
# Both constructors must return a Date object via cls.
# ==================================================
from datetime import date
class Date:
    def __init__(self, date,month,year):
        self.date = date
        self.month = month
        self.year = year
    @classmethod
    def from_string(self,D)    :
        self.date,self.month,self.year = D.split("-")
        return self(self.date,self.month,self.year)
        return self(self.date,self.month,self.year)
    @classmethod
    def from_module(self):
        t = date.today()
        return self(t.day, t.month, t.year)
    def show(self):
        print(self.date, self.month,self.year)

D1 = Date(10,12,2026)    
D2 = Date.from_string("10-12-2026")    
D3 = Date.from_module()    
D1.show()
D2.show()
D3.show()

