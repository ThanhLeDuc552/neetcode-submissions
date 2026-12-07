class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        reconstructed = ''.join(['' + char for char in s if char.isalpha() or char.isnumeric()])
        return reconstructed == reconstructed[::-1]