
if 20>10:
    print('20 is less than 10')
else:
    print('20 is greater than 10')

# write a conditional statement that checks the age of a person if the age is greater than 18 print you are an adult otherwise print your an minor

age=15

if age>18:
    print('your an adult')
else:
    print('ur an minor')


# get a number from input then check if the number is positive or negative 

number= input('enter number:   ')
print(number)
number=int(number)
print(type(number))
if number>0:
    print('positve')
else:
    print('negative')


# 1.Even or Odd
# Ask the user for a number. If it is divisible by 2, print "Even", else print "Odd".
user=input('enter number:  ')
print(user)
user=int(user)
print(type(user))
if user%2==0:
    print('even')
else:
    print('odd')


# 2.Positive or Negative
# Input a number. If it is greater than 0, print "Positive", else print "Negative or Zero".

zink=input('enter password:    ')
print(zink)
zink=int(zink)
print(type(zink))
if zink>0:
    print('positive')
else:
    print('negative or zero')


# 3.Voting Age Check
# Input a person’s age. If age ≥ 18 → print "Eligible to vote", else print "Not eligible".

age=input('enter ur age:  ')
age=int(age)
print(type(age))
if age>18:
    print('eligible to vote')
else:
    print('not eligible')
# 4.Largest of Two Numbers
# Input two numbers. If the first is greater, print "First is larger", else print "Second is larger or equal".

num1=input('enter num1:  ')
num2=input('enter num2:  ')
num1=int(num1)
num2=int(num2)
if num1>num2:
    print('first is larger')
else:
    print('second is larger or equal')



# 5.Pass or Fail
# Input exam marks. If marks ≥ 40, print "Pass", else print "Fail".

exam=input('exam marks:  ')
print(exam)
exam=int(exam)
print(type(exam))
if exam>40:
    print('pass')
else:
    print('fail')

# 6.Divisible by 5
# Input a number. If it is divisible by 5, print "Divisible by 5", else print "Not divisible by 5".

dum=input('enter number:  ')
dum=int(dum)
if dum%5==0: 
    print('divisible by 5')
else:
    print('not divisible by 5')

# 7.Even and Greater than 10
# Input a number. If it is even and greater than 10, print "Valid", else print "Not valid".

kun=input('enter number:  ')
kun=int(kun)
if kun%2==0 and kun>10:
    print('valid')
else:
    print('not valid')

# 8.Password Check
# Store a password (e.g., "secret123"). Ask the user to input a password. If it matches, print "Access granted", else print "Access denied".

correct_password='khalil jama'
password=input('enter ur passwod:  ')
if correct_password==password:
    print('access granted')
else:
    print('access denied')

# 9.Multiple of 3 or Not
# Input a number. If it’s divisible by 3, print "Multiple of 3", else print "Not a multiple of 3".

hun=input('enter num:  ')
hun=int(hun)
if hun%3==0:
    print('multi of 3')
else:
    print('not multi of 3')

# 10.Number Guessing (Simple)
# Store a secret number (e.g., 7). Input a guess. If guess equals the secret, print "Correct!", else print "Wrong!".

secret_num=4
guess=input('enter your guess:  ')
guess=int(guess)
if secret_num==guess:  
    print('correct')
else:
    print('wrong')


marks=input('enter marks:  ')
marks=int(marks)

if marks>=90: 
    grade='grade A'
elif marks>=80 and marks<=89: 
    grade='grade B'
elif marks>=70 and marks<=79:
    grade='grade C'
elif marks>=60 and marks<=69:
    grade='grade C'
else: 
    grade='grade C'
print(grade)



num4=input('enter num4: ')
num5=input('enter num5: ')
num6=input('enter num6: ')
num4=int(num4)
num5=int(num5)
num6=int(num6)
if num4>num5 and num4>num6:
    print(f'{num4} is largest')
elif num5>num4 and num5>num6:
    print(f'{num5} is largest')
else:
    print(f'{num6} is largest')



# 1.Odd and Less Than 50
# Input a number. If it’s odd and less than 50, print "Valid", else print "Invalid".

come=input('enter number:  ')
come=int(come)
if come%2==0 and come<50:
    print('valid')
else:
    print('invalid')



# 2.Check Last Digit
# Input a number. If the last digit is 0, print "Ends with 0", else print "Does not end with 0".

num7=input('enter number:  ')
num7=int(num7)
if num7//2==0:
    print('endswith 0')
else:
    print('doesnt end with 0')


# 3.Password Length
# Input a password string. If its length is at least 8 characters, print "Strong", else print "Weak".

num8=input 



# 4.Temperature Check
# Input today’s temperature. If it’s above 30, print "Hot", else print "Not hot".





# 5.Equal or Not Equal
# Input two numbers. If they are equal, print "Equal", else print "Not equal".

# 	If–Elif–Else Practice Problems





# 1.Number Sign Check
# Input a number and check:
# 	Positive
# 	Negative
# 	Zero



 

# 2.Grade System
# Input student marks and assign:
# 	90–100 → A
# 	80–89 → B
# 	70–79 → C
# 	60–69 → D
# 	Below 60 → F
grade_system=input('student marks')




# 3.Age Group Classification
# Input age and classify:
# 	Below 13 → Child
# 	13–19 → Teenager
# 	20–59 → Adult
# 	60+ → Senior





# 4.Day of the Week
# Input a number (1–7) and print the corresponding day (1 → Monday, 2 → Tuesday … 7 → Sunday).
# Else, print "Invalid number".





# 5.Traffic Lights
# Input a color ("red", "yellow", "green") and print the action:
# 	Red → Stop
# 	Yellow → Get ready
# 	Green → Go
# 	Otherwise → "Invalid color"






# 6.Month Seasons
# Input a month number (1–12). Print:

# 	12, 1, 2 → Winter
# 	3, 4, 5 → Spring
# 	6, 7, 8 → Summer
# 	9, 10, 11 → Autumn




# 7.BMI Category
# Input BMI value and classify:
# 	Below 18.5 → Underweight
# 	18.5–24.9 → Normal
# 	25–29.9 → Overweight
# 	30+ → Obese



# 8.Electricity Bill
# Input units consumed. Calculate cost:
# 	First 50 units → 2 per unit
# 	Next 100 units → 5 per unit
# 	Next 100 units → 8 per unit
# 	Above 250 units → 10 per unit



# 9.Exam Result
# Input marks of three subjects. If all ≥ 40 → Pass.
# 	If any subject < 40 → Fail.
# 	If average ≥ 80 → Distinction.
# 10.Odd/Even and Range Check



# Input a number.
# 	If it’s even and ≤ 50 → "Even small number"
# 	If it’s even and > 50 → "Even large number"
# 	If it’s odd and ≤ 50 → "Odd small number"
# 	Otherwise → "Odd large number"






