num = int(input("Enter a number:"))
prime_number = True
for n in range(2,num):
    if num%n == 0:
        prime_number = False
        break
print(prime_number)



