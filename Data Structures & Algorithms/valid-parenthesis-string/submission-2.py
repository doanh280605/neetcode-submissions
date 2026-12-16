class Solution:
    def checkValidString(self, s: str) -> bool:
        left = [] 
        star = [] 

        for i, c in enumerate(s): 
            if c == "(": 
                left.append(i)
            elif c == "*": 
                star.append(i) # append index because we will compare position of star and left
                # if left is behind star then star cant act as a closing one => failed
            else: 
                if not left and not star:
                    return False
                
                if left: 
                    left.pop() 
                else: 
                    star.pop() 
        
        while left and star: # if both left and star still have sth 
            # we start compare the position, else if one or two empty skip this while and return 
            if left.pop() > star.pop(): 
                return False
        
        return not left

