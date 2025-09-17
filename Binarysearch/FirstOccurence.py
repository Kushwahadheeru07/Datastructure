def firstOccurance(arr,target):

    low=0
    high=len(arr)-1
    res=-1

    while low<=high:

        mid=low+(high-low)//2

        if target>arr[mid]:
            low=mid+1

        elif target<arr[mid]:
            high=mid-1


        else:
            res=mid
            high=mid-1
    return res


arr=[1,2,3,4,5,5,6,7,8]
print(firstOccurance(arr,5))
    