class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)] 
        
        # add the nums from array to the hash table with their frequency
        for num in nums: 
            count[num] = 1 + count.get(num, 0)
        
        # create an array of array to store the frequency of the number base on their index
        for num, count in count.items(): 
            freq[count].append(num)
        
        res = []
        for i in range(len(freq) - 1, 0, -1): # iterates over the freq array from the highest
        # frequency number to the lowest frequency number 
            for num in freq[i]: 
                res.append(num)
                # if the length of the result array is equal to the k then return 
                if len(res) == k: 
                    return res