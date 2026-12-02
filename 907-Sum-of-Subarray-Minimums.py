class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        n = len(arr)
        stack = []
        res = [0] * n

        for i in range(n):
            while stack and arr[i] < arr[stack[-1]]:
                stack.pop()

            if stack:
                j = stack[-1]  
            else:
                j = -1

            res[i] = res[j] + (i - j) * arr[i]

            stack.append(i)
        
        return sum(res) % (10**9+7)
        
 

                



            


