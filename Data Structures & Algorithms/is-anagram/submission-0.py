class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen={}
        seen1={}
        for i in range(len(s)):
            if s[i] not in seen:
                seen[s[i]]=1
            else:
                seen[s[i]]+=1
        for i in range(len(t)):
            if t[i] not in seen1:
                seen1[t[i]]=1
            else:
                seen1[t[i]]+=1
        if seen==seen1:
            return True
        return False

