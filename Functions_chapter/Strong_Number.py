# Strong Number:
# A strong is a number such that the sum of the factorial of its digits is equal to the number itself. For example, 145 is a strong number because 1! + 4! + 5! = 145.
# 145 = 1! + 4! + 5! = 1 + 24 + 120 = 145 -> True
# 123 = 1! + 2! + 3! = 1 + 2 + 6 = 9 -> False
def fact(dig):    
   f = 1
   for i in range(dig,1,-1):
      f = f * i
   return f

def strong(dig):
   temp=dig
   res = 0
   while(dig > 0):
      d = dig % 10
      res += fact(d)
      dig = dig // 10
   if(res == temp):
      return "A Strong Number"
   else:
      return "Not a Strong Number"
a = int(input("Enter a Number = "))
print(strong(a))   
