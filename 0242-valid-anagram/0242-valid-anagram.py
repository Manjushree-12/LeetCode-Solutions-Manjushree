class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        freq={}
        for i in range(len(s)):
            freq[s[i]]=freq.get(s[i],0)+1

        for i in range(len(t)):
            freq[t[i]]=freq.get(t[i],0)-1
        for i in freq:
            if freq[i]!=0:
                return False

        return True