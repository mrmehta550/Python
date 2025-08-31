"""The input() function pauses your program and waits for the user to enter 
some text. Once Python receives the user's input, it assigns that input to a 
variable to make it convenient for you to work with."""

message = input("\nTell me something, and I will repeat it back to you:")
print(message)

"""when Python runs the first line, the user sees the prompt Tell me something, 
and I will repeat it back to you: . The program waits while the user enters 
their response and continues after the user presses enTer. The response is 
assigned to the variable message, then print(message) displays the input back to 
the user."""

"""WRITING CLEAR PROMPTS"""

print("\nWRITING CLEAR PROMPTS\n")

name = input("Please enter the name:")
print(f"\nHello,{name}")

#sometime you want to write a prompt that's longer than one line
#-then you can do, You can assign the prompt as a variable and pass that variable into input funtion.

prompt = "If you give me money, i will give you toffie."
prompt += "\What types of flavour you want?"

name = input(prompt)

"""USING int() TO ACCEPT NUMERICAL INPUT

--> It is same as previous concept"""

print("\nUSING int() TO ACCEPT NUMERICAL INPUT\n")

age = input("How old are you? ")
print(f"\nYou are {age} years old.")
"""age >= 18 #Through an error bcz python can't compare string and int."""

age = input("How old are you? ")
age = int(age)  # Convert the input to an integer  
age >= 18

print("\nAnother example\n")

height = input("How tall are you, in inches?")
height = int(height)  # Convert the input to an integer

if height >= 48:
    print("\nYou are tall you are enough to ride!")
else:
    print("\nYou'll be able to ride when you are a little older.")

"""3)The Modulo Operator"""

print("\n3)The Modulo Operator\n")

num = input("Enter the number, then i will tell you the number is even or odd")
num = int(num)  # Convert the input to an integer

if num % 2 == 0:
    print(f"\n{num} is even number.")
else:
    print(f"\n{num} is odd number.")    


