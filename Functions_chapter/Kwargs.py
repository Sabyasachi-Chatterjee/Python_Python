def details(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} : {value}")
    return None
    
_Name = input("Enter Your Name = ")
_School = input("Enter Your School Name = ")
_Class = int(input("Enter Your Class = "))
_Section = input("Enter Your Section = ")
_Roll_No = int(input("Enter Your Roll No. = "))
print(details(Name = _Name , School = _School , Class = _Class , Section = _Section , Roll_No = _Roll_No))