"""
w.a.p on to display sum of even and sum of cubes of odd from 5 to 10
"""
odd_sum = 0
even_sum = 0
for num in range(5,11):
    if num%2 == 0:

        square = num **2
        even_sum = even_sum + square

    else:
         cube = num**3
         odd_sum = odd_sum + cube
print("even sum total :",even_sum)
print("odd sum total  :",odd_sum)
