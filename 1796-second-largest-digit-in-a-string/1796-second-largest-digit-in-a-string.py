class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        nums = set()
        for ch in s:
            if ch.isdigit():
                nums.add(int(ch))

        if len(nums) < 2:
            return -1
        largest = -1
        second_largest = -1
        for item in nums:
            if item > largest :
                second_largest = largest
                largest = item
            elif item > second_largest and item < largest:
                second_largest = item 
        return second_largest