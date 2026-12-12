class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        j=0
        c=0
        maxs=0
        while j<len(nums):
            if nums[j]==1:
                c+=1
                j+=1
                maxs=max(maxs,c)
            else:
                c=0
                j+=1
        return maxs
