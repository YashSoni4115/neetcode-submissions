class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {')': '(', '}': '{', ']': '['}

        stack = []

        for char in s:
            if char in mapping.values():
                stack.append(char)
            else:
                if len(stack) == 0:
                    return False
                elif mapping[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
        
        return True if len(stack) == 0 else False