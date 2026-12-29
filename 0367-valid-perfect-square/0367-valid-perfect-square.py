class Solution(object):
    def isPerfectSquare(self, x):
        """
        :type num: int
        :rtype: bool
        """
        if x < 2:
            return True
        left , right = 1,x //2
        while left <= right:
            mid = left + (right-left)//2
            if mid * mid == x:
                return True
            if mid * mid < x:
                ans = mid
                left = mid + 1
            else:
                right = mid - 1
        return ans * ans == x