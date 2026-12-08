class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        pairs = {")": "(", "]": "[", "}": "{"}
        for i in s:
            if i in "({[":
                st.append(i)
            elif i == ")":
                if st and st[-1] == pairs[i]:
                    st.pop()
                else:
                    return False
            elif i == "]":
                if st and st[-1] == pairs[i]:
                    st.pop()
                else:
                    return False
            elif i == "}":
                if st and st[-1] == pairs[i]:
                    st.pop()
                else:
                    return False
        return len(st)==0
