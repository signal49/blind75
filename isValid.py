# LC 20. Valid Parentheses
# https://leetcode.com/problems/valid-parentheses/


class Solution:
    # Pattern: Stack, bracket matching (template 4) -- O(n) time / O(n) space
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for ch in s:
            if ch in pairs:  # closing bracket: must match the latest opener
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        return not stack  # leftover openers mean invalid


if __name__ == "__main__":
    sol = Solution()
    assert sol.isValid("()") is True
    assert sol.isValid("()[]{}") is True
    assert sol.isValid("(]") is False
    assert sol.isValid("([)]") is False
    assert sol.isValid("{[]}") is True
    assert sol.isValid("(") is False
    print("all tests passed")
