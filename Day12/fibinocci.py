def fibi(n):
    count = 0
    first = 0
    second = 1
    while(count!=n):
         sum = first+second
         print(sum)
         first = second
         second =  sum
         count = count + 1
        
print(fibi(7))