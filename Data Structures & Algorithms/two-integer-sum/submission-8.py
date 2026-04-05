class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = defaultdict(int)

        for i, num in enumerate(nums):
            mp[num] = i 

        for i, num in enumerate(nums):
            diff = target - num
            if diff in mp and mp[diff] != i:
                return [i, mp[diff]]
        
        return []
            

