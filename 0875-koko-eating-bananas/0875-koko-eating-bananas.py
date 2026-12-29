class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        res_max=[]
        l,r=1,max(piles)
        while l<=r:
            res=0
            mid=(l+r)//2
            for i in piles:
                res+=math.ceil(i/mid)
            if res<=h:
                res_max.append(mid)
                r=mid-1
            else:
                l=mid+1
        return min(res_max)

    