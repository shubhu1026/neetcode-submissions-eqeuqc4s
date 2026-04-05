class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {}

        for i,n in enumerate(nums): 
            remainder = target - n

            if remainder in mp:
                return [mp[remainder], i]
            
            mp[n] = i

        