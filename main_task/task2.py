# Prompt the user for a number either on a form input or the terminal. Depending on whether the number is even or odd, display  either “odd” or “even” to the user.

user=int(input('enter number: '))
if user%2==0:
    res=f'{user} is even'
else:
   res=f'{user} is odd'
print(res)

# If the number is a multiple of 4, print out “divisible by 4”.
# Once you learn functions,revisit this and write this code inside a function.

if user%4==0:
    res=f'{user} divisible by 4'
else:
    res=f'{user} not divisible by 4'
print(res)