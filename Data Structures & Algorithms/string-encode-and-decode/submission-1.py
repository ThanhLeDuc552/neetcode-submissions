class Solution:
    '''
    Given a list of strings
    - string can contain any character (even space or newline)
    
    encode the list into a single str such that the decode can convert back to the org list

    1. convert a type of ds to string and back
    - dict: the string can already contain the syntax
    - list: nah

    2. convert to num
    - ascii char -> its oct pos (o(k), k = len(str) => o(nk))
    - join the num list (delim random, within differ between) (o(n))
    - run split twice, get the num string, convert digit -> int -> correspond string
    - ord(char) -> return ascii code
    - chr(ascii) -> return char

    '''
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ''
        encoded_strs = []
        for s in strs:
            encoded_str = []
            if s:
                for char in s:
                    encoded_str.append(str(ord(char)))
                encoded_strs.append(' '.join(encoded_str))
            else: 
                encoded_strs.append(str(257))
        return '/'.join(encoded_strs)
        
    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        org_strs = []
        for sub_s in s.split('/'):
            org_str = ''
            for _ascii in sub_s.split(' '):
                _ascii = int(_ascii)
                if _ascii != 257:
                    org_str += chr(_ascii)
            org_strs.append(org_str)
        return org_strs