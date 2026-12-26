def drive_speed(speed):
    if(speed <= 70):
        dem_points = 0
    else:
        dem_points = ((speed - 70) // 5)
    if(dem_points == 0):
        print("Demerit Points is = ", dem_points)
        print("OK!")
    elif(dem_points > 0 and dem_points <= 12):
        print("Demerit Points is = ", dem_points)
        print("Drive Safely!")
    else:
        print("Demerit Points is = ", dem_points)
        print("License Suspended!")
speed = int(input("Enter Your Driving Speed = "))
drive_speed(speed)