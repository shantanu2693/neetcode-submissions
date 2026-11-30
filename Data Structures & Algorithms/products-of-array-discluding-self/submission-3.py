class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_multiples = [1] * len(nums)
        right_multiples = [1] * len(nums)
        final_list = [None] * len(nums)

        left_multiples[0] = nums[0]
        
        for i in range(1,len(nums)-1):
            left_multiples[i] = left_multiples[i-1] * nums[i]

        
        right_multiples[len(nums)-1] = nums[len(nums) - 1]
        
        for j in range(len(nums)-2,0,-1):
            right_multiples[j] = right_multiples[j+1] * nums[j]

        for k in range(len(nums)):
            if (k == 0):
                final_list[k] = right_multiples[k+1]
            elif (k == (len(nums)-1)):
                final_list[k] = left_multiples[k-1]
            else:
                final_list[k] = left_multiples[k-1] * right_multiples[k+1]

        return final_list
               