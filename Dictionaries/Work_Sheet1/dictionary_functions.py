
"""
Dictionaries let you store and organize data using key-value pairs. They are fundamental for mapping, counting, and fast lookups.
Log Session a dictionary to store the roll numbers (as keys) and names (as values) for 3 students.
Sample Output: {101: 'Ravi', 102: 'Priya', 103: 'Amit'}
Suppose you write a dictionary with the same key twice. What value is stored?
Sample Input: d = {'x': 1, 'y': 2, 'x': 5}
Sample Output: {'x': 5, 'y': 2}
How can you check if the key 'fruit' exists in a dictionary called d?
Sample Input: d = {'fruit': 'apple', 'veg': 'carrot'}
Sample Output: True (when checked for 'fruit')
Count the frequency of each letter in the string "apple", store results in a dictionary, and print it.
Sample Input: "apple"
Sample Output: {'a': 1, 'p': 2, 'l': 1, 'e': 1}
"""
# Dictionary Programs Using Functions

# 1. Store roll numbers and names
def student_details():
    students = {
        101: "Guru",
        102: "virat",
        103: "rohith"
    }
    print("Student Dictionary:")
    print(students)
#2. Duplicate key example
def duplicate_key():
    d = {'x': 1, 'y': 2, 'x': 5}
    print("\nDictionary with Duplicate Key:")
    print(d)
#3. Check if key exists
def check_key():
    d = {'fruit': 'apple', 'veg': 'carrot'}
    print("\nChecking Key 'fruit':")
    print('fruit' in d)
#4. Count frequency of letters
def letter_frequency():
    word = "apple"
    freq = {}

    for ch in word:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    print("\nLetter Frequency:")
    print(freq)

#Function Calls
student_details()
duplicate_key()
check_key()
letter_frequency()