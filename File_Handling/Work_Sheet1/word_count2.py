
"""
Task 1: Word Count Script
Covers: Basic syntax, data types, and file I/O
Description: Read a text file, count the frequency of each word, and output the results as a dictionary.
"""
#Word Count Script
word_count = {}

with open("sample.txt", "r") as file:
    for line in file:
        words = line.split()

        for word in words:
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1

print(word_count)