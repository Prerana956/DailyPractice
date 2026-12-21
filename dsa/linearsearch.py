def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return i
    return -1
numbers = [10,20,30,40,50]
result = linear_search(numbers,40)
if result != -1:
    print("Element found at index:",result)
else:
    print("Element not found")
    