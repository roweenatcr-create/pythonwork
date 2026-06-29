"""
def indexing (self,substring) returns index of first occurence of substring 
syntax:-

text = "orange"
        012345
text.index("o")

returns error if substring is not in the given string

def find(self,substring) returns index of first occurence of substring

returns -1 if the substring is not in the string.
def rfind(self, substring) returns index of last occurence of substring

def count(self, substring) returns no of occurence of substring.


def strip() removing a space or substring from both the end of a string not from other areas. 

"""

"""
text = "python programming"
position = text.index("pro")
print(text.count("p"))
print(position)
print(text.index("pro"))

print(text.find("pro"))

print(text.rfind("p"))

print(text.find("java"))

print(text.index("java"))

text = "$python $programming$"


position = text.strip("$")

print("This is"+position+".....")

"""

text = "Helloo"
"""

print(text.index("o"))
print(text.find("o"))
print(text.rfind("o"))
print(text.count("o"))

"""

magazine = "pdgjhsuusd"

anangram = True

for ch in text:
    if text.count(ch)!=magazine.count(ch):

        anangram = False

        break
print(anangram)


note = "pain"
note1 = "card"
note2 = "carbon"

magazine ="pneumonoultramicroscopicsilicovolcanoconiosis"

container_word = True
for ch in note:
    if note.find(ch)==-1:

        container_word = False
        break
    
print(container_word)
    

print(text.count("o"))

for ch in text:
    
    if text.count(ch)>1:
        print(text.count(ch))



    

