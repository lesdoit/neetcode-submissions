class Solution:
    def checkValidString(self, s: str) -> bool:
        st1 = deque()
        st2 = deque()

        for i, ch in enumerate(s):
            if ch == '(':
                st1.append(i)
            elif ch == ')':
                if st1:
                    st1.pop()
                elif st2 and st2[-1] < i:
                    st2.pop()
                else:
                    return False
            else:
                st2.append(i)
        
        if not st1: return True
        while st1:
            if st2 and st2[-1] > st1[-1]: 
                st2.pop()
                st1.pop()
            else:
                return False
        return True