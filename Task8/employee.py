class Employee:

    def __init__(self,name,id,salary):
        self.name = name
        self.id = id
        self.salary = salary
    def dispaly_employee(self):

        print(self.name,self.id,self.salary)

class Manager(Employee):

    def __init__(self, name, id, salary,department,position):
        super().__init__(name, id, salary)
        self.department = department
        self.position = position
    def dispaly_Manager(self):

        print(self.department,self.position)

Manager_instances = Manager("Arun",123,"25000","Software","Developer")
Manager_instances.dispaly_employee()
Manager_instances.dispaly_Manager()