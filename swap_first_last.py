def swap_first_last(num):
    l=num%10
    num=num//10
    a=l
    p=1
    d=0
    while num:
        if num<10:
            d=(a*10**p)+d+num
            break
        else:
            l=num%10
            num=num//10
            d=(l*10**p)+d
        p+=1
    return d
