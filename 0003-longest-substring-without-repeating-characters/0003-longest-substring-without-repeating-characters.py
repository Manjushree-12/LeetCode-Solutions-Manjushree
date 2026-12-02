class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        max_len=0
        j=0
        sw={}
        for i in range(len(s)):
            while s[i] in sw:
                del sw[s[j]] 
                j+=1
            leng=i-j+1
            max_len=max(max_len,leng)
            sw[s[i]]=i
        return max_len