def lowerboundbinarysearch(arr, target):
    st = 0
    end = len(arr) - 1
    ans = len(arr)  # default if all elements < target

    while st <= end:
        mid = st + (end - st) // 2

        if arr[mid] >= target:
            ans = mid
            end = mid - 1  # search left
        else:
            st = mid + 1   # search right

    return ans

arr = [1, 2, 3, 4, 5, 6, 7, 8]
target = 7
print(lowerboundbinarysearch(arr, target))
