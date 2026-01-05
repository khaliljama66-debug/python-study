# TASK 5: Using Python or PHP or Java or Ruby or JavaScript
# Implement a program that takes 3 users  inputs from the terminal or the Browser, and stores them in three variables. Return the largest of the three. Do this without using the the inbuilt max () function!
# The goal of this exercise is to think about some internals that programs normally take care of for us. 


# num1=int(input('enter num1: '))
# num2=int(input('enter num2: '))
# num3=int(input('enter num3: '))
# if num1>num2 and num1>num3:
#     res=f'{num1} is greatest'
# elif num2>num1 and num2>num3:
#     res=f'{num2} is greatest'
# else:
#     res=f'{num3} is greatest'
# print(res)


def check_num(num1,num2,num3):
    if num1>num2 and num1.num3:
        res=f'{num1} is the largest'
    elif  num2>num1 and num2>num3:
        res=f'{num2} is the largest'
    else:
        res=f'{num3} is the largest'
    return res
dj=int(input('enter num1: '))
dk=int(input('enter num2: '))
ej=int(input('enter num3: '))
jj=check_num(dj,dk,ej)
print(jj)