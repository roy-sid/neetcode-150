class Solution:
    def isValid(self, s: str) -> bool:
        n = len(s)
        stack = []
        for i in range (n):
            # if open bracket then append to stack
            if s[i] == '(' or s[i] == '{' or s[i] == '[':
                stack.append(s[i])
            else:
                #close bracket (check 3 cases)
                #1. stack cant be empty ')' isse start nhi hoga
                if len(stack) == 0:
                    return False
                #now stack ka top element nikal ke rkho to match
                last = stack.pop()
                #2. check if jo close bracket hai vo ek dum latest open se match ho rha hai ki nhi
                if  s[i] == ')' and last == '(' or s[i] == '}' and last == '{'or s[i] == ']' and last == '[' :
                    continue
                else:
                    return False
        return len(stack) == 0
            

                
        