"""
Using the continue statement in a loop



"""
print("\nUsing the continue statement in a loop\n")

current_number = 0

while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue
    print(current_number)