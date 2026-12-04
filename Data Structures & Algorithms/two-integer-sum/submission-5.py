class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d_nums = dict()
        idx = 0
        for num in nums:
            if (d_nums.get(num)):
                d_nums[num].append(idx)
            else:
                d_nums[num] = [idx]
            idx += 1

        for num in d_nums.keys():
            a = d_nums.get(target - num)
            if a:
                if (len(a) > 1): #case target composed of 2 same vals but diff idx
                    return a
                elif target - num != num: #case target composed of 2 different vals
                    return (d_nums[num] + a)
            