"""
10. Electricity Bill Calculator
    Create a function to calculate electricity bill using slab system.
"""
def bill(units):

   cost_of_100 = 4.33
   cost_of_150 = 5.89
   final_cost = 0

   while True:
       units = int(input("Enter the units: "))

       if units == 0:
            break
       if units <= 100:
            bill = units * cost_of_100
       else:
            bill = (100 * cost_of_100) + ((units - 100) * cost_of_150)

       print("Bill for", units, "units =", bill)
       final_cost = final_cost+ bill
   print("Total Electricity bill:", final_cost)   
   return final_cost
   
   
bill(6)