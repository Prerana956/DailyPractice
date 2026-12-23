#1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]
#no of comparisions


arr = [28, 17, 44, 5, 10, 81, 11]

partitions = 0
comparisons = 0

def merge_sort(arr):
    global partitions

    if len(arr) <= 1:
        return arr

    # Find mid and divide
    mid = len(arr) // 2

    partitions += 1

    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)


# Sort and merge

def merge(left, right):
    global comparisons

    result = []
    i = j = 0

    while i < len(left) and j < len(right):

        comparisons += 1

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


print("Original array:", arr)

sorted_arr = merge_sort(arr)

print("Sorted array:", sorted_arr)
print("Number of partitions:", partitions)
print("Number of comparisons:", comparisons)