"""
Dictionary :-
syntax -
variable_name = {key1:value1,key2:value2}
A key value is also associated with the main value which in turn helps us to search the contains faster.
print(variable_name["key1"])
Here value in a key is updated but key can't be updated. 
New key can be added but already existed key cannot be updated but value can be updated.
""" 
employee = {"id":100,"name":"john","department":"qa","salary":120000}

print(employee["salary"])

print(employee["department"])

product_list = {"id":201,"tittle":"Rice","category":"Food","price":120}

print(product_list["price"])
print(product_list["category"])

for k in product_list:
    print(k,"=>",product_list[k])



product_list["price"] = 200 # value can be updated but value cannot be updated.

print(product_list)

# new key is added using this method.
product_list["brand"]="Basmathi"
print(product_list)