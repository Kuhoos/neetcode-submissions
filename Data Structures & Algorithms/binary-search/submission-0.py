class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target not in nums:
            return -1
        count=0
        for i in range(len(nums)):
            if nums[i]!=target:
                count+=1
            else:
                return count
