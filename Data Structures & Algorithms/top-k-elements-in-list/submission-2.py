class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}
        for num in nums:
            if num not in freqMap:
                freqMap[num] = 1
            else:
                freqMap[num] += 1

        # print(freqMap)

        buckets = {}
        for key in freqMap:
            freq = freqMap[key]
            if freq not in buckets:
                buckets[freq] = [key]
            else:
                buckets[freq].append(key)

        # print(buckets)

        res = []
        freq = len(nums)
        while freq > 0:
            if freq in buckets:
                bucketFreqs = buckets[freq]

                for val in bucketFreqs:
                    res.append(val)

                    if len(res) == k:
                        return res

            freq -= 1


        return res