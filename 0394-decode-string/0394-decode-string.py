class Solution:
    def decodeString(self, s: str) -> str:
        stack = []    
        k = 0
        curr_str = ""

        for char in s:
            if char.isdigit():
                k = k * 10 + int(char)
            elif char == '[':
                stack.append((curr_str, k))
                curr_str = ""
                k = 0
            elif char == ']':
                prev_str, num = stack.pop()
                curr_str = prev_str + (curr_str * num)
            else:
                curr_str += char

        return curr_str

