class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_p = max(piles)
        l = 1
        res = max_p
        while l <= max_p:
            k = (l + max_p) // 2
            time = 0
            for p in piles:
                time += math.ceil(p/k)
            
            if time <= h:
                res = k
                max_p = k - 1
            else:
                l = k + 1
        
        return res
        