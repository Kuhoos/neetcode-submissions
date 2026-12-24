class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n!=1:
            if n in seen:
                return False
            seen.add(n)
            tot=0
            while n>0:
                digit=n%10
                tot+=digit**2
                n=n//10
            n=tot
        return True
