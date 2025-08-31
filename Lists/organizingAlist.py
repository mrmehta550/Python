"""
oraganizing a list in python means arranging its element in a specific order
or structure, such as sorting,filtering,grping or recording. 
"""

"""
(1) Sorting a List permanently with the sort() Method

--->Python's sort() method makes it relatively easy to sort a list
suppose we have a list of cars and we want to arrange it alphabetically order
"""
print("\n(1) Sorting a list permanently with the sort mehtod.\n")

cars = ['bmw','audi','jaguar','defender','range rover']
cars.sort()
print(cars)

cars = ['bmw','audi','jaguar','defender','range rover']
cars.sort(reverse=True) # print reverse alphabetical order by passing the argument reverse=True to the sort() method
print(cars)


"""
(2) Sorting a List temporarily with the sorted() Function
"""
print("\n(2) Sorting a list temporarily with the sorted function\n")

company = ['bmw', 'audi', 'toyota', 'subaru']

print("Here is the original list:")
print(company)

print("\nHere is the sorted list:")
print(sorted(company))

print("\nHere is the original list again:")
print(company)

'''Sorting a list alphabetically is a bit more complicated when all the values are not in 
lowercase.'''

'''
(3) Printing a List reverse Order
--> To reverse the original order of a list, you can use the reverse() method
'''
print("\n(3) Printing a List reverse Order\n")

revers_num = [43,343,435,224]
revers_num.reverse()
print(revers_num)

"""
(4) Finding the length of a list
--> You can quickly find the length of a list by using the len() function
"""
print("\n(4) Finding the length of the list\n")

y = ["f",'g','c','k']
length = len(y)
print(length)

cars = ['bmw', 'audi', 'toyota', 'subaru']
length = len(cars)
print(length)