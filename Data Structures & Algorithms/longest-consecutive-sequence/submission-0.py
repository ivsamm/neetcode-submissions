class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        left = 0
        max_sequence = 1
        current_sequence = 1
        nums.sort()

        for right in range(1, len(nums)):
            if nums[right] == nums[right - 1]:
                continue
            
            if nums[right] == nums[right - 1] + 1:
                current_sequence += 1
                max_sequence = max(max_sequence, current_sequence)
            
            else:
                left = right
                current_sequence = 1
        return max_sequence
