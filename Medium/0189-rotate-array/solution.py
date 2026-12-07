class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        def rotate(s,e,list):
            while s<e:
                list[s]=list[s]^list[e]
                list[e]=list[s]^list[e]
                list[s]=list[s]^list[e]
                s+=1
                e-=1
            return list
        nums[:]=nums[::-1]
        k=k%len(nums)
        rotate(0,k-1,nums)
        print(rotate(k,len(nums)-1,nums))
        return nums
