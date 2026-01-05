age=input('enter age: ')
age=int(age)
if age>=18:
    voter=input('are you a voter yes/no: ')
    if voter=='yes':
        print('you are eligible to vote')
    else:
        print('you need to regester to vote ')
else:
    print('you are to young to vote')





family_income=input('enter family income: ')
family_income=int(family_income)
gpa=input('enter gpa: ')
gpa=float(gpa)
if gpa>=3.5:
    if family_income>40000:
        print('scholarship awarded')
    else:
        print('not eligible due to income')
else:
    print('gpa requirement not met ')





age=input('enter age: ')
medical_clearence=input('enter medical clearence yes/no: ')
age=int(age)
medical_clearence=int(medical_clearence)
if age>=16:
    if medical_clearence=='yes':
        print('you can join the gym')
    else:
        print('medical clearence required')
else:
    print('too young for gym membership')
