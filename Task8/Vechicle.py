class Vechicle:
    def __init__(self,brand,model,rental_price_perday):

        self.brand = brand
        self.model = model
        self.rental_price = rental_price_perday

    def display(self):
        print(self.brand,self.model,self.rental_price)

class Car(Vechicle):

    def __init__(self, brand, model, rental_price_perday,fuel):
        super().__init__(brand, model, rental_price_perday)
        self.fuel = fuel
    def display_car(self):
        print(self.fuel)
car_instance = Car("BMW","5 series",35000,"Diescel")

car_instance.display()
car_instance.display_car()