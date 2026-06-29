"""
1. used vechicle crud {id,name,owner type,running km, condition,location,model}
2. expense crud
3.leads cruds {id,name,contact_information,course,status,source}
"""
class Usedvechilecrud:
    def __init__(self):
        self.used_vehicle=[]
    def post(self,**kwargs):
        self.used_vehicle.append(kwargs)
        print("The list has been updated")
    def get(self):
        print(self.used_vehicle)
    def retrieve(self,id=None):
        data = [m for m in self.used_vehicle if m["id"]==id] 
        print(data)
    def put(self,id=None,**kwargs):
        data = [f for f in self.used_vehicle if f["id"]==id][0]
        data.update(kwargs)
    def delete(self,id=None):
        data = [m for m in self.used_vehicle if m["id"]==id][0]
        self.used_vehicle.remove(data)
        print("The used_vechle is deleted....")

usedvechicle_instance = Usedvechilecrud()
usedvechicle_instance.post(id=1,name="bmw",owner_type="1",running_km="250",condition="Good condition",location="Thrissur",model="5series")
usedvechicle_instance.post(id=2,name="suv",owner_type="3",running_km="300",condition="Average condition",location="Kochi",model="500 series")
usedvechicle_instance.post(id=3,name="Mahindra",owner_type="2",running_km="360",condition="Average",location="Trivandrum",model="swift")
usedvechicle_instance.get()
usedvechicle_instance.retrieve(id=2)
usedvechicle_instance.put(id=3,name="Mahindra suv",running_km="360")
usedvechicle_instance.get()
usedvechicle_instance.delete(id=2)
usedvechicle_instance.get()  

