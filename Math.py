import math
while(True):
  print("Menu :-")
  print("Press 1 to Get the Square Root of the Input Number.")
  print("Press 2 to Get the Next Largest Integer of the Input Floating Point Number.")
  print("Press 3 to Get the Round off of the Input Floating Point Number to previous Nearest Integer.")
  print("Press 4 to Get the Result Number of the Input Number to the Input Power.")
  print("Press 5 to Get the Absolute Value of the Input Number.")
  print("Press 6 to Get the Result Degrees of the Input Radians.")
  print("Press 7 to Get the Result Radians of the Input Degrees.")
  print("Press 8 to Get the Sine Number of the Input Degrees.")
  print("Press 9 to Get the Cosine Number of the Input Degrees.")
  print("Press 10 to Get the Tangest Number of the Input Degrees.")
  ch = int(input("Enter Your Choice = "))
  match(ch):
   case 1:
     n = int(input("Enter a Number = "))
     Sqrt = math.sqrt(n)
     print("The Square Root of the Number is = ", Sqrt)
   case 2:
     n = float(input("Enter a Number = "))
     Ceil = math.ceil(n)
     print("The Next Largest Integer of the Floating Point Number is = ", Ceil)
   case 3:
     n = float(input("Enter a Number = "))
     Floor = math.floor(n)
     print("The Round off of the Floating Point Number to the previous Nearest Integer is = ", Floor)
   case 4:
     base = int(input("Enter a Base Number = "))
     exponent = int(input("Enter an Exponent Number = "))
     Pow = math.pow(base,exponent)
     print("The Result of the Base to Raised Exponent Power is = ", Pow)
   case 5:
     n = int(input("Enter a Number = "))
     Fabs = math.fabs(n)
     print("The Absolute Value  of the Number is = ", Fabs)
   case 6:
     n = int(input("Enter the Radians = "))
     Degrees = math.degrees(n)
     print("The Resultant Degrees of the Radians is = ", Degrees)
   case 7:
     n = int(input("Enter the Degrees = "))
     Radians = math.radians(n)
     print("The Resultant Radians of the Degrees = ", Radians)
   case 8:
     n = int(input("Enter the Degrees = "))
     Radians = math.radians(n)
     Sin = math.sin(Radians)
     print("The Resultant Radians of the Degrees is = ", Radians)
     print("The Resultant Sine of the Degrees is = ", Sin)
   case 9:
     n = int(input("Enter the Degrees = "))
     Radians = math.radians(n)
     Cos = math.cos(Radians)
     print("The Resultant Radians of the Degrees is = ", Radians)
     print("The Resultant Cosine of the Degrees is = ", Cos)
   case 10:
     n = int(input("Enter the Degrees = "))
     Radians = math.radians(n)
     Tan = math.tan(Radians)
     print("The Resultant Radians of the Degrees is = ", Radians)
     print("The Resultant Tangent of the Degrees is = ", Tan)
   case default:
     print("Invalid Choice! Re-enter the Choice!")
  print("Do You Want To Continue(Yes/No)")
  ch = input("Enter Your Choice = ")
  if(ch == 'Yes'):
    continue
  else:
    break
print("Thank You For Using Us! Visit Again!")