
"""
Reverse Words in a String
Explanation: Reverse the order of words in a sentence, not the letters.
Input: "I love Python"
Expected Output: "Python love I"
"""
#Function to reverse words in a string
def reverse_words(text):
    words = text.split()
    print(" ".join(words[::-1]))

#Input string
text = "I love Python"

#Function call
reverse_words(text)