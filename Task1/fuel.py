"""
**3. Fuel Consumption**
A bike travels 180 km using 6 liters of petrol. Petrol price is ₹110 per liter.

Task: Find:

* Mileage (km per liter)
* Total cost of petrol used
* Cost per km

---
"""

distance=180
petrol_used=6
petrol_price=110
mileage=distance/petrol_used
print("The mileage is",mileage)
total_cost_petrol=petrol_used*petrol_price
print("The total cost perol:",total_cost_petrol)
cost_per_km=distance/petrol_price
print("The cost per kilometer:",cost_per_km)
