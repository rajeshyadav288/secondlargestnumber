def secondlargestNumber(arr):
    if len(arr) <= 1:
        return -1

    maximum = arr[0]
    secondmaximum = float("-inf")

    for i in range(len(arr)):
        if arr[i] > maximum:
            secondmaximum = maximum
            maximum = arr[i]
        elif arr[i] > secondmaximum and arr[i] < maximum:
            secondmaximum = arr[i]

    return secondmaximum

arr = list(map(int, input().split()))
print(secondlargestNumber(arr))
