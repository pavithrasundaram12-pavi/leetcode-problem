class Solution(object):
    def maxProduct(self,nums):
        num=[abs(i)for i in nums]
        num.sort()
        return abs(num[-1]*num[-2]*(10**5))