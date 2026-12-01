class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # similar to a DP problem - maximum product subarray

        # main observation: if including current number makes
        # sum less 
        # than max seen so far, then start a new one from there 

        # dp(i) = max sum of subarray ending at i 
        # transition: 
        # dp(i) = max(nums[i], nums[i] + dp(i-1))
        n = len(nums)
        ans = float('-inf')
        running = 0
        for i in range(n):
            running = max(nums[i], nums[i] + running)
            ans = max(ans, running)
        return ans
        