
"""
8. Nested Dictionaries
Nested dictionaries help organize complex data, like student records or configurations.
Represent student info with name, age, and a marks dictionary (math, english) using nested dictionaries for two students.
Access and print the english marks of 'Rahul' in:

        students = {

          'Rahul': {'age': 16, 'marks': {'math': 90, 'english': 88}},

          'Simran': {'age': 15, 'marks': {'math': 95, 'english': 92}}

        }
        
Expected Output: 88
"""
# Nested Dictionaries Using Functions
#1. Store information of two students
def student_info():
    students = {
        'Rahul': {
            'age': 16,
            'marks': {
                'math': 90,
                'english': 88
            }
        },
        'Simran': {
            'age': 15,
            'marks': {
                'math': 95,
                'english': 92
            }
        }
    }
    print("Student Details:")
    print(students)
    return students
#2. Access Rahul's English marks
def english_marks(students):
    mark = students['Rahul']['marks']['english']
    print("\nRahul's English Marks:")
    print(mark)
#Function Calls
data = student_info()
english_marks(data)