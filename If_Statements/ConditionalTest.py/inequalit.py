"""When you want to determine whether two values are not equal, you can 
combine an exclamation point and an equal sign (!=)."""

requesting_topping = 'mushrooms'
if requesting_topping != "achovies":
    print("Hold the achovies")


#((2)) NUMERICAL COMPARISONS
print("NUMERICAL COMPARISONS ")

answer = 17
if answer != 42:
    print( "That is not the correct answer. please try again!")

age = 19
if age < 21:
    print("you are not eligible to fill the form")

if age <= 19:
    print("you are  eligible to fill the formm")
if age > 2:
    print("You are eligible")

if age >= 21:
    print("You are also eligible")


#((3)) CHECKING MULIPLE CONDITION
"""sometimes you might need two conditions to be True to take an action. Other 
times you might be satisfied with just one condition being True. The keywords 
and and or can help you in these situations."""

print("CHECKING MULIPLE CONDITION")

print('(1) AND operation')
# Both the condition must be true if any one false then it return false
age_0 = 22
age_1 = 18
if age_0 >= 21 and age_1 >= 21:
    print("You are eligible")
else:
    print("you are not eligible")


print("(2) OR operation")
# If any one condition is true the condtion will be true 
age_0 = 22
age_1 = 18
if age_0 >= 21 or age_1 >= 21:
    print("You are eligible")
else:
    print("you are not eligible")

#((3)) CHECKING WHETHER A VALUE IS IN A LIST
#---> Sometimes it’s important to check whether a list contains a certain value before tracking action.By using key-word "in".

print("(3) CHECKING WHETHER A VALUE IS IN A LIST")
requested_toppings = ['mushrooms','onions','pine']
if 'mushrooms' in requested_toppings:
    print("True")
else:
    print("false")

#((4)) CHECKING WHETHER A VALUE IS NOT IN A 

print("(4) CHECKING WHETHER A VALUE IS IN A LIST")

banned_users = ["aman","vishl","jamber"]
user = "anurag"
if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")


#((5)) BOOLEAN EXPRESSIONS
#-->A Boolean expression is just another name for a conditional test. A Boolean value is either True or False