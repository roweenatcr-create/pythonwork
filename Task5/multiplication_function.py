"""
7. Multiplication Table Function
   Write a function that prints the multiplication table of a given number.
"""

def multi(num,n):
    

    for i in range(1,n+1):

        result = i * num
        print(f"{num}*{i} = {result}")
        i = i+1
        

multi(4,8)