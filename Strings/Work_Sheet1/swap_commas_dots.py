
"""
Swap Commas and Dots in a String
Explanation: Replace commas with dots and dots with commas.
Input: "23,45.89,78.90"
Expected Output: "23.45,89.78,90"
"""
#Function to swap commas and dots
def swap_commas_dots(text):
    text = text.replace(',', '#')
    text = text.replace('.', ',')
    text = text.replace('#', '.')
    
    print(text)

#Input string
text = "23,45.89,78.90"

#Function call
swap_commas_dots(text)