class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # anagram: same frequency of characters
        # each anagram should link to the same freqCount
        # we just need to maintain a freqMap, mapping freqCount to the sublists

        freqMap = {}

        def freqCount(strList):
            counts = [0] * 26

            for ch in strList:
                ind = ord(ch) - ord('a')
                counts[ind] += 1

            return tuple(counts)

        for curr in strs:
            key = freqCount(curr)

            # print("curr: ", curr)
            # print("key: ", key)

            if key not in freqMap:
                freqMap[key] = [curr]
            else:
                freqMap[key].append(curr)

        res = []

        for key in freqMap:
            values = freqMap[key]
            res.append(values)

        return res