"""
Inheritance This is a method to provide that the child class is inherits the attributes and features and properties and methods of parent class using the inheritance.

The case when a parent had a consructor and if then child class defines a constructor then  we should call the parent class constructor in the child class constuctor.
for that we use a constructor called super().__init__(method_name)
"""
class Parent:

    def car(self):
        print("glanza")
class child(Parent):

    def scooter(self):
        print("Activa")

child_instances = child() 
child_instances.scooter()
child_instances.car()


"********************************"



