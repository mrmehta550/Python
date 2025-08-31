

#store information about the pizza being ordered.
pizza = {
    'crust' : 'thick',
    'toppings': ["mushroom",'extra cheese']
}

#Summarize the order
print(f"You ordered a {pizza['crust']}-crust pizza"
     " with the following order:")

for topping in pizza['toppings']:
    print("\t" + topping)

# store information some person's like more than 1 programming languages
print("\nPrinting person like more than 1 langauges\n")

favorite_languages = {
    "visha" :["python","c++"],
    "ruby" : ["C"],
    "khushi" : ["tailwind css","php","ruby"],
    "sohan" : ["html"],
}

for name,languages in favorite_languages.items():
    print(F"\n{name.title()}'s favorite language are:")
    for language in languages:#to run through each person’s list of favorite languages. 
        print(f"\t{language.title()}")