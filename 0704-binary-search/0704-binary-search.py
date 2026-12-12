class Solution:
    def search(self, arr: list[int], target: int) -> int:
        s,e=0,len(arr)-1
        while s<=e:
            mid=(s+e)//2
            if arr[mid]==target:
                return mid
            elif arr[mid]>target:
                e=mid-1
            else:
                s=mid+1
        return -1
        