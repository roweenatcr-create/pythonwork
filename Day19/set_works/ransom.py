magazine = "panamacanal"

note = "mas"

for ch in note:# mas

    if ch not in magazine:# mas

        print("not a randsome note")

        break
else:

    print("randsome note")
    
print("====Another method=====")

magazine_set = set(magazine)
note_set = set(note)

print(note_set.issubset(magazine_set)) 