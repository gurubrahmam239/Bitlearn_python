
"""
Detect URLs Within a String
Explanation: Extract all URLs from the string.
Input: "Check this link: https://openai.com and http://github.com"
Expected Output: URLs found: ['https://openai.com', 'http://github.com']
"""
import re

#Function to find URLs
def find_urls(text):
    urls = re.findall(r'https?://\S+', text)
    print("URLs found:", urls)

#Input string
text = "Check this link: https://openai.com and http://github.com"

#Function call
find_urls(text)