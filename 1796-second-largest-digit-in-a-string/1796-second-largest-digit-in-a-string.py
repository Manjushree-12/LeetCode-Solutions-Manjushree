class Solution:
    def secondHighest(self, s: str) -> int:
        
        max_d=-1
        second_max=-1
        for i in range(len(s)):
            if s[i].isdigit():
                num= int(s[i])
                if num > max_d:
                  second_max=max_d
                  max_d=num
                elif num!=max_d and num>second_max:
                  second_max=max(second_max,num)
        return second_max
