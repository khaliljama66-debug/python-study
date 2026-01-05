# Write a program that lets the user input a password. Give them only 4 attempts to check the passwords entered against “admin@123”. If the password is correct access is granted. After you show them a message , the account is blocked.
# Once you learn functions,revisit this and write this code inside a function.

# user=list(range(1,5))
# attempts=4
# for i in user:
#     password=input('enter password: ')
#     correct_password='admin@123'
#     if password==correct_password:
#         print('access is granted')
#         break
#     else:
#         attp=attempts-i
#         if attp==0:
#             print('acc blocked')
#         else:
#             print(f'wrong password try again you have {attp} attempts remaining')


def check_password():
    user=list(range(1,5))
    attempts=4
    for i in user:
        password=input('enter password: ')
        correct_password='admin@123'
        if password==correct_password:
            res= 'access is granted'
            break
        else:
            attp=attempts-i
            if attp==0:
                res= 'acc blocked'
            else:
                print (f'wrong password try again you have {attp} attempts remaining')
    return res 
            
kj=check_password()
print(kj)