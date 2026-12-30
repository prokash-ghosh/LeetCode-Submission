class Solution(object):
    def getRow(self, rowIndex):
        """
        :type rowIndex: int
        :rtype: List[int]
        """
        n = rowIndex+1
        result = []
        for i in range(n):
            row = [1] * (i + 1)
            result.append(row)
        for i in range(n):
            for j in range(1,i):
                result[i][j]=result[i-1][j]+result[i-1][j-1]
        return result[n-1]