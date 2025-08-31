"""
FLAG IN WHILE LOOP:

A flag in a Python while loop is a boolean variable (usually True or False) used to control the flow of the loop.
It acts as a signal to determine when the loop should continue or terminate. Flags are particularly useful when the loop's 
exit condition depends on dynamic events or multiple conditions.

How It Works:

Initialization: The flag is initialized before the loop starts.

Condition Check: The loop runs as long as the flag satisfies the condition (e.g., while flag:).

Update: The flag is updated inside the loop based on certain conditions, which can stop the loop when needed.
"""

prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program."

active = True # Flag variable to control the loop
while active:
    message = input(prompt)

    if message == 'quit':
        active = False # Set the flag to False to exit the loop
    else:
        print(message)