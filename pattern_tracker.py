'''
Write a function that counts the number of valid consecutive digit pairs
in a string. A valid pair consists of two adjacent digits where the second
digit is exactly one greater than the first.
A 9 followed by a 0 is NOT a valid pair.

def pattern_tracker(text: str) -> int:

pattern_tracker("123")  # Expected: 2
pattern_tracker("12a34")  # Expected: 2
pattern_tracker("987654321")  # Expected: 0
pattern_tracker("01234567")  # Expected: 7
pattern_tracker("abc")  # Expected: 0
pattern_tracker("1a2b3c4")  # Expected: 0
pattern_tracker("112233")  # Expected: 2
'''


def pattern_tracker(text: str) -> int:
    count = 0
    for i in range(len(text) - 1):
        current = text[i]
        next = text[i+1]
        if int(next) == int(current) + 1:
            count += 1
    return count


print(pattern_tracker("123a"))
