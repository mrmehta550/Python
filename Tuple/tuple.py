"""Python refers to values that cannot change as immutable, and an immutable list is called a tuple
 Defining Tuple: A tuple looks just like a list except you use parentheses () instead of square 
brackets."""
print("\nTuple looks like this:\n")

dimension = (200, 50)
print(dimension[0])
print(dimension[1])

my_t = (2,)
print(my_t)

"""
((1))LOOPING THROUGH ALL VALUES IN A TUPLE
"""
print("\n(1)Looping through all values in a tuple\n")

X = ("vishal", "ram", "mohan")
for A in X:
    print(A)

X = range(1, 4)
for A in X:
    print(A)

"""((2)) WRITING OVER A TUPLE
     --> Although you can't modify a tuple, you can assign a new value to a variable 
that represents a tuple. So if we wanted to change our dimensions, we could 
redefine the entire tuple:"""

print("(2)Modified dimension:")

marks_std = (19,33)
print("Original marks of student")

for x in marks_std:
    print(x)

marks_std = (99, 55) 
print("Modified dimension:")
for x in marks_std:
    print(x)