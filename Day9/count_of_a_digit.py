number = int(input("Entet a number:"))

count = 0

while(number!=0):
    digit = number%10
    count = count+1
    number = number//10
print(count)
count = 0
while(number!=0):
    digit = number%10
    count = count+1
    number = number//10
print(count)