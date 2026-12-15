class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # A freqMap is an array
        # At index i, it holds the frequency of the character
        # Ordering starts with 'a' at index 0, ending with 'z' at index 25
        freqMap = []

        for i in range(26):
            freqMap.append(0)

        for ch in s:
            ind = self.fetchIndex(ch)
            freqMap[ind] += 1

        for ch in t:
            ind = self.fetchIndex(ch)
            freqMap[ind] -= 1

        for i in range(26):
            if freqMap[i] != 0:
                return False

        return True


    def fetchIndex(self, s: str) -> int:
        return ord(s) - ord('a')