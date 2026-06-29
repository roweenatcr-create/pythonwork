
"""
Comprehension is amethod used to new list|set|tuple|dictionaries from a sequence
list comprehension - []
set comprehension - {}
tuple comprehension - ()
dictionary comprehension - {key,value}
syntax:-      3rd         1st       2nd
result = [return value iteration condition]
"""
numbers = [2,4,6,8,10]

squares = [num**2 for num in numbers ]

print(squares)

cubes =[num**3 for num in numbers]

print(cubes)

sum = [num+2 for num in numbers]
print(sum)

