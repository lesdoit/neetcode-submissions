class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) - sum(cost) < 0: 
            return -1 
        
        cur = 0
        ans = 0
        for i in range(len(gas)):
            cur += (gas[i] - cost[i]) 
            if cur < 0: 
                cur = 0
                ans = i + 1 
        
        return ans 
            

