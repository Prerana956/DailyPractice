def binary_search(arr,key):
    low = 0
    high = len(arr)-1

    while low <= high:
        mid = (low+high)//2
        if arr[mid] == key:
            return mid
        elif key > arr[mid]:
            low = mid +1
        else:
            high = mid -1
    return -1
arr = [10,20,30,40,50]
key=int(input("enter key to search:"))
result = binary_search(arr,key)
if result != -1:
    print("key found at index:",result)
    print("key found at position:", result+1)
else:
    print("key not found")