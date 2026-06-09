
"""
1.	Basic Syntax and Data Types
•	Concepts: Variables, basic data types (integers, floats, strings), and control structures (ifelse, loops). 
•	Task: 
•	Write a script that reads a text file and counts the occurrence of each word. 
•	Validation: Verify that the output dictionary correctly represents word counts for given test files. 

"""
#Count occurrences of words in a text file
word_count = {}
file = open("sample.txt", "r")
for line in file:
    words = line.lower().split()

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
file.close()
print(word_count)