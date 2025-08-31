'''Lists are ideal for storing sets of numbers, and Python provides a 
variety of tools to help you work efficiently with lists of numbers'''

"""
((1)) Using the range() Function
-->Python's range() function makes it easy to generate a series of numbers. 
"""
print("(1)Using the range() Function\n")

for value in range(1,5):
    print(value)

print("This is the second example of range function")
print("Using the range() Function\n")

for digits in range(5):
    print(digits)
print("\n")

"""
((2)) Using range() to Make a list of Numbers

--->  If you want to make a list of numbers, you can convert the results of range()
directly into a list using the list() function. When you wrap list() around a 
call to the range() function, the output will be a list of numbers
"""
print("\nex(1):Using range() to Make a list of Numbers \n")

number = list(range(1,5))
print(number)

print("ex(2):Using range() to Make a list of Numbers \n")
digits = list(range(9))
print(digits)

"""
We can also use the range() function to tell Python to skip numbers in a 
given range. If you pass a third argument to range(), Python uses that value 
as a step size when generating numbers."""

print('\nFor example, here"s how to list the even numbers between 1 and 10:\n')

even_numbers = list(range(2 , 11, 2))    #the range() function starts with the value 2 and then 
                                         #adds 2 to that value. It adds 2 repeatedly until it reaches or passes the end 
                                         #value, 11, and produces this result
print(even_numbers)

even_numbers = list(range(2, 11, 2)) 
print(even_numbers)

#(3) performing Square operation in list function

print("\n(3) printing the square number\n")

squares = [] # start with an empty list called squares
for value in range(1 ,11):
    square = value ** 2 #rrent value is raised to the second power and assigned to the variable square
    squares.append(square) # each new value of square is appended to the list squares.
print(f"this is method 1 for printing {squares}")

squares = []
for value in range(1,11):
    squares.append(value**2)

print(f"this is method 2 for printing {squares}")


#((4)) Simple Statistics with a list of Numbers
#-> you can easily find the minimum, maximum, and sum of a list of numbers

print("\n(4) Simple Statistics with a list of Numbers\n")

digits = [1,2,3,4,5,6,7,8,9]

digits = [int(d) for d in digits]  # Convert all elements to integers

print(f"this is method of finding minimum number {min(digits)}")
print(f"this is method of finding maximum number {max(digits)}")
print(f"this is method of finding sum of digits {sum(digits)}") 

"""
((5)) List Comprehensions
--->A list comprehension combines the for loop and the creation of new elements into one line, and automatically 
appends each new element."""

print("\n(5) List Comprehensions\n")  

cube = [value**3 for value in range(1, 11)]
print(f"this is method of list comprehensions for printing cube {cube}")