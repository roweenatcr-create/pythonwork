movies = {"kgf" : 10,
    "arm" : 9,
    "abcd" : 7,
    "bahubali" : 9,
    "vazha 1" : 8,
    "vazha 2" : 10}

ratings = [k for k,v in movies.items() if v > 8 ]
print(ratings)