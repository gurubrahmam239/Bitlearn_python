
"""
For each student in the  students dictionary, print the name and all subject marks.
"""
#Print student names and their subject marks
def print_student_marks():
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
    for name, details in students.items():
        print("Student:", name)
        for subject, mark in details['marks'].items():
            print(subject, mark)
        print()
#Function Call
print_student_marks()