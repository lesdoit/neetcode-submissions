class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        num1l, num2l = len(num1), len(num2)
        if num2l > num1l:
            num1, num2 = num2, num1
            num1l, num2l = num2l, num1l
        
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
            res.append(carry)
            return res
        

        #print(f"ad hoc add: {add_helper([7, 8, 9], [9, 6])}")

        # long multiplication operation 
        # iterate over smaller number's digits
        carry = 0
        prev = []
        running = []
        for i, dig in enumerate(num2):
            cur = [0]*i
            for j, digit in enumerate(num1):
                ans_dig = dig * digit 
                ans_dig += carry
                cur.append(ans_dig%10)
                carry = ans_dig // 10
            cur.append(carry)
            carry = 0
            
            running = add_helper(cur, prev)
            
            prev = running
        
        running = running[::-1]
        cut = 0
        for i, dig in enumerate(running):
            if dig == 0:
                cut = i
            else: 
                break
        if cut == len(running) - 1:
            running = [0]
        else:
            running = running[cut+1:]
        running = [str(x) for x in running]
        return ''.join(running)
            


