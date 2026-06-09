
"""
List Comprehension
Log Session a list of fruits: "apple", "banana", "cherry", "kiwi", "mango".
Use list comprehension to create a new list containing fruits with the letter "a".
Convert all fruit names to uppercase using list comprehension.
Replace "banana" with "orange" using list comprehension.
"""
#Create a list of fruits
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

#Fruits containing the letter 'a'
fruits_with_a = [fruit for fruit in fruits if 'a' in fruit]

#Convert all fruit names to uppercase
uppercase_fruits = [fruit.upper() for fruit in fruits]

#Replace "banana" with "orange"
updated_fruits = ["orange" if fruit == "banana" else fruit for fruit in fruits]

#Print results
print("Fruits with 'a':", fruits_with_a)
print("Uppercase Fruits:", uppercase_fruits)
print("Updated Fruits:", updated_fruits)