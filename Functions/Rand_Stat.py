import random
import statistics
while(True): 
   print("MENU:-")
   print("-"*12)
   print("RANDOM")
   print("Press 1 to Get any Random Value between 0.0 and 1.0.")
   print("Press 2 to Get any Random Value between a Specified Range.")
   print("Press 3 to Get any Random Sequence between a Specified Range and Step Value.")
   print("-"*12)
   print("STATISTICS")
   print("Press 4 to Get the Mean of any Sequence.")
   print("Press 5 to Get the Median of any Sequence.")
   print("Press 6 to Get the Mode of any Sequence.")
   ch = int(input("Enter Your Choice = "))
   match ch:
       case 1:
           Random = random.random()
           print("The Random Value between 0.0 and 1.0 is = ", Random)
       case 2:
           a = int(input("Enter a Starting Value of the Range = "))
           b = int(input("Enter a Ending Value of the Range = "))
           Random = random.randint(a,b)
           print("The Random Value between the Specified Range is = ", Random)
       case 3:
            a = int(input("Enter a Starting Value of the Range = "))
            b = int(input("Enter a Ending Value of the Range = "))
            c = int(input("Enter the Increment or Decrement Value of the Range = "))
            Random = random.randrange(a,b,c)
            print("The Random Sequence between the Specified Range and Step Value is = ", Random)
       case 4:
            list1 = []
            for i in range(0,5):
                elems = int(input(f"Enter the elements {i+1} = "))
                list1.append(elems)
            Mean = statistics.mean(list1)
            print("The Mean Value of the Specified Range is = ", Mean)
       case 5:
            list1 = []
            for i in range(0,5):
                elems = int(input(f"Enter the Elements {i+1} = "))
                list1.append(elems)
            Median = statistics.median(list1)
            print("The Median Value of the Specified Range is = ", Median)
       case 6:
           list1 = []
           for i in range(0,5):
            elems = int(input(f"Enter the Elements {i+1} = "))
            list1.append(elems)
           Mode = statistics.mode(list1)
           print("The Mode Value of the Specified Range is = ", Mode)
       case default:
           print("Invalid Choice! Re-enter Your Valid Choice!")
   while(True):
           print("Do You Want To Continue (Yes/No)?")
           ch = input("Enter Yes/No Choice = ")
   
           if ch == "Yes" or ch == "yes":
               break
           elif ch == "No" or ch == "no":
               print("Thank You!!")
               exit()
               
           else: 
               print("Re-enter Yes/No Choice = ")