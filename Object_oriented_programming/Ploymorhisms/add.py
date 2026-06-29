def add(*args):# *args will accept or pass any number of parameter as tuple 
    print(sum(args))
add(10)
add(10,20)
add(10,20,30)# tuple is used because the order cannot be changed also it cannot be upadated in the sequence. 
# ** will accept or pass any number of parameter as dictionary
# Example 

def display_name(**kwargs):
    print(kwargs["name"])
    print(kwargs["course"])
    print(kwargs)

display_name(roll=123,name="ajith",course="django")
