class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        brute force: (o(nlogn))
        - dict: counting
        - sort dict
        - get k elems using list cut through key
        '''
        count = dict() # for counting
        for n in nums:
            if n not in count:
                count[n] = 0
            count[n] += 1
        c = sorted(count.keys(), key = lambda k: count[k])
        return c[-1:-k-1:-1]