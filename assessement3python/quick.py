swaps = 0
partitions = 0

def quick_sort(arr, low, high):
    global swaps, partitions

    if low < high:
        partitions += 1

        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1

                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    swaps += 1

        if i + 1 != high:
            arr[i+1], arr[high] = arr[high], arr[i+1]
            swaps += 1

        pi = i + 1

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

quick_sort(arr, 0, n - 1)

print("Sorted Array:", arr)
print("Total Number of Swaps:", swaps)
print("Total Number of Partitions:", partitions)