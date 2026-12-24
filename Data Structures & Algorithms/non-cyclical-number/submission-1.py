class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n!=1:
            if n in seen:
                return False
            seen.add(n)
            tot=0
            while n>0:
                dig=n%10
                tot+=dig**2
                n=n//10
            n=tot
        return True