"""
object Oriented questions - It is a way of programming allows us to bring relworld entities into programming by using class and objects.
Class and objects:-

Class - plan|template|blue print for creating an object
Object - a real world entity to store a variable or data
Syntax to create a class:-

class = classname()
    attr1:str:
    attr2:str
    attr3:int
    attr4:int
    .........
    .........

    def method_1_atrribute(self,attr1,attr2.....):
        self.attr1=attr_name
        self.attr2=attr_name
        self.attr3=attr_name
        self.attr4=attr_name

    def method_2_attribute(self):
        print(self.attr1,self.attr2,self.attr3,self.attr4.....)

Syntax to create an object:-

object_name = classname()
object_name.method_1_atrribute("","","","",.....)
object_name.method_2_atrribute()



Constructor:- is a special method
automatically invoked during object creation
name of constructor __init__()
constuctor is used for intializing attributes of object

python - __init___
=> intialize attributes


***** Object oriented features ******

1.Inheritance:-
2.Ploymorphisms:-
3.Abstraction:-
4.Encapsulation:-

"""

class Aitools:

    name: str
    vendor: str
    model: str

    def set_attribute(self,name,vendor,model):
       self.name = name
       self.vendor= vendor
       self.model = model 
    
    def chat(self):
        print("Chating....")

    def image_generating(self):
     print("Generate image....")

chatgpt = Aitools()

chatgpt.chat()
chatgpt.image_generating()

gemini = Aitools()

gemini.chat()
gemini.image_generating()