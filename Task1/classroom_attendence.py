"""
**4. Classroom Attendance Percentage**
A student attended 42 classes out of 50 total classes.

Task:

* Calculate attendance percentage
* Check if the student is eligible (minimum required = 75%)

"""
student_attended_classes=42
total_classes=50
attendence_percentage=(student_attended_classes/total_classes)*100
print("The student attendemce percentage:",attendence_percentage)
eligible=attendence_percentage>=75
print("The eligibility",eligible)