"""
matchung cases are used for one more cases and conditions

"""

day = input("Enter the day:")

match day:

    case "s": print("Sunday")
    case "m": print("Monday")
    case "t": print("Tuesday")
    case "w": print("wednesday")
    case "T": print("Thursday")
    case "f": print("Friday")
    case "S": print("Saturday")
    case _: print("Invalid")
    
