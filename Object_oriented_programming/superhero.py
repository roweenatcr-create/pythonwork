class Superhero():

    name:str
    power:str
    universe:str

    def __init__(self,name,power,universe):
        self.name=name
        self.power=power
        self.universe=universe
    def display_atrr(self):

        print(f"Name: {self.name}, Super power: {self.power}, Universe: {self.universe}")

hero_instance1 = Superhero("Minalmurali","run","basil")
hero_instance1.display_atrr()
        