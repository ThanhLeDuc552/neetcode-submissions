class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        prod: 32-bit int
        output[i] = E(input) / input[i]
        len(output) = len(input)

        
        '''
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        # fill prefix
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i - 1]
        
        # fill suffix
        for j in range(len(nums) - 2, -1, -1):
            suffix[j] = suffix[j + 1] * nums[j + 1]

        # final arr
        return [prefix[i] * suffix[i] for i in range(len(nums))]