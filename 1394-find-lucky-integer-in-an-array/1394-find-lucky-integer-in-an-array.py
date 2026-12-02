class Solution:
    def findLucky(self, arr: List[int]) -> int:

        freq = {}

        for i in arr:
            freq[i] = freq.get(i, 0) + 1

        lucky = -1

        for key, value in freq.items():
            if key == value:
                lucky = max(lucky, key)

        return lucky
        