"""
14. Fibonacci Series
    Print Fibonacci series up to n terms using a while loop.

"""

n = int(input("Enter a number:"))
first = 0
second = 1
count = 0
while(count!=(n-1)):
    sum = first+second
    first = second
    second =  sum
    count = count + 1
print(sum)

