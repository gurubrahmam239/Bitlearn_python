
"""
Question: Write a recursive function reverse_string(s) that returns the reversed string.
Sample data:
print(reverse_string("python"))
Expected output:
nohtyp
"""
#Recursive function to reverse a string
def reverse_string(text):
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]

#Test case
print(reverse_string("python"))