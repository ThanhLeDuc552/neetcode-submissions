class Solution:
    def isPalindrome(self, s: str) -> bool:
        reconstructed = ''.join(['' + char.lower() for char in s if char.isalpha() or char.isnumeric()])
        return reconstructed == reconstructed[::-1]