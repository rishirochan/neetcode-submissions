class Solution:
    def isValid(self, s: str) -> bool:
        parans = {'}': '{', ')': '(', ']': '['}
        stack = []

        for p in s:
            if p in parans:
                if not stack or stack[-1] != parans[p]:
                    return False
                stack.pop()
            else:
                stack.append(p)
        return not stack