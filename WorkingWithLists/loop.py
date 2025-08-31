"""
>>>>Looping Throuh an Entire List 

--->When you want to do the same action with every item in a list, you can 
use Python's for loop
"""
students = ['rohan','vishal','sahil']
for student in students: #we define for loop.this line tells python to pull a name from the list student and associte it with the variable students.
    print(student)


alpha = ['x','y','z']
for alphas in alpha:
    print(alphas)


cities= ['Mumbai','delhi','west bengal']
for city in cities:
    print(f"{city.title()} is the beautyful city!!\n")
    print(f"I wants to visit once in {city.title()}\n")

print("This is my dream place ")
    