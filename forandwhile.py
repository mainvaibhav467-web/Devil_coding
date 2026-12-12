#question 1

for i in range(1,11):
    print(i)
#question 2

for i in range(2,21,2):
    print(i)
    
#question 3

for i in range(10,0,-1):
    print(i)

#question 4

for roll_no in range(1,16):
    print("Roll number=",roll_no)

#question 5

vegetable=["Potato","Onion","Lady finger"]
for index, vegetable in enumerate(vegetable):
    print(index,vegetable)

#question 6

i=1
while i<6:
    print(i)
    i+=1

#question 7

attempt=1
while attempt<=3:
    print("Attempt=",attempt)
    attempt+=1


#question 8

for stop in range(1,6):
    print("stop=",stop)

#question 9

for i in range(1,16):
    if i==5:
        continue
    print(i)

# question 10

for floor in range(1,11):
    print("Floor=",floor)
    if floor==4:
        break

# question 11

for _ in range(8):
    print("Drink water")



# question 12


for i in range(1,11):
    print(f"A{i}")


# question 13    


number=7
for multipler in range(1,11):
    print(number,"x",multipler,"=",number*multipler)

# question 14


total_num=0
for i in range(1,101):
    total_num+=1
    print(total_num)

# question 15


for i in range(1,26,2):
    print(i)
