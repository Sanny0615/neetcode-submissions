class Solution:
    def isValid(self, s: str) -> bool:
        pairs={']':'[','}':'{',')':'('}
        st=[]
        for i in s:
            if i in pairs.values():
                st.append(i)
            elif st and pairs[i] == st[-1]:
                st.pop()
            else:
                return False
        return not st
        