
class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:

        n = len(nums)
        stack = []
        out = [-1] * n

        for i in range(2 * n):

            while stack and nums[i % n] > nums[stack[-1]]:
                index = stack.pop()
                out[index] = nums[i % n]

            if i < n:
                stack.append(i)

        return out
