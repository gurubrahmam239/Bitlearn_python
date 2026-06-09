
"""
Task: Write a Python program to find the list of words that are longer than n from a given list of words.
Sample input: ['hello', 'world', 'python', 'is', 'great'], n = 4
Output: ['hello', 'world', 'python', 'great']
"""
#Function to find words longer than n
def longer_words(words, n):
    result = []

    for word in words:
        if len(word) > n:
            result.append(word)

    print(result)
#Input
words = ['hello', 'world', 'python', 'is', 'great']
n = 4
#Function call
longer_words(words, n)