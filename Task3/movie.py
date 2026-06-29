"""
19. Write a program for movie ticket pricing:
    Age < 12 → Rs.100
    12 - 60 → Rs.200
    >60 → Rs.150
    Weekend → add Rs.50 extra
"""
age = int(input("Enter the age:"))
day = input("Enter the day:")
first_price = 100
second_price = 200
third_price =150
if (day == "saturday" or "Sunday") and age <12 :
    weekend_price = first_price+50
    print("The ticket price of the movie is", weekend_price)
elif (day != "saturday" or "Sunday") and age <12:
    print("The ticket price of the movie is", first_price)
elif (day == "saturday" or "Sunday") and age in range(12,61):
    weekend_price = second_price+50
    print("ticket price of the movie is", weekend_price)
elif (day != "saturday" or "Sunday")and age in range(12,61):
    print("The ticket price of the movie is",third_price)
elif (day == "saturday" or "Sunday")and age>60:
    weekend_price=third_price+50
    print ("The ticket price of the movie is",weekend_price)
else:
    print("The ticket price of the body is 150")

