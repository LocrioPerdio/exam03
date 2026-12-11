'''
Write a function that determines if two strings are permutations of each other.
Case sensitive. Whitespace and punctuation count as regular characters.
Empty strings are permutations of each other.

def string_permutation_checker(s1: str, s2: str) -> bool:

string_permutation_checker("abc", "bca")  # Expected: True
string_permutation_checker("abc", "def")  # Expected: False
string_permutation_checker("listen", "silent")  # Expected: True
string_permutation_checker("hello", "bello")  # Expected: False
string_permutation_checker("", "")  # Expected: True
string_permutation_checker("a", "")  # Expected: False
string_permutation_checker("Abc", "abc")  # Expected: False
string_permutation_checker("a gentleman","elegant man")  # Expected: True
'''

def string_permutation_checker(s1: str, s2: str) -> bool:
    if len(s1) == len(s2):
        return all(char in s1 for char in s2)
    return False


print(string_permutation_checker("abc", "bca"))
print(string_permutation_checker("abc", "def"))
print(string_permutation_checker("listen", "silent"))
print(string_permutation_checker("hello", "bello"))
print(string_permutation_checker("", ""))
print(string_permutation_checker("a", ""))
print(string_permutation_checker("Abc", "abc"))
print(string_permutation_checker("a gentleman","elegant man"))
