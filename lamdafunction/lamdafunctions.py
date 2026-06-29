"""
anonymous functions on a single function expression 
"""

def add(a,b):
    return a+b
print(add(4,5))
"""
in this case we use lamda funtion on a single expression.
"""

add = lambda n1,n2:n1+n2
print(add(3,4))

sub = lambda n2,n3:n2-n3
print(sub(5,3))

odd_or_even = lambda num: "even" if num%2 == 0 else "odd"
print(odd_or_even(10))

square = lambda num : num **2
print(square(3))

largest = lambda num1,num2:num1 if num1>num2 else num2
print(largest(6,9))

min_two = lambda n1,n2 :n1 if n1<n2 else n2
print(min_two(9,4))