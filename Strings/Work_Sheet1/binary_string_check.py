
"""
Check If a String is a Binary String
Explanation: Test if the string contains only '0' and '1'.
Input: "101101"
Expected Output: Is binary string: Yes
"""
#Function to check binary string
def is_binary(text):
    for ch in text:
        if ch not in ('0', '1'):
            print("Is binary string: No")
            return

    print("Is binary string: Yes")

#Input string
text = "101101"

#Function call
is_binary(text)