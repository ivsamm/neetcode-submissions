class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i, val in enumerate(nums):
            dif = target - val
            if dif in d.keys():
                return sorted([i, d[dif]])
            else:
                d[val] =  i;

        return [-1,-1]

