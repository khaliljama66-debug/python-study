# Write a program that displays a numbers 1 to 50 inside a list.
num=list(range(1,51))

# From 1 above display the ones divisible by 7 or 5 inside a list.
day=[]
for k in num:
    if k%5==0 or k%7==0:
        day.append(k)
print(day)


# Find sum and average of values in the range between 10 to 40.

my_list=list(range(10,41))
sum=0

for i in my_list:
    sum=sum+i

print(sum)

averge=sum/len(my_list)
print(averge)



number=list(range(1,201))
sum=0

for s in number:
    sum=sum+s
print(sum)
average=sum/len(number)
print(average)

# Put in a list the first 10 odd numbers between 10 to 50. 

lack=list(range(10,51))
count=0
odd=[]
for b in lack:
    if b%2!=0:
        count=count+1
        odd.append(b)
        if count==10:
            break
print(odd)


# put in a list the first 5 even numbers btwn 1 and 20

lst=list(range(1,21))
count=0
even=[]
for i in lst:
    if i%2==0:
        count=count+1
        even.append(i)
        if count==5:
            break

print(even)


# write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.

cod=int(input('enter number: '))
x=list(range(1,11))
for b in x:
    mult=cod*b
    print(f'{cod}*{b}={mult}')


# write a program that counts and prints the number of even numbers between 1 and 50 using a for loop




ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
Display the total quantity of the 3 above.

ls1=[ ('Jay', '20'), ('Mo', '30'), ('Mya', '32') ]

total_quantity=0
for j in ls1:
    quantity=int(j[1])
    total_quantity=total_quantity+quantity
print(total_quantity)






 Write a program that displays a numbers 1 to 50 inside a list.

com=list(range(1,51))
kay=[]
for n in com:
    if n%7==0 and n%5==0:
        kay.append(n)
print(kay)





 From 1 above display the ones divisible by 7 or 5 inside a list.

Write a program that calculates the total stock in a company from the array/list below if we know that the stock is the last digit in every array/list

prods = [[‘omo’,’30kshs’,’300’], [‘milk’,’50kshs’,’200’],[‘bread’,’45kshs’,’359’], [‘coffee’,’5kshs’,’79’]]

prods = [['omo','30kshs','300'], ['milk','50kshs','200'],['bread','45kshs','359'], ['coffee','5kshs','79'],['mango','50ksh','1000']]
  
total_stock=0
for b in prods:
    # print(b[2])
    stock=int(b[2])
    total_stock=total_stock+stock
print(total_stock)




write a program that counts and prints the number of even numbers between 1 and 50 using a for loop

zaj=list(range(1,51))
count=0
for j in zaj:
    if j%2==0:
        count=count+1
print(count)






