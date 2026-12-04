class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        brute force: (o(nlogn))
        - dict: counting
        - sort dict
        - get k elems using list cut through key

        dict n:f -> dict f:n (still sort the frequency list)
        '''

        count = dict() # for counting
        for n in nums:
            if n not in count:
                count[n] = 0
            count[n] += 1

        res = [[] for _ in range(len(nums))] # sorted f:n array
        for i in count.keys():
            res[count[i] - 1].append(i)
        k_copy = k
        final = []
        for i in range(len(nums) - 1, -1, -1):
            if res[i]:
                for n in res[i]:
                    if k_copy == 0: break
                    final.append(n)
                    k_copy -= 1
        
        return final