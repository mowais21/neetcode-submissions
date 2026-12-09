class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpenMap = {
            "}": "{",
            "]": "[",
            ")": "("
        }

        stack = []
        # stack operations
        # insert(i)
        # pop()

        for ch in s:
            if ch in ["(", "[", "{"]:
                # if starting bracket, push to stack
                stack.append(ch)
            else:
                # ending character
                if len(stack) == 0:
                    return False
                potentialStart = stack.pop()
                matches = closeToOpenMap[ch] == potentialStart
                if not matches:
                    return False

        if len(stack) > 0:
            return False

        return True
                
