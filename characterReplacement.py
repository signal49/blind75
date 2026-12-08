# LC 424. Longest Repeating Character Replacement
# https://leetcode.com/problems/longest-repeating-character-replacement/

from collections import defaultdict


class Solution:
    # Pattern: Sliding Window, longest valid (template 3) -- O(n) time / O(1) space
    def characterReplacement(self, s: str, k: int) -> int:
        counts = defaultdict(int)
        left = ans = max_freq = 0
        for right, ch in enumerate(s):
            counts[ch] += 1
            max_freq = max(max_freq, counts[ch])
            # chars to replace = window size - most common char count
            while (right - left + 1) - max_freq > k:
                counts[s[left]] -= 1
                left += 1
            # (max_freq may be stale after shrinking -- that's fine: the answer
            #  only grows when a genuinely larger max_freq appears)
            ans = max(ans, right - left + 1)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.characterReplacement("ABAB", 2) == 4
    assert sol.characterReplacement("AABABBA", 1) == 4
    assert sol.characterReplacement("A", 0) == 1
    print("all tests passed")
