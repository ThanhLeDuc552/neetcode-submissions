class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        - char appearing same num of time & same char -> dict
        '''
        if (len(s) != len(t)): return False

        #init dict
        dict_s = dict()
        for char in s:
            if not dict_s.get(char):
                dict_s[char] = 0
            dict_s[char] += 1
        
        #char & count check
        for char in t:
            if not dict_s.get(char):
                return False
            if (dict_s[char] == 0):
                return False
            dict_s[char] -= 1
        
        #final count check
        return all(c == 0 for c in dict_s.values())