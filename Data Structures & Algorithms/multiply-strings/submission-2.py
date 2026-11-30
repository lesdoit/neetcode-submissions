class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if "0" in [num1, num2]:
            return "0"
        
        num1 = [int(x) for x in num1]
        num2 = [int(x) for x in num2]
        num1.reverse()
        num2.reverse()

        def add_helper(n1, n2):
            res = []
            if len(n1) < len(n2):
                n1, n2 = n2, n1
            
            carry = 0
            cur = 0
            for i, dig in enumerate(n1):
                cur = dig + carry
                if i < len(n2):
                    cur += n2[i]
                res.append(cur%10)
                carry = cur//10
            if carry:
                res.append(carry)
            return res
        
        running = []
        for i, dig in enumerate(num2):
            cur = [0]*i
            carry = 0
            for j, digit in enumerate(num1):
                ans_dig = dig * digit 
                ans_dig += carry
                cur.append(ans_dig%10)
                carry = ans_dig // 10
            if carry:
                cur.append(carry)
            
            running = add_helper(cur, running)
        
        return "".join(str(x) for x in reversed(running))
            


