
"""
Find Uncommon Words Between Two Strings
Explanation: List words present in only one of the two strings.
Input: "red blue green", "blue yellow red"
Expected Output: Uncommon words: ['green', 'yellow']
"""

#Function to find uncommon words
def find_uncommon_words(str1, str2):
    words1 = set(str1.split())
    words2 = set(str2.split())

    uncommon = list((words1 - words2) | (words2 - words1))

    print("Uncommon words:", uncommon)

#Input strings
str1 = "red blue green"
str2 = "blue yellow red"

#Function call
find_uncommon_words(str1, str2)
