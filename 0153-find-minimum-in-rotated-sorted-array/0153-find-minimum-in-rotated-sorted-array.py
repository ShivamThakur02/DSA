class Solution:
    def findMin(self, nums: list[int]) -> int:
        l, r = 0, len(nums)-1
        res = []

        while l <= r:
            mid = (l+r)//2

            if nums[l] <= nums[mid]:
                res.append(nums[l])
                l = mid+1
            else:
                res.append(nums[mid])
                r = mid-1

        return min(res)