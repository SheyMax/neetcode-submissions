class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        frequencies = {}
        bucket = [[] for _ in range(len(nums)+1)]
        result = []

        for nb in nums:
            frequencies[nb] = frequencies.get(nb, 0) + 1
        
        for nb, freq in frequencies.items():
            bucket[freq].append(nb)

        for i in range(len(bucket)-1, 0, -1):
            for j in bucket[i]:
                result.append(j)
                if len(result) == k:
                    return result