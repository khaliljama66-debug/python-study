def area_redtangle(lengh,side):
    
    area=lengh*side
    return area
tri1=area_redtangle(10,5)
print(tri1)
ar2=area_redtangle(10,20)
print(ar2)




def largest_number(num1,num2,num3,num4):
    if num1>num2 and num1>num3 and num1>num4:
        res=f'{num1} is largest'
    elif num2>num1 and num2>num3 and num2>num4:
        res=f'{num2} is largest'
    elif num3>num1 and num3>num2 and num3>num4:
        res=f'{num3} is largest'
    else:
        res=f'{num4} is largest'
    return res

num1=int(input('enter num1: '))
num2=int(input('enter num2: '))
num3=int(input('enter num3: '))
num4=int(input('enter num4: '))
Lnumber=largest_number(num1,num2,num3,num4)
print(Lnumber)



def student_grade(student_marks):
    if student_marks>=0 and student_marks<=100:
        if student_marks>79:
            res='grade A'
        elif student_marks>=60 and student_marks<=79:
            res='grade B'
        elif student_marks>=49 and student_marks<=59:
            res='grade C'
        elif student_marks>=40 and student_marks<=49:
            res='grade D'
        else:
            res='grade E'
    else:
        res='invalid marks'
    return res

marks=int(input('enter marks: '))
kha=student_grade(marks)
print(kha)

ponse=int(input('enter number: '))
if ponse%2==0:
    print('even')
else:
    print('odd')

def check_num(num1):
    if num1%2==0:
        res=f'{num1} is even'
    else:
        res=f'{num1} is odd'
    return res

jj=int(input('enter num'))
hj=check_num(jj)
print(hj)