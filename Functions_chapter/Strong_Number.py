# Strong Number:
# A strong is a number such that the sum of the factorial of its digits is equal to the number itself. For example, 145 is a strong number because 1! + 4! + 5! = 145.
# 145 = 1! + 4! + 5! = 1 + 24 + 120 = 145 -> True
# 123 = 1! + 2! + 3! = 1 + 2 + 6 = 9 -> False

def digit(num):
   temp = num
   sum = 0
   while temp > 0:
      dig = temp % 10
      sum = (sum * 10) + dig
      temp = temp // 10
   return dig
num = int(input("Enter a number = "))
dig = digit(num)
def fact(dig):
      while(num > 0):
       f = 1
       for i in range(dig,1,-1):
         f = f * i
         final_f = final_f + f
      return final_f
def strong(final_f):
   if num == final_f:
      return f"{num} is a Strong Number."
print(strong(num))