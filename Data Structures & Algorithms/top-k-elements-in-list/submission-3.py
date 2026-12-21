from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = Counter(nums)
        sorted_counter = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
        return list(sorted_counter.keys())[:k]