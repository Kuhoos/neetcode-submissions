class Solution:
    def findMin(self, nums: List[int]) -> int:
        min_el=float('inf')
        for i in range(len(nums)):
            if nums[i]<min_el:
                min_el=nums[i]
        return min_el