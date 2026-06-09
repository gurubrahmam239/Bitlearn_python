
"""
5. One for All: The Magic of Class Attributes
Scenario:
All students in a school belong to the same institution. How can you ensure this is reflected in every student object?

What you’ll learn:
Class (static) attributes: properties shared by all instances
When and why to use them

Task:
Define a Student class where every student has the same school_name.

Example:
If you create two students and print their school_name:

Expected Output:
Central High School Central High School
"""
#Student class
class Student:
    school_name = "Central High School"   # Class attribute

#Create objects
student1 = Student()
student2 = Student()

#Print school name
print(student1.school_name, student2.school_name)

