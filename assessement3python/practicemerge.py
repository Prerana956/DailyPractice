comparision = 0
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left,right)
def merge(left,right):
    global comparision
    result = []
    i = 0
    j = 0
    while i<len(left) and j<len(right):
        comparision = comparision + 1
        if left[i]<right[j]:
            result.append(left[i])
            i = i+1
        else:
            result.append(right[j])
            j = j+1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
n = int(input("enter number of elements:"))
arr=[]
for i in range(n):
    num = int(input("enter element:"))
    arr.append(num)
print("original array:",arr)
arr = merge_sort(arr)
print("sorted array:",arr)
print("number of comparisions:", comparision)
