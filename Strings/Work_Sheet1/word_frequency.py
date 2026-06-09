

"""
Count Frequency of Words in String (Short Form)
Explanation: Show how many times each word appears.
Input: "apple apple orange"
Expected Output: {'apple': 2, 'orange': 1}
"""
#Function to count frequency of words
def word_frequency(text):
    words = text.split()
    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    print(freq)

#Input string
text = "apple apple orange"

#Function call
word_frequency(text)