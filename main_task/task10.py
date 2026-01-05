# // Write a program that calculates the total stock in a company from the array/list below if we know that the stock is the last digit in every array/list.

# // prods = [[‘omo’,’30kshs’,’300’], [‘milk’,’50kshs’,’200’],[‘bread’,’45kshs’,’359’], [‘coffee’,’5kshs’,’79’]]

def calc_stock(prods):
    total_stock=0
    for b in prods:
        stock=int(b[2])
        total_stock=stock+total_stock
    return total_stock


prods = [['omo','30kshs','300'], ['milk','50kshs','200'],['bread','45kshs','359'], ['coffee','5kshs','79']]
jj=calc_stock(prods)
print(jj)