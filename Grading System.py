#Grading system
marks = int(input("Enter your marks here: "))
if (marks>=90):
    print("Your Grade is A+")
elif (marks>=80):
    print("Your grade is A")
elif(marks>=70):
    print("Your Grade is B+")
elif(marks>=60):
    print("Your Grade is B")
elif(marks>=50):
  print("Your Grade is C+")
elif(marks>=40):
   print("Your Grade is C")
elif(marks>=30):
    print("FAILED")
elif(marks>=20):
    print("FAILED")
elif(marks>=10 & marks>=0):
    print("FAILED")
else:
    print("Invalid")
