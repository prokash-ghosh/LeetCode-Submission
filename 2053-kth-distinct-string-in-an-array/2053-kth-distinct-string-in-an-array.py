class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        freq = {}
        for item in arr:
            freq[item] = freq.get(item, 0) + 1
        count = 0
        for item in arr:
            if freq[item]==1:
                count += 1
                if count == k:
                    return item
        return ""