class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = dict()
        for num in nums:
            if not count.get(num):
                count[num] = 0
            count[num] += 1
        return any(c > 1 for c in count.values())