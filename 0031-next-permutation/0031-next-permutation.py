class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        index = -1
        #finding the pivot element
        for i in range(n-2,-1,-1):
            if nums[i]<nums[i+1]:
                index = i
                break
        #find next greater and swap
        if index != -1:
            for j in range(n-1,index,-1):
                if nums[j]> nums[index]:
                    swap_index = j
                    nums[index],nums[swap_index] = nums[swap_index],nums[index]
                    break
        #reverse the remaining
        nums[index+1:] = nums[index+1:][::-1]
        return nums