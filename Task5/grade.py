"""
8. Student Grade Calculator
   Create a function that accepts marks and returns grade based on conditions.
"""
def grade(n):
    total_marks = 0
    count = 0
    while(True):

       marks = int(input("Enter the marks:"))
       total_marks = total_marks+marks
       count = count + 1
       if count == n:
            
            if total_marks in range(0,201):
                print("Total marks:",total_marks,"and grade:F")
            elif total_marks in range(200,301):
                print("Total marks:",total_marks,"and grade:E")
            elif total_marks in range(300,401):
                print("Total marks:",total_marks,"and grade:D")
            elif total_marks in range(400,501):
                print("Total marks:",total_marks,"and grade:c")
            elif total_marks in range(500,601):
                print("Total marks:",total_marks,"and grade:B")
            else:
                print("Total marks:",total_marks,"and grade:A")
            break
    
grade(5)          