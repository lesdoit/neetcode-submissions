class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        n = len(nums)
        closest_reachable = n-1
        for i in range(n-2, -1, -1):
            if nums[i] >= (closest_reachable - i):
                closest_reachable = i
            
        return closest_reachable == 0