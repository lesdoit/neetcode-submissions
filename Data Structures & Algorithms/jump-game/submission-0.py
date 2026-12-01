class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # dp(i): can you reach end from i? 
        # transitions: 
        # dp(i) = true if nums[i] < k and dp(k+i) is true for i<k<n-1
        # dp(i) = true if nums[i] >= (n-i) 
        
        n = len(nums)
        memo = {}

        def dp(i):
            if i >= n-1: return True
            if i in memo: return memo[i]

            for j in range(nums[i], 0, -1):
                if (i + j >= (n-1)) or (dp(i + j)): 
                    memo[i] = True
                    return True
            memo[i] = False
            return False
        
        return dp(0)