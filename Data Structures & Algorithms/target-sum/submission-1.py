from functools import cache

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        @cache
        def helper(idx, remainder):
            if (idx == len(nums)):
                if (remainder == 0):
                    return 1
                return 0
            return helper(idx+1, remainder + nums[idx]) + helper(idx+1, remainder - nums[idx])
        return helper(0, target)
