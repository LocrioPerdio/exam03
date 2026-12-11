'''
Write a function that sorts a list of strings according to multiple criteria:
1. Primary sort: By string length (shortest first)
2. Secondary sort: ASCII order, except letters are compared case-insensitively
   (for strings of same length)
3. Tertiary sort: By number of vowels (ascending, for same length and lexically equal)
4. Equal strings will appear in the same order as in the input list.


def cryptic_sorter(strings: list[str]) -> list[str]:

print(cryptic_sorter(["apple","cat","banana","dog","elephant"]))  # Expected: ["cat","dog","apple","banana","elephant"]
print(cryptic_sorter(["aaa","bbb","AAA","BBB"]))# Expected: ["aaa", "AAA", "bbb", "BBB"]
print(cryptic_sorter(["hello","world","hi","test"]))  # Expected: ["hi","test","hello","world"]
print(cryptic_sorter([]))  # Expected: []
print(cryptic_sorter([""]))  # Expected: [""]
'''

def count_vowels(s: str) -> int:
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

def cryptic_sorter(strings: list[str]) -> list[str]:
    return sorted(strings, key=lambda s: 
                        
                        (len(s),
                        s.lower(),
                        count_vowels(s)))
    

print(cryptic_sorter(["aaa","bbb","AAA","BBB"]))