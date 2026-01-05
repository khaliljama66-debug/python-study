# Write a program that prints the largest of 4 inputs taken as input from a user.
# Once you learn functions,revisit this and write this code inside a function.

num1=int(input('enter num1: '))
num2=int(input('enter num2: '))
num3=int(input('enter num3: '))
num4=int(input('enter num4: '))
if num1>num2 and num1>num3 and num1>num4:
    res=f'{num1} is the largest'
elif num2>num1 and num2>num3 and num2>num4:
    res=f'{num2} is the largest'
elif num3>num1 and num3>num2 and num3>num4:
    res=f'{num3} is the largest'
else:
    res=f'{num4} is the largest'
print(res)






