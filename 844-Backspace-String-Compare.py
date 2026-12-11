class Solution(object):
    def backspaceCompare(self, s, t):
        stack1 = []
        for i in range(len(s)):
            if s[i] != "#":
                stack1.append(s[i])
            else:
                if stack1:
                    stack1.pop(-1)

        stack2 = []
        for i in range(len(t)):
            if t[i] != "#":
                stack2.append(t[i])
            else:
                if stack2:
                    stack2.pop(-1)
        
        if stack1 == stack2:
            return True
        return False
        