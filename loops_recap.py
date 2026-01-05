


slope=list(range(1,11))
for s in slope:
    square=s**2
    print(square)

yama=list(range(1,21))
for y in yama:
    if y%2!=0:
        print(y)


dam=list(range(10,201))
for d in dam:
    if d%5==0:
        print(d)

wilder=list(range(1,21))
day=[]
for w in wilder:
    if w%2==0:
        day.append(w)
print(day)


cam=list(range(1,101))
tump=[]
for c in cam:
    if c%3==0 or c%7==0:
        tump.append(c)
print(tump)





x=list(range(1,101))
tanji=[]
num=0
for i in x:
    if i%3==0 or i%7==0:
        num=num+1
        tanji.append(i)
        if num==5:
            break
print(tanji)



val=list(range(10,51))
y=0
for i in val:
    y=y+i
print(y)



    




prods = [[‘omo’,’30kshs’,’300’], [‘milk’,’50kshs’,’200’],[‘bread’,’45kshs’,’359’], [‘coffee’,’5kshs’,’79’]]



for b in prods:
    stock=int(b[2])
    total_stock=total_stock+stock
print(total_stock)







fast=list(range(1,4))
att=3
for f in fast:
    sim=input('enter sim:')
    correct_sim='4567'
    if sim==correct_sim:
        print('access granted')
        break
    else:
        remainaing=att-f
        if remainaing==0:
            print('account blocked')
        else:
            print(f'wrong pin try again {remainaing} attempts remaining')
            




