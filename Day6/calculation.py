"""
calculation
"""

number_1 = int(input("Enter the number 1:"))
number_2 = int(input("Enter the number 2:"))

operations = input("Enter the operations (+,-,*,/):")
"""

match operations:
    case "+": print(f"{number_1} + {number_2} = {number_1+number_2}")
    case "-": print(f"{number_1} - {number_2} = {number_1-number_2}")
    case "*": print(f"{number_1} * {number_2} = {number_1*number_2}")
    case "/": print(f"{number_1} / {number_2} = {number_1/number_2}")
    case _: print("Invalid")
"""

match operations:
    case "+": print(f"{number_1}+{number_2}={number_1+number_2}")
    case "-": print(f"{number_1}_{number_2}={number_1-number_2}")
    case "*": print(f"{number_1}*{number_2}={number_1*number_2}")
    case "/": print(f"{number_1}/{number_2}={number_1/number_2}")
    case "**": print(f"{number_1}**{number_2}={number_1**number_2}")
    case _: print("Invalid")
