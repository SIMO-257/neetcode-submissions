class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        map_nums = {}

        for n in nums:
            if n in map_nums:
                map_nums[n] += 1
            else:
                map_nums[n] = 1

        L = dict(sorted(map_nums.items(), key=lambda item: item[1]))

        return list(L)[-k:]
    