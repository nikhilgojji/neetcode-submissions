class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, v in enumerate(nums):
            targ = target - v
            if targ in seen:
                return [seen[targ], i]
            else:
                seen[v] = i

        
