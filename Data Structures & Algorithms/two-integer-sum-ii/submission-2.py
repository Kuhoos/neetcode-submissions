class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i=0
        j=len(numbers)-1
        while i<j:
            r=numbers[i]+numbers[j]
            if target==r:
                return [i+1,j+1]
            elif target>r:
                i+=1
            else:
                j-=1
