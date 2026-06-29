trip = {"anal":2000,"aravind":1800,"aswin":2500,"jithish":750}

trip["rohan"]=500 #add a new key value pair
trip["anal"]+=1000 # update value in a existed key with the already existed value.
trip["aswin"]+=1000
trip["aravind"]-=500
trip["ravi"]=400
trip["anal"]+=250
print(trip)
for k in trip:
    print(k,"=>",trip[k])
# total expenses
"""
total = 0
for k in trip:
    v = trip[k]
    total+=v
print("Total expenses:",total)
"""

for k in trip:
    print(k,"=>",trip[k])

total = 0

for k in trip:
    v=trip[k]
    total+=v
print(total)