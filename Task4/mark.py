"""
9. Student Marks Entry
   Keep asking marks for students. Stop when user enters -1. 
   Display total students and average marks.

"""


student_mark = int(input("Enter the marks:"))
count = 0
sum = 0
while(student_mark!=-1):
    student_mark = int(input("Enter the marks"))
    count = count + 1
    sum = sum + student_mark
average = sum/count
print("Total students", count)
print("Average mark:",average)