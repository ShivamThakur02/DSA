class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        res=0
        nearest_result=float("inf")
        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l,r=i+1,len(nums)-1
            while l<r:
                res=nums[i]+nums[l]+nums[r]
                if abs(res-target)<abs(nearest_result-target):
                    nearest_result=res
                if res==target:
                    return res
                if res<target:
                    l+=1
                else:
                    r-=1
        return nearest_result
                

                    

        