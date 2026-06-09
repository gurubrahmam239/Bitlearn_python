
"""
Description: Count the number of tuples where every element is divisible by a given integer K.
This builds filtering skills and strengthens logic construction for data validation.
Input: lst = [(3, 6), (9, 12, 15), (4, 8)], K = 3
Output: 2
"""
#Function to count tuples where all elements are divisible by K
def count_divisible_tuples(lst, k):
    count = 0

    for t in lst:
        if all(num % k == 0 for num in t):
            count += 1

    print(count)

#Input
lst = [(3, 6), (9, 12, 15), (4, 8)]
k = 3
#Function call
count_divisible_tuples(lst, k)  