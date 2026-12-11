'''
Write a function that rotates an array to the right by k positions.
Rotating right by k means the last k elements move to the front.

def twist_sequence(arr: list[int], k: int) -> list[int]:

  # Expected: [4,5,1,2,3]
  # Expected: [3,1,2]
  # Expected: [1,2,3,4]
  # Expected: [2,3,1]
  # Expected: []
'''


def twist_sequence(arr: list[int], k: int) -> list[int]:
    # Si la lista está vacía, la devolvemos tal cual
    if not arr:
        return arr
    
    # Manejar casos donde k es mayor que el largo de la lista
    n = len(arr)
    k = k % n
    
    # Tomamos los últimos k elementos y los ponemos al inicio
    return arr[-k:] + arr[:-k]



print(twist_sequence([1,2,3,4,5], 2))
print(twist_sequence([1,2,3], 1))
print(twist_sequence([1,2,3,4], 0))
print(twist_sequence([1,2,3], 5))
print(twist_sequence([], 3))
