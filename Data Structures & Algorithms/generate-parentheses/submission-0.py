class Solution:
    def helper(self, n:int, op:int, cl:int, temp: List[str], res: List[str])->List[str]:
        if(op == n and cl == n):
            res.append("".join(temp))
            return

        #case of open paranthesis
        if(op<n):
            temp.append('(')
            self.helper(n,op+1,cl,temp,res)
            temp.pop()

        if(cl<op):
            temp.append(')')
            self.helper(n,op,cl+1,temp,res)
            temp.pop()
       


    def generateParenthesis(self, n: int) -> List[str]:
        temp = []
        res = []
        self.helper(n,0,0,temp,res)
        return res
        