import operator as op
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st=[]
        ops={
            '+':op.add,
            '-':op.sub,
            '*':op.mul,
            '/':op.truediv
        }

        for t in tokens:
            if t in ops:
                a=st.pop()
                b=st.pop()
                x=ops[t](b,a)
                if t=='/':
                    x=int(x)
                st.append(x)
            else:
                st.append(int(t))
        return st[0]
            

        