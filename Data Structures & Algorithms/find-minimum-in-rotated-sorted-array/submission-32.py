class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
            [1, 2, 3, 4, 5 ,6]
            [6, 1, 2, 3, 4, 5]
            [5, 6, 1, 2, 3, 4]
            [4, 5, 6, 1, 2, 3]
            [3, 4, 5, 6, 1, 2]
            [2, 3, 4, 5, 6, 1]

            nums[l] > nums[r] -> arr is rotated

        """

        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[l] > nums[r]:
                if nums[m] > nums[r]:
                    l = m + 1
                else:
                    r = m
            else:
                return nums[l]
        
        return nums[l]