"""
Methods in a dicionary
def keys(self) : returns all keys
def values (self): returns all values
def items(self): returns keys,values in the dictionary
"""

roman = {"I":1,"V":5,"X":10,"L":50}

roman["c"]=100
roman["D"]=500
roman["M"]=1000


print("Keys")

for k in roman.keys():
    print(k)

print("values")

for v in roman.values():
    print(v)

print("keys and values")  

for k,v in roman.items():
    print(k,v)






