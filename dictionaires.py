person={'fist_name':'khalil','last_name':'jama','age':20,'gender':'male'}
print(person)
print(type(person))
print(person['last_name'])
print(person['gender'])

person['occupation']='sofware developer'
person['age']=19
person.pop('gender')
print(person.keys())
print(person.values())
print(person.items())
print(person)


my_dict={
    'name':'kevin',
    'occupation':'sofware developer',
    'skills':['python','java','html','css'],
    'location':{'town':'nairobi','country':'kenya','street':'kimathi'}

}
print(my_dict['skills'][3])

print(my_dict['location']['street'])

car={
    'brand': 'toyota',
    'model': 'corolla',
    'features':['airbags','abs','bluetooth'],
    'owner':{
        'name':'brian otieno',
        'city':'kisumu',
        'country':'kenya'
     }
    
    
    
    }
print(car['features'][1])
print(car['owner']['city'])
car['features'].append('sunroof')
print(car)
car['features'].append('heated seats')
print(car)

car['owner']['phone']='87898678'
car['owner']['year']='2022'
print(car)

 
