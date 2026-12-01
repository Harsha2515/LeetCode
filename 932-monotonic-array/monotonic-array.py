class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        def inc(nums):
            for i in range(len(nums)-1):
                if nums[i]>nums[i+1]:
                    return False
            return True
        
        def dec(nums):
            for i in range(len(nums)-1):
                if nums[i]<nums[i+1]:
                    return False
            return True
        
        if inc(nums) or dec(nums):
            return True
        else:
            return False