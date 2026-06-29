num_1 = int(input("Enter a number:"))
num_2 = int(input("Enter a number:"))

greatest_num = num_1 if num_1> num_2 else num_2
i=1
lcm = 1
for i in range(1,greatest_num+1):
    if num_1%i == 0 :
        print(i)
print(lcm)