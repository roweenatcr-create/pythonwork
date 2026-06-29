"""
read low and high
give total of their

"""

low = int(input("Enter the lower:"))
Upper = int(input("Enter the Upper:"))

total = 0
for num in range(low,Upper+1):
    total = total+num
print(total)
 