class Solution:
    def checkPalindrome(self, s: str, low: int, high: int) -> bool:
        if low >= high:
            return True
        
        if not s[low].isalnum():
            return self.checkPalindrome(s, low+1, high)
        if not s[high].isalnum():
            return self.checkPalindrome(s, low, high-1)
            

        if s[low] == s[high]:
            return self.checkPalindrome(s, low+1, high-1)
            
        else:
            return False



    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        print(s)
        low = 0
        high = len(s) -1 
        return self.checkPalindrome(s, low, high)

        
        