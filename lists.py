fruits=['mango','orange','apple','berries','grapes']
print(type(fruits))
print(fruits[1:4])
fruits[3]='banana'
print(fruits)
fruits.append('lemon')
print(fruits)
fruits.insert(3,'tomato')
print(fruits)
print(fruits.count('apple'))
print(fruits)
# fruits.clear()
x=fruits.copy()
print(x)

num=[12,45,54,78,74]
fruits.extend(num)
print(fruits)

# print(fruits.index('mango'))

fruits.pop(2)
fruits.remove('mango')
fruits.reverse()
num.sort(reverse=True)
print(num)



days=['mon','tues','wed','thurs','fri','sat','sun']
print(days[4])
days[5]='saturday'
print(days)
days.append('januray')
days.pop()
days.insert(3,'feb')

print(days)




my_list=[10,20,['mango','orange','banana'],30,40]

my_list.insert(1,5)
print(my_list[2][1])
my_list[2].append('apple')
my_list[2].insert(1,'apple')
my_list[2].pop(2)
print(my_list)

