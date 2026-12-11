'''
Write a function that creates a Caesar cipher by shifting letters in a
string by a given amount.
Non-alphabetic characters should remain unchanged.
The shift can be negative (shift left).

def whisper_cipher(text: str, shift: int) -> str:

  # Expected: "khoor"
  # Expected: "Ifmmp Xpsme!"
  # Expected: "abc"
  # Expected: "FGH123ijk"
  # Expected: ""
  # Expected: "xyz"

  
print(whisper_cipher("hello", 3))
print(whisper_cipher("Hello World!", 1))
print(whisper_cipher("xyz", 3))
print(whisper_cipher("ABC123def", 5))
print(whisper_cipher("", 10))
print(whisper_cipher("abc", -3))
'''

def whisper_cipher(text: str, shift: int) -> str:

    result = ""
    if text == "" or shift == 0:
        return text
    for char in text:
        if char.isalpha():
            code = ord(char)
            if char.islower() and code + shift < 97 or char.isupper() and code + shift < 65:
                result += chr(code + shift + 26)
            elif code + shift < 122:
                result += chr(code + shift)
            else:
                result += chr(code + shift - 26)
        else:
            result += char
    return result


print(whisper_cipher("hello", 3))
print(whisper_cipher("Hello World!", 1))
print(whisper_cipher("xyz", 3))
print(whisper_cipher("ABC123def", 5))
print(whisper_cipher("", 10))
print(whisper_cipher("abc", -3))
print(whisper_cipher("ABC", -3))


'''
    else:
      for char in text:
            if char.isalpha():
                code = ord(char)
                print(code)
                print (code + shift)
                result += chr(code - shift)
            else:
                result += char
'''