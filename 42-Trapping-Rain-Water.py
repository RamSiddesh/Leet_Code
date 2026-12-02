class Solution:
    def trap(self, height: list[int]) -> int:
        stack = []
        water = 0
        n = len(height)

        for i in range(n):
            while stack and height[i] > height[stack[-1]]:

                floor = stack.pop()

                if not stack:
                    break

                left = stack[-1]
                right = i
                width = right - left - 1

                tall = (min(height[left],height[right]) - height[floor])

                water += tall * width

            stack.append(i)

        return water