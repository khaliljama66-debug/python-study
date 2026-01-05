him='string data'

print(him.find('a'))

                                # lists
my_list=['The lazy dog', ' ran so fast',[45,67,12,23], ' it hit the wall.']
my_list.append('hi')
print(my_list.count('so'))
print(my_list)
# my_list.clear()
print(my_list)

# my_list.insert()

list1=[45,67,12,23]
my_list.extend(list1)
print(my_list)
list1.sort(reverse=True)

print(my_list[2][1])

#                            TUPLES
my_truple=('john','mike','levi')

print(my_truple[1:3])
my_truple=list(my_truple)
print(type(my_truple))
my_truple[1]='khalil'
print(my_truple)
my_truple=tuple(my_truple)
print(type(my_truple))
print(len(my_truple))


#                               DICTIONARIES
car={
    'brand': 'toyota',
    'model': 'corolla',
    'features':('airbags','abs','bluetooth'),
    'owner':{
        'name':'brian otieno',
        'city':'kisumu',
        'country':'kenya',
        'beneficiaries':['Alex','mike','jane']

     }
    
    }

print(car['features'])
car['features']=list(car['features'])
print(type(car['features']))
car['features'].append('sunroof')
print(car['features'])
car['features']=tuple(car['features'])
print(car)
print(car['owner']['beneficiaries'])
car['owner']['beneficiaries'].insert(1,'mary')
print(car)



#                       OPERATORS
#       ARITHMETIC OPERATORS
# MODULO OPERATOR % => RETURNS THE REMAINER AFTER DIVION

x=11
y=2

