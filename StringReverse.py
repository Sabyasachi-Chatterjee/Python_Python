# def rev(n):
    
# n = input("Enter a Word = ")
# len(n)
# for i in range(1,(len(n) + 1)):
#     if()

def rev(str):
    new_str=""
    for i in range(len(str)-1,-1,-1):
        new_str+=str[i]
    return f"The Reversed Word is = {new_str}. "

print(rev("MCKV"))