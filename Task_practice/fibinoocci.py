def fibi(n):

    first = 0
    second = 1
    count = 0
    print(first,end=",")
    print(second,end=",")
    while(count<n-2):
        sum = first+second
        count+=1
        print(sum,end=",")
        first = second
        second = sum

fibi(7)
