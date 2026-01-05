trainees = ["John", [2, ["James","Mary"]]]
# 1. Display 2 from the list.
print(trainees[1][0])
print(trainees[1][1][1])

# 2. Output James  from the list.
print(trainees[1][1][0])
# 3. Using a method add 56 at the end of the list.
trainees.append(56)
print(trainees)
# 4. Using a method add the
#  name Mike between James and Mary
trainees[1][1].insert(1,'mike')

trainees[1].insert(1,100)
print(trainees)
# 5. Change the value of 2 to 8
trainees[1][0]=8

trainees[1][2][0]='alex'
print(trainees)
# 6. Remove John and Mary from the list.
trainees.remove('John')
trainees[0][2].pop()
trainees[0][2].pop(0)
trainees[0].pop(1)
print(trainees)
# 7. Using a function, determine the length of the list
print(len(trainees))
# Attempt questions in the link below. Whether you get the right answer or not, still read the solution explanation.
# https://realpython.com/quizzes/python-lists-tuples/viewer/
