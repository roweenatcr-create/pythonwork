num = int(input("Enter a number:"))
i = 0
first = 0
second = 1
print(first,end="\t")
print(second,end="\t")
while(i<=num-3):
    sum = first+second
  
    print(sum,end="\t")
    first = second
    second = sum
    i = i+1
