'''you can access any element in a list by 
   telling Python the position, or index, of the item desired.
'''   
print(">>> \nAccessing Elements in a List\n")

Cities = ['Muzaffarpur','Darbhanga','Sitamari']
print(Cities[0]) 
print(Cities[1].upper())
print(Cities[2])
print(Cities[1])

# if you print the single item of list then it show without bracket
print("\nPrint the last element of the list:\n")

"""Python has a special syntax for accessing the last element in a list.
 By asking for the item at index -1,
 Python always returns the last item in the list:"""

Cities = ['Muzaffarpur','Darbhanga','Sitamari']
print(Cities[-1]) 
print(Cities[-2]) 


"""
>>> Using Individual Values from a List

--> We can use individual values from a list just as you would any other variable.
    For example, you can use f-strings to create a message based on a 
    value from a list.
"""
print("\nUsing Individual Values from a List\n")

bicycles = ['trek', 'cannondale', 'redline', 'specialized']
message = f"My first bicycle was a {bicycles[0].title()}." #we build a sentence using the value at bicycles[0] and assign it to the variable message.
print(message)

"""
>>> Changing,Adding, and Removing Element

-->You'll build a list and then add and remove elements from it as your program runs its course."""

"""
(1) Modifying Elements in a list

--> The syntax of modifiying element is similar as the syntax of accessing element
     To change an element, use the name of the list followed by the index of the element you want to change
"""
print("\n(1) Modifying Elements in a list\n")


motercycles = ['Honda','Hero','Yamaha']
print(motercycles)

motercycles[0] = 'Pulser'
print(motercycles)

"""
(2) Adding Elements to a List
-->If you want to add a new element to a list for many reasons.
   Python provides several ways to add new data to existing lists.

==>Appending Elements to the End of a List.When you append an item to a list, the new element is added to the end 
of the list. Using the same list we had in the previous example, we'll add the 
new element 'ducati' to the end of the list:

"""
print("(2)Adding Elements to a List\n")

motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

motorcycles.append('ducati')
print(motorcycles)

motorcycles = [] 
motorcycles.append('honda') 
motorcycles.append('yamaha') 
motorcycles.append('suzuki') 


'''(3) Inseerting element into a list
   --> by using Insert()'''

print("\n(3) Inseerting element into a list\n")

name = ['Vishal','Mohan',"Shayam"]
print(name)

name.insert(0,'Rohan')
print(f"The inserted element in list is{name} at position first at index")

"""
(4) Removing Elements from a list
--> If want to remove an item or a set of items from a list
    by using del statement.
"""
print("\n(4) Removing Elements from a list\n")

Cities = ['Ara','patna','muzaffarpur','sitamari']
print(Cities)

del Cities[1]
print(f"The deleted element in list is{Cities} from position 2 at index 1")

"""
(5) Removig an Item using the pop() method
-->Sometimes you'll want to use the value of an item after you remove it from a list.
"""
print("\n(5) Removig an Item using the pop() method\n")

States = ['Bihar','punjab','mumbai']
print(States)

popped_States = States.pop()#we pop a value from the list and store that value in the variable popped_states
print(States) # we print the list to show that a value has been removed from the list. 

print(popped_States) #We print the popped value to prove that we still have access to the value that was removed.
last_State = States.pop()
print(f"The last state in the list is { last_State.title()}") #pop from the last

"""
(6) Popping Items from any position in a List

--> We use indexig method like variable.pop(index)
"""
print("\n(6) Popping Items from any position in a List\n")

stu_name = ['vishal','rohan','sohan']
first_stud = stu_name.pop(0)
print(f"the first name of the student is {first_stud.title()}")

"""
--->When we use del and pop() method

when you want to delete an item from a list 
and not use that item in any way, use the del statement; if you want to use an 
item as you remove it, use the pop() method
"""


"""
(7) Removing an Item by value

--> If you want to remove a element from a list but you don't know the position.
you known only value that you want to remove
  Syntax:Variable name.remove('value')
"""
print("\n(7) Removing an Item by value\n")

x = ['A','B','C','A']
x.remove('A') #the remove method delete only the first occurrence of the value.
print(x)

motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati'] 
print(motorcycles)

too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)

print(f"\nA {too_expensive.title()} is too expensive for me.")


