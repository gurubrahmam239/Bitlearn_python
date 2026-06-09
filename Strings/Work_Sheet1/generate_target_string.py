
"""
Generate Random Strings Until a Target String is Formed
Explanation: Keep generating random strings until you produce the target string.
Input: Target = "abc"
Expected Output: Randomly generated 'abc' after N attempts (N will vary)
"""

import random
import string

#Function to generate random strings until target is found
def generate_target(target):
    attempts = 0

    while True:
        attempts += 1
        random_str = ''.join(random.choice(string.ascii_lowercase)
                             for _ in range(len(target)))

        if random_str == target:
            print(f"Randomly generated '{target}' after {attempts} attempts")
            break

#Target string
target = "abc"

#Function call
generate_target(target)