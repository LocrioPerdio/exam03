'''
Write a function that converts a number from one base to another.
Support bases from 2 to 36 inclusive.
Use digits 0-9 and letters A-Z for values 10-35.
Return "ERROR" for invalid inputs.

def number_base_converter(number: str, from_base: int, to_base: int) -> str:

number_base_converter("1010", 2, 10)  # Expected: "10"
number_base_converter("FF", 16, 10)  # Expected: "255"
number_base_converter("255", 10, 16)  # Expected: "FF"
number_base_converter("123", 10, 2)  # Expected: "1111011"
number_base_converter("Z", 36, 10)  # Expected: "35"
number_base_converter("35", 10, 36)  # Expected: "Z"
number_base_converter("123", 1, 10)  # Expected: "ERROR"
number_base_converter("G", 16, 10)  # Expected: "ERROR"

'''

def number_base_converter(number: str, from_base: int, to_base: int) -> str:

    try:
        if from_base < 2 or from_base > 36 or to_base < 2 or to_base > 36:
            raise ValueError
        digits = "0123456789abcdefghijklmnopqrstuvwxyz"
        n = int(number, from_base)

    except Exception:
        return "ERROR"
    return str(n)







'''
def convert_base(num_str, from_base, to_base):
    # Validar que las bases estén en el rango permitido (2 a 36)
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36):
        return "ERROR"
    
    # Validar que los tipos de entrada sean correctos
    if not isinstance(num_str, str) or isinstance(from_base, bool) or isinstance(to_base, bool):
        return "ERROR"

    # 1. Convertir de la base de origen a un número entero (Base 10)
    try:
        # int() de Python ya maneja por defecto bases del 2 al 36 usando 0-9 y A-Z
        decimal_value = int(num_str, from_base)
    except (ValueError, TypeError):
        return "ERROR"
    
    # Caso especial para el número 0
    if decimal_value == 0:
        return "0"
    
    # 2. Convertir del valor decimal (Base 10) a la base de destino
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = []
    
    # Manejar números negativos si es necesario
    is_negative = decimal_value < 0
    decimal_value = abs(decimal_value)
    
    while decimal_value > 0:
        remainder = decimal_value % to_base
        result.append(digits[remainder])
        decimal_value //= to_base
        
    if is_negative:
        result.append('-')
        
    # Invertir la lista porque los residuos se obtienen de derecha a izquierda
    return "".join(reversed(result))

'''

