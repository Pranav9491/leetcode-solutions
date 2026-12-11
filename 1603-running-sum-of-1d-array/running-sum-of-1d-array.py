class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        n=len(nums)
        summ=0
        for i in range(1,n):
            nums[i]=nums[i-1]+nums[i]
        return nums