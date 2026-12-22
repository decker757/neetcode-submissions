class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        st = []
        """
            position = [4, 1] -> [6, 9]
            speed = [2, 3]
            time taken to reach 10 -> [3, 3]
            target = 10
        """

        sorted_ls = sorted(zip(position, speed), reverse=True)
        for p, s in sorted_ls:
            time = (target - p) / s
            if not st or time > st[-1]:
                st.append(time)
        return len(st)

            