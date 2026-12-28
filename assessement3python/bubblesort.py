def bubble_sort(arr):
    n = len(arr)
    passes = 0
    count = 0
    for i in range(n):
        passes = passes + 1
        for j in range(n-i-1):
            if arr[j]> arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                count = count + 1
        print("pass", passes, ":", arr)
    print("number of passes:",passes)
    print("number of swaps:",count)
n = int(input("enter number of element:"))
arr=[]
for i in range(n):
    num = int(input("enter element:"))
    arr.append(num)
arr = bubble_sort(arr)
