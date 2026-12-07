class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i, v in enumerate (nums):
            t = target-v
            if t in map:
                return[map.get(t),i]
            map[v] = i