text = "A man, a plan, a canal - panama"

count = 0

for ch in text:
    
    if ch.isalpha():
        
        count = count+1
print(count)