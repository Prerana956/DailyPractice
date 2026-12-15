def binary_search(arr,key):
    low = 0
    high = len(arr)-1

    while low <= high:
        mid = (low+high)//2

        if arr[mid]==key:
            return mid
        elif key < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1

arr = [5,9,17,25,45,59,63,71,89]
key = int(input("Enter number to search:"))
result = binary_search(arr, key)
if result != -1:
    print(f"found at index {result}")
else:
    print("not found!")    
