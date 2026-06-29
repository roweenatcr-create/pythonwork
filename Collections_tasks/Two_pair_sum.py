arr = [2,3,4,5]

target = 8

length = len(arr)-1 # identify the length and adjust it with the index starting at zero

for i in range(0,length): # here range starts at the zeroth index and ends with the pnealtymate index

    for j in range(i+1,length+1):# j moves from the next index of the of the i and ends in the last index

        curr_sum = arr[i] + arr[j]# adding elements in the index specified.

        if curr_sum == target: # conditions that agrees or not

            print(arr[i],arr[j]) # if agrees printing the pair
print("====Another Solutions====")

target = 8

for num in arr:# num is a variable each having the values at arr
    difference = target - num # taking the difference with each of the values in arr

    if difference in arr and difference!=num : # checking a conditions that difference is present in the arr and also checking whether the conditions that difference and num is not same
        print(difference,num) # printing the pair
print("====Another Method====")
arr = [2,3,4,5]

target = 8

length = len(arr)-1
left = 0
right = length

while(left<right):
    

    curr_sum = arr[left] + arr[right]
    if curr_sum ==  target:
        print(arr[left],arr[right])
        left = left+1 
        right = right-1 
    elif curr_sum < target:
         left = left+1
    else:
        curr_sum = arr[left]+arr[right-1] 
        right = right-1