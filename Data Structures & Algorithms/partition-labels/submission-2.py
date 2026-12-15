class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        table = {} 
        start = 0 
        end = 0 
        res = [] 

        for i in range(len(s)): 
            table[s[i]] = i 
        
        for i in range(len(s)): 
            end = max(end, table[s[i]])

            if i == end: 
                res.append(end - start + 1)
                start = i + 1
        
        return res