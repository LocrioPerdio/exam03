## Level ONE:

    # Bracket validator:

print(bracket_validator("()"))       # True
print(bracket_validator("([]{})"))   # True
print(bracket_validator("(]"))       # False
print(bracket_validator("([)]"))     # False
print(bracket_validator("((("))      # False
print(bracket_validator(""))         # True

    # Criptic sorter:

print(cryptic_sorter(["apple","cat","banana","dog","elephant"]))  # Expected: ["cat","dog","apple","banana","elephant"]
print(cryptic_sorter(["aaa","bbb","AAA","BBB"]))# Expected: ["aaa", "AAA", "bbb", "BBB"]
print(cryptic_sorter(["hello","world","hi","test"]))  # Expected: ["hi","test","hello","world"]
print(cryptic_sorter([]))  # Expected: []
print(cryptic_sorter([""]))  # Expected: [""]

## Level TWO:

    # Echo valiudator:

print(echo_validator("racecar"))  # Expected: True
print(echo_validator("A man a plan a canal Panama"))  # Expected: True
print(echo_validator("race a car"))  # Expected: False
print(echo_validator("Was it a car or a cat I saw"))  # Expected: True
print(echo_validator("hello"))  # Expected: False
print(echo_validator("Madam Im Adam"))  # Expected: True
print(echo_validator("madam"))  # Expected: True
print(echo_validator("Able was I ere I saw Elba"))  # Expected: True
print(echo_validator(""))  # Expected: False

    #Mirror matrix:

print(mirror_matrix([[1,2,3],[4,5,6]])) # Expected: [[3,2,1],[6,5,4]]
print(mirror_matrix([[1,2],[3,4],[5,6]]))  # Expected: [[2,1],[4,3],[6,5]]
print(mirror_matrix([[7]]))  # Expected: [[7]]
print(mirror_matrix([[1,2,3,4]]))  # Expected: [[4,3,2,1]]
print(mirror_matrix([[-1,-2],[-3,-4]]))  # Expected: [[-2,-1],[-4,-3]]

##LEVEL THREE:

    # Hidenp:

print(hidenp("abc", "a1b2c3"))  # Expected: True
print(hidenp("ace", "abcde"))  # Expected: True
print(hidenp("aec", "abcde"))  # Expected: False
print(hidenp("", "abc"))  # Expected: True
print(hidenp("abc", "ab"))  # Expected: False
print(hidenp("aaaa", "aaa"))  # Expected: False
print(hidenp("sing","subsequence testing"))  # Expected: True

    # Pattern_tracker:

print(pattern_tracker("123"))  # Expected: 2
print(pattern_tracker("12a34"))  # Expected: 2
print(pattern_tracker("987654321"))  # Expected: 0
print(pattern_tracker("01234567"))  # Expected: 7
print(pattern_tracker("abc"))  # Expected: 0
print(pattern_tracker("1a2b3c4"))  # Expected: 0
print(pattern_tracker("112233"))  # Expected: 2


## LEVEL FOUR

    #Anagram:

print(anagram("listen", "silent"))  # Expected: True
print(anagram("Triangle", "Integral"))  # Expected: True
print(anagram("Dormitory", "Dirty Room"))  # Expected: True
print(anagram("hello", "world"))  # Expected: False
print(anagram("", ""))  # Expected: True
print(anagram("abc", "abcc"))  # Expected: False

    #String permutation checker:

print(string_permutation_checker("abc", "bca"))
print(string_permutation_checker("abc", "def"))
print(string_permutation_checker("listen", "silent"))
print(string_permutation_checker("hello", "bello"))
print(string_permutation_checker("", ""))
print(string_permutation_checker("a", ""))
print(string_permutation_checker("Abc", "abc"))
print(string_permutation_checker("a gentleman","elegant man"))


##LEVEL FIVE

    # Twist sequence:
print(twist_sequence([1,2,3,4,5], 2))
print(twist_sequence([1,2,3], 1))
print(twist_sequence([1,2,3,4], 0))
print(twist_sequence([1,2,3], 5))
print(twist_sequence([], 3))



## LEVEL SIX:

    # Whisper cipher:
print(whisper_cipher("hello", 3))
print(whisper_cipher("Hello World!", 1))
print(whisper_cipher("xyz", 3))
print(whisper_cipher("XYZ", 3))
print(whisper_cipher("ABC123def", 5))
print(whisper_cipher("", 10))
print(whisper_cipher("abc", -3))
print(whisper_cipher("ABC", -3))