class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=[]
        curr=0
        for t in s:
            if t in l:
                idx=l.index(t)
                l=l[idx+1:]
            l.append(t)
            curr=max(len(l),curr)
        return curr