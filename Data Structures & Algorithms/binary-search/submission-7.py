class Solution:
    def search(self, nums: List[int], target: int) -> int:
        arr = nums

        while (len(arr) > 0):
            l = len(arr)
            middle = int(l/2)
            if (arr[middle] > target):
                arr = arr[0:middle]
            elif (arr[middle] < target):
                arr = arr[middle+1:]
            elif (arr[middle] == target):
                return nums.index(target)
        
        return -1
            