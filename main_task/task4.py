# TASK 4: Using Python or PHP or Java or Ruby or JavaScript
# Write a program which accepts email as form input or from terminal. Validate the email by checking if it's a valid email. 
# Hint: Check if it contains an “@” symbol and “.” symbol.
# Once you learn functions,revisit this and write this code inside a function.

# email=input('enter email: ')

# if email.find('@')==-1 and email.find('.')==-1:
#     res=f'{email} is an invalid email'
# else:
#     res=f'{email} is a valid email'
# print(res)


def check_email(email):
    if email.find('@')==-1 or email.find('.')==-1:
        res=f'{email} is invalid'
    else:
        res=f'{email} is valid'
    return res
jj=input('enter email: ')
dc=check_email(jj)
print(dc)