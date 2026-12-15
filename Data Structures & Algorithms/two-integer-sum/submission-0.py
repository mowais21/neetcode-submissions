class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums: array of integers
        # target: the total sum we are concerned about
        # goal: find ind i,j such that nums[i] + nums[j] = target
        # assumption: there is 1 unique answer, which always exists

        # ------------
        # Naive way: For each i, need to search for each j. O(n*m)
        # Better: Create a hashmap once, store the indices for each char. Each char can be present twice, so we should store an array of indices for each character

        indMap = {}

        # Fill in the array
        for i in range(len(nums)):
            num = nums[i]

            if num not in indMap:
                indMap[num] = [i]
            else:
                indMap[num].append(i)
        
        # For each index i, see if target - x exists in the array. If it does, j is one of the elements in the array
        for i in range(len(nums)):
            current = nums[i]
            other = target - current

            if other not in indMap: # Other doesn't exist
                continue
            elif current == other and len(indMap[other]) == 1: # i == j, skip
                continue
            elif current == other: # both numbers are the same, order of insertion implies the indices are in order
                return [indMap[current][0], indMap[current][1]]
            else:
                j = indMap[other][0]

                if i < j:
                    return [i, j]
                else:
                    return [j, i]




        return [-1, -1]
            
