class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pair_index = {}

        for i, num in enumerate(nums): 
            if target - num in pair_index: 
                return [pair_index[target - num], i]
            pair_index[num] = i