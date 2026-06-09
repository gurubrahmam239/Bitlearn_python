
"""
Description: Sort a tuple of (string, float) pairs by the float value in descending order.
Sorting by a specific field is essential in data analysis and organization, especially when dealing with mixed data types.
Input: t = (('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5'))
Output: [('item3', '24.5'), ('item2', '15.10'), ('item1', '12.20')]
"""
#Function to sort by float value in descending order
def sort_by_float(t):
    result = sorted(t, key=lambda x: float(x[1]), reverse=True)
    print(result)

#Input tuple
t = (('item1', '12.20'),
     ('item2', '15.10'),
     ('item3', '24.5'))

#Function call
sort_by_float(t)