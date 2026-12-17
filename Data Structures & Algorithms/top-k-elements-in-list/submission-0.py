class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums=sorted(nums)
        i=0
        n=len(nums)
        seen=[]
        while i<n:
            j=i
            while j<n and nums[i]==nums[j]:
                j+=1
            freq=j-i
            seen.append([freq,nums[i]])
            i=j
        seen.sort(reverse=True)
        return [num for freq,num in seen[:k]]