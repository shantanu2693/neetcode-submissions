class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)
        length, longest_length = 0,0
        
        for num in set_nums:
            if ((num-1) not in set_nums):
                length = 1
                while ((num+length) in set_nums):
                    length += 1
                longest_length = max(length,longest_length)

        return longest_length            
