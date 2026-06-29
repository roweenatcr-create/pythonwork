"""
slicing -  extracting a portion from a sequence
syntax 
text = "python programming"
text[start:end:step]
by default it is 1
text[0:8]
print(text[0:8])
"""


text = "python programming"

portion = text[10:15]

print(portion)

print(text[:7])# t starts from the 0th index
print(text[7:])# it ends in the last index of the string
print(text[:])# we will get the exact copy of the string

reversed_string = text[::-1]

print(reversed_string)