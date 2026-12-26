class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = Counter(bulbs)
        return [i for i in range(1, 101) if count[i] % 2 == 1]
        