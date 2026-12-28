comparison = 0
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left,right)
def merge(left,right):
    global comparison
    result =[]
    i = 0
    j = 0
    while i<len(left) and j<len(right):
        comparison = comparison + 1
        if left[i]<right[j]:
            result.append(left[i])
            i = i+1
        else:
            result.append(right[j])
            j=j+1

    result.extend(left[i:])
    result.extend(right[j:])
    return result
arr = [8,6,4,2,1,5,99,4,56,72,28]
print(merge_sort(arr))
print("number of comparisons:",comparison)