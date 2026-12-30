def bubble_sort(arr):
    n= len(arr)
    swap = 0
    passes = 0
    for i in range(n):
        passes = passes + 1
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swap = swap + 1
        print("pass",passes,":",arr)
    print("number of passes:",passes)
    print("number of swaps:",swap)
    return arr
def binary_search(arr,key):
    low = 0
    high = len(arr)-1
    while low <= high:
        mid = (low+high)//2
        if key == arr[mid]:
            return mid
        if key > arr[mid]:
            low = mid + 1
        else:
            high = mid - 1
    return -1
n = int(input("enter no of elements:"))
arr=[]
for i in range(n):
    num = int(input("enter element:"))
    arr.append(num)
print("original array:",arr)
bubble_sort(arr)
print("sorted array:",arr)
key = int(input("enter key to search:"))
result = binary_search(arr,key)
if result != -1:
    print("key found at index:",result)
    print("key found at position:", result+1)
else:
    print("key not found!")
