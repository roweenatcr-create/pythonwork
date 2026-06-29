class Staff:

    def __init__(self,name,id):

        self.name = name
        self.id = id
    def display(self):

        print(self.name,self.id)

class Doctor(Staff):

    def __init__(self, name, id,specialization,fee):
        super().__init__(name, id)        
        self.specialization = specialization
        self.fee = fee
    def display_doctor(self):
        print(self.specialization,self.fee)
doctors_instance = Doctor("Arun",234,"cardilogy",250)
doctors_instance.display()
doctors_instance.display_doctor()