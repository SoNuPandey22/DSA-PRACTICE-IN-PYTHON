# time complexity O(n)

def getSecondLargest(self, arr):
    if len(arr) < 2:
        return -1 
    highest = arr[0]
    second_highest = -1

    for i in range(1, len(arr)):
        if arr[i] > highest:
            second_highest = highest
            highest = arr[i]
        elif arr[i] > second_highest and arr[i] != highest:
            second_highest = arr[i]

    return second_highest