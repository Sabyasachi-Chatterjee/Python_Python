def Sum(*args):
    total = 0
    for i in args:
        total += i
    return total
a = int(input("Enter a Number = "))
b = int(input("Enter a Number = "))
c = int(input("Enter a Number = "))
d = int(input("Enter a Number = "))
e = int(input("Enter a Number = "))
result = Sum(a,b,c,d,e)
print(result)