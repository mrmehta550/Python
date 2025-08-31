"""
7-4. Pizza Toppings: Write a loop that prompts the user to enter a series of 
    pizza toppings until they enter a 'quit' value. As they enter each topping, 
    print a message saying you'll add that topping to their pizza."""

print("\nSolution 7-4\n")

"""prompts = "Enter a series of pizza topping that you wants"
prompts += "\nThen enter the 'quit' value to exit:\n"

active = True

while active:
    meassage = input(prompts)
    if meassage == 'quit':
        active = False
    else:
        print(prompts)"""

while True:
    pizza = input("What type of pizza topping you like:")
    if pizza == "quit":
        break
    print("I will add the {} topping to your pizza".format(pizza))


""" 7-5. Movie Tickets: A movie theater charges different ticket prices depending on 
    a person's age. If a person is under the age of 3, the ticket is free; if they are 
    between 3 and 12, the ticket is $10; and if they are over age 12, the ticket is 
    $15. Write a loop in which you ask users their age, and then tell them the cost 
    of their movie ticket."""

print("\nSolution 7-5\n")

"""age = input("What's your age:")
age = int(age)

while True:
 if == 'quit':
 break
 elif age < 3:
    print("The ticket is free")
 elif age >= 3 or age <= 12:
   print("The ticket is $10")
 else:
    print("The ticket is $15")"""

while True:
    age = input("How old are you?")

    if age == "quit":
       break
    age = int(age)
    if age < 3:
       print("The ticket is free")
    elif age >= 3 or age <= 12:
       print("The ticket is $10")
    else:
       print("The ticket is $15")

"""7-6. Three Exits: Write different versions of either Exercise 7-4 or Exercise 7-5 
    that do each of the following at least once:
 •	Use a conditional test in the while statement to stop the loop.
 •	Use an active variable to control how long the loop runs.
 •	Use a break statement to exit the loop when the user enters a 'quit' value."""

print("\nSolution 7-6\n")



""" 7-7. Infinity: Write a loop that never ends, and run it. (To end the loop, press 
      ctrl-C or close the window displaying the output.)
"""

print("\nSolution 7-7\n")

infinite_loop = 0
infinite_loop += 1

while infinite_loop < 5:
   #infinite_loop += 1
   print(infinite_loop)

