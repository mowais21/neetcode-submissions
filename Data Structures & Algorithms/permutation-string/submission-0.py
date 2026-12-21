class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        freq_s1 = [0] * 26
        freq_win = [0] * 26

        for i in range(n1):
            freq_s1[ord(s1[i]) - ord('a')] += 1
            freq_win[ord(s2[i]) - ord('a')] += 1

        if freq_win == freq_s1:
            return True

        for r in range(n1, n2):
            freq_win[ord(s2[r]) - ord('a')] += 1
            freq_win[ord(s2[r - n1]) - ord('a')] -= 1
            if freq_win == freq_s1:
                return True

        return False