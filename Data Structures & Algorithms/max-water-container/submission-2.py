class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        j=len(heights)-1
        curr=0
        max_sum=0
        while i<j:
            curr=min(heights[i],heights[j])*(j-i)
            max_sum=max(max_sum,curr)
            if heights[i]<heights[j]:
                i+=1
            else:
                j-=1
        return max_sum