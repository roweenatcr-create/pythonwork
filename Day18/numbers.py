numbers = [10,11,12,7,8,9,12,13]

odd =[]

for num in numbers:
    if num%2 != 0:
        odd.append(num)

print(odd)

sum = 0
for num in numbers:

    sum +=num
print(sum) 

mean = sum/len(numbers)
print("Mean:",mean)

print("====Median====")
numbers.sort(reverse=False)
print(numbers)


length = len(numbers)
print(length)

if length%2 != 0:
     
    mid = numbers[length//2]
    print("middle number:",mid)
    print("odd")
else:
    mid_1 =numbers[length//2]
    print("Middle number 1",mid_1)
    mid_2 = numbers[(length//2)-1]
    print("middle number 2",mid_2)
    print((mid_1+mid_2)/2) 
    print("even")

print("===Mode===")

max_frequent_count = numbers.count(numbers[0])

max_frequent_number = numbers[0]

for num in numbers:
    if numbers.count(num) > max_frequent_count:

        max_frequent_count = numbers.count(num)
        max_frequent_number = num
 
print("Mode :",max_frequent_number)