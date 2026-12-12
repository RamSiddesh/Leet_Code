class Solution(object):
    def dailyTemperatures(self, temperatures):

        stack = []
        out = [0]*len(temperatures)
        
        for i in range(len(temperatures)-1,-1,-1):
            cur_temp = temperatures[i]

            while stack and cur_temp >= temperatures[stack[-1]]:
                stack.pop()

            if stack:
                out[i] = stack[-1] - i
            
            stack.append(i)

        return out

            
        