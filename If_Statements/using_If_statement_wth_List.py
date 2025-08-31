"""USING if STATEMENTS WITH LISTS

 -->You can manage changing conditions efficiently, such as the availability of certain items in a restaurant throughout a 
    You can also begin to prove that your code works as you expect it to in 
    all possible situations"""

"""((1)) Checking for Special items

   ---->Let's continue with the pizzeria example. The pizzeria displays a message 
whenever a topping is added to your pizza, as it’s being made. The code for 
this action can be written very efficiently by making a list of toppings the 
customer has requested and using a loop to announce each topping as it’s 
added to the pizza"""

print("\n order item are:-")
ordered_items = ["pizza","cold drink","water bottel"]
for ordered_item in ordered_items:  
   print(f"Adding {ordered_item}")
#print("\n order item are:-")

""" But what if the pizzeria runs out of green peppers? An if statement 
inside the for loop can handle this situation appropriately:"""
print("example: 2 \n")
ordered_items = ["pizza","cold drink","water bottel","green peppers"]
for ordered_item in ordered_items:
   if ordered_item == "green peppers":
      print("Sorry, we are out of green pepper right now")
   else:
      print(f"Adding{ordered_item}")
#print("\n order item are:-\n")

"""((2)) CHECKING THAT A LIST IS NOT EMPTY
         As an example, let’s check whether the list of requested toppings is 
empty before building the pizza. If the list is empty, we’ll prompt the user 
and make sure they want a plain pizza. If the list is not empty, we’ll build 
the pizza just as we did in the previous examples:"""
print("CHECKING THAT A LIST IS NOT EMPTY\n")

requested_toppings = []
if requested_toppings:
   for requested_topping in requested_toppings: #. When the name of a list is used in an if statement, Python returns True if the list
                                                  #contains at least one item; an empty list evaluates to False. If requested_toppings psses the conditional test, 
      print(f"Adding {requested_topping}")
   print("\nFinished making your pizza!")
else:
   print("Are you sure you want a plane pizza\n")

"""((3)) USING MULTIPLE LISTS
   ----> example defines two lists. The first is a list of available top
pings at the pizzeria, and the second is the list of toppings that the user has 
requested. This time, each item in requested_toppings is checked against the 
list of available toppings before it's added to the pizza:"""

print("USING MULTIPLE LISTS\n")

available_item = ["panner piyaja","sahi panner","chicken","rosted chicken"]

ordered_items = ["chicken","rosted chicken","chicken lolipop"]
for ordered_item in ordered_items:
   if ordered_item in available_item:
      print(f" you can order only {ordered_item}.")
   else:
      print(f"Sorry, we don't have {ordered_item}")

print("\nFinished making your order")

"""available_toppings = ['mushrooms', 'olives', 'green peppers',
                      'pepperoni', 'pineapple', 'extra cheese']
requested_toppings = ['mushrooms', 'french fries', 'extra cheese']
for requested_topping in requested_toppings:
     if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
     else:
        print(f"Sorry, we don't have {requested_topping}.")
print("\nFinished making your pizza!")"""