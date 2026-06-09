
"""
Execute Code Stored in a String
Explanation: Run the code present in the string (useful but risky if input is untrusted).
Input: "print(5+2)"
Expected Output: 7
"""
#Function to execute code stored in a string
def execute_code(code):
    exec(code)

#Code stored in a string
code = "print(5+2)"

#Function call
execute_code(code)