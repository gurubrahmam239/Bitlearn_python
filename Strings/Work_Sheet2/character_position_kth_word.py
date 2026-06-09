
"""
Find the Position of a Character in the k-th Word
Explanation: Given a list of strings, find the position of a specific character in the k-th word.
Input: List = ["hello", "world"], k = 2, char = "r"
Expected Output: Position: 2
"""
#Function to find the position of a character in the k-th word
def find_position(words, k, char):
    position = words[k - 1].find(char)
    print("Position:", position)

#Input
words = ["hello", "world"]
k = 2
char = "r"

#Function call
find_position(words, k, char)