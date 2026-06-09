
"""
Looping Through Lists
Log Session a list of numbers from 1 to 5.
Use a for loop to print each number.
Use a while loop to print each number.
Use list comprehension to create a new list with each number squared.
"""
#Create a list of numbers
numbers = [1, 2, 3, 4, 5]

#Using a for loop
print("For Loop:")
for num in numbers:
    print(num)

#Using a while loop
print("While Loop:")
i = 0
while i < len(numbers):
    print(numbers[i])
    i += 1

#Using list comprehension
squared = [num**2 for num in numbers]

print("Squared List:", squared)