class Employee:

    def __init__(self,name,id,department):
        self.name = name
        self.id = id
        self.department = department
    def dispaly_employee(self):

        print(self.name,self.id,self.department)

class Developer(Employee):

    def __init__(self, name, id, department,programming_language,frame_work):
        super().__init__(name, id, department)
        self.programming_language = programming_language
        self.frame_work = frame_work
    def dispaly_developer(self):

        print(self.programming_language,self.frame_work)

Developer_instances = Developer("Arun",123,"Software","Python","Pandas")
Developer_instances.dispaly_employee()
Developer_instances.dispaly_developer()