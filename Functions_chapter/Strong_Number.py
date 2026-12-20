# Strong Number:
# A strong is a number such that the sum of the factorial of its digits is equal to the number itself. For example, 145 is a strong number because 1! + 4! + 5! = 145.
# 145 = 1! + 4! + 5! = 1 + 24 + 120 = 145 -> True
# 123 = 1! + 2! + 3! = 1 + 2 + 6 = 9 -> False

def fact(num):
   f = 1
   for i in range(num,1,-1):
      f *= i
   return f
def strong(num):
   temp = num
   res = 0
   while(num > 0):
      d = num % 10
      res += fact(d)
      num = num // 10
   if(res == temp):
      return True
   else:
      return False
a = int(input("Enter a Number = "))
print(strong(a))
