""" A for loop is effective for looping through a list, but you shouldn’t modify 
a list inside a for loop because Python will have trouble keeping track of the 
items in the list. To modify a list as you work through it, use a while loop. 
Using while loops with lists and dictionaries allows you to collect, store, and 
organize lots of input to examine and report on later. """

"""MOVING ITEMS FROM ONE LIST TO ANOTHER

-->Consider a list of newly registered but unverified users of a website. After 
we verify these users, how can we move them to a separate list of confirmed 
users? One way would be to use a while loop to pull users from the list of 
unconfirmed users as we verify them and then add them to a separate list of 
confirmed users. Here's what that code might look like:"""

print("\nMOVING ITEMS FROM ONE LIST TO ANOTHER\n")

#Start with user that need to be verified,
# and an empty list to hold confirmed users.

unconfirmed_users = ['vishal','rohal','sohan']
confirmed_users = []

#Verify each user until there are no more unconfirmed users.
# Move each verified user into the list of confirmed users.

while unconfirmed_users:
    current_user = unconfirmed_users.pop()

    print(f"Verifying user: {current_user.title()}")
    confirmed_users.append(current_user)

#Display all confirmed users.
print("\nThe following users have been confirmed:")
for confirmed_user in confirmed_users:
    print(confirmed_user.title())

"""print("\nExample 2\n")

#List of student that are not verified of the couser

unverified_studs = ['vishal','abhinav','gagan','babal']
verified_studs = []

while unverified_studs:
    current_user = unverified_studs.pop()

    print(f"Verifying user:{current_user.title()}")
    verified_studs.append(current_user)

    print("\nThe following list have been confirmed")
    for verified_stud in verified_studs:
        print(verified_stud.title())"""