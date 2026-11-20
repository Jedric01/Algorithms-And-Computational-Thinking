import math 

def merge_sort(ls: list[int]):

    if len(ls) <= 1:
        return ls

    left = merge_sort(ls[:len(ls)//2])

    right = merge_sort(ls[len(ls)//2:])

    return merge(left, right)

def merge(left: list[int], right: list[int]) -> list[int]:
    i = 0
    j = 0
    combined = []

    left.append(math.inf)
    right.append(math.inf)

    while i < len(left) - 1 or j < len(right) - 1:
        if left[i] < right[j]:
            combined.append(left[i])
            i += 1
        else:
            combined.append(right[j])
            j += 1

    return combined

numbers = [38, 27, 43, 3, 9, 82, 10]

sorted = merge_sort(numbers)

print(sorted)