def table(a):
    for i in  range(1,11):
        result = a * i
        print(f"{a} X {i} = {result}")
    
n = int(input("Enter a Number = "))
print(f"The Table of {n} is = ")
table(n)