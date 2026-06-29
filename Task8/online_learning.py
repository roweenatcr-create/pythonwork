class User:
    def __init__(self,username,email):
        self.username=username
        self.email = email
    def display_user(self):
        print(self.username,self.email)
class Student(User):
    def __init__(self,username,email,coursename,progress_percentage):
        super().__init__(username,email)
        self.coursename = coursename
        self.progress_pencentage = progress_percentage

    def display_student(self):
        print(self.coursename,self.progress_pencentage)
user_intsance = Student("Arun@123","Arun123@gmail.com","BBA",78)
user_intsance.display_user()
user_intsance.display_student()
