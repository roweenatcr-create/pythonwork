class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def dispaly_person(self):

        print(self.name,self.age)

class Teacher(Person):

    def __init__(self, name, age, subject, salary):
        super().__init__(name, age)
        self.subject = subject
        self.salary = salary
    def dispaly_Teacher(self):

        print(self.subject,self.salary)

Manager_instances = Teacher("Arun",25,"english",25000)
Manager_instances.dispaly_person()
Manager_instances.dispaly_Teacher()