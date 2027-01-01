class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1

        while right > left:

            sum = numbers[right] + numbers[left]

            if sum > target:
                right -= 1
            elif sum < target:
                left += 1
            elif sum == target:
                return [1 + left, 1 + right]