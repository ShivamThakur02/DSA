class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        low,high=0,len(matrix)-1
        while low<=high:
            row=(low+high)//2
            if matrix[row][0]>target:
                high=row-1
            elif matrix[row][-1]<target:
                low=row+1
            else:
                break
        if high<low:
            return False
        l,r=0,len(matrix[0])-1
        while l<=r:
            mid=(l+r)//2
            if matrix[row][mid]==target:
                return True
            elif matrix[row][mid]<target:
                l=mid+1
            else:
                r=mid-1
        return False
        