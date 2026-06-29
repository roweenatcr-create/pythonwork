class Grandparent():
    def properties(self):
        print("Grand Parent properties...")

class Parent(Grandparent):

    def house(self):

        print("Parents House...")

class Child(Parent):
    def social_media_account(self):
        print("Child Social media account...")

child_instance = Child()
child_instance.social_media_account()
child_instance.house()
child_instance.properties() 