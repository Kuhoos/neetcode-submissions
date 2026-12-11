class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i=0
        j=1
        n=len(nums)
        while i<n-1:
            if nums[i]+nums[j]==target:
                return [i,j]
            else:
                j+=1
                if j==n:
                    i+=1
                    j=i+1
        