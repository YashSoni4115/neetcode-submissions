class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = set(['+', '-', '*', '/'])

        stack = []

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                t1, t2 = stack.pop(), stack.pop()
                if token == "+":
                    result = t1 + t2
                if token == "-":
                    result = t2 - t1
                if token == "*":
                    result = t2 * t1
                if token == "/":
                    result = int(t2 / t1)
                stack.append(result)
        
        return stack[0]