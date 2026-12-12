#question 1
age=int(input("Enter your age"))
if age >=18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")
#question 2
marks=float(input("Enter the marks"))
if marks>=40:
    print("Passed")
else:
    print("Failed")
#queston 3
num1=float(input("Enter first the number"))
num2=float(input("Enter the second number"))
if num1>num2:
    print("largest=",num1)
elif num1<num2:
    print("Largest=",num2)
else:
    print("Both number is equal")
#question 4
Balance=4000
b=int(input("Enter the amount"))
if b<Balance:
    print("Transaction succesful")
else:
    print("insufficient value")

#queation 5
color=input("Enter the color(red,yellow,green)")
if color=="red":
    print("stop")
elif color=="yellow":
    print("Wait")
elif color==("green"):
    print("Go")
else:
    print("Invalid color enterd")

#question 6
temp=float(input("Enter the temperature in celcus"))
if temp<15:
    print("The weater is cold")
elif 15<=temp<=30:
    print("The weather is pleasent")
else:
    print("Ther weater is hot")

#question 7

year=int(input("enter the year"))
if (year%4==0 and year%100!=0)or (year%400==0):
    print(f"{year} is leap year")
else:
    print(f"{year} is not a leap year")

#question 8

experience=float(input("Enter the experienced year"))
if experience>5:
    print("Bonus is received")
else:
    print("Not that experieced")

#question 9

day_late=int(input("Enter number of late days"))
if day_late >0:
    print("Fees are charged")
else:
    print("No fine")


#question 10

number=float(input("Enter the number"))
if 1<=number<=100:
    print("The number lies between 1 and 100")
else:
    print("The number does not lies between 1 and 100")

#question 11


email="user2525.com"
if "@" in email:
    print("Valid email: contain '@'")
else:
    print("Invalid email")

#question 12

team_score=int(input("Enter the team score"))
target_score=int(input("Enter the target score"))
if team_score>=target_score:
    print("The team has won the match")
else:
    print("The team has lost the match")

#question 13

battery_percentage=15
if battery_percentage<20:
    print("Charge your phone")
else:
    print("Batery level good")

#question 14

age=12
if age<=12:
    print("ticket price=5 ruppes after the discaunt")
else:
    print("ticket price=12")



