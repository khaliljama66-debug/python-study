my_ds=[23,'jane',(560),['lessons','math',{'currency':'kes'}],978,(76,'john')]
print(my_ds[3][2]['currency'])

print(my_ds[2])

print(my_ds[3][1])

my_ds[3][2]['amount']=90


# 5. Reverse 987 to 789 without using an inbuilt -method or Assigning 789 manually.


print(my_ds[4])
my_ds[4]=str(my_ds[4])
print(type(my_ds))
my_ds[4]=my_ds[4][::-1]
print(my_ds)
my_ds[4]=int(my_ds[4])
print(type(my_ds[4]))


# my_ds[1]='john'
# print(my_ds)

y='khalil'
y=y[::-1]
print(y)

# Change the name “John” to “Jane” 


my_ds[5]=list(my_ds[5])
print(type(my_ds))
my_ds[5][1]='jane'
print(my_ds)
my_ds[5]=tuple(my_ds[5])
print(type(my_ds[5]))
print(my_ds)