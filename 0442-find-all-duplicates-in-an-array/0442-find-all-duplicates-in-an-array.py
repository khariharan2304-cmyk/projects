class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        ans = []
        n = len(nums)
        for x in nums:
            x = abs(x)
            if nums[x-1]<0:
                ans.append(x)
            nums[x-1] *= -1
        return ans
        