'''
Write a function that transforms a string by alternating the case of
alphabetic characters only.
Non-alphabetic characters remain unchanged and are NOT counted in the
alternation index.
The first alphabetic character should be lowercase, the second uppercase, etc.

def string_sculptor(text: str) -> str:

string_sculptor("hello")  # Expected: "hElLo"
string_sculptor("Hello World")  # Expected: "hElLo WoRlD"
string_sculptor("   hello   ")  # Expected: "   hElLo   "
string_sculptor("abc123def")  # Expected: "aBc123DeF"
string_sculptor("Python3.9!")  # Expected: "pYtHoN3.9!"
string_sculptor("")  # Expected: ""
'''

def string_sculptor(text: str) -> str:
    low_text = text.lower()
    up = False
    result = ""
    for char in low_text:
        if char.isalpha() and not up:
            # print("ONE")
            up = True
            result += char
            continue
        elif char.isalpha() and up:
            # print("TWO")
            result += char.upper()
            up = False
        else:
            # print("THREE")
            result += char
            continue
    return result

  # Expected: "hElLo"
  # Expected: "hElLo WoRlD"
  # Expected: "   hElLo   "
  # Expected: "aBc123DeF"
  # Expected: "pYtHoN3.9!"
  # Expected: ""

print(string_sculptor("hello"))
print(string_sculptor("Hello World"))
print(string_sculptor("   hello   "))
print(string_sculptor("abc123def"))
print(string_sculptor("Python3.9!"))
print(string_sculptor(""))