def greater(a,b):
    if(a > b):
        result = a,'is Greater'
    else:
        result = b,'is Greater'
    return result
a = int(input("Enter the First Number = "))
b = int(input("Enter the Second Number = "))
print(greater(a,b))