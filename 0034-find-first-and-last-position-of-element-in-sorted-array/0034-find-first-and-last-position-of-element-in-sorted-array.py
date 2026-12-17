class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def binaryserch(bias):
            ans=-1
            s=0
            e=len(nums)-1
            while s<=e:
                mid=(s+e)//2
                if nums[mid]>target:
                    e=mid-1
                elif nums[mid]<target:
                    s=mid+1
                else:
                    ans=mid
                    if bias==True:
                        s=mid+1
                    else:
                        e=mid-1
            return ans
        return [binaryserch(False),binaryserch(True)]
        