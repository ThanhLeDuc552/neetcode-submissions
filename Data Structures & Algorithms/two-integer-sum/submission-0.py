class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
        - len >= 2
        - nums[i] + nums[j] = target
        - i != j
        - every input has exactly 1 pair satisfy this

        1. brute: o(n^2)
        2. prefix sum: only for sum in window
        3. 
        '''
        for i in range(len(nums) - 1):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]