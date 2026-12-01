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
        memo = {}
        def dp(i): 
            if i == 0: return nums[i]
            if i in memo: return memo[i]
            ans = max(nums[i], nums[i] + dp(i-1))
            memo[i] = ans
            return ans
        
        ans = float('-inf')
        for i in range(n):
            ans = max(ans, dp(i))
        return ans