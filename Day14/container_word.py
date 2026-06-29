note = "pain"
note1 = "card"
note2 = "carbon"

magazine ="pneumonoultramicroscopicsilicovolcanoconiosis"

container_word = True
for ch in note2:

    if magazine.find(ch)== -1:

        container_word = False
        break

print(container_word)