class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        low = high = sum = 0 
        n = len(nums)
        res = float('inf')
        while high < n:
            sum += nums[high]
            
            while sum >= target:
                length = high - low + 1
                res = min(res,length)
                sum -= nums[low]
                low += 1
            high +=1
        return 0 if res == float('inf') else res