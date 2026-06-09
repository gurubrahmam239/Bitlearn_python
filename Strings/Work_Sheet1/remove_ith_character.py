
"""
Remove the i-th Character from a String
Explanation: Remove the character at a given index in a string (starting from 0).
Input: String = "Python", i = 2
Expected Output: "Pythn"
"""
#Input
text = "Python"
i = 2

#Remove i-th character
text = text[:i] + text[i+1:]

#Print result
print(text)