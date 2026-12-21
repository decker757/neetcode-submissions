class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []

        for t in tokens:
            if t not in {"+", "-", "*", "/"}:
                st.append(int(t))
            else:
                second = st.pop()
                first = st.pop()
                if t == "+": st.append(first + second)
                elif t == "-": st.append(first - second)
                elif t == "/": st.append(int(first / second))
                elif t == "*": st.append(first * second)
        
        return st[0]
                