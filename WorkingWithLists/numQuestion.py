'''
4-3. Counting to Twenty: Use a for loop to print the numbers from 1 to 20, 
inclusive.
4-4. One Million: Make a list of the numbers from one to one million, and then 
use a for loop to print the numbers. (If the output is taking too long, stop it by 
pressing ctrl-C or by closing the output window.)
4-5. Summing a Million: Make a list of the numbers from one to one million, 
and then use min() and max() to make sure your list actually starts at one and 
ends at one million. Also, use the sum() function to see how quickly Python can 
add a million numbers.
4-6. Odd Numbers: Use the third argument of the range() function to make a 
list of the odd numbers from 1 to 20. Use a for loop to print each number.
4-7. Threes: Make a list of the multiples of 3 from 3 to 30. Use a for loop to 
print the numbers in your list.
4-8. Cubes: A number raised to the third power is called a cube. For example, 
the cube of 2 is written as 2**3 in Python. Make a list of the first 10 cubes (that 
is, the cube of each integer from 1 through 10), and use a for loop to print out 
the value of each cube.
4-9. Cube Comprehension: Use a list comprehension to generate a list of the 
first 10 cube'''

print("SOLUTION OF 4.3")
for x in range(1, 21):
    print(x)

print("SOLUTION OF 4.5")
summing_number = list(range(1, 1_00))
min_value = min(summing_number)
print(f"the min value in the list is:{min_value}")
max_value = max(summing_number)
print(f"The maax value is:{max_value}")
sum = sum(summing_number)
print(f"The sum of list is:{summing_number}")

print("SOLUTION OF 4.6")
odd_number = list(range(1, 21, 2)) # 1 start, 21 stop, 2 step
print(odd_number)

print("SOLUTION OF 4.7")

threes = list(range(3, 31, 3))
print(f"this is the multiple of 3 in the list{threes}")

print("SOLUTION OF 4.8")
cubes = []
for num in range(1,11):
   #cube = num**3
   cubes.append(num**3)
print(cubes)

print("SOLUTION OF 4.9")
cube_compr = [value**3 for value in range(1, 11)]
print(f"using list compresion method {cube_compr}")
