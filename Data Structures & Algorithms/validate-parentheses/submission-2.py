class Solution:
    def isValid(self, s: str) -> bool:
        '''
        Input: s = "[]"
                     ^
        stack: []
        '''
        parentheses = {'(':')','[':']','{':'}'}
        st = deque()
        for ch in s:
            if ch in parentheses.keys():
                st.append(ch)
                continue 
            if not st: #check if empty
                return False
            if ch == parentheses[st[-1]]:
                st.pop()
            else:
                return False    
        if not st:
            return True
        return False