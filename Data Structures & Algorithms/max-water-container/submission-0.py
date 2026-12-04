class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = len(heights)
        max_water_area = 0
        start = 0
        end = l - 1
        while (start < end):
            water_height = min(heights[start],heights[end])
            water_width = end - start
            water_area = water_height * water_width

            max_water_area = max(water_area, max_water_area)

            if (heights[start] < heights[end]):
                start += 1
            else:
                end -= 1

        return max_water_area