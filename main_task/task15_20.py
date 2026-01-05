# TASK 15: Using Python or PHP or Java or Ruby or JavaScript
# Write a program that takes input of someone's basic salary and benefits, adds them to find the gross salary then uses  the gross salary to find the NHIF. 
# To find the Kenya NHIF Rate using THIS LINK:  
# Write a normal program but use functions if you feel comfortable.



def calculate_gross(benifits,basic):
    gross_salary=benifits+basic
    return gross_salary
basic_salary=float(input('enter basic salary: '))
benifits= float(input('enter benifits: '))
# calculate_gross(basic_salary,benifits)
gross_salary=calculate_gross(basic_salary,benifits)
print(gross_salary)

# function to calculate nhif
def calc_nhif(gross):
     if gross <= 5999:
          return 150
     elif gross<=7999:
          return 300
     elif gross<=11999:
          return 400
     elif gross<=14999:
          return 500
     elif gross<=19999:
          return 600
     elif gross<=24999:
          return 750
     elif gross<=29999:
          return 850
     elif gross<=34999:
          return 900
     elif gross<=39999:
          return 950
     elif gross<=44999:
          return 1000
     elif gross<=49999:
          return 1100
     elif gross<=59999:
          return 1200
     elif gross<=69999:
          return 1300
     elif gross<=79999:
          return 1400
     elif gross<=89999:
          return 1500
     elif gross<=99999:
          return 1600
     else:
          if gross>=100000:
               return 1700
          
          
          

          
   
   







# TASK 16: Using Python or PHP or Java or Ruby or JavaScript
# Continue with the program above, then use  the gross salary to find the NSSF. 
# To find the Kenya NSSF Rate  using 6% of the Gross Salary. BUT ONLY A MINIMUM OF 18,000 Gross Salary CAN BE USED IN NSSF. 
# Write a normal program but use functions if you feel comfortable.

def calc_nssf(gross):
     base=gross if gross<=18000 else 18000
     return base*0.06
nssf=calc_nssf(gross_salary)
res=(f'{nssf} decreased')



     
     










# Task 17: Using Python or PHP or Java or Ruby or JavaScript
# Continue with the same program and calculate an individual’s NHDF using:
#  i.e NHDF = gross_salary *  0.015
# Write a normal program but use functions if you feel comfortable.

def calc_nhdf(gross):
     return gross*0.015
nhdf=calc_nhdf(gross_salary)
res=(f'{nhdf} decreased')









# Task 18: Using Python or PHP or Java or Ruby or JavaScript
# Calculate the taxable income.
# i.e taxable_income = gross salary - (NSSF + NHDF + NHIF) 
# Write a normal program but use functions if you feel comfortable.

def calc_taxible_income(gross_salary, nhif, nssf, nhdf):
         return (nhif , nssf , nhdf)
taxable_income = calc_taxible_income(gross_salary, calc_nhdf, nssf, nhdf)
res=(f"Taxable Income: {taxable_income}")








# TASK 19: Using Python or PHP or Java or Ruby or JavaScript
# Continue with the same program and find the person's PAYEE using the taxable income above.
# Find the Kenya PAYEE Tax Rate using THIS LINK
# Write a normal program but use functions if you feel comfortable.

def calc_payee(taxable_income):
    tax = 0.0
    relief = 2400  

    if taxable_income <= 24000:
        tax = taxable_income * 0.10
    elif taxable_income <= 32333:
        tax = (24000 * 0.10) + (taxable_income - 24000) * 0.25
    elif taxable_income <= 500000:
        tax = (24000 * 0.10 +
               (32333 - 24000) * 0.25 +
               (taxable_income - 32333) * 0.30)
    elif taxable_income <= 800000:
        tax = (24000 * 0.10 +
               (32333 - 24000) * 0.25 +
               (500000 - 32333) * 0.30 +
               (taxable_income - 500000) * 0.325)
    else:
        tax = (24000 * 0.10 +
               (32333 - 24000) * 0.25 +
               (500000 - 32333) * 0.30 +
               (800000 - 500000) * 0.325 +
               (taxable_income - 800000) * 0.35)

    tax -= relief
    return max(tax, 0)  
        




# Task 20: Using Python or PHP or Java or Ruby or JavaScript
# Continue with the same program and calculate an individual’s Net Salary using:
#  net_salary = gross_salary - (nhif + nhdf +  nssf + payee)

# Write a normal program but use functions if you feel comfortable.

def calc_net_salary(gross, nhif, nssf, nhdf, payee):
    return  (nhif , nssf , nhdf , payee)

net_salary = calc_net_salary(gross_salary, calc_nhif, nssf, nhdf, taxable_income)
res=(f"{net_salary}")
print(res)