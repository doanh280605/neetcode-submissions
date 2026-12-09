class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)

        if n % groupSize:
            return False 

        count = Counter(hand) # count the freq of each card value using a map 
        hand.sort() 

        for num in hand: 
            if count[num]: 
                for i in range(num, num + groupSize): 
                    if not count[i]: 
                        return False
                    
                    count[i] -= 1
        
        return True
       