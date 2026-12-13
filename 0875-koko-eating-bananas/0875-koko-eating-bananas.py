class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        ran=max(piles)
        l,r=1,ran
        res_arr=[]
        while l<=r:
            mid=(l+r)//2
            res=0
            for i in piles:
                res+=math.ceil(i/mid)
            if res<=h:
                res_arr.append(mid)
                r=mid-1
            else:
                l=mid+1
        return min(res_arr)
            
                
        