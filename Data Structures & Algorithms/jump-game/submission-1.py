class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # dp(i): can you reach end from i? 
        # transitions: 
        # dp(i) = true if nums[i] < k and dp(k+i) is true for i<k<n-1
        # dp(i) = true if nums[i] >= (n-i) 
        
        n = len(nums)
        closest_reachable = n-1
        for i in range(n-2, -1, -1):
            if nums[i] >= (closest_reachable - i):
                closest_reachable = i
            
        
        return closest_reachable == 0