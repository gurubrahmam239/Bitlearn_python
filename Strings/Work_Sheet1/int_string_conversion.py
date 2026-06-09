
"""
Convert Integer to String and Vice Versa
Explanation: Change a number to a string, and a string of digits to an integer.
Input: Integer = 123, String = "456"
Expected Output:
Integer to string: '123'
String to integer: 456
"""
#Function to convert integer to string and string to integer
def convert_values(num, text):
    str_num = str(num)
    int_text = int(text)

    print("Integer to string:", repr(str_num))
    print("String to integer:", int_text)

#Input values
num = 123
text = "456"

#Function call
convert_values(num, text)