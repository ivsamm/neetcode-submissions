class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        left = 0
        current_sequence = 1
        max_sequence = 1

        for right in range(len(nums)):
            if nums[right] == nums[right - 1]:
                continue

            if nums[right] == nums[right - 1] + 1:
                current_sequence += 1
                max_sequence = max(current_sequence, max_sequence)

            else:
                left = right
                current_sequence = 1
        return max_sequence
