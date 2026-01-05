# # Extra 5 If–Else Problems

# # 1.Odd and Less Than 50
# # Input a number. If it’s odd and less than 50, print "Valid", else print "Invalid".num


# # num=int(input("enter number: "))
# # if num%2!=0 and num<50:
# #     value='valid'
# # else:
# #     value="invalid"
# # print(value)



# # 2.Check Last Digit
# # Input a number. If the last digit is 0, print "Ends with 0", else print "Does not end with 0".

# # num=input("enter number: ")
# # if num.endswith('0'):
# #     end="ends with zero"
# # else:
# #     end="doesnt end with zero"
# # print(end)



# # 3.Password Length
# # Input a password string. If its length is at least 8 characters, print "Strong", else print "Weak".

# # password=input('enter string: ')

# # if len(password)>=8:
# #     res="strong"
# # else:
# #     res="weak"
# # print(res)


# # 4.Temperature Check
# # Input today’s temperature. If it’s above 30, print "Hot", else print "Not hot".


# # temp=int(input('enter todays temp: '))
# # if temp>30:
# #     res='hot'
# # else:
# #     res='not hot'
# # print(res)

# # 5.Equal or Not Equal
# # Input two numbers. If they are equal, print "Equal", else print "Not equal".

# # num1=int(input('enter number 1: '))
# # num2=int(input('enter number 2: '))
# # if num1==num2:
# #     res='equal'
# # else:
# #     res='not equal'
# # print(res)





# # 	If–Elif–Else Practice Problems

# # 1.Number Sign Check
# # Input a number and check:
# # 	Positive
# # 	Negative
# # 	Zero

# # number=int(input('enter number: '))
# # if number>10:
# #     res='positive'
# # elif number<10:
# #     res='negative'
# # else:
# #     res='zero'
# # print(res)





# # 2.Grade System
# # Input student marks and assign:
# # 	90–100 → A
# # 	80–89 → B
# # 	70–79 → C
# # 	60–69 → D
# # 	Below 60 → F

# # marks=int(input('enter students marks'))
# # if marks>=90 and marks<=100:
# #     res='grade A'
# # elif marks>=80 and marks<=89:
# #     res='grade b'
# # elif marks>=70 and marks<=79:
# #     res='grade c'
# # elif marks>=60 and marks <=69:
# #     res='grade d'
# # elif marks>=0 and marks<=100:
# #     res='grade f'
# # else:
# #     res='invalid marks'
# # print(res)





# # 3.Age Group Classification
# # Input age and classify:
# # 	Below 13 → Child
# # 	13–19 → Teenager
# # 	20–59 → Adult
# # 	60+ → Senior

# # age = int(input("Enter age: "))

# # if age < 0:
# #     print("Invalid age")
# # elif age < 13:
# #     print("Child")
# # elif age <= 19:
# #     print("Teenager")
# # elif age <= 59:
# #     print("Adult")
# # else:
# #     print("Senior")



# # 4.Day of the Week
# # Input a number (1–7) and print the corresponding day (1 → Monday, 2 → Tuesday … 7 → Sunday).
# # Else, print "Invalid number".

# # num=int(input('enter number (1-7): '))
# # if num==1:
# #     res='monday'
# # elif num==2:
# #     res='tuesday'
# # elif num==3:
# #     res='wednesday'
# # elif num==4:
# #     res='thursday'
# # elif num==5:
# #     res='firday'
# # elif num==6:
# #     res='saturday'
# # elif num==7:
# #     res='sunday'
# # else:
# #     res='invalid number'
# # print(res)






# # 5.Traffic Lights
# # Input a color ("red", "yellow", "green") and print the action:
# # 	Red → Stop
# # 	Yellow → Get ready
# # 	Green → Go
# # 	Otherwise → "Invalid color"


# # color = input("Enter traffic color (red,yellow,green): ").lower()

# # if color == "red":
# #     res="Stop"
# # elif color == "yellow":
# #     res="Get ready"
# # elif color == "green":
# #     res="Go"
# # else:
# #     print("Invalid color")
# # print(res)



# # 6.Month Seasons
# # Input a month number (1–12). Print:

# # 	12, 1, 2 → Winter
# # 	3, 4, 5 → Spring
# # 	6, 7, 8 → Summer
# # 	9, 10, 11 → Autumn

# mon=int





# # 7.BMI Category
# # Input BMI value and classify:
# # 	Below 18.5 → Underweight
# # 	18.5–24.9 → Normal
# # 	25–29.9 → Overweight
# # 	30+ → Obese





# # 8.Electricity Bill
# # Input units consumed. Calculate cost:
# # 	First 50 units → 2 per unit
# # 	Next 100 units → 5 per unit
# # 	Next 100 units → 8 per unit
# # 	Above 250 units → 10 per unit




# # 9.Exam Result
# # Input marks of three subjects. If all ≥ 40 → Pass.
# # 	If any subject < 40 → Fail.
# # 	If average ≥ 80 → Distinction.





# # 10.Odd/Even and Range Check
# # Input a number.
# # 	If it’s even and ≤ 50 → "Even small number"
# # 	If it’s even and > 50 → "Even large number"
# # 	If it’s odd and ≤ 50 → "Odd small number"
# 	# Otherwise → "Odd large number"