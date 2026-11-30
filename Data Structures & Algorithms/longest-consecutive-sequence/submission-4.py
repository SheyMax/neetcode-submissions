class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums = set(nums)
        length = 0
        for nb in nums:
            if nb-1 not in nums:
                count = 0
                while nb+count in nums:
                    count += 1
                if count > length:
                    length = count
        return length
                