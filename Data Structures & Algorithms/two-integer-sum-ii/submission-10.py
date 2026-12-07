class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ptr1 = 0
        ptr2 = len(numbers)-1
        while True:
            print(f'{ptr1} {ptr2}')
            _sum = numbers[ptr1] + numbers[ptr2]
            if _sum == target and ptr2 > ptr1:
                return [ptr1 + 1, ptr2 + 1]
            elif _sum > target:
                while ptr2 > 0 and numbers[ptr2] == numbers[ptr2 - 1]:
                    ptr2 -= 1
                ptr2 -= 1
            else:
                while ptr1 < len(numbers) - 1 and numbers[ptr1] == numbers[ptr1 + 1]:
                    ptr1 += 1
                ptr1 += 1
            
            
