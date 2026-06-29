text = "abbbacccc"

recursive_count = {}

for ch in text:
    if ch in recursive_count:
        recursive_count[ch]+=1
    else:
        recursive_count[ch]=1
print(recursive_count)

greatest = 1

for k,v in recursive_count.items():
    if v >  greatest:#a-2>1,3 > 2,3>1
        greatest = v   # greatest == 2, greatest == 3
    print(k)