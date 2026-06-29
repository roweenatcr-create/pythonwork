class Father:

    def coding(self):
        print("Father coding skills")

class Mother:
    def dance(self):

        print("Mother dancing skill")

class Child(Father,Mother):
    def sleeping(self):
        print("Child sleeping skill")

child_insta = Child()
child_insta.dance()
child_insta.coding()
child_insta.sleeping()