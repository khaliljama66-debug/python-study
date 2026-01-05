students=('mike','alex','kevin',[10,20,30,40],(70,80,90,100))
print(students[2])
print(type(students))
print(students[3][1])
print(students[4][2])
students=list(students)
print(type(students))
students[2]='john'
print(students)
students=tuple(students)
print(type(students))
print(students)


days = ("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")
#1. Find wednesday using an index
print(days[2])
#2. Using a function a find the length of the tuple.
print(len(days))
#3. Replace Thursday with Thur
days=list(days)
print(type(days))
days[3]='thur'
print(days)

days=tuple(days)
print(type(days))