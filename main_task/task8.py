# Write a program that takes as input the speed of a car e.g 80. If the speed is less than 70, it should print “Ok”. Otherwise, for every 5 km/s above the speed limit (70), it should give the driver one demerit point and print the total number of demerit points.
# For example, if the speed is 80, it should print: “Points: 2”. If the driver gets more than 12 points, the function should print: “License suspended”.
# Once you learn functions,revisit this and write this code inside a function.

# speed_limmit=70
# speed=int(input('enter speed: '))
# if speed<speed_limmit:
#     print('ok')
# else:
#     demerit_points=(speed-speed_limmit)//5
#     print(f'total number of demerit points:{demerit_points}') 
#     if demerit_points>12:
#         print('License suspended')


def check_speed(speed):
    speed_limit=70
    if speed<speed_limit:
        res=('ok')
    else:
        demerit_points=(speed-speed_limit)//5
        res=(f'total number of demerit points:{demerit_points}') 
        if demerit_points>12:
            res=('License suspended')
    return res

jj=int(input('enter speed: '))
kj=check_speed(jj)
print(kj)
