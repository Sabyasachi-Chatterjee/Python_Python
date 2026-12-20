def ice_water(a):
    if(a % 3 == 0 and a % 5 == 0):
        return "icewater"
    elif(a % 3 == 0):
        return "ice"
    elif(a % 5 == 0):
        return "water"
    else:
        return a
n = int(input("Enter a Number = "))
print(ice_water(n))