# ==========================================
# Sum Any Numbers (Easy)
# Write a function total(*args) that returns the sum of however many numbers
# are passed. Test it with 2 numbers, 5 numbers, and none.
# Uses: *args
# ==========================================

def add(*args):
   return sum(args)
print(add(10,20,30,40))


# ==========================================
#  Print a Profile (Easy)
# Write a function profile(**kwargs) that prints every key-value pair passed to it
# as "key: value". Call it with a few named arguments.
# Uses: **kwargs + .items()
# ==========================================

def profile(**kwargs):
   for k,v in kwargs.items():
      print(f"{k} : {v}")
profile(name="satyam",age = 19)

# BASIC 1: Multiply Everything (Easy)
# Write a function multiply(*args) that returns the product of all numbers passed.
# multiply(2, 3, 4) -> 24.
# Hint: start a result at 1, loop over args, multiply each.

def multiply(*args):
    r = 1
    for arg in args:
        r = r*arg
    return r        

print(multiply(2,2,2))


# BASIC 2: Count the Arguments (Easy)
# Write a function how_many(*args) that returns how many arguments were passed.
# Test with different counts.
# Hint: len(args).

def count(*args):
    return len(args)
print(count(10,20,30,40))

# BASIC 3: Greeting with kwargs (Easy)
# Write a function describe(**kwargs) that prints "name is Amit", "age is 21",
# etc., for whatever keyword arguments are passed.
# Hint: loop kwargs.items()

def greeting(**kwargs):
    for k,v in kwargs.items():
        print(f"{k} is {v}")

greeting(name="satyam",age = 19, course="CO")        

# MODERATE 1: Max of Many (Medium)
# Write a function biggest(*args) that returns the largest number passed
# without using max(). Handle the empty case by returning None.
# Hint: "best so far" pattern from #11.2, looping over args.

def biggest(*args):
    high = 0
    for v in args:
        if(v>high):
            high=v
    return high
print(biggest(10,20,30,50,70,2000,398398,98328,93894))        



# MODERATE 2: Spread a List (Medium)
# Write a function add3(a, b, c) that returns the sum of three numbers. Then,
# given a list nums = [4, 5, 6], call add3 by unpacking the list with *.
# Hint: add3(*nums).

def add3(*args):
    s = 0
    for num in args:
      s = num+s
    return s
l = [10,20,30,40]  
print(add3(*l))

# MODERATE 3: Order Summary (Medium)
# Write a function order(customer, *items, **details). Print the customer name,
# the list of items, and any extra details (like discount=10). Call it with a name,
# several items, and a couple of keyword details.
# Hint: combine positional + *args + **kwargs in the correct order.

def order(customer,*args,**kwargs):
    print(customer)
    for v in args:
        print(v)

    for k,v in kwargs.items():
            print(f"{k} {v}")  
print(order("satyam dubey","vegetables","grocieries","oils","medicines","supplements",total = 10020,discout= 600,payment_method = "cash"))              


# INTERVIEW 1: Predict the Output (Tricky)
# Without running it, predict what this prints, then verify:
def f(a, b=2, *args, **kwargs):
    print(a, b, args, kwargs)
f(1)                        #output 1 2 () {}
f(1, 2, 3, 4, x=5)          #1 2 (3,4) {x:5}
f(1, x=9)                   # 1 2 () {x:9}
# Tests: understanding of argument order & how each slot fills.


# INTERVIEW 2: Build Your Own print-sum (Tricky)
# Write a function my_sum(*args, sep="+") that prints the numbers joined by the
# separator and then the total. my_sum(1, 2, 3) -> "1+2+3=6". The
# separator must be changeable via a keyword.
# Tests: mixing *args with a keyword-only default; string joining.

def my_sum(*args, sep="+"):
    numbers = sep.join(str(number) for number in args)
    total = sum(args)
    print(f"{numbers}={total}")
    


my_sum(1, 2, 3)
my_sum(1, 2, 3, sep="-")


# INTERVIEW 3: Merge Dictionaries with ** (Tricky)
# Write a function merge(**kwargs) that accepts keyword arguments and returns
# them as one dictionary. Then, given two dicts a = {"x": 1} and b = {"y": 2},
# call it by unpacking both with ** so the result is {'x': 1, 'y': 2}.
# Tests: unpacking multiple dicts into **kwargs -> merge(**a, **b).

def merge(**kwargs):
    return kwargs

d1={"name":"satyam","age":19}
d2={"namee":"satyddam","agee":129}
print(merge(**d2,**d1))