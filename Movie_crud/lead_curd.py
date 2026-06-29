"""
1. used vechicle crud {id,name,owner type,running km, condition,location,model}
2. expense crud
3.leads cruds {id,name,contact_information,course,status,source}"""
class Lead_curd:
    def __init__(self):
        self.lead_list = []

    def post(self,**kwargs):
        self.lead_list.append(kwargs)
        print("The lead_list has been added")
    def get(self):
        print(self.lead_list)
    def retrieve(self,id=None):
        data = [f for f in self.lead_list if f["id"]==id]
        print(data)
    def put(self,id=None,**kwargs):
        data = [f for f in self.lead_list if f["id"]==id][0]
        data.update(kwargs)
    def delete(self,id=None):
        data = [m for m in self.lead_list if m["id"]==id][0]
        self.lead_list.remove(data)
        print("The lead_list is deleted....")

lead_list_instance = Lead_curd()
lead_list_instance.post(id=1,name="arun",conatct="9176857801",course="data science",status="online",source="insta ad")
lead_list_instance.post(id=2,name="nevin",contact="91546789322",course="Django",status="offline",source="friend")
lead_list_instance.post(id=3,name="Nandu",contact ="9144527400",course="data analytic",status="online",source="alumini")
lead_list_instance.get()
lead_list_instance.retrieve(id=2)
lead_list_instance.put(id=3,name="Sandya",course="data science")
lead_list_instance.get()
lead_list_instance.delete(id=2)
lead_list_instance.get()