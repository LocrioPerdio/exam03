'''
Write a function that checks if the string 'small' is a subsequence
of 'big'. A subsequence means all characters of 'small' appear in 'big'
in the same order, but not necessarily consecutively.
Function is case-sensitive.

def hidenp(small: str, big: str) -> bool:

hidenp("abc", "a1b2c3")  
hidenp("ace", "abcde")  
hidenp("aec", "abcde")  
hidenp("", "abc")  
hidenp("abc", "ab")  
hidenp("aaaa", "aaa")  
hidenp("sing","subsequence testing")  
'''

def hidenp(small: str, big: str) -> bool:
    if not small:
        return True
    iterator = iter(big)
    return all(char in iterator for char in small)

print(hidenp("abc", "a1b2c3"))  # Expected: True
print(hidenp("ace", "abcde"))  # Expected: True
print(hidenp("aec", "abcde"))  # Expected: False
print(hidenp("", "abc"))  # Expected: True
print(hidenp("abc", "ab"))  # Expected: False
print(hidenp("aaaa", "aaa"))  # Expected: False
print(hidenp("sing","subsequence testing"))  # Expected: True
