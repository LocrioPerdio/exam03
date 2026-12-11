'''
Write a function that checks if the brackets in a string are valid.

A string is valid if every opening bracket has a matching closing bracket
in the correct order.

Allowed brackets: (), [], {}

def bracket_validator(s: str) -> bool:

'''




def bracket_validator(s: str) -> bool:
    
    st: list[str] = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for char in s:
        if char in "([{":
            st.append(char)
        elif char in ")}]":
            if st.pop() != pairs[char]:
                return False
            
    return len(st) == 0


def main():
    print(bracket_validator("()"))
    print(bracket_validator("({})"))
    print(bracket_validator("jajaja"))
    print(bracket_validator("(]"))


main()


''''

1. Código en Python
python

def bracket_validator(s: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in s:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0
2. Explicación paso a paso
stack = []: creamos una lista vacía para guardar los símbolos que se abren.

pairs: relacionamos cada cierre con su apertura. Por ejemplo, ')': '('.

if char in '([{':: si encontramos una apertura, la guardamos con append().

stack.pop(): sacamos la última apertura y comprobamos si coincide con el cierre.

return False: si no coincide, o no hay ninguna apertura, la cadena es inválida.

return len(stack) == 0: al terminar, la pila debe estar vacía. Si quedan aperturas sin cerrar, devuelve False.

3. Ejemplos
python
print(bracket_validator("()"))       # True
print(bracket_validator("([]{})"))   # True
print(bracket_validator("(]"))       # False
print(bracket_validator("([)]"))     # False
print(bracket_validator("((("))      # False
print(bracket_validator(""))         # True
4. Entiende cómo funciona
Por ejemplo, con la cadena "([])":

(
Paso 1: guardamos (.

Pila: ['(']

[
Paso 2: guardamos [.

Pila: ['(', '[']

]
Paso 3: ] coincide con [, así que la quitamos.

Pila: ['(']

)
Paso 4: ) coincide con (. La pila queda vacía.

Resultado: True

Truco para recordarlo: cada apertura se guarda y cada cierre debe coincidir con la última apertura guardada.

La solución tiene una complejidad de tiempo de O(n), porque recorre la cadena una sola vez.
'''