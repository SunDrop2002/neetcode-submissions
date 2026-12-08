class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in ["(","{","["]: 
                stack.append(c)
            if c in [")","}","]"]:
                if len(stack) == 0:
                    return False
                peak = stack[-1]
                if ((c == ")" and  peak == "(") or (c == "}" and peak == "{") or (c == "]" and peak == "[")) : 
                    stack.pop()
                
                else : 
                    return False
           
        return not (len(stack) > 0)

