def merge_sort(arr):

    if len(arr)>1:

        mid=len(arr)//2

        left = arr[:mid]
        right = arr[mid:]

        left=merge_sort(left)
        right=merge_sort(right)

        result = []

        i = 0
        j = 0

        while i<len(left) and j<len(right):
            if left[i]<right[j]:
                result.append(left[i])
                i = i+1
            else:
                result.append(right[j])
                j = j+1

        result.extend(left[i:])
        result.extend(right[j:])

        return result
    
    return arr

arr = [28, 17, 44, 5, 10, 81, 11]

print("sorted array:",merge_sort(arr))
        