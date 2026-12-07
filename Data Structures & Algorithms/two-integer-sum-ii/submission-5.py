class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            sec_num = target - numbers[i]
            tail = 0
            head = len(numbers) - 1
            mid = (head + tail) // 2
            while True:
                if numbers[mid] == sec_num and mid != i:
                    return [i + 1, mid + 1]
                if numbers[mid] > sec_num:
                    head = mid - 1
                else:
                    tail = mid + 1
                if tail > head:
                    break
                mid = (head + tail) // 2
