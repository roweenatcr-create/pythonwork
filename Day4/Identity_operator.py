"""
Identity operator [is] : checks the two objects pointings to the same memory location or not 
it returns boolean values 
a object is created for each variable such as list, string. tuple, and set.
"""
aswin_fav_food = ["biriyani", "friedrice"]
anal_fav_food =["biriyani", "friedrice"]

print(aswin_fav_food is anal_fav_food)

person_from_thrissur = "hari"
person_from_palakkad = "hari"

print(person_from_palakkad is person_from_thrissur)