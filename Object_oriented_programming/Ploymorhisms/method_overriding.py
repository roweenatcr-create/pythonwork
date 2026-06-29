class Parent:
    def bike(self):
        print("passion pro")
        
    def car(self):

        print("swift")

class child(Parent):

    def bike(self):
        print("gurilla")

    def car(self):
        print("thar rox")

child_instance = child()
child_instance.bike()
child_instance.car()
