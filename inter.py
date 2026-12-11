'''
Write a function that returns a string with the characters that appear
in both strings, without repetitions. Characters are added in the order
they appear in the first string

def inter(s1: str, s2: str) -> str:

inter("hello", "world")  # Expected: "lo"
inter("banana", "band")  # Expected: "ban"
inter("abcabc", "bc")  # Expected: "bc"
inter("abc", "xyz")  # Expected: ""
inter("", "abc")  # Expected: ""

'''

def inter(s1: str, s2: str) -> str:
    result = ""
    for char in s1:
        if char not in result and char in s2:
            result += char
    return result




print(inter("hello", "world"))  # Expected: "lo"
print(inter("banana", "band"))  # Expected: "ban"
print(inter("abcabc", "bc"))  # Expected: "bc"
print(inter("abc", "xyz"))  # Expected: ""
print(inter("", "abc"))  # Expected: ""