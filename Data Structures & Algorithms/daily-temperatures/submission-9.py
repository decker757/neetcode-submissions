class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        st = []
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while st and st[-1][1] < t:
                idx, _  = st.pop()
                res[idx] = i - idx
            st.append((i, t))
        return res