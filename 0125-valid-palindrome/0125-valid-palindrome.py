class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        clean = ""
        for i in s:
            if i.isalnum():
                clean += i.lower()
        return clean[:]==clean[::-1]