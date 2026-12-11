'''
Write a function that merges two sorted lists into one sorted list.

def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:

shadow_merge([1,3,5], [2,4,6])  # Expected: [1,2,3,4,5,6]
shadow_merge([1,2,3], [4,5,6])  # Expected: [1,2,3,4,5,6]
shadow_merge([1], [2,3,4])  # Expected: [1,2,3,4]
shadow_merge([], [1,2,3])  # Expected: [1,2,3]
shadow_merge([1,1,2], [1,3,3])  # Expected: [1,1,1,2,3,3]

'''

def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    result = []
    for element in list1:
        result.append(element)
    for element in list2:
        result.append(element)
    result.sort()
    return result


print(shadow_merge([1,3,5], [2,4,6]))  # Expected: [1,2,3,4,5,6]
print(shadow_merge([1,2,3], [4,5,6]))  # Expected: [1,2,3,4,5,6]
print(shadow_merge([1], [2,3,4]))  # Expected: [1,2,3,4]
print(shadow_merge([], [1,2,3]))  # Expected: [1,2,3]
print(shadow_merge([1,1,2], [1,3,3]))  # Expected: [1,1,1,2,3,3]
