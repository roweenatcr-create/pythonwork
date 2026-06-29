"""
14. Fibonacci Series Function
    Create a function to generate Fibonacci series up to n terms.
"""
def fibi(n):
    count = 0
    first = 0
    second = 1
    print(first,end=",")
    print(second,end=",")
    while(count!=n-1):
         
         sum = first+second
         print(sum,end=",") 
         first = second
         second =  sum
         count = count + 1 
 
    
fibi(7)
