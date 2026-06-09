
"""
Description: Compute the frequency of each element in a tuple and return the result as a dictionary.
Element frequency counting is widely used for data summarization, analytics, and validation tasks.
Input: t = (1, 2, 2, 3, 3, 3)
Output: {1: 1, 2: 2, 3: 3}
"""
#Function to count frequency of elements in a tuple
def tuple_frequency(t):
    freq = {}

    for item in t:
        freq[item] = freq.get(item, 0) + 1

    print(freq)

#Input tuple
t = (1, 2, 2, 3, 3, 3)
#Function call
tuple_frequency(t)