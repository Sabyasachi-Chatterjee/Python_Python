def rect_sq_area(s,l,b):
    sq_area = s ** 2
    rect_area = l * b
    return f"Square Area = {sq_area} , Rectangle Area = {rect_area}"
s = int(input("Enter the Side of Square = "))
l = int(input("Enter the Length of Rectangle = "))
b = int(input("Enter the Breadth of Rectangle = "))
print(rect_sq_area(s,l,b))