
"""
Question: Write a function greet_person(name, greeting) that prints a personalized message like "Hello, John!" using the arguments.
Sample data:
greet_person("John", "Hi")
Expected output:
Hi, John!
"""
#Function to display a greeting message
def greet_person(user_name, message):
    print(f"{message}, {user_name}!")

#Function call
greet_person("John", "Hi")