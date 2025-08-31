"""5-3. Alien Colors #1: Imagine an alien was just shot down in a game. Create a variable called alien_color and assign it a value of 'green', 'yellow', or 'red'.
 •	Write an if statement to test whether the alien’s color is green. If it is, print a message that the player just earned 5 points.
 •	Write one version of this program that passes the if test and another that fails. (The version that fails will have no output.)

 5-4. Alien Colors #2: Choose a color for an alien as you did in Exercise 5-3, and write an if-else chain.
 •	If the alien's color is green, print a statement that the player just earned 5 points for shooting the alien.
 •	If the alien's color isn't green, print a statement that the player just earned 10 points.
 •	Write one version of this program that runs the if block and another that runs the else block

5-5. Alien Colors #3: Turn your if-else chain from Exercise 5-4 into an if-elif else chain.
 •	If the alien is green, print a message that the player earned 5 points.
 •	If the alien is yellow, print a message that the player earned 10 points.
 •	If the alien is red, print a message that the player earned 15 points.
 •	Write three versions of this program, making sure each message is printed for the appropriate color alien.

5-6. Stages of Life: Write an if-elif-else chain that determines a person's stage of life. Set a value for the variable age, and then:
 •	If the person is less than 2 years old, print a message that the person is a baby.
 •	If the person is at least 2 years old but less than 4, print a message that the person is a toddler.
 •	If the person is at least 4 years old but less than 13, print a message that the person is a kid.
 •	If the person is at least 13 years old but less than 20, print a message that the person is a teenager.
 •	If the person is at least 20 years old but less than 65, print a message that the person is an adult.
 •	If the person is age 65 or older, print a message that the person is an elder.

 5-7. Favorite Fruit: Make a list of your favorite fruits, and then write a series of independent if statements that check for certain fruits in your list.
 •	Make a list of your three favorite fruits and call it favorite_fruits.
 •	Write five if statements. Each should check whether a certain kind of fruit is in your list. If the fruit is in your list, the if block should print a statement, such as You really like bananas!"""

print("((5.3 nd 5.4 SOLUTION ))")

alien_color = "green"

if alien_color == "green":
    print("Play an earned 5 points")
elif alien_color == "yellow":
    print("the player earned 10 points.")
else:
    print("he player just earned 15 points")

print("((5.6 nd 5.7 SOLUTION))" )

"""age = 18
if age >=2:
    print("The person is a baby")
elif age < 2 or age >= 4:
    print("the person is a toddler.")
elif age < 4 or age >= 13:
    print("the person is a kid.")
elif age < 13 or age >= 20:
    print("the person is a teenager.")
elif age < 20 or age >= 65:
    print("the person is an elder.")
else:
    print("the person is an elder.")"""

age = 44
if age <= 2:
    print("The person is a baby.")
elif age <= 4:
    print("The person is a toddler.")
elif age <= 13:
    print("The person is a kid.")
elif age <= 20:
    print("The person is a teenager.")
elif age <= 65:
    print("The person is an adult.")
else:
    print("The person is an elder.")

print("((5.8 SOLUTION))" )

"""fav_fruit = "mango","apple","orange"

if fav_fruit == "mango":
    print("i like it seasonally")
elif fav_fruit == "apple":
    print("all time favorite")
elif fav_fruit == "orange":
    print("orange is also good")
else:
    print("Not in the list")"""

# List of favorite fruits
favorite_fruits = ['mango', 'strawberry', 'blueberry']

# Series of independent if statements checking for specific fruits
if 'banana' in favorite_fruits:
    print("You really like bananas!")

if 'apple' in favorite_fruits:
    print("You really like apples!")

if 'mango' in favorite_fruits:
    print("You really like mangoes!")

if 'strawberry' in favorite_fruits:
    print("You really like strawberries!")

if 'blueberry' in favorite_fruits:
    print("You really like blueberries!")

# Additional output to show the complete list
print("\nYour favorite fruits are:", ', '.join(favorite_fruits))
