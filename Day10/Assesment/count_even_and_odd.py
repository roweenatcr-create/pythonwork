"""
display the count of even and odd numbers from 1 to n
"""

limit = int(input("Enter the number :"))

odd_count = 0
even_count = 0

for num in range(1,limit+1):
    if num%2 == 0:
        even_count = even_count+1
    else:
        odd_count = odd_count+1

print("Even count",even_count)
print("odd_count",odd_count)