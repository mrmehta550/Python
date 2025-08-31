"""
USING BREAK TO EXIT A LOOP:

In Python, the 'break' statement is used to exit a loop prematurely. When a 'break' statement is encountered inside a loop, the loop is terminated immediately, and control is transferred to the next statement following the loop.

How It Works:

1. Loop Initialization: A loop is initialized (e.g., a 'while' or 'for' loop).
2. Condition Check: The loop continues to execute as long as its condition is true.
3. Break Condition: Inside the loop, a specific condition is checked. If this condition is met, the 'break' statement is executed.
4. Loop Termination: The 'break' statement causes the loop to terminate immediately, and the program continues with the next statement after the loop.

Example:

In the following example, we use a 'while' loop to repeatedly ask the user for input until they enter 'quit'. If the user enters 'quit', the 'break' statement is executed, and the loop is exited.

"""

print("\nExample: 1\n")

prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program."

while True:
    message = input(prompt)

    if message == 'quit':
        break
    else:
        print(message)

print("\nExample: 2\n")

"""consider a program that asks the user about places they’ve 
visited. We can stop the while loop in this program by calling break as soon 
as the user enters the 'quit' value"""

prompt = "\nTell me about a place you've visited:"
prompt += "\nEnter 'quit' to end the program."

while True:# it will run forever unless it reaches a break statement.
    location = input(prompt)

    if location == 'quit':
        break
    else:
        print("You've visited " + location + ".")