# Movie Crud 
"""
c - create
r - read               C R U D
u - update
d- delete

INOREDER TO ADD- post
"""
class Calorietracker:
    def __init__(self):
        self.foodlog = []

    def post(self,**kwargs):
        self.foodlog.append(kwargs)
        print("The foodlog has been added")
    def get(self):
        print(self.foodlog)
    def retrieve(self,id=None):
        data = [f for f in self.foodlog if f["id"]==id]
        print(data)
    def put(self,id=None,**kwargs):
        data = [f for f in self.foodlog if f["id"]==id][0]
        data.update(kwargs)
    def delete(self,id=None):
        data = [m for m in self.foodlog if m["id"]==id][0]
        self.foodlog.remove(data)
        print("The foodlog is deleted....")

foodlog_instance = Calorietracker()
foodlog_instance.post(id=1,title="dosa",meal_type="breakfast",calorie="250")
foodlog_instance.post(id=2,title="biriyani",meal_type="lunch",calorie="300")
foodlog_instance.post(id=3,title="friedrice",meal_type ="dinner",calorie="360")
foodlog_instance.get()
foodlog_instance.retrieve(id=2)
foodlog_instance.put(id=3,title="friedrice",calorie="360")
foodlog_instance.get()
foodlog_instance.delete(id=2)
foodlog_instance.get()

"""
task for monday
1. used vechicle crud {id,name,owner type,running km, condition,location,model}
2. expense crud
3.leads cruds {id,name,contact_information,course,status,source}

"""
