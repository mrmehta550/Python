"""
(1) SIPLE If STATEMENTS
-->if statement has one test and one action:

Syntax: if conditional_test:
             do something
"""
print("(1) this is the If statement")
age = 19
if age >= 18:
 print("You are old enough to vote!")
 print("Have you registered to vote yet?")

"""
(2) if-else Statements
--> In this statement if condition is TRUE then it print 1st statement then print else statement """

print("(2) This is If-else statement")
age = 17
if age >= 18:
    print("/nYou are old enough to vote!")
    print("Have you registered to vote yet?")
else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")

"""
(3) The if-elif-else Chain
--> you'll need to test more than two possible situations, and to evaluate 
these you can use Python's if-elif-else syntax"""
print("(3) The if-elif-else Chain")
age = 12

if age < 4:
   print("Your entery cost is $0.")
elif age < 18:
   print("your entery cost is $25.")
else:
   print("your admission cost is $40.")

print("Method 2")
age = 12
if age < 4:
 price = 0
elif age < 18:
 price = 25
else:
 price = 40
print(f"Your admission cost is ${price}.")

#(4) The if-elif-elif-else Chain
#--> More than 3 condition then we use this.
"""marks = 30
if marks < 25:
  grade = 'F'
elif marks >= 25 or marks <= 30:
  grade = 'D'
elif marks == 30:
  grade = "pass
else marks > 30:
  grade = "A" 
print(f"The grade of student is {grade}")"""
  
print("(4) The if-elif-elif-else Chain")
age = 12
if age < 4:
 price = 0
elif age < 18:
 price = 25
elif age < 65:
 price = 40
else:
 price = 20
print(f"Your admission cost is ${price}.")

"""
(5) OMITTING THE else BLOCK
   Python does not require an else block at the end of an if-elif chain. Sometimes an else block is useful; sometimes it is clearer to use an additional 
elif statement that catches the specific condition of interest """

"""(6) TESTING MULTIPLE CONDITIONS"""

requested_toppings = ['mushrooms', 'extra cheese']
if 'mushrooms' in requested_toppings:
 print("Adding mushrooms.")
if 'pepperoni' in requested_toppings:
 print("Adding pepperoni.")
if 'extra cheese' in requested_toppings:
 print("Adding extra cheese.")
 
print("\nFinished making your pizza!")