class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev = defaultdict(int)

        for i, val in enumerate(nums):
            diff = target - val
            if diff in prev:
                return [prev[diff], i]
            else:
                prev[val] = i

        return []