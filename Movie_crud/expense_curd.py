class Expensetracker:
    def __init__(self):
        self.expense_list = []

    def post(self,**kwargs):
        self.expense_list.append(kwargs)
        print("The expense_list has been added")
    def get(self):
        print(self.expense_list)
    def retrieve(self,id=None):
        data = [e for e in self.expense_list if e["id"]==id]
        print(data)
    def put(self,id=None,**kwargs):
        data = [e for e in self.expense_list if e["id"]==id][0]
        data.update(kwargs)
    def delete(self,id=None):
        data = [e for e in self.expense_list if e["id"]==id][0]
        self.expense_list.remove(data)
        print("The expense_list is deleted....")

expense_list_instance = Expensetracker()
expense_list_instance.post(id=1,title="Kurthi",price="456",category="Dress")
expense_list_instance.post(id=2,title="biriyani",price="150",category="Food")
expense_list_instance.post(id=3,title="Iphone",price ="150000",category="Electronic device")
expense_list_instance.get()
expense_list_instance.retrieve(id=2)
expense_list_instance.put(id=3,title="Samsung",price="120000")
expense_list_instance.get()
expense_list_instance.delete(id=1)
expense_list_instance.get()