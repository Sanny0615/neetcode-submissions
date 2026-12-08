class Solution:
    def isValid(self, s: str) -> bool:
        st=[]
        if len(s)%2 != 0:
            return False
        for i in s:
            if i in "([{":
                st.append(i)
            elif i == ")":
                if bool(st) and st[-1] == "(":
                    st.pop()
                else:
                    return False
            elif i == "]":
                if bool(st) and st[-1] == "[" :
                    st.pop()
                else:
                    return False
            elif i == "}":
                if bool(st) and st[-1] == "{":
                    st.pop()
                else:
                    return False
        if not len(st):
            return True
        else:
            return False


        