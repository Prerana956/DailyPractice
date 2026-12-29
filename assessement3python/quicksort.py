def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot = arr[0]
    left = []
    right = []
    for i in range(1,len(arr)):
        if arr[i] < pivot:
           left.append(arr[i])
    else:
           right.append(arr[i])
    return quick_sort(left)+[pivot]+quick_sort(right)
n = int(input("enter number of element:"))
arr = []
for i in range(n):
    num = int(input("enter element:"))
    arr.append(num)
arr = quick_sort(arr)
print("sorted array:",arr)
