##Simple Binary Search

def simplebinarysearch(arr,target):
    st=0
    n=len(arr)-1
    end=n-1

    while st<=end:
        mid=st+(end-st)//2

        if arr[mid]<target:
            st=mid+1
        elif arr[mid]>target:
            end=mid-1
        else:
            return mid
    return -1

arr=[1,2,3,4,5,6,7,8]
target=7
print(simplebinarysearch(arr,target))
