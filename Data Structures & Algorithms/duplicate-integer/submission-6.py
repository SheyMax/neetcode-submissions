class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        seen = set()
        for nb in nums:
            if nb in seen:
                return True
            else:
                seen.add(nb)
        return False
        