"""
set is unorderd, mutable but cannot be duplicated.
set can be updated by using another set.

st = {10,20,1,20,30,2,2}

methods:-

def union(self,set)
def intersection(self,set)
def difference(self,set)
def issubset(self,set) is set a is a subset of set b : set_a.issubset(setb)
def issuperset(self,set) is set a is a superset of set b : set_a.issuperset(setb)
def add()

"""

st = {10,20,1,20,30,2,2}

for num in st:
    print(num)

set_a = {10,20,30,40}

set_b = {30,40,100,200}

print(set_a.issuperset(set_b))
print(set_b.issubset(set_a))

union_set = set_a.union(set_b)

print("Union set:",union_set)

intersection_set = set_a.intersection(set_b)

print("Intersection set:",intersection_set)

difference_set_1 = set_a.difference(set_b)

print("difference set_1:",difference_set_1 )

difference_set_2 = set_b.difference(set_a)

print("difference set_2:",difference_set_2 )

set_c = {30,40,60,80,40,30,20,90}
set_d = {30,40,90,40,60,30,20,10}
print(set_c)
print(set_d)
print(set_c.issuperset(set_d))
print(set_c.issubset(set_d))

union = set_c.union(set_d)
print(union)
difference = set_d.difference(set_c)
print(difference)
intersection = set_c.intersection(set_d)
print(intersection)