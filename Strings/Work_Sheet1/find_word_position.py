
"""
Find the Location of a Word in a String
Explanation: Find the index where a word first appears in the string.
Input: String = "welcome to python", Word = "python"
Expected Output: Position: 11
"""
#Function to find the location of a word
def find_word_position(text, word):
    print("Position:", text.find(word))

#Input
text = "welcome to python"
word = "python"

#Function call
find_word_position(text, word)

