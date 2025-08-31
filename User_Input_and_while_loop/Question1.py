""" 7-1. Rental Car: Write a program that asks the user what kind of rental car they 
would like. Print a message about that car, such as “Let me see if I can find you 
a Subaru.”

 7-2. Restaurant Seating: Write a program that asks the user how many people 
are in their dinner group. If the answer is more than eight, print a message say
ing they'll have to wait for a table. Otherwise, report that their table is ready.

 7-3. Multiples of Ten: Ask the user for a number, and then report whether the 
number is a multiple of 10 or not."""


print("\nSolution 7.1\n")

Rental_car = input("What kind of rental car you want!!\n")
Rental_car = "Let me see if I can find you a Subaru."
print(Rental_car)

print("\nSolution 7.2\n")

Restaurant_seating = input(" Well come!!\n Plzz, inform us how many people are in their dinner group.")
Restaurant_seating = int(Restaurant_seating)

if Restaurant_seating < 9: #Convert String into integer
    print("Report that their table is ready.")
else:
    print("They'll have to wait for a table.")


print("\n Solution 7.3\n")

multiples_of_ten = input("Plz, Enter the number then i will say the number is divisible by 10 or Not!!!")
multiples_of_ten = int(multiples_of_ten)

if multiples_of_ten % 10 == 0:
    print("The number is divisible by ten. Thank you ")
else:
    print("The number is not divisiable by ten. Thank you!!")