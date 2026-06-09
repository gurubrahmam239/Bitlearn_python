
"""
11. Meet the Person: Calculate Age from Date of Birth
Scenario:
Log Session a birthday tracker! Determine someone’s age from their date of birth.

What you’ll learn:
Handling dates and calculating with them
Real-world use of classes

Task:
Make a Person class and compute age.

Example:
For a person born on 2000-05-25 (today is 2025-05-25):

Expected Output:
Alice is 25 years old.
"""

from datetime import date

#Person class
class Person:
    def __init__(self, name, birth_year, birth_month, birth_day):
        self.name = name
        self.dob = date(birth_year, birth_month, birth_day)

    def age(self):
        today = date(2025, 5, 25)  # Given date
        age = today.year - self.dob.year

        if (today.month, today.day) < (self.dob.month, self.dob.day):
            age -= 1

        return age

#Create object
person = Person("Alice", 2000, 5, 25)

#Print age
print(person.name, "is", person.age(), "years old.")
