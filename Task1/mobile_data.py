"""
**12. Mobile Data Usage**
A user has a 2GB/day data plan for 28 days.

Task:

* Calculate total data available in the month
* If the user consumes 1.5GB daily, calculate remaining data at the end
"""
data_per_day=2
no_of_days=28
total_data=data_per_day*no_of_days
print("The total data:",total_data)
daily_consumtion=1.5
remaining_data=data_per_day-daily_consumtion
total_remaining_data=remaining_data*no_of_days
print("The total earning:",total_remaining_data)