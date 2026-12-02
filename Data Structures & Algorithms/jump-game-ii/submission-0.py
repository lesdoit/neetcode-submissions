class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {} 

        def dp(i):
            if i >= n-1: 
                return 0
            if i in memo: 
                return memo[i]
            ans = float('inf')
            for j in range(1, nums[i]+1):
                if i + j >= n-1: 
                    ans = 1 
                    break 
                else: 
                    ans = min(ans, 1 + dp(i+j))
            memo[i] = ans 
            return ans 
        
        return dp(0)
            
