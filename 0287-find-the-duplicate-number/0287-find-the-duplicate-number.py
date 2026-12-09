class Solution:
    def findDuplicate(self, arr: list[int]) -> int:
        l,r=0,0
        while True:
            l=arr[l]
            r=arr[arr[r]]
            if l==r:
                break
        l=0
        while True:
            l=arr[l]
            r=arr[r]
            if l==r:
                return l
        