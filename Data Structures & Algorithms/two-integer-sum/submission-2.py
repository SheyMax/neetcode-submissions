class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        seen = {}

        for index, nb in enumerate(nums):
            rest = target - nb
            if rest in seen:
                return [seen[rest], index]
            seen[nb] = index

        return []