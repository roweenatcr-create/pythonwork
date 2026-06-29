"""
15. Ask the user to enter total shopping items count.
If items are more than 10, display "Bulk order", else "Normal order".
"""

items_count = int (input("Enter the items count...:"))

if items_count > 10:
    print("Bulk order")

else:
    print("Normal order")
 