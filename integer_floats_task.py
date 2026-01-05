# Convert a float to an integer with an inbuilt function in Python
temp = 56.8926
# temp = 56.8926 to 57
# temp=int(temp)
temp=round(temp)
print(temp)
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.89 
temp = 56.8926
temp=round(temp,2)
print(temp)

# Convert the float below to give the results as follows
# temp = 56.8926 to 56.893 
temp = 56.8926
temp=round(temp,3)
print(temp)

# Convert the float below to give the results as follows
# temp = 56.8926 to 8.926 
temp = 56.8926
temp=str(temp)
print(type(temp))
var=temp[3:]
print(var[0])
print(var[1:4])
var=var[0]+'.'+var[1:4]
print(var)
print(type(var))
var=float(var)
print(type(var))


# NB: Use string  slice & concatenation, but have result as float 








x=99.384 #3.84
x=str(x)
print(x)
# x=x.replace('.','')
print(x[3:6])
x=x[3:6]#384
print(x)
print(x[0])
print(x[1:3])
x=x[0]+'.'+x[1:3]
print(x)
x=float(x)
print(type(x))


my_num=0.678 # display 6.78
my_num=str(my_num)
my_num=my_num[2:5]#678
print(my_num[0])
print(my_num[1:3])
my_num=my_num[0]+'.'+my_num[1:3]
my_num=float(my_num)
print(my_num)
print(type(my_num))










my_num1=10.789 #display 78.9
my_num1=str(my_num1)
my_num1=my_num1[3:6]#789
my_num1=my_num1[0:2]+'.'+my_num1[2]
my_num1=float(my_num1)
print(my_num1)
print(type(my_num1))

side=input('enter side: ')
print(side)
print(type(side))
side=int(side)
per=side+side+side+side
print(per)



















