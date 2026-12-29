class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        st =""
        for i in range(len(digits)):
            st+= str(digits[i])
        st = int(st)
        st +=1
        st = str(st)
        return [int(ch) for ch in st]