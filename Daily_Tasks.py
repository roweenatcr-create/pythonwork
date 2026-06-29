"""
number =  int(input("Enter the number:"))

sum =0
product = 1
count = 0

while(number!=0):
    digit = number%10
    #square = digit**2
    #sum = sum+square
    cube = digit**3
    sum = sum+cube
    #print(digit)
    #product = product*digit
    count = count+1
    number = number//10

print(sum)
#print(product)
#print(count)
"""


"""
num = int(input("Enter the number:"))

even_count = 0
odd_count = 0

for n in range(1,num+1):
    if n%2 == 0:
        even_count = even_count+1
    else:
        odd_count = odd_count+1

print("Even count:",even_count)
print("Odd count:",odd_count)


number = int(input("Enter a number:"))
num = 0
while(number!=0):
    digit = number%10
    print(digit)
    
    if digit> num:
        num = digit
    
    number = number//10

print("Largest number :",num)



number = int(input("Enter a number:"))

num = 0

while(number!=0):
    digit = number%10
    print(digit)


    if  digit > num:
        num = digit
    
    number = number//10

print("Largest number:",num)

num = int(input("Enter a number"))

smallest = num%10

while(num!=0):
    digit = num%10

    if digit < num:

        smallest = digit
    
    num = num //10

print("Smallest number:",smallest)


number = int(input("Enter a number:"))

largest = 0
smallest = number%10

while(number!=0):

    digit = number %10

    if digit > largest:

        largest = digit

    if digit < smallest:

        smallest = digit
    number = number//10

print("Smallest number:", smallest)
print("Largest number:", largest)
text = "pythonprogrammingissimple"

char_count ={}


for ch in text:

    if ch in char_count:
        char_count[ch]+=1
    else:
        char_count[ch]=1

for k,v in char_count.items():
    if v==1:
        print(k)


text = ["hello","hai","hai","hai","hello"]

word_count = {}

for w in text:

    if w in word_count:

        word_count[w]+=1
    else:

        word_count[w]=1
print(word_count)


nums = [10,11,12,11,13,14,15]

nums_dictionary = {}

for n in nums:

    if n in nums_dictionary:

        nums_dictionary[n]+=1

    else:

        nums_dictionary[n]=1 
print(nums_dictionary)

for k , v in nums_dictionary.items():
    if v>1:
        print(k)

arr = [2,3,4,5]

target = 8

length = len(arr)-1

for i in range(0,length):
    for j in range(i+1,length+1):
        curr_sum = arr[i]+arr[j]
        if curr_sum == target:
            print(arr[i],arr[j])
print("====Another Method ====")


arr = [2,3,4,5]

target = 8

length = len(arr)-1
for num in arr:
    difference = target - num
    if difference in arr and difference!=num:
        print(difference,num)

print("====Another method====")


arr = [2,3,4,5]

target = 8

length = len(arr)-1

left = 0
right = length

while(left<right):

    curr_sum = arr[left]+arr[right]
    if curr_sum == target:
        print(arr[left],arr[right])
        left = left+1
        right = right -1 
    elif curr_sum < target:
        left = left+1
    else:
        right= right-1


movies_list = [
    {"titlle": "leo","languge":"Tamil","genre":"Action thriller","runtime":"2hr 50 min"},
    {"titlle": "Conguring","languge":"english","genre":"Horrer","runtime":"2hr 12 min"},
    {"titlle": "Vazha 2","languge":"malyalam","genre":"Comedy","runtime":"2hr 15 min"},
    {"titlle": "Drishyam","languge":"hindi","genre":"Drama thriller","runtime":"2hr 20 min"}
]

nums = [2,4,6,8,10]

squares =[num**2 for num in nums if num > 6]
print(squares)

movies = {"kgf" : 10,
    "arm" : 9,
    "abcd" : 7,
    "bahubali" : 9,
    "vazha 1" : 8,
    "vazha 2" : 10}


movies_list = {k for k,v in movies.items() if v > 8}
print(movies_list)
"""

