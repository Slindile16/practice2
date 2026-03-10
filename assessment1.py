# Python Loop Assessment
# Complete each function using loops.

def sum_to_n(n):
    """
    Return the sum of all numbers from 1 to n (inclusive).
    Example:
    sum_to_n(5) -> 15
    """
    count = 0
    for x in range(n+1):
        count +=x
    return count



def count_even_numbers(n):
    """
    Count how many even numbers exist between 1 and n (inclusive).

    Example:
    count_even_numbers(10) -> 5
    """
    even = 0
    for i in range(1,n+1):
        if i % 2 == 0:
            even += 1
    return even


def factorial(n):
    """
    Return the factorial of n using a loop.

    Example:
    factorial(5) -> 120
    """
    answer = 1
    for i in range(1,n+1):
        answer = answer * i
    return answer




def multiplication_table(n):
    """
    Return a list containing the multiplication table for n from 1 to 10.

    Example:
    multiplication_table(3)
    -> [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
    """
    return [i*n for i in range(1,10+1)]


def sum_of_digits(num: int):
    """
    Return the sum of the digits in a number.

    Example:
    sum_of_digits(1234) -> 10
    """
    number = str(num)
    digits = [i for i in number]
    answer = 0
    for i in digits:
        answer += int(i)
    return answer
print(sum_of_digits(1234))
        
    


def count_vowels(text):
    """
    Count the number of vowels (a, e, i, o, u) in the given string.

    Example:
    count_vowels("hello") -> 2
    """

    vowels = ['a','e','i','o','u']
    count = 0
    for i in text:
        if i in vowels:
            count+=1
    return count
# print(count_vowels("hello"))

def find_primes(n):
    """
    Return a list of all prime numbers from 2 up to n.

    Example:
    find_primes(10) -> [2, 3, 5, 7]
    """
    count = 0
    prime_numbers=[]
    for i in range(2,n+1):
        if i == 2:
            prime_numbers.append(i)
        if i == 3:
            prime_numbers.append(i)
        elif i % 2 != 0 and i % 3 != 0:
            count = count + 1
            prime_numbers.append(i)
    return prime_numbers
# print(find_primes(10))



def reverse_string(text):
    """
    Reverse a string using a loop.

    Example:
    reverse_string("hello") -> "olleh"
    """
    for i in text:
        new = text[::-1]
    return new
# print(reverse_string("hello"))

def pyramid_pattern(n):
    """
    Return a list of strings forming a pyramid pattern of stars.

    Example:
    pyramid_pattern(3)
    -> [
        "*",
        "**",
        "***"
       ]
    """
    pyramid = []

    for i in range(1, n + 1):
        stars = "*" * i
        pyramid.append(stars)

    return pyramid


# print(pyramid_pattern(3))


def multiplication_grid(n):
    """
    Create an n x n multiplication grid using nested loops.

    Example:
    multiplication_grid(3)
    -> [
        [1, 2, 3],
        [2, 4, 6],
        [3, 6, 9]
       ]
    """
    
    grid = []
    
    for i in range(1, n + 1):      # rows
        row = []
        for j in range(1, n + 1):  # columns
            row.append(i * j)
        grid.append(row)
    
    return grid


# print(multiplication_grid(4))
    