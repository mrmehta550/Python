# Simple while loop 

current_number = 1
while current_number <= 5:
    print(current_number)
    current_number += 1

"""
1) Letting the Choose When to Quit

--> The user wants by putting most of the program inside a while loop.We'll define a quit value and then  
    keep the program running as long as the user has not entered the quit value.
"""
print("\n 1) Letting the Choose When to Quit\n")

prompt = "Tell me something i will repeat it back to you:"
prompt += "\nEnter 'Quit' to end the program. "

message = " " 
while message != 'quit':
    message = input(prompt)
    print(message)