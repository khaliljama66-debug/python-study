students={'mike','alex','john','alex'}
print(students)
print(type(students))

students.add('khalil')
print(students)

students.discard('max')
print(students)


my_list=[10,20,30,40,50,30,20,10]
my_list=set(my_list)
print(my_list)
my_list=list(my_list)
print(my_list)
my_list.sort()
print(my_list)
my_list.sort(reverse=True)
print(my_list)


days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)

# Remove friday and sunday from the set using methods.
days.discard('friday')
print(days)
days.remove('sunday')
print(days)

# Add them back to the set
