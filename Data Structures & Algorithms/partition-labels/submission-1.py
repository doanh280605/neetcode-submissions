class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        table = {}
        res = []
        size = 0
        start = 0 

        for i in range(len(s)): 
            table[s[i]] = i

        for i in range(len(s)): 
            size = max(size, table[s[i]])

            if i == size: 
                res.append(size - start + 1)
                start = i + 1
        
        return res