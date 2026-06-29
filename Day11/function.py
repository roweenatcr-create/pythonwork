"""
functions : functions are used for specific task or  repeated actions of a set of operations

there are two types of functions :
1. Bulit in functions - which in built functions
example :
print()
sum()
len()
min()
max()


2. user defined functions - defined by user itself
it is built in two steps
1. function definition
2. function call

syntax:
  
def function_name(parameter 1, parameter 2, parameter 3......):
    function definition or body

function call

"""

def say_morning():
    print("Good Morning")

say_morning()
say_morning()
say_morning()

def sub(num1,num2):
    print(num1-num2)

sub(6,4)

def leap_year(year):
    if (year%100 == 0 and year%400 == 0) or (year%100 != 0 and year%4 == 0):
        return True
    else:
        return False
    
qert = leap_year(1900)
print(qert)
print(leap_year(1900))
