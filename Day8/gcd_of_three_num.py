"""
gcd of three numbers

"""

num1 =int(input("Enter the number 1:"))
num2 =int(input("Enter the number 2:"))
num3 =int(input("Enter the number 3:"))
# smallest_num = min(num1,num2,num3)
if num1<num2 and num1<num3:
    smallest_num = num1 
elif num2<num1 and num2<num3:
    smallest_num = num2 
else:
    smallest_num = num3
gcd = 1
for i in range(1,smallest_num+1):
    if num1%i == 0 and num2%i ==0 and num3%i==0:
        gcd = i
print(gcd)
