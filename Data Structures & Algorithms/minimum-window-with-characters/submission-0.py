class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""
        countT={}
        seen={}

        i=0
        have=0
        minLen=float("inf")
        result=""

        for char in t:
            countT[char] = countT.get(char, 0) + 1
        need=len(countT)

        for j in range(len(s)):
            seen[s[j]]=seen.get(s[j],0)+1

            if s[j] in countT and seen[s[j]] == countT[s[j]]:
                have+=1

            while have==need:
                curr_len=j-i+1

                if curr_len<minLen:
                    minLen=curr_len
                    result=s[i:j+1]

                seen[s[i]]-=1

                if s[i] in countT and seen[s[i]]<countT[s[i]]:
                    have-=1
                i+=1
        return result


