class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0,len(nums)-1
        start,end = 0,len(nums)-1
        
        while (l < r):
            m = l + (r-l)//2
            if (nums[m] > nums[r]):
                l = m + 1
            elif (nums[m] < nums[r]):
                r = m 
            
        pivot = l

        if (target >= nums[pivot] and target <= nums[end]):
            l,r = pivot,end
        else:
            l,r = 0,pivot-1

        while (l <= r):
            m = l + (r-l)//2
            if (nums[m] > target):
                r = m - 1
            elif (nums[m] < target):
                l = m + 1
            else:
                return m
        
        return -1

                