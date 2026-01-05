# Take three inputs from a user, separately. Print the largest of the numbers.
# Hint: Determine what type of data is taken in as input.
num1=input('enter number1: ')
num1=int(num1)
num2=input('enter number2: ')
num2=int(num2)
num3=input('enter number3: ')
num3=int(num3)
if num1>num2 and num1>num3:
    large=f'{num1} is largest'
elif num2>num1 and num2>num3:
    large=f'{num2} is largest'
else:
    large=f'{num3} is largest'

print(large)

 




# 2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature is
#  too high”,if the temperature is above 15 display “Normal temperature” otherwise display “Cold 
# temperature”

temp=input('enter temperature: ')
temp=float(temp)
if temp>30:
    value='temperature is to high'
elif temp>15:
    value='temperature is normal'
else:
    value='cold temperature'

print(value)
    





# 3.	Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
# and if another variable y is greater than 100. If both conditions are true, print "Conditions met",
#  otherwise print "Conditions not met"

x=15
y=120
if x>=10 and x<=20:
    if y>100:
        met='conditions met'
    else:
        met="only x is between 10 and 20"
else:
    met='conditions not met '

print(met)










#  4. Write a Python program that checks if a variable password is equal to the string "secret123". 
# If it is, print "Access   granted", otherwise print "Access denied"


password=input('enter password: ')
print(type(password))
correct_password='secret123'
if password==correct_password:
    correct='access granted'
else:
    correct='access denied'

print(correct)


# 5. Write a Python program that checks if a variable student_score is greater than 90. If true,
#  check if the attendance is greater than 80. If both conditions are true, print "Excellent
#  student", otherwise print "Good score, but attendance needs improvement"

student_score=input('enter student score: ')
student_score=int(student_score)
if student_score>90:
    attendance=input('enter attendance: ')
    attendance=int(attendance)
    if attendance>80:
        answer='excellent student'
    else:
        answer='good score but attendance needs improvment'
else:
    answer='poor score'

print(answer)






# Takes a transaction amount and account type ("Standard" or "Premium") as input
# If the account type is "Standard":
# Check if the amount is above 500:
# If it is, print "Transaction exceeds the limit for Standard accounts."
# If not, print "Transaction approved."
# If the account type is "Premium":
# Check if the amount is above 1,000:
# If it is, print "Transaction exceeds the limit for Premium accounts."
# If not, print "Transaction approved"



transaction_amount=input('enter transaction amout: ')
account_type=input('enter account type standard/premium: ').lower()
transaction_amount=int(transaction_amount)
if account_type=="standard":
    if transaction_amount>500:
        res="Transaction exceeds the limit for Standard accounts."
    else:
        res='Transaction approved.'
elif account_type=='premium':
    if transaction_amount>1000:
        res="Transaction exceeds the limit for Premium accounts."
    else:
        res="Transaction approved."
else:
    res='acc type is niether standard or premium'

print(res)




# 1.Assume start_date = '2024-01-01' and end_date = '2024-12-31'. Write a conditional statement that checks:
# If start_date comes before end_date, print "Valid period",
# If start_date is after end_date, print "Invalid period".
# If both dates are the same, print "One-day period".

start_date='2024-01-01' 
end_date = '2024-12-31'
if start_date<end_date:
    ctrl='valid period'
elif start_date>end_date:
    ctrl="Invalid period"
else:
    ctrl="One-day period"

print(ctrl)


# 2.Given two strings str1 and str2, write a conditional statement that checks:
# If str1 is longer than str2, print "str1 is longer".
# If str2 is longer than str1, print "str2 is longer".
# If both have equal length, print "Both are of equal length".

str1=input('enter str1: ')
str2=input('enter str2: ')
if len(str1)> len(str2):
    value=f"{str1} is longer"
elif len(str2)>len(str1):
    value=f'{str2} is longer'
else:
    value="both are equal lengths"

print(value)


# 3.Given a list valid_ids = [101, 102, 103] and a variable user_id = 105, write a conditional
#  statement that:
# Prints "Access Granted" if user_id is in valid_ids.
# Prints "Access Denied" if user_id is not in valid_ids.

valid_ids=[101, 102, 103]
user_id=102
if user_id  in valid_ids:
    alt='access granted'
else:
    alt='access denied'

print(alt)




# 4.Given a variable value that could be of any type, write a conditional statement that:
# Prints "String Detected" if value is a string.
# Prints "Integer Detected" if value is an integer.
# Prints "Unknown Type" for any other type.

value=102
if type(value)==str:
    result='string detected'
elif type(value)==int:
    result='integer detected'
else:
    result='unkown type'
print(result)


# 5.Given x = 7 and y = 14, write nested conditional statements that print:
# "x and y are both even" if both x and y are even numbers.
# "Only y is even" if only y is even.
# "Neither x nor y are even" if both are odd.

x=8
y=14
if x%2==0:
    if y%2==0:
        shift=f'{x} and {y} are both even'
    else:
        shift=f"only {x} is even"
else:
    if y%2==0:
        shift=f'only {y} is even'
    else:
        shift=f"Neither {x} nor {y} are even"
    
# print(shift)


# Take four inputs from a user, separately. Print the largest of the numbers.


num1=int(input('enter number1: '))
print(type(num1))
num2=int(input("enter number2: "))
print(type(num2))
num3=int(input("enter number3: "))
print(type(num3))
num4=int(input("enter number4: "))
print(type(num4))
if num1>num2 and num1>num3 and num1>num4:
    large=f"{num1} is the largest"
elif num2>num1 and num2>num3 and num2>num4:
    large=f"{num2} is largest"
elif num3>num1 and num3>num2 and num3>num4:
    large=f"{num3} is largest"
else:
    large=f"{num4} is largest"

print(large)