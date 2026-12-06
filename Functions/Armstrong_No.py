def armstrong(a):
    s = 0
    temp = a
    while(a > 0):
        d = a % 10
        s = s + (d**3)
        a = a//10
    if(s == temp):
        print(temp, "is an Armstrong Number.")
    else:
        print(temp, "is not an Armstrong Number.")
a = int(input("Enter a Number = "))
print(armstrong(a))
    