from collections import defaultdict


class Solution:

    def characterReplacement(self, s: str, k: int) -> int:
        # Sliding window [l, r] representing the current substring being tested.
        # Invariant: we want the longest window where (window_len - max_freq) <= k,
        # meaning we only need to replace non-dominant characters and have at most k left.
        freqMap = defaultdict(int)
        maxFreqInWindow = 0
        maxLen = 0
        l = 0

        # MISTAKE 1 FIXED: Previously, `freqMap[s[r]] += 1` ran at the top of a
        # `while l < lenString` loop even when `r` stayed put, double-counting `s[r]`
        # on later iterations. Advancing `r` with a `for` loop ensures each index `r`
        # is added to `freqMap` exactly once.
        for r in range(len(s)):
            curr = s[r]
            freqMap[curr] += 1

            # Track the highest frequency of a single character seen in a valid window.
            # Revisit tip: even if `freqMap[s[l]]` drops when shrinking `l`, a smaller
            # `maxFreqInWindow` can't produce a new best `maxLen` on its own because the
            # window is shrinking; `maxLen` only grows when `maxFreqInWindow` increases.
            maxFreqInWindow = max(maxFreqInWindow, freqMap[curr])

            # If more than `k` characters need replacement, shrink from the left until valid.
            while (r - l + 1) - maxFreqInWindow > k:
                freqMap[s[l]] -= 1
                l += 1

            # MISTAKE 2 FIXED: Previously, `maxLen` was only updated inside
            # `if isValid and r < lenString - 1:`, which missed valid windows ending at
            # the last index (e.g., `s = "ABAB", k = 2` at `r = 3`). Updating `maxLen`
            # here after any necessary shrinking captures every valid window.
            maxLen = max(maxLen, r - l + 1)

        return maxLen