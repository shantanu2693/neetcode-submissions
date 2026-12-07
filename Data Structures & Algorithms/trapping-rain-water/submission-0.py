class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        leftMax = [0] * len(height)
        rightMax = [0] * len(height)

        result = 0

        for i in range(1,len(height),1):
            leftMax[i] = max(leftMax[i-1],height[i-1])

        for j in range(len(height)-2,-1,-1):
            rightMax[j] = max(rightMax[j+1],height[j+1])

        for k in range(len(height)):
            diff = min(leftMax[k],rightMax[k]) - height[k]
            if (diff >= 0):
                result += diff
            else:
                continue

        return result
