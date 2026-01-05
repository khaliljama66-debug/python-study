# Write a program that takes the email and password as input from a user and checks if they are equal to “admin@mail.com” and password is “Admin@123” , if so then print  “Login is Successful” and if not print “Invalid username or password”. ONLY accept 3 tries after which it notifies you that you have been blocked.
# Once you learn functions,revisit this and write this code inside a function

him=list(range(1,4))
trys=3
for i in him:
    email=input('enter email: ')
    password=input('enter password: ')
    correct_email='admin@mail.com'
    correct_password='Admin@123'
    if email==correct_email and password==correct_password:
        print('Login is Successful')
        break
    else:
        remaining_trys=trys-i
        if remaining_trys==0:
            print('you have been blocked')
        else:
            print(f'wrong password try again {remaining_trys} tries remaining')