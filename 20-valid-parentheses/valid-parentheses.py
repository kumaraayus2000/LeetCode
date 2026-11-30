class Solution:
    def isValid(self, s: str) -> bool:
        
        s1 = []

        for c in s:
            if c=='[' or c=='{' or c=='(':
                s1.append(c)
            elif s1:
                if c == '}' and s1[-1]=='{':
                    s1.pop()
                elif c==']' and s1[-1]=='[':
                    s1.pop()
                elif c==')' and s1[-1]=='(':
                    s1.pop()
                else:
                    return False
            else:
                return False

        if s1:
            return False
        
        return True
