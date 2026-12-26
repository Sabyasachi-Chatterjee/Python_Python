def add(a):
    sum = 0
    sum = sum + a
    return sum
def multi_3_5(a):
    sum = 0
    li = []
    for i in range(0,a+1):
        if(i % 3 == 0 or i % 5 == 0):
            sum += add(i)
            li.append(i)
            continue
    return f" The Sum is = {sum} and Multiples is = {li}"
n = int(input("Enter a Ending Limit = "))
result = multi_3_5(n)
print(result)