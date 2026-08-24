class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i = len(a) - 1
        j = len(b) - 1
        carry = 0
        res = []
        
        while i >= 0 or j >=0 or carry:
            t = carry
            if i >= 0:
                t += int(a[i])
                i -= 1

            if j >= 0:
                t += int(b[j])
                j -= 1    

            res.append(str(t % 2))
            carry = t // 2 
        return ''.join(res[::-1])