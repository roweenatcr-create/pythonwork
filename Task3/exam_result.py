"""
13. Write a program to check exam result:
   If any subject mark < 40 → Fail
   If all ≥ 40 and average ≥ 75 → Distinction
   If average ≥ 60 → First Class
   Else → Pass

"""

first_subject = int(input("Enter the first subject mark"))
second_subject = int(input("Enter the second subject mark"))
third_subject = int(input("Enter the third subject mark"))

average = (first_subject+second_subject+third_subject)/3


if first_subject <40 and second_subject< 40 and third_subject <40:

    print("Fail")

elif first_subject >= 40 and second_subject>= 40 and third_subject>= 40 and average >=75:
    print("Distinction")
elif average>=60:
    print("First class")

else:
    print("Pass")