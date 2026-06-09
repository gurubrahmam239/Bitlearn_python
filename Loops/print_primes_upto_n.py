
"""
Using only loops, print all prime numbers between 2 and n (n is user input).
"""
#Function to print prime numbers from 2 to n
def print_primes(limit):
    for num in range(2, limit + 1):
        is_prime = True

        for divisor in range(2, num):
            if num % divisor == 0:
                is_prime = False
                break

        if is_prime:
            print(num)
#User input
n = int(input("Enter a number: "))
#Function call
print_primes(n)