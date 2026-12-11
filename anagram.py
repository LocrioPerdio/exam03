'''
Write a function that checks if two strings are anagrams.
They must contain exactly the same letters with the same quantity,
ignoring case and spaces.

def anagram(s1: str, s2: str) -> bool:

anagram("listen", "silent")  # Expected: True
anagram("Triangle", "Integral")  # Expected: True
anagram("Dormitory", "Dirty Room")  # Expected: True
anagram("hello", "world")  # Expected: False
anagram("", "")  # Expected: True
anagram("abc", "abcc")  # Expected: False
'''


def anagram(s1: str, s2: str) -> bool:
    st1 = s1.replace(" ", "").lower()
    st2 = s2.replace(" ", "").lower()
    if len(st1) == len(st2):
        return all(char in st1 for char in st2)
    else:
        return False


print(anagram("listen", "silent"))  # Expected: True
print(anagram("Triangle", "Integral"))  # Expected: True
print(anagram("Dormitory", "Dirty Room"))  # Expected: True
print(anagram("hello", "world"))  # Expected: False
print(anagram("", ""))  # Expected: True
print(anagram("abc", "abcc"))  # Expected: False