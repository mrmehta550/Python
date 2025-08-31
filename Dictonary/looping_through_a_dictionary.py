#Looping Through a Dictionary

"""
1)  Looping Through All Key-Value Pairs
"""

user_0 = {
    "username" :"vishal550",
    "firstname" : "Vishal",
    "lastname": "Kumar",
    }
for key, value in user_0.items():
    print(f"\nkey: {key}")
    print(f"Value:{value}")


"""2)  Looping Through All Keys in a Dictionary
---->  The keys() method is useful when you don't need to work with all of the 
values in a dictionary.
"""
print("\n Looping through all keys in a dictionary: \n")

fav_langs = {
    "vishal": "Python",
    "sarah": "JavaScript",
    "jain": "Java",
}

for name in fav_langs.keys():
    print(f"{name.title()}")

friends = ["vishal", "jain"]  #we make a list of frd we want to print a msg to.Inside the loop,we print each person name
for name in fav_langs.keys():
    print(name.title())

    if name in friends:
        language = fav_langs[name].title()
        print(f"\t{name.title()}, I see you love {language}!")

if 'eric' not in fav_langs.keys():
    print("Eric, please take our poll!")

"""
3)  Looping Through a Dictionary's Keys in a Particular Order
--->One way to do this is to sort the keys as they're returned in the for loop. 
You can use the sorted() function to get a copy of the keys in order:"""

print("\nLooping through a dictionary's key in a particualar order: \n")

stud_marks = {
    "Vishal": 60,
    "Anurag": 45,
    "rohan" : 50,
    "adit" : 48,
    "uditi" : 55,
}

for name, marks in sorted(stud_marks.items()):
    print(f"The total marks of {name.title()} is {marks}.")

for name in sorted(stud_marks.keys()):
    print(f"Print only name by using keys {name.title()}.")

for marks in sorted(stud_marks.values()):
    print(f"Print only the marks by using values not keys  {marks}.")