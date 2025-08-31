""" Consider a game featuring aliens that can have different colors and point 
values. This simple dictionary stores information about a particular alien:
"""
alien_0 = {"color": "green", "points": 5}
print(alien_0["color"])
print(alien_0["points"])

"""
A dictioonary in python is a collection of key-value: pairs. A key's value can be a number,a string, a list, or even another dictionary. 
In the python the dictonary wrapped with braces{} """

"""
!)_ADDING NEW KEY-VALUE PAIRS
"""
print('\n 1:ADDING NEW KEY-VALUE PAIRS \n')

alien_1 = {"color": "red", "points":6}
print(alien_1)
alien_1["x_position"] = 0 
alien_1["y_position"] = 25
print(alien_1)

"""
(2) STARTING WITH AN EMPTY DICTIONARY
-->Typically we use this for writing large amount of data
"""
print('\n 2) STARTING WITH AN EMPTY DICTIONARY \n')

alien_0 = {}
alien_0["color"] = "Black"
alien_0["points"] = 6

print(alien_0)

"""(3) MODIFYING VALUES IN A DICTIONARY

 ----> give the name of the dictionary with the key in square brackets and then the new value you want associated with that key
       For example, consider an alien that changes from green to yellow 
       as a game progresses:"""

print("\n(3) MODIFYING VALUES IN A DICTIONARY\n")

alien_2 ={"color": "green"}
print(f"The alien is {alien_2['color']}.")

alien_2['color'] = 'yellow'
print(f"The alien is now {alien_2["color"]}")

alien_2 ={"x_position": 0, "y_position": 25,"speed":"medium"}
print(f"The original position is {alien_2['x_position']}")

 # Move the alien to the right.
 # Determine how far to move the alien based on its current speed.

if alien_2["speed"] == 'slow':
    x_increment = 1
elif alien_2["speed"] == "medium":
    x_increment = 2
else:
    x_increment = 3 #This must be a fast alien

# The new position is the old position plus the increment
alien_2['x_position'] = alien_2['x_position'] + x_increment

print(f"The new position: {alien_2["x_position"]}")

"""
(3) REMOVING KEY-VALUE PAIRS
 --> BY using del key value"""

print("\n(3) REMOVING KEY-VALUE PAIRS\n")

alien_3 = {"color":"blue", "points":5}
print(f"The original statement:{alien_3}")

del alien_3["color"]
print(f"After deletation{alien_3}")

"""
(4) A DICTIONARY OF SIMILAR OBJECTS
--> You can also use a dictionary to store one kind of information about many objects.
    For example, say you want to poll a 
    number of people and ask them what their favorite programming language 
    is. A dictionary is useful for storing the results of a simple poll, like this:
    """
print("\n4: A DICTIONARY OF SIMILAR OBJECTS\n")

favorite_language = {
    'vishal': 'python',
    'sarah' : 'c',
    'princies' : 'ruby',
    'phil' : 'python',
}

language = favorite_language['vishal'].title()
print(f"The favorite language of Vishal is {favorite_language}")

"""
(5) USING GET TO ACCESS VALUES
"""
print("\nUSING GET TO ACCESS VALUES\n")
alien_0 = {'color': 'green', 'speed': 'slow'}
point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)