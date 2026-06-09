
"""
Description: Given a list of pairs (tuples), separate each position into its own list (unzipping).
Unzipping is key for parallel data processing and converting between row-wise and column-wise formats.
Input: lst = [(1, 'a'), (2, 'b'), (3, 'c')]
Output: [1, 2, 3]
['a', 'b', 'c']
"""
#Function to unzip a list of tuples
def unzip_tuples(lst):
    first, second = zip(*lst)

    print(list(first))
    print(list(second))
#Input list
lst = [(1, 'a'), (2, 'b'), (3, 'c')]
#Function call
unzip_tuples(lst)