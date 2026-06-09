
"""
Task: Write a Python program to count the number of strings where the string length is 2 or more and the first and last character are the same from a given list of strings.
Sample input: ['abc', 'xyz', 'aba', '1221']
Output: 2
"""
#Function to count matching strings
def count_strings(words):
    count = 0

    for word in words:
        if len(word) >= 2 and word[0] == word[-1]:
            count += 1

    print(count)

#Input list
words = ['abc', 'xyz', 'aba', '1221']

#Function call
count_strings(words)