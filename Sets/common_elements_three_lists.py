
"""
Python program to find common elements in three lists using sets
Story: Three friends want to pick a movie everyone likes. Which ones do they all like?
Sample Input:
a = ["Toy Story", "Frozen", "Moana"]
b = ["Moana", "Coco", "Frozen"]
c = ["Frozen", "Moana", "Up"]
Sample Output:
["Frozen", "Moana"]
"""

#Function to find common elements in three lists
def common_movies(a, b, c):
    result = list(set(a) & set(b) & set(c))
    print(result)

#Input lists
a = ["Toy Story", "Frozen", "Moana"]
b = ["Moana", "Coco", "Frozen"]
c = ["Frozen", "Moana", "Up"]

#Function call
common_movies(a, b, c)
