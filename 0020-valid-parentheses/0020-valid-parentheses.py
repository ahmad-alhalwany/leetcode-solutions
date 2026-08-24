class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapdic = {")":"(" , "}":"{" , "]":"["}

        for i in s:
            if i in mapdic.values():
                stack.append(i)
            elif i in mapdic.keys():
                if not stack or mapdic[i] != stack.pop():
                    return False
        return not stack            

        