"""
17. Write a program to check character type:
   Alphabet → check uppercase or lowercase
   Digit → print "Number"
   Special character → print "Special Character"
"""

ch = input("Enter a character: ")
if ch.isalpha():# string method
    print(ch," is an alphabet.")
    if ch.islower():
        print("The character is a lowercase ")
    else:
        print("The character is a uppercase")
elif ch.isdigit():
    print(ch," is a number.")
elif ch.isalnum():
    print(ch,"is a alphanumeric")
else:
    print(ch," is a special character.")

