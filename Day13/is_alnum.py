def alnum_count(text):

    alpha_count = 0
    digit_count = 0
    count = 0

    for al in text:

        if al.isalpha():

            alpha_count +=1
        if al.isdigit():
      
             digit_count +=1

        if al.isalnum():
             count +=1
   
    print(alpha_count)
    print(digit_count)
    print(count)

print(alnum_count("hello! word123 python"))


