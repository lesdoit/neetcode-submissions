class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n = len(s)
        
        idx = defaultdict(list)
        
        for i, ch in enumerate(s):
            idx[ch].append(i)
        


        res = []
        i = 0
        while i < n:
            start = i
            end = idx[s[i]][-1]
            if start == end:
                res.append(1)
            else:
                while i < end:
                    end = max(end, idx[s[i]][-1])
                    i+=1
                res.append(end - start + 1)
            i = end + 1
        return res