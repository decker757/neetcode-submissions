class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(i, cur):
            if len(cur) == len(nums):
                res.append(cur[:])

            for n in nums:
                if n in cur:
                    continue
                cur.append(n)
                backtrack(i + 1, cur)
                cur.pop()

        backtrack(0, [])
        return res
