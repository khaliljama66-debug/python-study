name='  JOHn  .'
print(name)
print(type(name))
name=name.lower()
name=name.replace('.','')
name=name.strip()
print(name)

sentence_one='The Dog Breed is German Shepherd'
print(sentence_one)
print(sentence_one[8:23])


sentence_two= 'defeats the clinton forces,this was her moment on the triumph'
print(sentence_two)
print(sentence_two[12:26])


sentence_three='The lazy dog; ran so fast; it hit the wall.'

sentence_three=sentence_three.split(';')
print(sentence_three)
# print(type(sentence_three)) 

print(len(sentence_three))


first_name='  Joh.n'
last_name='  Do,e' 
first_name=first_name.replace('.','')
first_name=first_name.strip()
print(first_name)
last_name=last_name.replace(',','')
last_name=last_name.strip()
print(last_name)
full_name=first_name+' '+last_name
print(full_name)


r= '["E","W","C"]' 
print(r)
# print=(type(r))
r=r.replace('[','')
print(r)
r=r.replace(']','')
print(r)
r=r.replace('"','')
print(r)
r=r.replace(',','')
print(r)

