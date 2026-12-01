class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        hashmap = {}
        out = []

        for i in nums2:
            while stack and i > stack[-1]:
                small = stack.pop()
                hashmap[small] = i
            stack.append(i)

        
        for i in nums1:
            out.append(hashmap.get(i,-1))

        return out


        