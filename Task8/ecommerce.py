class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price
    def display_product(self):

        print(self.name,self.price)
class Electronic_product(Product):
    def __init__(self, name, price,warrenty_year):
        super().__init__(name, price)
        self.warrety_year = warrenty_year

    def display_electronic(self):
        print(self.warrety_year)

electronic_instance = Electronic_product("iphone","150000","2")
electronic_instance.display_product()
electronic_instance.display_electronic()
            