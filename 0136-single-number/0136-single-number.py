class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen = []
        for i in nums:
            if i not in seen:
                seen.append(i)
            else:
                seen.remove(i)
        return seen[0]