def digit_count(text):

    count = 0

    for di in text:

        if di.isdigit():

            count +=1
    return count

print(digit_count("abc123"))

print(digit_count("abc"))

text = " hello! word123 python "