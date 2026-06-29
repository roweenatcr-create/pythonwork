nums = [10,11,12,11,13,14,15]

nums_dictionary = {}

for num in nums:

    nums_dictionary[num]=nums.count(num)
print(nums_dictionary)

for k,v in nums_dictionary.items():
    if v>1:
        print(k) 