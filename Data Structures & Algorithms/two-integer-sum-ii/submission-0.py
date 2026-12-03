class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        pair = {}

        for i, num in enumerate(numbers): 
            if target - num in pair: 
                return [pair[target - num] + 1, i + 1]
            pair[num] = i
