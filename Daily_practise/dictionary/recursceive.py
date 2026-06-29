text = "program"

recursive_count = {}

for ch in text:
    if ch in recursive_count:
        recursive_count[ch]+=1
    else:
        recursive_count[ch]=1
print(recursive_count)

for k,v in recursive_count.items():
    if v==1:
        print(k)