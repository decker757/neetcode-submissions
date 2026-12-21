class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        bracket_map = {")": "(", "]": "[", "}": "{"}

        for ch in s:
            if ch == "(" or ch == "[" or ch == "{":
                st.append(ch)
            else:
                if (st and st[-1] != bracket_map[ch]) or not st:
                    return False
                else:
                    st.pop()
        
        return True if st == [] else False