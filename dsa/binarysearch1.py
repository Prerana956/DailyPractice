def binary_search(arr,key):
    low = 0
    high = len(arr)-1

    while low<=high:
        mid = (low+high)//2

        if arr[mid]==key:
            return mid
        
        elif key>arr[mid]:
            low = mid + 1

        else:
            high = mid -1

arr =[10,20,30,40,50,60,70,80,90]

key = int(input("Enter element to search:"))

result = binary_search(arr,key)

if result != -1:
    print("Element found at index:",result)
    
else:
    print("element not found!")