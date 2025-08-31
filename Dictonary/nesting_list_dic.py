"""
Nesting: sometimes you want to store multiple dict..  in a list,or a list of items as a value in a dictionary
this is a nesting"""

"""
1)) A LIST OF DICTIONARIES
--> """

print("\n1)) A LIST OF DICTIONARIES\n")

#We create three dict.., each representing a different alien. we store each of these dict in a list called aliens.

alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}
alien_2 = {'color': 'red', 'points': 15}

aliens = [alien_0, alien_1, alien_2]

for alien in aliens:
    print(alien)

"""In the following example we use range() to create a fleet of 30 aliens:"""
print("\n")
#Make an empty list for storing aliens.
aliens = []

#Make 30 green alien
for alien_number in range(30):
    new_alien = {'color': 'green', 'points':5,'speen':'slow'}
    aliens.append(new_alien)

                    
#show the first 5 aliens.
for alien in aliens[:5]:
    print(alien)
print("...")

 # Show how many aliens have been created.
print(f"Total number of aliens: {len(aliens)}")

#For example, to change the first three aliens to yellow, mediumspeed aliens worth 10 points each, we could do this:

for alien in aliens[0:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10

    elif alien['color'] == 'yellow':
        alien['color'] = 'red'
        alien['speed'] = 'fast'
        alien['points'] = 15

#Show the first 5 aliens.
for alien in aliens[:5]:
    print(alien)
print("...")