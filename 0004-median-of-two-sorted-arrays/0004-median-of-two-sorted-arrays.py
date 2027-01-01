class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        a,b=nums1,nums2
        total=len(a)+len(b)
        if len(a)>len(b):
            a,b=b,a
        l,r=0,len(a)-1
        while True:
            mid1=(l+r)//2
            mid2=(total//2)-mid1-2
            aleft=a[mid1] if mid1>=0 else float("-infinity")
            aright=a[mid1+1] if (mid1+1)<len(a) else float("infinity")
            bleft=b[mid2] if mid2>=0 else float("-infinity")
            bright=b[mid2+1] if (mid2+1)<len(b) else float("infinity")
            if aleft<=bright and bleft<=aright:
                if total%2==0:
                    return (max(aleft,bleft)+min(aright,bright))/2
                if total%2!=0:
                    return min(aright,bright)
            elif aleft>bright:
                r=mid1-1
            else:
                l=mid1 +1
            