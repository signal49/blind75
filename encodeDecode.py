# LC 271. Encode and Decode Strings (Premium)
# https://leetcode.com/problems/encode-and-decode-strings/
# Free version: https://neetcode.io/problems/string-encode-and-decode

from typing import List


class Codec:
    # Pattern: length-prefix encoding -- O(n) time / O(1) extra space
    def encode(self, strs: List[str]) -> str:
        # "4#neet4#code" -- the length says exactly how many chars to read,
        # so '#' or digits inside a string can't confuse the decoder
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        res, i = [], 0
        while i < len(s):
            j = i
            while s[j] != "#":  # read the length digits
                j += 1
            length = int(s[i:j])
            start = j + 1
            res.append(s[start : start + length])
            i = start + length
        return res


if __name__ == "__main__":
    c = Codec()
    for case in [["neet", "code", "love", "you"], ["we", "say", ":", "yes"], [], [""], ["a#b", "12#", "#"]]:
        assert c.decode(c.encode(case)) == case, case
    print("all tests passed")
