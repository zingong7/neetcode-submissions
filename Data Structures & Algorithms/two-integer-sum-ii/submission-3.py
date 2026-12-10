class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        sorted(numbers)
        st = 0
        end = len(numbers) - 1

        while st <= end:
            addition = numbers[st] + numbers[end]
            if addition == target:
                return [st + 1,end + 1]
            elif addition > target:
                end -= 1
            else:
                st += 1

            
        