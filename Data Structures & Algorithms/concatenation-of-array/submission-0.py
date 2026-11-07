class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        anw = []
        for j in range(2):
            for i in nums:
                anw.append(i)
        return anw