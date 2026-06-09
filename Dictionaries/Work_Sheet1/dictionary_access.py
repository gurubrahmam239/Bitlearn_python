
"""
2. Access Dictionaries
Knowing how to access values by key lets you use and process dictionary data effectively.
Given marks = {'math': 75, 'science': 80}, access and print the marks for 'science'.
What happens if you try to access a key that doesn’t exist in a dictionary? Try to print the value for key 'english' in marks = {'math': 75}.
Expected Output: A KeyError.
How can you safely access a value for key 'history' in a dictionary scores without causing an error?
Sample Input: scores = {'math': 80, 'science': 90}
Expected Output: If not present, print a custom message like 'Not found'.
Print all subjects and marks from this dictionary: student = {'math': 90, 'english': 88, 'science': 92}.
Sample Output:
math 90
english 88
science 92
"""
#Dictionary Access Programs Using Functions
#1. Access value using key
def access_science_marks():
    marks = {'math': 75, 'science': 80}
    print("Science Marks:", marks['science'])

#2. Access a key that does not exist
def key_error_demo():
    marks = {'math': 75}
    try:
        print(marks['english'])
    except KeyError:
        print("KeyError: 'english' not found")
#3. Safely access a key using get()
def safe_access():
    scores = {'math': 80, 'science': 90}

    print("History Marks:", scores.get('history', 'Not found'))

#4. Print all subjects and marks
def print_all_marks():
    student = {
        'math': 90,
        'english': 88,
        'science': 92
    }
    print("\nSubjects and Marks:")
    for subject, mark in student.items():
                print(subject, mark)
#Function Calls
access_science_marks()
key_error_demo()
safe_access()
print_all_marks()