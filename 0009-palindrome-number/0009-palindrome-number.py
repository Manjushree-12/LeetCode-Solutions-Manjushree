class Solution:
    def isPalindrome(self, x: int) -> bool:
        n=x
        rev=0
        while n>0:
            digit=n%10
            rev=10*rev+digit
            n//=10
        if rev==x:
            return True
        return False 
        