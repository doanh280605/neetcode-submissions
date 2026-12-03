class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1 # minimum amount of banana koko can eat
        right = max(piles) # maximum amount of banana koko can eat

        res = right

        while left <= right: 
            mid = (left + right) // 2 # middle value represent the middle amount of banana koko can eat
            hours = 0

            for pile in piles: 
                hours += math.ceil(pile / mid)
            
            if hours <= h: 
                res = min(res, mid)
                right = mid - 1
            else: 
                left = mid + 1
        return res