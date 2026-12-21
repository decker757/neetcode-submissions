class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        maxLeft = [0] * n
        maxRight = [0] * n
        minLR = [0] * n

        for i in range(1, n):
            maxLeft[i] = max(height[i - 1], maxLeft[i - 1])
        for i in range(n - 2, -1, -1):
            maxRight[i] = max(height[i + 1], maxRight[i + 1])
        for i in range(n):
            minLR[i] = min(maxLeft[i], maxRight[i])

        res = 0
        for i in range(n):
            if minLR[i] >= height[i]:
                res += minLR[i] - height[i]

        return res