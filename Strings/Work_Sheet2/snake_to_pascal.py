
"""
Convert Snake Case to Pascal Case
Explanation: Change a snake_case string (words separated by underscores) into PascalCase (words start with uppercase, no underscores).
Input: "my_variable_name"
Expected Output: "MyVariableName"
"""
#Function to convert snake_case to PascalCase
def snake_to_pascal(text):
    words = text.split('_')
    result = ''.join(word.capitalize() for word in words)
    print(result)

#Input string
text = "my_variable_name"

#Function call
snake_to_pascal(text)