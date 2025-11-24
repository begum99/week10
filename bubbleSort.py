import time


def bubbleSort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range (0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if (swapped == False):
            break
def bubbleSort2(arr):
    swapped = True
    while swapped:
        swapped = False
        for i in range (len(arr)-1):
            if arr[i] > arr[i+1]:
                swapped = True
                temp = arr[i+1]
                arr[i+1] = arr[i]
                arr[i] = temp
ar2 = [65, 35, 26, 14, 23, 12, 91]
bubbleSort2(ar2)
ar = [64, 34, 25, 12, 22, 11, 90]
bubbleSort(ar)
print(ar)
print(ar2)

t = time.time()
print(t)
