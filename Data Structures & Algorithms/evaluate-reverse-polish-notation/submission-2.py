class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        def isOperator(t: str):
            if t == "+" or t == "-" or t == "*" or t == "/":
                return True
            return False

        def performOperation(l: int, r: int, op: str) -> int:
            if op == '+':
                return r + l
            elif op == '-':
                return l - r
            elif op == '*':
                return r * l
            else:
                if l == 0:
                    return 0
                else:
                    return l / r


        for t in tokens:
            if not isOperator(t):
                stack.append(int(t))
            else:
                operator = t

                r = stack.pop()
                l = stack.pop()

                res = performOperation(l, r, operator)
                stack.append(int(res))
        
        return stack.pop()