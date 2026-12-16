class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = {}

        res = 0
        l = 0
        r = 0

        while r < len(s):
            curr = s[r]

            if curr in charSet:
                l = max(l, charSet[curr] + 1)

            charSet[curr] = r
            curLen = r - l + 1
            res = max(curLen, res)
            r += 1

        return res