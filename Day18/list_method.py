"""
Class list:
def append(self,object) add object at end of the list.
def insert(self,index,element) add element at the specified index. 
def pop(self,index=-1,)to remove element at specified index.# by defaultit will be -1.
def remove(self,element) to remove first occerance of specified element 
def index(self,element) return index position first occurance of element
def count(self,element) return  number of occurances of element. 
def reverse(self) to reverse the order of the list.
def sort(self,reverse = False) for listing ascending order.
def sort(self,reverse = True) for listing descending order.



"""


orders = ["tea","coffee","juice","tea","dosa","juice"]
print(orders)
"""
print(orders.sort(reverse=True))

#desending = orders.sort(True)
#print(desending)

orders.reverse()
print(orders)
"""
orders.append("friedrice")

print(orders)
print("=========")
print(orders.index("juice"))
print(orders.count("tea"))
print(orders.count("idily"))
print("=========")
orders.insert(2,"idly")

print(orders)

orders.pop(2)

print(orders)


orders.remove("coffee")

print(orders)