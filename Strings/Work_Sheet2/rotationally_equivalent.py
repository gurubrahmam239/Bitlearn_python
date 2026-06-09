
"""
Check if Two Strings are Rotationally Equivalent
Explanation: Check if one string can be rotated (circularly shifted) to match the other.
Input: "abcde", "cdeab"
Expected Output: Rotationally equivalent: Yes
"""
#Function to check rotational equivalence
def check_rotation(str1, str2):
    if len(str1) == len(str2) and str2 in (str1 + str1):
        print("Rotationally equivalent: Yes")
    else:
        print("Rotationally equivalent: No")

#Input strings
str1 = "abcde"
str2 = "cdeab"

#Function call
check_rotation(str1, str2)