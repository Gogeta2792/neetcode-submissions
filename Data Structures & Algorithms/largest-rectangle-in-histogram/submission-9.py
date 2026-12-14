class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for i, h in enumerate(heights):
            start = i
            while stack and h < stack[-1][1]:
                idx, height = stack.pop()
                area = (i - idx) * height
                max_area = max(area, max_area)
                start = idx
            stack.append([start, h])
        
        while stack:
            i, h = stack.pop()
            area = (len(heights) - i) * h
            max_area = max(area, max_area)
        
        return max_area