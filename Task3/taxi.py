"""
14. Write a program to calculate taxi fare:
   First 5 km → Rs.10/km
   Next 5 km → Rs.8/km
   Remaining → Rs.5/km
"""
distance = int(input("Enter the distance"))

first_5_km = distance - 5
second_distance = range(6,11)


if distance <= 5:
    fare = distance*10
    print(fare)
elif distance in second_distance:
    fare = (5*10)+((distance - 5)*8)
    print(fare)
else:
    fare = (5*10)+(5*8)+((distance - 5 - 5)*5)
    print(fare)
