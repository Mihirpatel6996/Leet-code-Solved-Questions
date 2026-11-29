class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five,ten = 0,0

        for i in range(0,len(bills)):
            if bills[i] == 5:
                five+=1
            elif bills[i] == 10:
                if five:
                    five-=1
                    ten +=1
                else:
                    return False
            elif bills[i] ==20:
                if ten and five:
                    ten -=1
                    five-=1
                elif five >= 3:
                    five -=3
                else:
                    return False
        
        return True

                
        