class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums=set(nums)
        curr_count=1
        max_count=1
        for num in nums:
            if num-1 not in nums:
                curr_count=1
                next_num=num+1
                while next_num in nums:
                    curr_count+=1
                    next_num+=1
                max_count=max(max_count,curr_count)
        return max_count

