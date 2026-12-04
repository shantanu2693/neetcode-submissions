class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)

        start = 0
        end = len(sorted_nums) - 1
        final_result = []

        for i in range(len(sorted_nums)):
            target = sorted_nums[i]
            target = (-1)*target
            start = i + 1
            end = len(sorted_nums) - 1

            while (start < end):
                current_sum = sorted_nums[start] + sorted_nums[end]

                if (current_sum > target):
                    end -= 1
                elif (current_sum < target):
                    start += 1
                else:
                    final_result.append([sorted_nums[i],sorted_nums[start],sorted_nums[end]])
                    start += 1

        seen = set()
        unique_list = []
        for sublist in final_result:
            key = tuple(sorted(sublist))
            if key not in seen:
                seen.add(key)
                unique_list.append(sublist)

        return unique_list    
