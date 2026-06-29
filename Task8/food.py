class Restaurent:
    
    def __init__(self,name,location):
        self.name = name
        self.location = location
    def dispaly_restaurent(self):

        print(self.name,self.location)

class Order(Restaurent):
    def __init__(self, name, location,order_amount):
        super().__init__(name, location)
        self.order_amount = order_amount
    def dispaly_order(self):

        print(self.order_amount)

Order_instances = Order("Arun","thrissur",890)
Order_instances.dispaly_restaurent()
Order_instances.dispaly_order()