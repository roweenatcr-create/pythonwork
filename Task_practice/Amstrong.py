num = int(input("Enter a  number:"))

count = 0
num_copy = num

while(num!=0):
    digit = num%10
    count = count+1
    num = num//10
print(count)
total = 0
while(num_copy!=0):
    digit = num_copy%10
    square = digit**count
    total = total+square
    num_copy= num_copy//10
print(total)