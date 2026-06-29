"""
class :- plan|template|blue print for creating an object 
         The class had attributes and methods 
"""
"""
String:-

here string is a class having methods and atrributes
String is unmutabale. Once defined cannot be modified again.
attributes includes:-
1.name
2.category
methods includes
1.  upper()
2.  lower()
3.  casefold()
4.  capitilaze()
5.  isalpha()returns true if all the characters in a string is alphabet 
6.  isdigit()returns true if all the characters in a string is digits. 
7.  isalnum()returns true if all the characters in a string is alaphabets or digits. 
In the above three cases spaces is not allowed between words.

The methods are called using an object which is builds from a class.
The object is created from a class is:
*  object_name = classname() 

To call a method using a object is 
*  object_name.method_name

Object can't call methods from other class
In the method of calling, a value is returned so we print or assign them a variable and print that variable.

Once an object is defined and a method is called the original object is not modified after that.

"""

"""
indexing

syntax:

text = ""
print(text[3])
"""

text = "python programming"

print(text.upper())
print(text.casefold())
print(text.capitalize())

result = text.upper()

print(result)
print(text)