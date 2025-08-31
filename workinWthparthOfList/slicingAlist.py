#((1)) Slicing a List

print("\nExample of Slicing a List\n")

player = ["anurag","abhinash","aditya","vishal", 'eli']
print(player[0:3])#prints a slice of this list, which includes just the first three players
print(player[1:4])
print(player[:3])
print(player[2:])
print(player[:-3])
print(player[-2:])

"""((2)) LOOPING THROUGH A SLICE
    -->  You can use a slice in a for loop if you want to loop through a subset of the elements in a list. '"""

print("\nLooping through slicing\n")

list_student = ["Mohan","Rohsn","Visha","Bably","Golki"]
print("Here are the list of student participate in comptition ")

for x in list_student[:4]:
    #print("Example of LOOPING THROUGH A SLICE ")
    print(x.lower())

'''
((3)) COPYING A LIST
  --> For example, imagine we have a list of our favorite foods and want to 
make a separate list of foods that a friend likes. This friend likes everything 
in our list so far, so we can create their list by copying ours.'''

print('\n(3) Copying righting\n')

My_food = ["rice","golgape","chicken","omellette","Chapati"]
frd_fav = My_food[:]

print(My_food)
print(frd_fav)

y_food = ["rice","golgape","chicken","omellette","Chapati"]
frdd_fav = y_food[:]

for x in y_food[:]:
    #print("Example of LOOPING THROUGH A SLICE ")
    print(x.lower())
    print(frdd_fav)