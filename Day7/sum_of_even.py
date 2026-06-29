"""
sum of even numbers from 10 to 50
"""
total = 0
for num in range(10,21):
    if num%2 == 0:
        total = total+num

print(total)

sum = 0
for n in range(20,30):
    if n%2 == 0:
        sum = sum+(n**2)
        print(sum)
print(sum)