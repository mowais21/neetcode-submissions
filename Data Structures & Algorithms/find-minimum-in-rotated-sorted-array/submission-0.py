class Solution:
    def findMin(self, nums: List[int]) -> int:
        # i -> (i + k) % n
        # the original array has been rotated k times, we don't know k
        # we want to perform a binary search on the rotated array
        # finding the minimum means finding the pivot point  

        # 1,2,3,4,5,6 -4-> 3,4,5,6,1,2
        # (3),4,|5|,6,1,(2) -> left is sorted, right is not sorted, search right
        # 3,4,(5),|6|,1,(2) -> left is sorted, right isn't
        # 3,4,5,(6),|1|,(2)

        l = 0
        r = len(nums) - 1

        while l < r:
            if nums[l] <= nums[r]:
                return nums[l]
            else:
                mid = l + (r - l) // 2

                # one half is sorted, the other isn't. search the unsorted array.
                if nums[l] <= nums[mid]:
                    l = mid + 1
                else:
                    r = mid

        return nums[l]
            